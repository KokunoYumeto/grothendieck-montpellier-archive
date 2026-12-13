"""Preserve the pre-hook review and render the final checkpoint09 PDF sample."""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,concurrent.futures,shutil
from PIL import Image
R=Path(__file__).resolve().parents[1]
out=R/'records/layout/ch03_checkpoint09'
old=R/'records/layout/ch03_checkpoint09_prehook'
assert out.exists() and not old.exists()
pre={'recorded_utc':datetime.now(timezone.utc).isoformat(),'actor':'root, GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','scope':'All eight contact-sheet parts individually viewed before the hook citation/bibliography insertion;68 distinct physical pages. No clipping or overlap visible. Both overflow-repair pages included.','pdfs':{}}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
 pre['pdfs'][name]=json.loads((out/name/(name+'_render.json')).read_text())
(out/'VISUAL_REVIEW.json').write_text(json.dumps(pre,indent=2)+'\n')
shutil.move(out,old)
pages={
 'TOME':[1,6,9,10,20,40,60,80,100,119,130,132,138,139,143,144,147,153,180,185,186,187,190,191,192,193,194,195,196,197,198,199,200,205,208,214,222],
 'TOME_WITH_HIS_TEXT':[1,7,10,11,22,42,64,84,104,121,134,136,142,143,147,148,151,157,184,189,190,191,194,195,196,197,198,199,200,201,202,203,204,209,212,218,226]
}
def run(item):
 name,seq=item;p=out/name
 z=subprocess.run(['python',str(R/'code/render_review.py'),str(R/(name+'.pdf')),'--pages',','.join(map(str,seq)),'--output',str(p)],check=True,capture_output=True,text=True)
 sheet=Image.open(p/(name+'_contact.png'))
 for i,y in enumerate(range(0,sheet.height,1575),1):
  sheet.crop((0,y,sheet.width,min(y+1575,sheet.height))).save(p/(name+f'_contact_part{i}.png'))
 return json.loads(z.stdout)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for row in pool.map(run,pages.items()):print(json.dumps(row))
