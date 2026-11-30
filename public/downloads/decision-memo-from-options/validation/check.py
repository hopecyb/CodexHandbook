"""独立核对固定报价与来源；不以关键词证明决策质量。"""
import argparse,csv,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'solution');a=p.parse_args()
for n,h in json.loads((ROOT/'validation/input-manifest.json').read_text()).items():
    assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,'input changed'
with (a.output/'matrix.csv').open(encoding='utf-8') as f: rows=list(csv.DictReader(f))
assert len(rows)==3
for r,key in zip(rows,'ABC'):
    src=(ROOT/f'input/option-{key}.md').read_text()
    cost=int(re.search(r'固定费用 (\d+) 元',src)[1]);days=int(re.search(r'(\d+) 天内',src)[1])
    assert r==dict(option=key,cost_cny=str(cost),setup_days=str(days),csv_export='yes',eligible='yes' if cost<=2400 and days<=7 else 'no',evidence=f'{key}-1;{key}-2;{key}-3'),'matrix differs'
text=(a.output/'memo.md').read_text()
for key in 'ABC':
    for i in range(1,4): assert f'{key}-{i}' in text,'missing opposing or supporting evidence'
assert all(x in text for x in ['1200','3 天','续年','附件','不付款','1000','暂停推荐']), 'missing conditions'
print('CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present')
