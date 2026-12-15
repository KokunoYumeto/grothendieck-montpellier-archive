"""Additional source witnesses for this check. No PDFs or images saved."""
import json,subprocess,fitz,hashlib,base64,sys
k=sys.argv[1]
if k=='XIII':
 j={'url':'https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIII-25-01-04.pdf','sha256':'4bce76e0657feb0f835415cd0991b7cfc0a0dd99784714ab4f10ffdb8ffb4f0d'}
else:j=json.load(open('../C2_XIII_SUP/'+k+'.json'))
d=subprocess.check_output(['curl','-fsSL','--max-time','35',j['url']]);assert hashlib.sha256(d).hexdigest()==j['sha256']
f=fitz.open(stream=d,filetype='pdf')
if k=='XIII':
 for n in [52,54]:
  pix=f[n-1].get_pixmap(matrix=fitz.Matrix(1.65,1.65),colorspace=fitz.csGRAY)
  print(json.dumps([n,base64.b64encode(pix.tobytes('jpg',jpg_quality=85)).decode()]))
else:
 for n in ([1,3,4,5,6] if k=='CMSup' else [1,4,5,7,24,25]):print(n,f[n-1].get_text())
