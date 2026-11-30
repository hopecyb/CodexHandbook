"""独立读取源 CSV 和 SVG 几何，不导入生成器。"""
import argparse,csv,hashlib,json,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'solution');a=p.parse_args()
for n,h in json.loads((ROOT/'validation/input-manifest.json').read_text()).items():
    assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h, 'input changed'
with (ROOT/'input/monthly.csv').open() as f: source=list(csv.DictReader(f))
with (a.output/'chart-data.csv').open() as f: assert list(csv.DictReader(f))==source, 'CSV differs'
assert [int(r['views']) for r in source]==[1200,1500,1350,1800,1650,2100]
ns={'s':'http://www.w3.org/2000/svg'};svg=ET.parse(a.output/'chart.svg').getroot()
assert svg.attrib['viewBox']=='0 0 800 440' and svg.attrib['role']=='img'
assert svg.find('s:title',ns) is not None and svg.find('s:desc',ns) is not None
bars=[r for r in svg.findall('.//s:rect',ns) if 'data-month' in r.attrib]
assert len(bars)==6
for bar,row in zip(bars,source):
    b=bar.attrib; v=int(row['views'])
    assert b['data-month']==row['month'] and int(b['data-value'])==v
    assert float(b['height'])==v/8 and float(b['y'])+float(b['height'])==360, 'misleading geometry'
labels=[t.text for t in svg.findall('.//s:text',ns)]
assert all(str(v) in labels for v in [0,600,1200,1800,2400,1500,1350,1650,2100])
report=(a.output/'report.md').read_text()
assert all(t in report for t in ['2100','900','75%','并非逐月上涨','非去重人数','chart.svg','chart-data.csv'])
print('CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%')
