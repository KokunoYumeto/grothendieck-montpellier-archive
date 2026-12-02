from motives_patchlib import *
def fix(key,*pairs):
 p,n=key.split(':');ls=(OUT/'reports/motives_drafts'/p.split('_')[0]/(p+'.tex')).read_text().splitlines();s=data['lines'].get(key,ls[int(n)-1])
 for a,b in pairs:
  if a not in s:
   if b in s:continue
   raise ValueError((key,a))
  s=s.replace(a,b)
 data['lines'][key]=s
 save()
 return s
