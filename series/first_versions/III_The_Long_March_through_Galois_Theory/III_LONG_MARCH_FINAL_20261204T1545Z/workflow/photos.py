"""Make working contact sheets from the original folios; publication files never contain these scans."""
from pathlib import Path
import subprocess,concurrent.futures
from PIL import Image, ImageDraw
base=Path(__file__).resolve().parent
def run(c):
 inp=base/'web'/('MS'+c+'.pdf')
 out=base/'photo'/c;out.mkdir(parents=True,exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','760','-jpeg','-jpegopt','quality=84',str(inp),str(out/'scan')],check=True)
 pics=sorted(out.glob('scan*.jpg'))
 for n in range(0,len(pics),12):
  sheet=Image.new('RGB',(1200,1332),'white');draw=ImageDraw.Draw(sheet)
  for j,p in enumerate(pics[n:n+12]):
   img=Image.open(p);img.thumbnail((300,414));x,y=(j%4)*300,(j//4)*444;sheet.paste(img,(x+(300-img.width)//2,y+23));draw.text((x+8,y+4),c+' / '+p.stem.split('-')[-1],fill='black')
  sheet.save(out/f'view-{n//12+1}.jpg',quality=88)
 return c,len(pics)
with concurrent.futures.ThreadPoolExecutor(2) as pool:print(list(pool.map(run,['148','159'])))
