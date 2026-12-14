"""Read selected sources in memory, retaining no downloaded PDF."""
import subprocess,fitz,hashlib,sys,base64,json
urls=['https://www.math.muni.cz/~rosicky/papers/elem7.pdf','https://zll22.user.srcf.net/writing/homotopical-algebra/2015-02-20-Main.pdf','https://grothendieck.umontpellier.fr/157-4.pdf']
u=urls[int(sys.argv[1])]
a=subprocess.check_output(['curl','-fsSL','--max-time','90',u])
d=fitz.open(stream=a,filetype='pdf')
print(json.dumps([u,len(a),len(d),hashlib.sha256(a).hexdigest(),d.metadata.get('creationDate')]))
if u!=urls[2]:
 for n in ([1,3,7,19] if u==urls[0] else [1,29]):
  print(n,d[n-1].get_text())
else:
 for n,x0,y0,x1,y1,angle in [(99,.083,.70,.38,.875,62),(100,.127,.086,.9,.278,0),(104,.17,.69,.9,.812,0),(105,.12,.703,.85,.835,0),(153,.11,.55,.92,.84,0)]:
  p=d[n-1];clip=fitz.Rect(x0*p.rect.width,y0*p.rect.height,x1*p.rect.width,y1*p.rect.height)
  pix=p.get_pixmap(matrix=fitz.Matrix(3,3).prerotate(angle),clip=clip,colorspace=fitz.csGRAY)
  print(json.dumps([n,base64.b64encode(pix.tobytes('jpg',jpg_quality=90)).decode()]))
