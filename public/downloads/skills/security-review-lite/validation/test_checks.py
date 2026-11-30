"""Temporary-copy regression tests; not a model-routing evaluation."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Checks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pack = Path(self.temp.name) / ROOT.name
        shutil.copytree(ROOT, self.pack, ignore=shutil.ignore_patterns('__pycache__'))

    def run_check(self, *args):
        return subprocess.run([sys.executable, '-O', str(self.pack / 'scripts/inspect.py'), *args],
                              capture_output=True, text=True, timeout=10)

    def mutate(self, change):
        path = self.pack / 'fixtures/positive.json'
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data), encoding='utf-8')

    def result(self, *args):
        p = self.run_check(*args)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_package_structure(self):
        for name in ('README.md', 'SKILL.md', 'LICENSE.md', 'references/format.md',
                     'fixtures/trigger-cases.json', 'scripts/inspect.py', 'validation/test_checks.py'):
            self.assertTrue((self.pack / name).is_file(), name)
        text = (self.pack / 'SKILL.md').read_text()
        self.assertTrue(text.startswith('---\nname: ' + self.pack.name + '\n'))
        self.assertIn('description:', text.split('---')[1])

    def test_trigger_fixture_is_design_only(self):
        cases = json.loads((self.pack / 'fixtures/trigger-cases.json').read_text())
        self.assertTrue({'trigger', 'do-not-trigger', 'clarify-if-scope-ambiguous'} <= {x['expected'] for x in cases})

    def test_read_only_and_repeatable(self):
        def snapshot():
            return {str(p.relative_to(self.pack)): p.read_bytes() for p in self.pack.rglob('*') if p.is_file()}
        before = snapshot()
        first, second = self.run_check(), self.run_check()
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(before, snapshot())

    def test_two_rules_severity_and_redaction(self):
        p = self.run_check()
        data = json.loads(p.stdout)
        self.assertEqual(len(data['findings']), 3)
        self.assertEqual({x['severity'] for x in data['findings']}, {'high', 'medium'})
        self.assertEqual(data['findings'][0]['line'], 4)
        self.assertNotIn('SYNTHETIC_NOT_A_REAL_CREDENTIAL', p.stdout)

    def test_clean_control_is_not_audit(self):
        data = self.result('--project', str(self.pack / 'fixtures/negative'))
        self.assertEqual(data['findings'], [])
        self.assertIn('不是完整安全审计', data['boundary'])

    def test_syntax_error_does_not_echo_source(self):
        (self.pack / 'fixtures/positive/app.py').write_text('SECRET = "SYNTHETIC_VALUE" @@@')
        p = self.run_check()
        self.assertEqual(p.returncode, 2)
        self.assertNotIn('SYNTHETIC_VALUE', p.stderr)

    def test_symlink_rejected(self):
        (self.pack / 'fixtures/positive/linked.py').symlink_to(self.pack / 'fixtures/negative/app.py')
        self.assertEqual(self.run_check().returncode, 2)

    def test_shell_true_and_alias_blind_spot(self):
        (self.pack / 'fixtures/positive/app.py').write_text(
            'import subprocess\nfrom os import system as run\nsubprocess.run("echo synthetic", shell=True)\nrun("echo synthetic")\n')
        data = self.result()
        self.assertEqual(len(data['findings']), 1)
        self.assertEqual(data['findings'][0]['rule'], 'dangerous-call')


if __name__ == '__main__':
    unittest.main(verbosity=2)
