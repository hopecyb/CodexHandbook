"""负向测试：临时副本截断柱形；不改参考答案。"""
import shutil,subprocess,sys,tempfile,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'bad';shutil.copytree(ROOT/'solution',out)
    p=out/'chart.svg';tree=ET.parse(p)
    for r in tree.getroot().iter():
        if 'data-month' in r.attrib:
            r.set('height',str(float(r.attrib['height'])-75))
            r.set('y',str(float(r.attrib['y'])+75))
    tree.write(p,encoding='unicode')
    result=subprocess.run([sys.executable,str(ROOT/'validation/check.py'),'--output',str(out)],capture_output=True,text=True)
    assert result.returncode!=0 and 'misleading geometry' in result.stderr
    print('NEGATIVE PASS: truncated bars rejected (checker exit 1)')
