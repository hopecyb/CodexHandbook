"""只读预览固定练习材料。演练在新建的临时副本中进行，随后自动回退。"""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

START = Path(__file__).resolve().parents[1] / 'starter' / 'inbox'


def snapshot(root):
    """记录文件路径、字节摘要和目录；拒绝符号链接和特殊文件。"""
    if root.is_symlink() or not root.is_dir():
        raise ValueError("需要普通练习目录")
    state = {}
    for p in root.rglob('*'):
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            raise ValueError(f"练习不处理链接：{rel}")
        if p.is_dir():
            state[rel] = 'dir'
        elif p.is_file():
            state[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
        else:
            raise ValueError(f"练习不处理特殊文件：{rel}")
    return state


def plan(root):
    state = snapshot(root)
    rows = []
    for name in sorted(state):
        if state[name] == 'dir':
            continue
        path = Path(name)
        if len(path.parts) != 1:
            rows.append(('已归档', name, ''))
            continue
        if name.startswith('纪要-') and path.suffix == '.md':
            folder = '会议'
        elif name.startswith('票据-') and path.suffix == '.csv':
            folder = '账单'
        else:
            rows.append(('待确认', name, ''))
            continue
        target = folder + '/' + name
        status = '同名冲突' if target in state or state.get(folder, 'dir') != 'dir' else '移动'
        rows.append((status, name, target))
    return rows


def matches_reference(rows):
    # 用户批准的是教材里的三项，不因新增同前缀文件而自动扩大。
    reference = START.parents[1] / 'solution' / 'preview.csv'
    with reference.open(encoding='utf-8-sig', newline='') as f:
        expected = [(r['判定'], r['原位置'], r['拟去向']) for r in csv.DictReader(f)]
    return sorted(rows) == sorted(expected)


def move_new(src, dest):
    # 同一临时文件系统内创建硬链接；若目标已经存在，link 直接失败，不会替换。
    os.link(src, dest)
    src.unlink()


def apply(root, rows):
    moved, created = [], []
    for action, source, target in rows:
        if action != '移动':
            continue
        dst = root / target
        if not dst.parent.exists():
            dst.parent.mkdir()
            created.append(dst.parent)
        move_new(root / source, dst)
        moved.append((source, target))
    return moved, created


def undo(root, moved, created, expected):
    if snapshot(root) != expected:
        raise ValueError("副本自整理后有变化，停止回退")
    for source, target in reversed(moved):
        move_new(root / target, root / source)
    for folder in reversed(created):
        folder.rmdir()  # 只删除本次创建且已空的目录


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['preview', 'rehearse'], nargs='?', default='preview')
    parser.add_argument('--approve', action='store_true', help='确认在临时副本中演练')
    args = parser.parse_args()
    if args.mode == 'rehearse' and not args.approve:
        parser.error('请先看 preview，再使用 rehearse --approve')
    before = snapshot(START)
    rows = plan(START)
    for status, name, target in rows:
        print(' | '.join((status, name, target or '原位')))
    if args.mode == 'preview':
        print('仅预览：未写入文件')
        return
    if not matches_reference(rows):
        parser.exit(1, '预览与练习参考清单不同；没有执行，请重新核对材料\n')
    with TemporaryDirectory(prefix='handbook-organizer-') as temp:
        copy = Path(temp) / 'inbox'
        shutil.copytree(START, copy)
        if snapshot(copy) != before or plan(copy) != rows:
            raise ValueError('副本与预览不一致')
        moved, created = apply(copy, rows)
        after = snapshot(copy)
        expected = dict(before)
        for directory in created:
            expected[directory.relative_to(copy).as_posix()] = 'dir'
        for source, target in moved:
            expected[target] = expected.pop(source)
        if after != expected:
            raise ValueError('位置或内容不符合预览')
        for source, target in moved:
            print(f'已在副本移动：{source} → {target}')
        undo(copy, moved, created, after)
        if snapshot(copy) != before or snapshot(START) != before:
            raise ValueError('回退与起始材料不一致')
        print(f'副本已回退 {len(moved)} 项：路径、目录和文件内容与起点一致；起始材料未变')


if __name__ == '__main__':
    main()
