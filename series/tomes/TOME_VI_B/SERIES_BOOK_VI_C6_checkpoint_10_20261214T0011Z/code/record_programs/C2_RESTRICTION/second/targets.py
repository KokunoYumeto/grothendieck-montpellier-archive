from cites import *
def page(key):
 data=urlopen(urls[key][0],timeout=24).read()
 pages=subprocess.run(['pdftotext','-','-'],input=data,capture_output=True,check=True).stdout.decode().split('\f')
 if key=='Groth2012v2':
  for i in range(23,27):
   print(i+1,[l[:144] for l in pages[i].splitlines() if re.search(r'^(Theorem |Proposition |Corollary |Remark |Lemma |Proof)|Der1|Der 1|Der-|disjoint union',l)])
 if key=='Cisinski2009LocallyConstant':
  for i in (14,15): print(i+1,' '.join(pages[i].split())[:1620])
 if key=='ZhangWk27':
  for i in range(2,5):
   print(i+1,[l[:165] for l in pages[i].splitlines() if re.search(r'^(Theorem |Proposition |Corollary |Remark |Lemma |Proof)|finite product|product of|finite set',l)])
list(cf.ThreadPoolExecutor(3).map(page,['Groth2012v2','Cisinski2009LocallyConstant','ZhangWk27']))
