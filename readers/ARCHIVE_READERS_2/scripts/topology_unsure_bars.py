from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from topology_merge import closing,SRC,PAGES
out=[]
for p in PAGES:
 t=(SRC/'french'/p['cote']/(p['page']+'.tex')).read_text();i=0
 while True:
  a=t.find('\\unsure{',i)
  if a<0:break
  j=a+len('\\unsure');k=closing(t,j);s=t[j+1:k-1];d=0;n=0;l=0
  while l<len(s):
   if s[l]=='\\':l+=2;continue
   if s[l]=='{':d+=1
   elif s[l]=='}':d-=1
   elif s[l]=='|' and d==0:n+=1
   l+=1
  if n>=2 or (n==1 and (s.startswith('|') or s.endswith('|'))):out.append(f"{p['page']}:{t[:a].count(chr(10))+1} [{n}] {s}")
  i=a+len('\\unsure{')
Path('/workspace/scratch/11746215f628/final_work/reports/topology_unsure_bars.txt').write_text('\n'.join(out)+'\n')
print('\n'.join(out));print('TOTAL',len(out))
