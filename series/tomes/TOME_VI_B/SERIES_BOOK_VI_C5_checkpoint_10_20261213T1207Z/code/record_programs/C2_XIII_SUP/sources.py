import sys,json,hashlib,subprocess,fitz,datetime
urls={'BGLSup':'1509.07377','LRVSup':'1902.06777','CMSup':'1312.0432','RRSup':'1403.3042'}
name=sys.argv[1]; url='https://arxiv.org/pdf/'+urls[name]
d=subprocess.check_output(['curl','-fsSL','--max-time','25',url]);p=fitz.open(stream=d,filetype='pdf')
r={'key':name,'url':url,'size':len(d),'sha256':hashlib.sha256(d).hexdigest(),'pages':len(p),'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
open(name+'.json','w').write(json.dumps(r,indent=2)+'\n')
for i,q in enumerate(p):
 s=q.get_text()
 if len(sys.argv)>2:
  if str(i+1) in sys.argv[2:]: print('page',i+1,s)
 else:
  if i==0:print(s[:590])
  for line in s.splitlines():
   if any(w in line for w in ['8.4.','8.8.','club','closed unbounded','Theorem','Proposition 2.', 'Lemma','conﬂuence']):print(i+1,line)
