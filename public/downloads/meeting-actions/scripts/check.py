"""核对这一次会议的表，不要求事项与下一步照抄参考用词。"""
import argparse
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    'M02': ('已承诺', '方晴', '2026-10-09 17:00'),
    'M03': ('提议', '未定', '未定'),
    'M04': ('待确认', '未定', '未定'),
    'M05': ('已承诺', '周禾', '未定'),
}


def check(file):
    notes = (ROOT / 'starter/notes.md').read_text(encoding='utf-8')
    quotes = dict(re.findall(r'^- (M\d+) [^：]+：(.+)$', notes, re.M))
    with file.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if len(rows) != len(EXPECTED) or {r['原句编号'] for r in rows} != set(EXPECTED):
        raise ValueError('需要 M02 到 M05 各一项；M01 只是背景')
    for row in rows:
        key = row['原句编号']
        values = tuple(row[c] for c in ('状态', '负责人', '期限'))
        if values != EXPECTED[key]:
            raise ValueError(f'{key}：状态、负责人或期限与原话不符')
        if row['原句'] != quotes[key]:
            raise ValueError(f'{key}：请逐字摘录原句')
        if not all(row[c].strip() for c in ('事项', '下一步')):
            raise ValueError(f'{key}：事项与下一步不能为空')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('table', type=Path, nargs='?', default=ROOT / 'solution/actions.csv')
    try:
        check(p.parse_args().table)
    except (KeyError, ValueError, OSError) as e:
        p.exit(1, f'未通过：{e}\n')
    print('PASS：4 项原句可定位；2 项承诺、1 项提议、1 项待确认；负责人和期限有据')
