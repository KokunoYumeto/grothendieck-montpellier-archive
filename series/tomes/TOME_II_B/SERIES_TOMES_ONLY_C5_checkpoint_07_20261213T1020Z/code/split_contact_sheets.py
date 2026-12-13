"""Split long review contact sheets into readable three-row panels."""
from pathlib import Path
from PIL import Image
import argparse
p=argparse.ArgumentParser();p.add_argument('directory',type=Path);a=p.parse_args()
for source in a.directory.glob('*_contact.png'):
 im=Image.open(source)
 for i,top in enumerate(range(0,im.height,1575),1):
  target=source.with_name(source.stem+'_part'+str(i)+'.png')
  im.crop((0,top,im.width,min(top+1575,im.height))).save(target)
 print(source.name,im.height)
