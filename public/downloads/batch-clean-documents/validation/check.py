"""固定样例独立期望值，不复用清洗函数。"""
import argparse,csv,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'solution/reference');a=p.parse_args()
for n,h in json.loads((ROOT/'validation/input-manifest.json').read_text()).items():
    assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,'input changed'
expected=[['DOC-01','2026-06-03','选题会','角色甲'],['DOC-02','2026-06-04','素材盘点','角色乙'],['DOC-03','2026-06-05','发布回看','角色丙']]
with (a.output/'fields.csv').open(encoding='utf-8') as f: assert list(csv.reader(f))==[['id','date','title','owner']]+expected,'fields differ'
body=['确认两篇草稿。','缺少一张合成封面。','核对公开前清单。']
for row,b in zip(expected,body):
    key,day,title,owner=row
    assert (a.output/f'documents/{day}_{key}.md').read_text()==f'# {title}\n\n编号：{key}\n日期：{day}\n负责人：{owner}\n\n{b}\n','document differs'
log=json.loads((a.output/'execution.json').read_text())
assert len(log['files'])==4 and len(log['sources'])==3
for name,h in log['files'].items(): assert hashlib.sha256((a.output/name).read_bytes()).hexdigest()==h,'manifest differs'
assert len(list((a.output/'documents').glob('*.md')))==3
print('CHECK PASS: 3 names, bodies, fields; input hashes unchanged')
