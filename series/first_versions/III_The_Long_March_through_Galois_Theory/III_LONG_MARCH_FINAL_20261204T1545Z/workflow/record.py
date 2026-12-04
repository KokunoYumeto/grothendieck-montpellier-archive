"""Append manually written entries keyed by the manuscript scan; does not read a manuscript."""
from pathlib import Path
import csv,sys
c=sys.argv[1]
dest=Path('deliver/reading_parts')/f'{c}.tsv'
fresh=not dest.exists()
with dest.open('a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 if fresh:w.writerow(['cote','page_file','what_the_page_does','main_statement','section_or_why'])
 for line in sys.stdin:
  if not line.strip():continue
  n,act,main,label=line.strip().split('|')
  w.writerow([c,f'{c}_scan{int(n):03}.tex',act,main,label])
