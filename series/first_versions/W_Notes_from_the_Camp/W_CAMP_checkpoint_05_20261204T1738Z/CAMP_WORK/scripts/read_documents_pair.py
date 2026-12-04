from pathlib import Path
import sys
r=Path('/workspace/scratch/177ff9398e5b/HEXAGON_SERIES_W_CAMP');c=sys.argv[1]
files=sorted((r/'his_french'/c).glob('*.tex'))
start=int(sys.argv[2]) if len(sys.argv)>2 else 0;end=int(sys.argv[3]) if len(sys.argv)>3 else len(files)
for p in files[start:end]:
 a=p.read_text().splitlines();ep=r/'his_english'/c/p.name;b=ep.read_text().splitlines() if ep.exists() else []
 print('\n===',p.name,'French/English paired; matching lines printed once ===')
 for i in range(max(len(a),len(b))):
  x=a[i] if i<len(a) else '';y=b[i] if i<len(b) else ''
  if x==y:print(f'{i+1} BOTH {x}')
  else:
   print(f'{i+1} FR {x}');print(f'{i+1} EN {y}')
