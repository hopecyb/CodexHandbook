"""预览、执行与撤销；不移动或改写 input。"""
import argparse,csv,datetime,hashlib,json,re,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def plan():
    aliases={'ID':'id','编号':'id','日期':'date','主题':'title','标题':'title','负责人':'owner','内容':'body','正文':'body'}
    rows=[];ids=set()
    for src in sorted((ROOT/'input').glob('*.txt')):
        data={}
        for line in src.read_text(encoding='utf-8').splitlines():
            if not line.strip(): continue
            pair=re.split('[:：]',line.strip(),maxsplit=1)
            if len(pair)!=2 or pair[0] not in aliases: raise ValueError('unknown field')
            key=aliases[pair[0]]
            if key in data: raise ValueError('duplicate field')
            data[key]=pair[1].strip()
        if set(data)!={'id','date','title','owner','body'} or not all(data.values()): raise ValueError('missing field')
        if not re.fullmatch(r'DOC-\d{2}',data['id']) or data['id'] in ids: raise ValueError('invalid or duplicate id')
        ids.add(data['id']);data['date']=datetime.date.fromisoformat(data['date'].replace('/','-').replace('.','-')).isoformat()
        rows.append(dict(source=src.name,sha256=digest(src),target=f'documents/{data["date"]}_{data["id"]}.md',**data))
    if len(rows)!=3: raise ValueError('expected three documents')
    return sorted(rows,key=lambda r:r['id'])
p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True)
pv=sub.add_parser('preview');pv.add_argument('--plan',type=Path,required=True)
ap=sub.add_parser('apply');ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
rb=sub.add_parser('rollback');rb.add_argument('--output',type=Path,required=True)
a=p.parse_args()
if a.cmd=='preview':
    if a.plan.exists(): raise FileExistsError('plan exists; choose a new path')
    a.plan.write_text(json.dumps(plan(),ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PREVIEW PASS: 3 mappings; no documents written')
elif a.cmd=='apply':
    rows=plan()
    if json.loads(a.plan.read_text())!=rows: raise ValueError('stale or edited plan')
    if a.output.exists(): raise FileExistsError('output exists; no overwrite')
    a.output.mkdir(parents=True);(a.output/'documents').mkdir()
    try:
        for r in rows:
            (a.output/r['target']).write_text(f'# {r["title"]}\n\n编号：{r["id"]}\n日期：{r["date"]}\n负责人：{r["owner"]}\n\n{r["body"]}\n',encoding='utf-8')
        with (a.output/'fields.csv').open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=['id','date','title','owner']);w.writeheader();w.writerows({k:r[k] for k in w.fieldnames} for r in rows)
        hashes={str(f.relative_to(a.output)):digest(f) for f in sorted(a.output.rglob('*')) if f.is_file()}
        (a.output/'execution.json').write_text(json.dumps({'files':hashes,'sources':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    except Exception:
        shutil.rmtree(a.output);raise
    print('APPLY PASS: 3 documents; originals unchanged')
else:
    # 仅删除完整、未被后续修改的本工具产物；有新增文件或编辑时拒绝。
    out=a.output.resolve()
    if out in [ROOT, ROOT/'input', ROOT/'solution', ROOT/'validation']: raise ValueError('protected directory')
    log=json.loads((out/'execution.json').read_text());expected=log['files']
    if set(expected)!={f'documents/2026-06-0{i+2}_DOC-0{i}.md' for i in range(1,4)}|{'fields.csv'}: raise ValueError('invalid manifest')
    actual={str(f.relative_to(out)):digest(f) for f in out.rglob('*') if f.is_file() and f.relative_to(out)!=Path('execution.json')}
    if actual!=expected: raise ValueError('output changed; preserve and inspect')
    if log['sources']!=plan(): raise ValueError('sources changed')
    if set(str(f.relative_to(out)) for f in out.rglob('*') if f.is_dir())!={'documents'}: raise ValueError('extra directory')
    shutil.rmtree(out);print('ROLLBACK PASS: generated directory removed; originals unchanged')
