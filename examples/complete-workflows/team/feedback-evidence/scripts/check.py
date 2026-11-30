"""从原始反馈重新计数，不把重复来信当作不同用户。"""
import argparse
from collections import Counter
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {frozenset(s.split()) for s in (
    'F01 F04 F08 F13 F17 F20', 'F02 F07 F14 F19', 'F03 F09 F12 F16',
    'F05 F10 F18', 'F11 F15', 'F06',
)}


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def check(path):
    raw = read(ROOT / 'starter/feedback.csv')
    source = {r['反馈编号']: r for r in raw}
    if len(raw) != 20 or len(source) != 20:
        raise ValueError('起始数据应有 20 个不同的反馈编号')
    rows = read(path)
    seen, groups = Counter(), set()
    for row in rows:
        ids = row['反馈编号'].split()
        if not ids or set(ids) - source.keys():
            raise ValueError('每一行都需要可回查的反馈编号')
        seen.update(ids)
        group = frozenset(ids)
        groups.add(group)
        distinct_users = {source[key]['用户编号'] for key in ids}
        if int(row['反馈条数']) != len(ids) or int(row['独立用户数']) != len(distinct_users):
            raise ValueError(f"{ids[0]}：反馈条数或独立用户数有误")
        quote = row['引文编号']
        if quote not in group or row['代表原话'] != source[quote]['原话']:
            raise ValueError(f"{ids[0]}：引文应逐字来自本组")
        if not row['问题'].strip() or not row['下一步核实'].strip():
            raise ValueError(f"{ids[0]}：问题与待核实的问题均需填写")
    if seen != Counter(source.keys()):
        raise ValueError('20 个编号应各出现一次：请查漏项与跨行重复')
    if groups != GROUPS:
        raise ValueError('与本题的分组口径不同；按出问题的环节和现象逐行复核')
    n_users = len({r['用户编号'] for r in raw})
    print(f'PASS：{len(rows)} 个问题；{len(seen)} 条反馈各出现一次；全表 {n_users} 位独立用户；引文和组内人数已核对')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('table', type=Path, nargs='?', default=ROOT / 'solution/issues.csv')
    try:
        check(p.parse_args().table)
    except (ValueError, KeyError, OSError) as e:
        p.exit(1, f'未通过：{e}\n')
