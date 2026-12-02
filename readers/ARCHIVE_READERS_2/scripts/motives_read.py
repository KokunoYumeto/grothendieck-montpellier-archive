import re,sys
from pathlib import Path
ROOT=Path('/workspace/scratch/11746215f628');c,lo,hi=sys.argv[1:4];lang=sys.argv[4] if len(sys.argv)>4 else 'en'
d=ROOT/('archive_work/french' if lang=='fr' else 'final_work/reports/motives_drafts')/c
for p in sorted(d.glob('*.tex')):
 n=int(p.stem[-3:])
 if not int(lo)<=n<=int(hi):continue
 print('\n===',p.stem,'===')
 for i,l in enumerate(p.read_text().splitlines(),1):
  if not l.strip() or l.lstrip().startswith('%'):continue
  # Drawing geometry and formatting are separately compared by check_pages;
  # semantic node labels remain visible in this editorial reading view.
  l=re.sub(r'\\begin\{tikzpicture\}(?:\[[^\]]*\])?', '<picture>',l)
  l=re.sub(r'\\end\{tikzpicture\}', '</picture>',l)
  l=re.sub(r'\\(?:draw|fill|path|coordinate)(?:\[[^\]]*\])?[^;]*;', '<drawing>',l)
  if l.count('<drawing>') and not re.search(r'[A-Za-zÀ-ÿ]{3,}',l.replace('<drawing>','').replace('<picture>','').replace('</picture>','')):continue
  if l.strip() in ('\\[','\\]','\\(','\\)','\\end{tikzcd}}','\\end{tikzcd}','\\end{aligned}','\\end{array}','\\end{tabular}','\\begin{aligned}','\\end{equation}'):continue
  # Strip nonsemantic font wrappers only in the reading display, preserving
  # diplomatic marks, every alternative, and every mathematical character.
  for macro in ['handwritten','uline','uuline']:
   pat='\\'+macro+'{'
   while pat in l:
    a=l.index(pat);b=a+len(pat);j=b;depth=1
    while j<len(l) and depth:
     if l[j]=='{' and (j==0 or l[j-1]!='\\'):depth+=1
     if l[j]=='}' and (j==0 or l[j-1]!='\\'):depth-=1
     j+=1
    if depth:break
    l=l[:a]+l[b:j-1]+l[j:]
  l=l.replace('\\deleted{','D{').replace('\\inserted{','I{').replace('\\unsure{','U{')
  print(f'{i}: {l}')
