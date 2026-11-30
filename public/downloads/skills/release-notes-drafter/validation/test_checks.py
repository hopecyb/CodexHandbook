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

    def test_separate_visibility_and_preserve_sources(self):
        data = self.result()
        self.assertEqual([r['source'] for r in data['groups']['user']], ['PR-101', 'PR-102'])
        self.assertEqual([r['source'] for r in data['groups']['internal']], ['PR-103'])
        self.assertEqual([r['source'] for r in data['groups']['unconfirmed']], ['PR-104'])
        self.assertEqual(data['status'], 'draft-not-published')

    def test_invalid_visibility_rejected(self):
        p = self.run_check('--input', str(self.pack / 'fixtures/negative.json'))
        self.assertEqual(p.returncode, 2)
        self.assertIn('invalid visibility', p.stderr)

    def test_duplicate_id_rejected(self):
        self.mutate(lambda d: d['entries'].append(d['entries'][0]))
        self.assertEqual(self.run_check().returncode, 2)

    def test_summary_is_not_invented(self):
        text = '修复空列表导出时报错的问题。'
        self.assertEqual(self.result()['groups']['user'][1]['summary'], text)

    def test_semantic_exaggeration_is_not_detected(self):
        self.mutate(lambda d: d['entries'][0].update(summary='准确率百分之百，速度提升百倍'))
        self.assertIn('百分之百', self.result()['groups']['user'][0]['summary'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
