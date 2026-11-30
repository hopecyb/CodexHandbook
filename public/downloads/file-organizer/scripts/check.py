"""核对预览表，检查回退遇到新文件时能否停手。"""
import csv
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from organize import START, apply, matches_reference, plan, snapshot, undo


def main():
    with (START.parents[1] / 'solution/preview.csv').open(encoding='utf-8', newline='') as f:
        reference = {(r['判定'], r['原位置'], r['拟去向']) for r in csv.DictReader(f)}
    assert len(reference) == 6 and set(plan(START)) == reference
    with TemporaryDirectory() as tmp:
        root = copytree(START, Path(tmp) / 'inbox')
        log, dirs = apply(root, plan(root))
        organized = snapshot(root)
        assert len(log) == 3
        original_name = root / '纪要-排期.md'
        original_name.write_text('后来放入的文件', encoding='utf-8')
        changed = snapshot(root)
        try:
            undo(root, log, dirs, organized)
        except ValueError as e:
            assert str(e) == "副本自整理后有变化，停止回退"
        else:
            raise AssertionError('有冲突时误执行回退')
        assert snapshot(root) == changed
    with TemporaryDirectory() as tmp:
        root = copytree(START, Path(tmp) / 'inbox')
        (root / '纪要-未经批准.md').write_text('新增文件', encoding='utf-8')
        assert not matches_reference(plan(root))
    print('PASS：6 个文件的计划与参考表一致；新增文件不被自动批准；回退遇到新文件时保留现场')


if __name__ == '__main__':
    main()
