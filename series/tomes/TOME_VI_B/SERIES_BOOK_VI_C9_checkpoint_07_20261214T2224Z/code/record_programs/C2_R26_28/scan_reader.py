"""Render the cited 157-1 sheets to stdout, leaving source bytes in memory."""
import hashlib,fitz,subprocess,base64,json,sys
groups={'R26':range(66,70),'R28':range(80,90),'R29':[*range(91,101),*range(103,110),118,119,120,128,129,130]}
def render(which):
 url='https://grothendieck.umontpellier.fr/157-1.pdf'
 data=subprocess.check_output(['curl','-fsSL','--max-time','90',url])
 assert hashlib.sha256(data).hexdigest()=='e9d514e74f5235ce37829fbed0b35ae33d774d2bfbfe6a2c5f5b4ec2f71c372a'
 with fitz.open(stream=data,filetype='pdf') as doc:
  print(json.dumps([url,len(data),len(doc),hashlib.sha256(data).hexdigest()]))
  for n in groups[which]:
   p=doc[n-1]
   sz=(760 if which=='R29' else 840)/p.rect.height
   page=p.get_pixmap(matrix=fitz.Matrix(sz,sz),colorspace=fitz.csGRAY)
   print(json.dumps([n,p.get_text()[:70],base64.b64encode(page.tobytes('jpg',jpg_quality=60 if which=='R29' else 78)).decode()]))
if __name__=='__main__': render(sys.argv[1])
