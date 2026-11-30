#!/usr/bin/env python3
"""Verify fixed teaching snapshots in disposable copies; never modify inputs."""
from pathlib import Path
import hashlib
import json
import platform
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MULTI = False
records = []
def run(label, args, cwd, expected=0):
    result = subprocess.run([str(a) for a in args], cwd=cwd, text=True, capture_output=True)
    records.append({'label': label, 'command': [str(a) for a in args],
                    'cwd': str(cwd), 'input': 'bundled fixed fixture; see input-manifest.json',
                    'stdout': result.stdout, 'stderr': result.stderr, 'exit': result.returncode})
    assert result.returncode == expected, (label, result.stdout, result.stderr)
    return result

def fingerprints(directory):
    return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(directory.rglob('*')) if p.is_file()}

def tests(label, dest, expected, passed, failed, probes=False):
    if MULTI:
        for test in sorted((ROOT / 'validation').glob('*.test.mjs')):
            shutil.copy2(test, dest / test.name)
    elif probes:
        shutil.copy2(ROOT / 'validation/probes.test.mjs', dest / 'probes.test.mjs')
    args = ['node', '--test', '--test-reporter=tap'] + [p.name for p in sorted(dest.glob('*.test.mjs'))]
    result = run(label, args, dest, expected)
    assert f'# pass {passed}\n' in result.stdout, result.stdout
    assert f'# fail {failed}\n' in result.stdout, result.stdout

before = fingerprints(ROOT / 'starter')
manifest = ROOT / 'validation/input-manifest.json'
if manifest.exists():
    assert json.loads(manifest.read_text()) == before, 'starter differs from recorded input hashes'
with tempfile.TemporaryDirectory(prefix='a2-') as tmp:
    work = Path(tmp) / 'work'
    shutil.copytree(ROOT / 'starter', work)
    tests('BASELINE', work, 1 if MULTI else 0, 0 if MULTI else 1, 4 if MULTI else 0)
    diff = ROOT / 'validation/DIFF_FILE.patch'
    run('PATCH_CHECK', ['git', 'apply', '--check', diff], work)
    run('PATCH_APPLY', ['git', 'apply', diff], work)
    target = ROOT / ('solution' if MULTI else 'proposed')
    for name in before:
        assert (work / name).read_bytes() == (target / name).read_bytes(), name
    tests('MODIFIED', work, 0, 4 if MULTI else 1, 0)
    if not MULTI:
        assert diff.read_bytes() == (ROOT / 'review.patch').read_bytes()
        tests('MODIFIED_PROBES', work, 1, 1, 2, probes=True)
    restored = Path(tmp) / 'rollback'
    shutil.copytree(work, restored)
    if not MULTI:
        (restored / 'probes.test.mjs').unlink()
    run('ROLLBACK', [ROOT / 'ROLLBACK.sh', restored], ROOT)
    for name in before:
        assert hashlib.sha256((restored / name).read_bytes()).hexdigest() == before[name]
    tests('RESTORED_BEHAVIOR', restored, 1 if MULTI else 0, 0 if MULTI else 1, 4 if MULTI else 0)
    if MULTI:
        collision = Path(tmp) / 'collision'
        shutil.copytree(ROOT / 'starter', collision)
        run('CONFLICT_A_CHECK', ['git', 'apply', '--check', ROOT / 'failures/agent-a.patch'], collision)
        run('CONFLICT_A', ['git', 'apply', ROOT / 'failures/agent-a.patch'], collision)
        run('CONFLICT_B_ON_BASELINE', ['git', 'apply', '--check', ROOT / 'failures/agent-b.patch'], restored)
        run('CONFLICT_B_REJECTED', ['git', 'apply', '--check', ROOT / 'failures/agent-b.patch'], collision, 1)
        recovered = Path(tmp) / 'recovered'
        shutil.copytree(ROOT / 'starter', recovered)
        # Coordinator selects A's semantics; B's deduplication patch is not accepted.
        run('RECOVERY_A', ['git', 'apply', ROOT / 'failures/agent-a.patch'], recovered)
        for name in ('summarize.mjs', 'format.mjs'):
            shutil.copy2(ROOT / 'solution' / name, recovered / name)
        tests('RECOVERED_BEHAVIOR', recovered, 0, 4, 0)
    else:
        answer = Path(tmp) / 'answer'
        shutil.copytree(ROOT / 'solution', answer)
        tests('REFERENCE_FIX', answer, 0, 3, 0)
    # The modified copy remains changed until the temporary exercise finishes.
    for name in before:
        assert (work / name).read_bytes() == (target / name).read_bytes()
assert before == fingerprints(ROOT / 'starter'), 'starter changed'
# Publish only actual observations; durations/temporary paths are raw evidence.
(ROOT / 'validation/input-manifest.json').write_text(json.dumps(before, indent=2) + '\n')
(ROOT / 'validation/run-output.json').write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
summary = ['# 实跑记录：2026-11-30', '',
           '环境：' + platform.platform() + '; ' + subprocess.check_output(['node','--version'], text=True).strip(),
           'Python ' + platform.python_version() + '; ' + subprocess.check_output(['git','--version'], text=True).strip(),
           '作者固定样本自检；未启动多 Agent、Codex 客户端或远程 CI。',
           '命令在练习根执行：python3 validation/check.py；退出 0。',
           '输入 SHA-256：validation/input-manifest.json；原件前后哈希一致。',
           '临时副本已自动清理，随包目标快照仍保持修改后内容。', '',
           'changed field: ' + ('normalize / summarize / format contracts' if MULTI else 'effectiveDiscount: Math.max(discountPercent, 20); receipt quote style'),
           'MODIFIED_FILE: ' + str(target / ('normalize.mjs' if MULTI else 'totals.mjs')),
           'DIFF_FILE: ' + str(diff),
           'VERIFICATION: ' + str(ROOT / 'VERIFICATION.txt'),
           'ROLLBACK: ' + str(ROOT / 'ROLLBACK.sh'), '']
for item in records:
    summary.extend([f"## {item['label']}", 'cwd: ' + item['cwd'],
                    'command: ' + ' '.join(item['command']), 'input: ' + item['input'],
                    'exit: ' + str(item['exit']), 'stdout:', item['stdout'], 'stderr:', item['stderr']])
summary += ['恢复状态：逆补丁后的文件逐项 SHA-256 等于 starter；恢复后的测试结果等于基线。',
            '未验证：真实模型分派与审查质量、远程 CI、Windows、生产输入；人工仍需阅读文稿和评分。']
(ROOT / 'VERIFICATION.txt').write_text('\n'.join(summary) + '\n')
# Reopen all four artifact types claimed by this run.
for artifact in (target / ('normalize.mjs' if MULTI else 'totals.mjs'), diff,
                 ROOT / 'VERIFICATION.txt', ROOT / 'ROLLBACK.sh'):
    assert artifact.read_bytes()
for item in records:
    print(f"{item['label']}: exit={item['exit']}")
print('result: PASS; starter hashes unchanged; rollback restored baseline')
