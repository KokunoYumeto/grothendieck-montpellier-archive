"""Search text-bearing files of the supplied B collections. No claims of exhaustive coverage."""
import re, csv, sys
from pathlib import Path
R=Path(sys.argv[1])
P={k:re.compile(v,re.I) for k,v in {

'criterion':r'(?:(?:pointwise|ponctuell?).{0,65}(?:Kan|extension|right adjoi|limite?|extension à droite)|(?:Kan|right adjoi|extension).{0,50}(?:pointwise|ponctuell?))',
'weight':r'(?:(?:subterminal|thin|preorder|préordre|support|crible|sieve).{0,80}(?:pointwise|comma|extension|Kan|virgule)|(?:pointwise|comma|extension|Kan|virgule).{0,80}(?:subterminal|thin categor|preorder|préordre|crible|sieve))',
}.items()}
with open('thin_credit.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['file','pattern','count','first_line'])
 for d in ['our_papers','ours','field','library','draft','notes','index','runs']:
  n=m=0
  for p in sorted((R/d).rglob('*')):
   if not p.is_file() or p.suffix.lower() not in ['.txt','.tex','.md','.json','.tsv','.jsonl','.csv']:continue
   n+=1
   s=p.read_text(errors='replace')
   t=s.replace('\n',' ')
   hit=False
   for k,v in P.items():
    h=list(v.finditer(t))
    if h:w.writerow([p.relative_to(R),k,len(h),s.count('\n',0,h[0].start())+1]);hit=True
   m+=hit
  print(d,n,m,flush=True)

