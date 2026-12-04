"""Print a chosen scan range from the pinned external reader, or find terms by cote and scan."""
import re,sys
from pathlib import Path
base=Path(__file__).resolve().parent/'web'
def pages(c,lang):
 if lang=='en':
  data=(base/'LaLongueMarche_English.tex').read_text().split(r'\section*{Cote 140-'+str(c)+'}')[1].split(r'\section*{Cote 140-')[0]
 else:
  data=(base/f'LM_reader_draft_140-{c}.tex').read_text().split(r'\section*{La Longue Marche, cote')[1]
 parts=re.split(r'\\scanpage\{(\d+)\}',data)
 return {int(n):t for n,t in zip(parts[1::2],parts[2::2])}
if __name__=='__main__':
 c,mode=sys.argv[1:3];p=pages(c,'en')
 if mode=='find':
  rx=re.compile(sys.argv[3],re.I)
  for n,t in p.items():
   for m in list(rx.finditer(t))[:1]:print(n,' '.join(t[max(0,m.start()-25):m.end()+100].split()))
 else:
  for n in map(int,sys.argv[3:]):
   print('===',c,n)
   for lang in mode.split('+'):
    txt=pages(c,lang).get(n,'')
    print(re.sub(r'\n+', ' ', '\n'.join(l for l in txt.splitlines() if not l.startswith('%'))))
