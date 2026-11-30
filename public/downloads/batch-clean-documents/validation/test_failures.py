"""实测拒绝覆盖、过期预览、误改与撤销；全部使用临时副本。"""
import hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(script,*args,error=None):
    r=subprocess.run([sys.executable,str(script),*map(str,args)],capture_output=True,text=True)
    if error:
        assert r.returncode==1 and error in r.stderr,(r.stdout,r.stderr)
    else: assert r.returncode==0,(r.stdout,r.stderr)
    return r
with tempfile.TemporaryDirectory() as tmp:
    base=Path(tmp);case=base/'fixture';shutil.copytree(ROOT,case)
    script=case/'solution/clean.py';out=base/'output';plan=base/'preview.json'
    before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (case/'input').iterdir()}
    run(script,'preview','--plan',plan)
    assert not out.exists()
    rows=json.loads(plan.read_text());rows[0]['target']='documents/collision.md'
    bad=base/'edited.json';bad.write_text(json.dumps(rows))
    run(script,'apply','--plan',bad,'--output',out,error='stale or edited plan');assert not out.exists()
    source=next((case/'input').glob('*.txt'));original=source.read_bytes();source.write_bytes(original+b'\n')
    run(script,'apply','--plan',plan,'--output',out,error='stale or edited plan');source.write_bytes(original)
    # 原文档结构错误必须在创建输出前拒绝。
    source=case/'input/零散记录 甲.txt';original=source.read_bytes()
    for changed,error in [
        (original.replace('负责人：角色甲\n'.encode(),b''),'missing field'),
        (original.replace(b'DOC-01',b'DOC-02'),'invalid or duplicate id'),
        (original.replace(b'2026/06/03',b'2026/13/03'),'month must be in 1..12'),
    ]:
        source.write_bytes(changed)
        run(script,'apply','--plan',plan,'--output',out,error=error);assert not out.exists()
        source.write_bytes(original)
    run(script,'apply','--plan',plan,'--output',out)
    run(case/'validation/check.py','--output',out)
    run(script,'apply','--plan',plan,'--output',out,error='output exists; no overwrite')
    doc=next((out/'documents').glob('*.md'));saved=doc.read_bytes();doc.write_bytes(saved+b'changed')
    run(script,'rollback','--output',out,error='output changed; preserve and inspect');assert out.exists();doc.write_bytes(saved)
    extra=out/'documents/execution.json';extra.write_text('later note')
    run(script,'rollback','--output',out,error='output changed; preserve and inspect');assert extra.exists();extra.unlink()
    extra_dir=out/'later';extra_dir.mkdir()
    run(script,'rollback','--output',out,error='extra directory');extra_dir.rmdir()
    run(script,'rollback','--output',out);assert not out.exists()
    after={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (case/'input').iterdir()};assert before==after
    print('NEGATIVE PASS: edited/stale plan, invalid fields/date/ID, overwrite, changed/extra-output rollback rejected (exit 1 each)')
    print('ROLLBACK PASS: temporary output removed; input hashes restored/unchanged')
