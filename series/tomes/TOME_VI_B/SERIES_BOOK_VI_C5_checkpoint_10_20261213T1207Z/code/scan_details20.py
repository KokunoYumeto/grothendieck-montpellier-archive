from pathlib import Path
import fitz,hashlib
H=Path('/tmp/SERIES_BOOK_VI');root=H/'fence_primary';B=Path(__file__).resolve().parents[1]
D=fitz.open(root/'montpellier.pdf')
for n,k,f,x,y,w,h in [(278,'crop',2.8,176,1064,1297,650),(307,'crop',2.8,176,420,1297,1039),(278,'line',2.35,166,1290,1143,231),(307,'line',2.35,166,803,1143,288)]:
 z=D[n-1].get_pixmap(matrix=fitz.Matrix(f,f),clip=fitz.Rect((x+.25)/f,(y+.25)/f,(x+w-.25)/f,(y+h-.25)/f))
 assert (z.width,z.height)==(w,h)
 fn=str(n)+k+'.png'
 a=z.tobytes('png');b=(B/'records/overlaps20'/fn).read_bytes()
 print(fn,hashlib.sha256(a).hexdigest(),a==b)
 (root/('replay_'+fn)).write_bytes(a)

