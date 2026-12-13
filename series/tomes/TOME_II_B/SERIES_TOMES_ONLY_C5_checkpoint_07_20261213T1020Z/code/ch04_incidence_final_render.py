"""Final incidence page audit, reusing only byte-identical previously inspected pixels."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
import fitz
from PIL import Image,ImageDraw

root=Path(__file__).resolve().parents[1]
prior_dir=root/'records/layout/ch04_incidence'
out=prior_dir/'final';out.mkdir(exist_ok=False)
baseline=json.loads((prior_dir/'BASELINE.json').read_text())
earlier=json.loads((prior_dir/'RENDER_COMPARISON.json').read_text())
result={'utc':datetime.now(timezone.utc).isoformat(),'visual_status':'pending actual root image inspection',
 'method':'All pages compared at scale1 against the accepted pre-incidence PDF, then at scale1.5 against every incidence image already inspected by root; render unmatched pages and a whole-book sample.',
 'previous_actual_inspection':'Root viewed all22 contact sheets from records/layout/ch04_incidence/RENDER_COMPARISON.json in the preceding work segment; that historical receipt remains unchanged.',
 'editions':{}}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
 basefile=root/baseline['editions'][name]['baseline_pdf']
 assert hashlib.sha256(basefile.read_bytes()).hexdigest()==baseline['editions'][name]['sha256']
 old=fitz.open(basefile);new=fitz.open(root/(name+'.pdf'))
 old_hashes={}
 for i,p in enumerate(old):
  h=hashlib.sha256(p.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).samples).hexdigest()
  old_hashes.setdefault(h,[]).append(i+1)
 prior_hashes={}
 for r in earlier['editions'][name]['rendered']:
  f=root/r['file'];im=Image.open(f).convert('RGB')
  h=hashlib.sha256(im.tobytes()).hexdigest();prior_hashes.setdefault(h,[]).append(r['file'])
 same_base=[];same_prior=[];changed=[]
 for i,p in enumerate(new):
  h=hashlib.sha256(p.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).samples).hexdigest()
  if h in old_hashes:same_base.append({'page':i+1,'baseline_pages':old_hashes[h],'pixel_sha256':h});continue
  h=hashlib.sha256(p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).samples).hexdigest()
  if h in prior_hashes:same_prior.append({'page':i+1,'prior_images':prior_hashes[h],'pixel_sha256':h})
  else:changed.append(i+1)
 sample=sorted({1,2,len(new),*range(25,len(new),50)})
 selected=sorted(set(changed+sample));files=[];tiles=[];contacts=[]
 for number in selected:
  p=new[number-1];path=out/f'{name}_p{number:03d}.png'
  p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(path)
  files.append({'physical_page':number,'printed_page':p.get_label(),'file':str(path.relative_to(root)),'changed':number in changed})
  im=Image.open(path).convert('RGB');im.thumbnail((612,792))
  tile=Image.new('RGB',(632,824),'white');tile.paste(im,((632-im.width)//2,26))
  ImageDraw.Draw(tile).text((12,8),f'{name} physical {number} / printed {p.get_label()}',fill='black');tiles.append(tile)
 for offset in range(0,len(tiles),6):
  group=tiles[offset:offset+6];contact=Image.new('RGB',(1264,824*((len(group)+1)//2)),'#cccccc')
  for j,tile in enumerate(group):contact.paste(tile,((j%2)*632,(j//2)*824))
  path=out/f'{name}_contact_{offset//6+1:02d}.png';contact.save(path);contacts.append(str(path.relative_to(root)))
 result['editions'][name]={'pages':len(new),'pdf_sha256':hashlib.sha256((root/(name+'.pdf')).read_bytes()).hexdigest(),
  'log_sha256':hashlib.sha256((root/(name+'.log')).read_bytes()).hexdigest(),'identical_to_baseline':same_base,
  'identical_to_inspected_incidence_images':same_prior,'changed_pages':changed,'spread_sample':sample,'rendered':files,'contacts':contacts}
(out/'RENDER_COMPARISON.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({n:{'pages':d['pages'],'inherited_identical_pages':len(d['identical_to_baseline'])+len(d['identical_to_inspected_incidence_images']),
 'changed_pages':d['changed_pages'],'contacts':d['contacts']} for n,d in result['editions'].items()},indent=2))
