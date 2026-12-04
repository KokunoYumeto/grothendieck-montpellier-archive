from pathlib import Path
import sys
r=Path('/workspace/scratch/177ff9398e5b/HEXAGON_SERIES_W_CAMP');c=sys.argv[1]
files=sorted((r/'his_french'/c).glob('*.tex'))
a=int(sys.argv[2]) if len(sys.argv)>2 else 0;b=int(sys.argv[3]) if len(sys.argv)>3 else len(files)
for f in files[a:b]:
 print('\nPAGE',c,f.name)
 fr=f.read_text().splitlines();e=r/'his_english'/c/f.name;en=e.read_text().splitlines() if e.exists() else []
 if not en: print('NO ENGLISH FILE')
 for i in range(max(len(fr),len(en))):
  x=fr[i] if i<len(fr) else '';y=en[i] if i<len(en) else ''
  print(str(i+1)+(' BOTH '+x if x==y else ' FR '+x+'\n    EN '+y))
