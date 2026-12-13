"""Render the current checkpoint10 sample without altering any older review."""
from pathlib import Path
import concurrent.futures
import json
import subprocess
from PIL import Image

R=Path(__file__).resolve().parents[1]
out=R/'records/layout/ch03_checkpoint10'
assert not out.exists(), 'Refusing to overwrite an existing rendering'
early=[1,8,10,20,40,60,80,100,119,130,143,153,180,185,186,187]
main=early+list(range(190,238))+[244,252,259]
reader=[1,9,11,22,42,64,84,104,121,134,147,157,184,189,190,191]+list(range(194,242))+[248,256,263]
pages={'TOME':main,'TOME_WITH_HIS_TEXT':reader}
def run(item):
    name,seq=item
    p=out/name
    result=subprocess.run(['python',str(R/'code/render_review.py'),str(R/(name+'.pdf')),
        '--pages',','.join(map(str,seq)),'--output',str(p)],
        check=True,capture_output=True,text=True)
    sheet=Image.open(p/(name+'_contact.png'))
    parts=[]
    for i,y in enumerate(range(0,sheet.height,1575),1):
        part=p/(name+f'_contact_part{i}.png')
        sheet.crop((0,y,sheet.width,min(y+1575,sheet.height))).save(part)
        parts.append(str(part))
    record=json.loads(result.stdout)
    record['contact_parts']=parts
    return record
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    for record in pool.map(run,pages.items()):print(json.dumps(record))
