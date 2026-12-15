"""Search text-bearing files of the supplied B collections. No claims of exhaustive coverage."""
import re, csv, sys
from pathlib import Path
R=Path(sys.argv[1])
P={k:re.compile(v,re.I) for k,v in {

'sieves':r'(?:subterminal|sub-terminal|thin categor|preorder|préordre|sieve|crible|subsingleton|at most one (?:morphism|arrow)|comma projection|comma inclusion|inclusion of (?:the )?comma).{0,270}(?:pointwise (?:right |left )?(?:extension|kan)|ponctuelle|kan extension|adjoint to restriction|extension de Kan)|(?:pointwise (?:right |left )?(?:extension|kan)|ponctuelle|kan extension|adjoint to restriction|extension de Kan).{0,270}(?:subterminal|sub-terminal|thin categor|preorder|préordre|sieve|crible|subsingleton|at most one (?:morphism|arrow)|comma projection|comma inclusion|inclusion of (?:the )?comma)',
}.items()}
with open('thin_specific.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['file','pattern','count','first_line'])
 for d in ['our_papers','ours','field','library','draft','notes','index','runs']:
  n=m=0
  for p in sorted((R/d).rglob('*')):
   if not p.is_file() or p.suffix.lower() not in ['.txt','.tex','.md','.json','.tsv','.jsonl','.csv']:continue
   n+=1
   s=p.read_text(errors='replace')
   if not ('kan' in s.lower() or 'adjoint to restriction' in s.lower() or 'ponctuel' in s.lower()):continue
   t=s.replace('\n',' ')
   hit=False
   for k,v in P.items():
    h=list(v.finditer(t))
    if h:w.writerow([p.relative_to(R),k,len(h),s.count('\n',0,h[0].start())+1]);hit=True
   m+=hit
  print(d,n,m,flush=True)

