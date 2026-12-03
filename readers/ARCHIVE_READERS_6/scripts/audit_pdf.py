#!/usr/bin/env python3
"""Audit a compiled reader and optionally render a reproducible page sample.

Rendering is recorded separately from actual human/model visual inspection.
The caller must inspect the images and record the pages looked at.
"""
from pathlib import Path
import argparse,csv,hashlib,json,math,re,shutil
import fitz
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(__file__).resolve().parents[1]
def table(path):
 return list(csv.DictReader(path.open(),delimiter='\t')) if path.exists() else []

def log_stats(path):
 text=path.read_text(errors='replace') if path.exists() else ''
 widths=[];current='front matter';records=[]
 for line in text.splitlines():
  m=re.search(r'AR-SOURCE\s+(\S+)',line)
  if m:current=m[1]
  m=re.search(r'Overfull \\([hv])box \(([\d.]+)pt too (?:wide|high)\).*?(?:at lines (\d+)--(\d+))?',line)
  if m:
   item={'kind':m[1],'points':float(m[2]),'source_page':current,'log_line':line};records.append(item)
   if m[1]=='h':widths.append(float(m[2]))
 return {'overfull_hboxes':len(widths),'overfull_gt_2pt':sum(x>2 for x in widths),'max_overfull_pt':max(widths,default=0),'overflows':records,'missing_characters':len(re.findall('Missing character:',text)),'errors':len(re.findall(r'^!|^.*(?:LaTeX|Package .*?) Error:',text,re.M)),'engine_audit':re.findall(r'AR-AUDIT[^\n]+(?:\n(?!\s*\()[^\n]*)?',text)}

