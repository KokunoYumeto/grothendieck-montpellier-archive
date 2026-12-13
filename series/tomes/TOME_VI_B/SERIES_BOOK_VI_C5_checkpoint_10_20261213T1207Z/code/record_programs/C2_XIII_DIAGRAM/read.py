from pathlib import Path
import subprocess as sp,fitz,hashlib,datetime,json,sys,re
urls={
'BrownCyclicXIX':'https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf',
'BrownCyclicArxiv':'https://arxiv.org/pdf/1106.0046',
'ReedyXIII':'https://math.mit.edu/~psh/reedy.pdf',
'ZhangWk27':'https://arxiv.org/pdf/2609.18617v2',
'ReachHirschhorn':'https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/pshmain.pdf',
'GKR3':'https://arxiv.org/pdf/1802.09889',
'GKRXIX':'https://math.jhu.edu/~eriehl/lifting.pdf',
'GKR2':'https://maths.mq.edu.au/~rgarner/Papers/Injlifting.pdf',
'Lurie2009HigherTopos':'https://www.math.ias.edu/~lurie/papers/HTT.pdf',
'Groth2013':'https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf',
'Beke2000':'https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/beke.pdf',
'RiehlBiloc33':'https://emilyriehl.github.io/files/cathtpy.pdf',
'LurieHA2017':'https://www.math.ias.edu/~lurie/papers/HA.pdf',
'QuillenLinear33':'https://aareyanmanzoor.github.io/assets/books/homotopical-algebra-dyslexic.pdf',
'PiBase929':'https://raw.githubusercontent.com/pi-base/data/main/theorems/T000929.md',
'PiBase930':'https://raw.githubusercontent.com/pi-base/data/main/theorems/T000930.md',
'PiBase931':'https://raw.githubusercontent.com/pi-base/data/main/theorems/T000931.md',
'PiBase929a':'https://topology.pi-base.org/theorems/T000929',
'PiBase930a':'https://topology.pi-base.org/theorems/T000930',
'PiBase931a':'https://topology.pi-base.org/theorems/T000931',
}
k=sys.argv[1];url=urls[k]
r=sp.run(['curl','-fsSL','--max-time','50',url],stdout=sp.PIPE)
if r.returncode: print('failed',k);sys.exit(1)
data=r.stdout
D=Path(__file__).resolve().parent
meta=dict(url=url,key=k,sha256=hashlib.sha256(data).hexdigest(),size=len(data),utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
if data.startswith(b'%PDF'):
 with fitz.open(stream=data,filetype='pdf') as doc:
  meta['pages']=len(doc)
  print(meta)
  for n in range(1,len(doc)+1):
   if len(sys.argv)>2 and str(n) not in sys.argv[2:]:continue
   if k=='Lurie2009HigherTopos' and n<685:continue
   if k=='LurieHA2017' and n not in range(116,130):continue
   if k=='QuillenLinear33' and n>85:continue
   s=doc[n-1].get_text()
   lines=s.splitlines()
   if len(sys.argv)>2:print(n,s)
   else:
    for ln in lines:
     if re.search(r'^(Theorem 11.6.1|Theorem 11.6.|Proposition A.2.8.2|Lemma A.2.8.3|Proposition 3.13|Proposition 1.3.5.3|Theorem 1.3|Example.*B\.|Theorem 12.3.2|Proposition 1.30|Lemma 1.31|Theorem 14.2.|Corollary 14.3.)|many projectives',ln):
      print(n,lines[0],lines[-1],ln[:135])
else:
 print(meta)
 print(re.sub(r' +',' ',re.sub('<.*?>','',data.decode()))[:2200])
(D/(k+'.json')).write_text(json.dumps(meta,indent=2)+'\n')
