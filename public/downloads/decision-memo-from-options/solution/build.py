"""固定材料的参考编排，不宣称自动评估任意报价。"""
import argparse,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'solution');a=p.parse_args()
a.output.mkdir(parents=True,exist_ok=True)
with (a.output/'matrix.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['option','cost_cny','setup_days','csv_export','eligible','evidence'])
    for key,cost,days in [('A',600,2),('B',1800,5),('C',3600,10)]:
        w.writerow([key,cost,days,'yes','yes' if cost<=2400 and days<=7 else 'no',f'{key}-1;{key}-2;{key}-3'])
(a.output/'memo.md').write_text((ROOT/'solution/memo-template.md').read_text(),encoding='utf-8')
print('BUILD PASS: matrix.csv, memo.md')
