"""Primary proceedings in memory. CLI optional ordinal numbers to render."""
import fitz,subprocess,hashlib,sys,base64,json
url='https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1904/ICM1904.ocr.pdf'
data=subprocess.check_output(['curl','-fsSL','--retry','1','--max-time','120',url])
with fitz.open(stream=data,filetype='pdf') as doc:
 print(json.dumps([url,len(doc),hashlib.sha256(data).hexdigest()]))
 if len(sys.argv)==1:
  for n in [1,2,3,*range(149,164)]:
   print(n,doc[n-1].get_text()[:110].replace('\n',' '))
 for n in map(int,sys.argv[1:]):
  p=doc[n-1]; z=1180/p.rect.height
  m=p.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY)
  print(json.dumps([n,base64.b64encode(m.tobytes('jpg',jpg_quality=80)).decode()]))
