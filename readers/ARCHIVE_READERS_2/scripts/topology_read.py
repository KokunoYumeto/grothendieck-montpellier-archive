import sys,re
from pathlib import Path
from topology_merge import HUNKS,SRC,OUT,raw_line
cote=sys.argv[1];lo=int(sys.argv[2]);hi=int(sys.argv[3]);mode=sys.argv[4] if len(sys.argv)>4 else 'both'
def display(s):
 if len(s)>1200 and ('\\draw' in s) and s.lstrip().startswith(('\\figure{','\\margin{\\figure{')):
  labels=re.findall(r'\\node[^;]*;',s)
  return '[graphic construction; all node labels: '+(' '.join(labels) if labels else '(none)')+']'
 return s
for n in range(lo,hi+1):
 p=SRC/'french'/cote/f'{cote}_scan{n:03}.tex';e=OUT/'english_new'/cote/p.name
 if not p.exists():continue
 print('\n###',p.stem)
 for i,(f,en) in enumerate(zip(p.read_text().splitlines(),e.read_text().splitlines()),1):
  if f.strip() and not raw_line(f) and not re.match(r'^\s*(?:\.\.\s*controls|--\s*\(|\([-0-9.]+,[-0-9.]+\)(?:--|\.\.))',f):
   if mode in {'both','pair','fr'}:print(i,'FR',display(f))
   if mode in {'both','pair','en'}:print(i,'EN',display(en))
 if mode in {'both','hunks'}:
  for h in HUNKS:
   if h['page']==p.stem:
    print('HUNK',h['hunk'],'OLD FR',h['French before (line numbers)'],'NOW FR',h['French now (line numbers)'])
    for tag,key in [('BEFORE','French before'),('EN OLD','the English now standing there')]:
     for line in h[key].split(' ⏎ '):
      if not raw_line(line) and not re.match(r'^\s*(?:\.\.\s*controls|--\s*\(|\([-0-9.]+,[-0-9.]+\)(?:--|\.\.))',line):print(tag,display(line))
