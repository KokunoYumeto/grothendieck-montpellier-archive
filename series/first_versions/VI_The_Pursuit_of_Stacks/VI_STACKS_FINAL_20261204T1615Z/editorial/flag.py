import csv,sys
from pathlib import Path
c=sys.argv[1]
with (Path('work/records')/(c+'.flags.tsv')).open('a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for line in sys.stdin:
  n,k,old,new,why,confidence=line.strip().split('|')
  w.writerow([c,f'{c}_scan{int(n):03}.tex',k,old,new,why,confidence])