def analyze(stem,render=False,pages=None,baseline=False):
 pdfpath=ROOT/(stem+'.pdf');texpath=ROOT/(stem+'.tex');logs=ROOT/'logs'
 out=ROOT/'qa'/stem;out.mkdir(parents=True,exist_ok=True)
 previous=json.loads((out/'audit.json').read_text()) if (out/'audit.json').exists() else {}
 stats=log_stats(logs/(stem+'.log'))
 baseline_path=out/'baseline.json'
 if baseline and not baseline_path.exists():
  baseline_path.write_text(json.dumps(stats,indent=2))
  shutil.copyfile(logs/(stem+'.log'),out/'baseline.log')
 prior=json.loads(baseline_path.read_text()) if baseline_path.exists() else None
 receipts=logs/(stem+'.success.json');valid=False
 if receipts.exists():
  receipt=json.loads(receipts.read_text());valid=all((ROOT/name).exists() and hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest for name,digest in receipt['sha256'].items())
 doc=fitz.open(pdfpath);outside=[];rawlinks=0;arlinks=0;pdf_marker_ids=set();wrong_urls=[];named_by_page={}
 linkrows=table(logs/(stem+'.ar-links.tsv'));marker_by_id={int(x['marker']):x for x in linkrows}
 for pno,page in enumerate(doc,1):
  # BBox log uses unrotated PDF coordinates, whereas page.rect follows rotation.
  bounds=page.rect*page.derotation_matrix
  for kind,bbox,*_ in page.get_bboxlog():
   if kind not in ['fill-text','stroke-text','fill-path','stroke-path','fill-image','fill-shade']:continue
   b=fitz.Rect(bbox)
   if b.is_empty or b.is_infinite:continue
   if b.x0<bounds.x0-.01 or b.y0<bounds.y0-.01 or b.x1>bounds.x1+.01 or b.y1>bounds.y1+.01:
    outside.append({'page':pno,'kind':kind,'bbox':list(b),'sheet':list(bounds)})
  for link in page.get_links():
   rawlinks+=1;name=link.get('id','')
   if not name and link.get('xref'):name=doc.xref_get_key(link['xref'],'NM')[1]
   if not name.startswith('AR'):continue
   arlinks+=1
   ids=[int(x) for x in name[2:].split(',') if x.isdigit()]
   pdf_marker_ids.update(ids);named_by_page.setdefault(pno,[]).extend(ids)
   for mid in ids:
    row=marker_by_id.get(mid)
    if not row:wrong_urls.append({'page':pno,'marker':mid,'reason':'unknown marker'});continue
    expected=f"https://grothendieck.umontpellier.fr/web/viewer.html?file=../{row['cote']}.pdf#page={int(row['scan'])}"
    if link.get('uri')!=expected:wrong_urls.append({'page':pno,'marker':mid,'expected':expected,'actual':link.get('uri')})
 missing_pdf=[r['source_id'] for r in linkrows if int(r['marker']) not in pdf_marker_ids]
 unlinked=[r['source_id'] for r in linkrows if int(r['linked_runs'])==0]
 anchor_only=[r['source_id'] for r in linkrows if int(r.get('direct_runs',0))==0]
 auto=[r['source_id'] for r in linkrows if r['source_id'].startswith('auto:')]
 scales=table(logs/(stem+'.ar-scales.tsv'))
 small=[r for r in scales if float(r['scale'])<.7-1e-6 or float(r.get('effective_vs_11pt',r['scale']))<.7-1e-6]
 scans=table(logs/(stem+'.ar-scans.tsv'))
 scanpages={r['cote']+'_scan'+r['scan'].zfill(3):[int(n) for n in r['physical_pages'].split(',') if n] for r in scans}
 expected_scans=set(re.findall(r'^% SOURCE (\S+) SHA256',texpath.read_text(),re.M))
 missing_scans=sorted(expected_scans-set(scanpages))
 selected=set(pages or ([] if render else previous.get('rendered_pages',[])))
 if render:
  n=len(doc);selected.update([1,min(2,n),min(3,n),min(7,n),max(1,round(n*.25)),max(1,round(n*.5)),max(1,round(n*.75)),max(1,n-1),n])
  for r in (prior or stats)['overflows']:
   if r['points']>2:selected.update(scanpages.get(r['source_page'],[]))
  selected={p for p in selected if 1<=p<=len(doc)}
  for pno in sorted(selected):
   pix=doc[pno-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False)
   pix.save(out/f'p{pno:04d}.png')
  font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
  chosen=sorted(selected)
  for offset in range(0,len(chosen),4):
   group=chosen[offset:offset+4];canvas=Image.new('RGB',(1260,1810),'#dddddd');draw=ImageDraw.Draw(canvas)
   for k,pno in enumerate(group):
    im=Image.open(out/f'p{pno:04d}.png');im.thumbnail((610,855))
    x=20+(k%2)*625;y=40+(k//2)*895
    draw.text((x,y-25),f'{stem}, page {pno}',font=font,fill='black');canvas.paste(im,(x,y))
   canvas.save(out/f'sheet_{offset//4+1:02d}.png')
 result={'stem':stem,'pdf_pages':len(doc),'current_build_receipt':valid,'log':stats,'baseline':prior,'raw_pdf_links':rawlinks,'named_source_link_runs':arlinks,'source_markers':len(linkrows),'source_ids':len({r['source_id'] for r in linkrows}),'unlinked':unlinked,'missing_pdf_markers':missing_pdf,'wrong_urls':wrong_urls,'anchor_only':anchor_only,'automatic_source_ids':auto,'source_scans':len(expected_scans),'linked_scans':len(scanpages),'missing_scans':missing_scans,'ink_outside_sheet':outside,'resize_calls':len(scales),'scale_below_floor':small,'minimum_resize_ratio':min((float(r['scale']) for r in scales),default=1),'minimum_effective_vs_11pt':min((float(r.get('effective_vs_11pt',r['scale'])) for r in scales),default=1),'rendered_pages':sorted(selected)}
 result['pdf_sha256']=hashlib.sha256(pdfpath.read_bytes()).hexdigest()
 audit_inputs=[logs/(stem+suffix) for suffix in ['.log','.ar-links.tsv','.ar-scans.tsv','.ar-scales.tsv','.success.json']]
 result['audit_input_sha256']={path.relative_to(ROOT).as_posix():hashlib.sha256(path.read_bytes()).hexdigest() for path in audit_inputs}
 result['rendered_pdf_sha256']=result['pdf_sha256'] if render else previous.get('rendered_pdf_sha256')
 (out/'audit.json').write_text(json.dumps(result,indent=2))
 summary={k:v for k,v in result.items() if k not in ['log','baseline','anchor_only','ink_outside_sheet','source_ids']}
 summary.update(overfull_gt_2pt=stats['overfull_gt_2pt'],missing_characters=stats['missing_characters'],ink_outside_sheet=len(outside),anchor_only=len(anchor_only))
 print(json.dumps(summary,indent=2));return result

def main():
 ap=argparse.ArgumentParser();ap.add_argument('stems',nargs='+');ap.add_argument('--render',action='store_true');ap.add_argument('--pages');ap.add_argument('--save-baseline',action='store_true');a=ap.parse_args()
 for stem in a.stems:analyze(stem,a.render,[int(x) for x in a.pages.split(',')] if a.pages else None,a.save_baseline)

if __name__=='__main__':main()
