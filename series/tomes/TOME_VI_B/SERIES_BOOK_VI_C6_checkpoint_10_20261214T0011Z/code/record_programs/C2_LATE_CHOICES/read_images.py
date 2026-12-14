"""Read the Montpellier sheets used in this comparison, in memory only."""
import hashlib,fitz,subprocess,base64,json,sys
ns = {3:[129,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,277,278,279,280,281,283,284,289,290,314,315,316,317,322],4:[145,271,296,297,298]}
ns[3]=sorted(set(ns[3]+[150,151,160,161,313,327,329,331,333,339,341,343,345]+list(range(219,229))))
def render(k):
 url='https://grothendieck.umontpellier.fr/157-%s.pdf'%k
 data=subprocess.check_output(['curl','-fsSL','--max-time','90',url])
 with fitz.open(stream=data,filetype='pdf') as doc:
  print(json.dumps([url,len(data),len(doc),hashlib.sha256(data).hexdigest()]))
  for n in ns[k]:
   p=doc[n-1]
   sz=(1310 if n in (296,316,322,278,247) else 840)/p.rect.height
   page=p.get_pixmap(matrix=fitz.Matrix(sz,sz),colorspace=fitz.csGRAY)
   print(json.dumps([n,p.get_text()[:70],base64.b64encode(page.tobytes('jpg',jpg_quality=78)).decode()]))
if __name__=='__main__': render(int(sys.argv[1]))
