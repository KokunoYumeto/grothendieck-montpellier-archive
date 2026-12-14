"""Read primary documents through pipes. Only hash receipts enter the record."""
import subprocess as sp, hashlib, sys, pathlib, json, re
from datetime import datetime,timezone
sources={
'BrownBiloc33':('https://pi.math.cornell.edu/~kbrown/scan/1973.0186.pdf',[10,11]),
'Cisinski2009LocallyConstant':('https://www.math.univ-toulouse.fr/~dcisinsk/lcmodcat3.pdf',list(range(10,16))),
'Cisinski2009Arxiv':('https://arxiv.org/pdf/0803.4342',list(range(10,16))),
'BrownAlternate':('https://www.ams.org/tran/1973-186-00/S0002-9947-1973-0341469-9/S0002-9947-1973-0341469-9.pdf',[10,11,12]),
}
key=sys.argv[1]
url,pg=sources[key]
source=sp.run(['curl','-fsSL','--max-time','35',url],stdout=sp.PIPE).stdout
if not source.startswith(b'%PDF'):raise ValueError('PDF unavailable: '+key)
if 'Brown' in key:
 for n in [9,10,11,12]:
  img=sp.run(['pdftoppm','-r','180','-f',str(n),'-l',str(n), '-singlefile','-png','-'],input=source,stdout=sp.PIPE,check=True).stdout
  out=sp.run(['tesseract','stdin','stdout'],input=img,stdout=sp.PIPE,check=True).stdout.decode()
  print('Page',n,out[:70], '\n'.join(l for l in out.splitlines() if any(t in l.lower() for t in ['lemma','factor','fibration','graph','universal','weak','product','428','429'])))
if 'Cisinski' in key:pass
pages=sp.run(['pdftotext','-layout','-','-'],input=source,stdout=sp.PIPE,check=True).stdout.decode().split('\f')
pathlib.Path(key+'.json').write_text(json.dumps(dict(key=key,url=url,sha256=hashlib.sha256(source).hexdigest(),byte_count=len(source),pdf_pages=len(pages)-1,date=datetime.now(timezone.utc).isoformat()),indent=2))
for p,s in enumerate(pages,1):
 if len(sys.argv)>2:
  if str(p) in sys.argv[2:]:print(s)
 elif p in pg:
  if 'Brown' in key: print(p,s[:2250])
  else:print(p,s.splitlines()[0] if s.splitlines() else '',*[line for line in s.splitlines() if re.search(r'3\.1[1234]|3\.8\.|3\.9\.|locally constant.*(ed|adjoint)',line)][:6])
