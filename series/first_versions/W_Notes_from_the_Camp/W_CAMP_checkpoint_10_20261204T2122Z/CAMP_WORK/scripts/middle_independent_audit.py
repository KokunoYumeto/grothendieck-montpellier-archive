"""Append manually decided nonauthor audit rows; no semantic inference."""
import csv
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
def rows(*items):
 p=BASE/'audit'/'MIDDLE_ROOT_ROW_AUDIT.tsv'
 fresh=not p.exists()
 with p.open('a',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  if fresh:w.writerow(['record_file','row_key','section','status','raw_checked','prose_checked','assessment','repair'])
  for item in items:
   assert len(item)==8,item
   w.writerow(item)
