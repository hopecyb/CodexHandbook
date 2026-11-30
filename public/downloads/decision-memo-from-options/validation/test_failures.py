"""负向测试：只写支持推荐的证据；保留数值表。"""
import shutil,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'biased';shutil.copytree(ROOT/'solution',out)
    shutil.copyfile(ROOT/'validation/failures/biased-memo.md',out/'memo.md')
    result=subprocess.run([sys.executable,str(ROOT/'validation/check.py'),'--output',str(out)],capture_output=True,text=True)
    assert result.returncode!=0 and 'missing opposing or supporting evidence' in result.stderr
    print('NEGATIVE PASS: biased memo rejected (checker exit 1)')
