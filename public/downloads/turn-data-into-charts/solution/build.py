"""Python 标准库；固定教学数据，生成可离线打开的 SVG。"""
import argparse, csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('--output', type=Path, default=ROOT/'solution')
a = p.parse_args()
rows = list(csv.DictReader((ROOT/'input/monthly.csv').open(encoding='utf-8')))
a.output.mkdir(parents=True, exist_ok=True)
with (a.output/'chart-data.csv').open('w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['month','published_items','views']); w.writeheader(); w.writerows(rows)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="0 0 800 440" aria-labelledby="title desc">',
         '<title id="title">2026 年 1—6 月总浏览次数（合成数据）</title>',
         '<desc id="desc">纵轴从零开始，上限 2400 次；横轴为月份，柱顶标注原值。</desc>',
         '<rect width="800" height="440" fill="white"/>',
         '<g font-family="system-ui, sans-serif" font-size="16" fill="#172554">',
         '<text x="60" y="25">总浏览次数（次）</text>']
for tick in range(0, 2401, 600):
    y = 360-tick/8
    parts += [f'<path d="M60 {y} H760" stroke="#cbd5e1"/>', f'<text x="10" y="{y+5}">{tick}</text>']
for i,r in enumerate(rows):
    v=int(r['views']); x=85+i*110; h=v/8
    parts += [f'<rect data-month="{r["month"]}" data-value="{v}" x="{x}" y="{360-h}" width="60" height="{h}" fill="#2563eb"/>',
              f'<text x="{x}" y="{350-h}">{v}</text>', f'<text x="{x-5}" y="390">{r["month"]}</text>']
parts += ['<text x="60" y="425">完整自然月；非去重人数，不推断增长原因。</text>','</g></svg>']
(a.output/'chart.svg').write_text('\n'.join(parts),encoding='utf-8')
first,last=int(rows[0]['views']),int(rows[-1]['views'])
(a.output/'report.md').write_text(f'# 月度汇报页\n\n![月度总浏览次数](chart.svg)\n\n2026 年 6 月总浏览次数为 {last} 次，比 1 月增加 {last-first} 次（{(last-first)/first:.0%}），期间并非逐月上涨。\n\n口径：合成数据，完整自然月，浏览次数非去重人数。来源：input/monthly.csv 第 2—7 行；图表数据见 chart-data.csv。纵轴 0—2400 次，间隔 600 次。无因果证据，不归因于内容质量或发布频率。\n',encoding='utf-8')
print('BUILD PASS: chart.svg, chart-data.csv, report.md')
