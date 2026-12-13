"""Display images of selected leaves of 157-4, read in memory."""
import subprocess,hashlib,fitz,json,base64,sys
url='https://grothendieck.umontpellier.fr/157-'+(sys.argv[1] if len(sys.argv)>1 else '4')+'.pdf'
data=subprocess.check_output(['curl','-fsSL','--max-time','80',url])
with fitz.open(stream=data,filetype='pdf') as doc:
 print(json.dumps([url,len(data),len(doc),hashlib.sha256(data).hexdigest()]),flush=True)
 for line in sys.stdin:
  if line.strip()=='stop': break
  for page in map(int,line.split()):
   p=doc[page-1]
   k=1470./p.rect.height
   d=p.get_pixmap(matrix=fitz.Matrix(k,k),colorspace=fitz.csGRAY).tobytes('jpg',jpg_quality=70)
   print(json.dumps([page,p.get_text()[:60],base64.b64encode(d).decode()]),flush=True)
  print('END',flush=True)
