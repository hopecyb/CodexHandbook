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

    def test_impact_and_major_risk(self):
        data = self.result()
        self.assertEqual(data['plans'][0]['affected'], ['src/app.js', 'tests/app.test.js'])
        self.assertEqual(data['plans'][0]['risk'], 'major-change')
        self.assertFalse(data['executed_install'])
        self.assertEqual(len(data['plans'][0]['rollback']), 2)

    def test_unknown_dependency_rejected(self):
        p = self.run_check('--input', str(self.pack / 'fixtures/negative.json'))
        self.assertEqual(p.returncode, 2)
        self.assertIn('unknown dependency', p.stderr)

    def test_unparseable_version_not_guessed(self):
        self.mutate(lambda d: d['targets'].update({'sample-kit': 'workspace:*'}))
        self.assertEqual(self.result()['plans'][0]['risk'], 'unknown-version')

    def test_same_major_is_not_safety_claim(self):
        self.mutate(lambda d: d['targets'].update({'sample-kit': '1.9.0'}))
        data = self.result()
        self.assertEqual(data['plans'][0]['risk'], 'same-major')
        self.assertTrue(data['unknowns'])

    def test_missing_input_fails(self):
        self.assertEqual(self.run_check('--input', str(self.pack / 'missing.json')).returncode, 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
