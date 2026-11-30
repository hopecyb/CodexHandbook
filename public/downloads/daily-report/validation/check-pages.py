#!/usr/bin/env python3
"""Check only the two a1 case pages, not the shared site build."""
import argparse
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root', type=Path, required=True)
args = parser.parse_args()
paths = ['automate-a-daily-report.md', 'understand-a-codebase.md']
complete = all(len((text := (args.root / 'src/content/docs/cases' / name).read_text())) >= 4000 and all(token in text for token in ['## 最小示例', '## 完整练习', '## 错误示例与改写', '## 验证方式', '## 失败恢复', '## 实际运行记录', '2026-11-30', '/illustrations/zh/a1-']) for name in paths)
print('pages: PASS (2 complete cases)' if complete else 'pages: FAIL (original thin cases or incomplete edit)')
sys.exit(0 if complete else 1)
