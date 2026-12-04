"""Append a batch of individually authored page reports after validating the whole batch."""
import csv
import os
import sys
from pathlib import Path
c=sys.argv[1]
target=Path('work/records')/(c+'.tsv')
header=['cote','page_file','what_the_page_does','main_statement','section_or_why']
with target.open() if target.exists() else open(os.devnull) as f:
    old=list(csv.reader(f,delimiter='\t')) or [header]
seen={r[1] for r in old[1:]}
for line in sys.stdin:
    n,label,does,stmt=line.rstrip('\n').split('|',3)
    name=f'{c}_scan{int(n):03}.tex'
    if name in seen or not Path('source/his_french',c,name).is_file():
        raise ValueError(name)
    seen.add(name)
    old.append([c,name,does,stmt,'sec:'+label])
tmp=target.with_suffix('.pending')
with tmp.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(old)
tmp.replace(target)
