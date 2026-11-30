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

    def test_aligned_structure(self):
        data = self.result()
        self.assertEqual(data['status'], 'aligned-structure')
        self.assertFalse(data['rewritten'])

    def test_four_drift_rules(self):
        data = self.result('--input', str(self.pack / 'fixtures/negative.json'))
        self.assertEqual({x['rule'] for x in data['findings']},
                         {'paragraph-count', 'link-targets', 'code-blocks', 'term-missing'})

    def test_duplicate_link_count_matters(self):
        self.mutate(lambda d: d['pairs'][0].update(translation=d['pairs'][0]['translation'] + '\n[Again](/skills/overview/)\n'))
        self.assertIn('link-targets', {x['rule'] for x in self.result()['findings']})

    def test_unclosed_fence_is_incomplete(self):
        self.mutate(lambda d: d['pairs'][0].update(translation='```sh\nhello'))
        self.assertEqual(self.run_check().returncode, 2)

    def test_wrong_meaning_can_pass_structure(self):
        self.mutate(lambda d: d['pairs'][0].update(translation=d['pairs'][0]['translation'].replace('Use a skill to check.', 'Never use a skill to check.')))
        self.assertEqual(self.result()['status'], 'aligned-structure')


if __name__ == '__main__':
    unittest.main(verbosity=2)
