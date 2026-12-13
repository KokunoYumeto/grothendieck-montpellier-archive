"""Read only relevant regions of 157-4 in memory, retaining no image files."""
import fitz,hashlib,subprocess,base64,json
regions=[(7,.12,.7,.55,.89),(33,.19,.29,.83,.71),(2,.41,.2,.82,.3),(15,.66,.66,.91,.77),(31,.54,.075,.9,.14),(32,.4,.32,.91,.4)]
data=subprocess.check_output(['curl','-fsSL','--max-time','90','https://grothendieck.umontpellier.fr/157-4.pdf'])
assert hashlib.sha256(data).hexdigest()=='b4ee7c61575e75a814622f0ab285ab66fadb986affc637273a5a993256ecb11d'
d=fitz.open(stream=data,filetype='pdf')
for n,x0,y0,x1,y1 in regions:
 p=d[n-1]
 clip=fitz.Rect(x0*p.rect.width,y0*p.rect.height,x1*p.rect.width,y1*p.rect.height)
 pix=p.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip,colorspace=fitz.csGRAY)
 print(json.dumps([n,base64.b64encode(pix.tobytes('jpg',jpg_quality=90)).decode()]))
for n,x0,y0,x1,y1,angle in [(7,.11,.64,.56,.88,34),(5,.08,.32,.89,.65,0),(10,.19,.11,.8,.49,0),(17,.16,.43,.87,.8,0),(35,.12,.16,.9,.42,0)]:
 p=d[n-1]
 clip=fitz.Rect(x0*p.rect.width,y0*p.rect.height,x1*p.rect.width,y1*p.rect.height)
 pix=p.get_pixmap(matrix=fitz.Matrix(2,2).prerotate(angle),clip=clip,colorspace=fitz.csGRAY)
 print(json.dumps([n,base64.b64encode(pix.tobytes('jpg',jpg_quality=90)).decode()]))
