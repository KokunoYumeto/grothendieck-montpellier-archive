"""Record actual visual review; does not alter source, style, or PDFs."""
from pathlib import Path
import json,hashlib,csv,datetime,re
O=Path('/workspace/scratch/11746215f628/final_work');R=O/'reports';V=R/'motives_visual'
selections=json.loads((V/'selection.json').read_text())
notes={
 'AR156-3_EN_reading':[
  ([1,2],'Title page and edition-selection guide are readable and consistently spaced.'),
  ([6,8,9,16,22],'Early and middle manuscript pages preserve readable text, displays, braces, margin material and small diagrams without visible collisions.'),
  ([28],'Scan024: the rotated hatched geometric figure and its labels fit inside the page.'),
  ([30,37,43],'Dense mathematical prose, boundary notation, footnote/margin material, and the right-side caution remain readable within the page.'),
  ([38],'Scan034: the nested aligned expressions and tall parentheses render fully; the repaired kern construction introduces no collision or clipping.'),
  ([40],'Scan036: the centered implication diagram and paired underbraces are visible, with adequate space between diagram and prose.'),
  ([45],'Scan041: the final two-row diagram, equal arrow, and following text render fully.'),
  ([46,47],'The source table shows all scan rows cleanly with aligned columns; the exclusions page reads None.')],
 'AR156-3_EN_full':[
  ([1,2],'Title page and edition-selection guide are readable and consistently spaced.'),
  ([6,13,15,30,47],'Dense manuscript text with deletions, insertions, alternatives, marginal annotations, displays and early diagrams remains readable; no off-sheet content or unintended collision is visible.'),
  ([8,16,51,71],'Apparatus continuation pages remain readable. Page071 is a short continuation for scan025 and intentionally leaves the rest of the page empty before the next scan.'),
  ([66],'Scan024: the rotated hatched geometric figure and all its labels fit, with manuscript prose and apparatus separated.'),
  ([84,93],'Scan030 diagrams and scan033 dense body/notes render clearly, without collision with the apparatus.'),
  ([97,98,99],'Scan034: the nested aligned expressions, parentheses and lower annotation render fully; both apparatus continuations are readable.'),
  ([103,104],'Scan036: main implication diagram and apparatus render fully. Page104 was also viewed in a fresh enlarged crop and independent Poppler render; no clipping is present.'),
  ([115],'Scan041: final diagram and complete apparatus render fully.'),
  ([116,117],'Source table columns and scan rows align; exclusions page reads None.')]
}
reviews=[]
for x in selections:
 e=x['edition']
 if e not in notes:continue
 assert x['actually_viewed_pages']==x['rendered_pages']
 pdf=O/(e+'.pdf');actual=hashlib.sha256(pdf.read_bytes()).hexdigest()
 assert actual==x['pdf_sha256'],(e,'PDF changed during baseline review')
 mappings={}
 with (O/(e+'.ar-scans.tsv')).open() as f:
  for row in csv.DictReader(f,delimiter='\t'):
   for p in row['physical_pages'].split(','):
    if p.strip():mappings.setdefault(int(p),[]).append('156-3_scan'+row['scan'].zfill(3))
 log=(O/(e+'.log')).read_text(errors='replace')
 pages=[]
 for n in x['actually_viewed_pages']:
  p=V/(e+'_p'+str(n).zfill(3)+'.png')
  pages.append({'physical_page':n,'source_pages_from_map':mappings.get(n,[]),'render_file':str(p.relative_to(O)),'render_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'actually_viewed':True})
 reviews.append({'edition':e,'pdf_file':pdf.name,'pdf_sha256':actual,'physical_page_count':x['physical_pages'],'review_status':'sample passed; layout baseline before announced final rebuild','rendering':'PyMuPDF at 1.35x (97.2 dpi); full page104 additionally fresh 2.5x crop and Poppler120dpi','physical_pages_rendered':x['rendered_pages'],'physical_pages_actually_viewed':x['actually_viewed_pages'],'pages':pages,'findings':[{'physical_pages':p,'status':'pass','observation':s} for p,s in notes[e]],'blocking_findings':[],'log_observations':{'overfull_box_messages':len(re.findall(r'Overfull \\[hv]box',log)),'missing_character_messages':len(re.findall(r'Missing character',log))},'limitations':'This is an actual visual sample, not a claim that every physical page was viewed. Later PDF rebuilds require hash/pixel comparison or renewed review of changed pages. It does not replace textual source, mathematics or hyperlink audits.'})
result={'reviewer':'translation_motives','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Independent visual layout baseline, English AR156-3 reading and full editions only. French AR13 visual ownership was reassigned to translation_other before any French images were viewed here.','total_physical_pages_actually_viewed':sum(len(x['physical_pages_actually_viewed']) for x in reviews),'changes_to_pdf_or_style':False,'reviews':reviews}
(R/'VISUAL_REVIEW_motives.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('Recorded',len(reviews),'PDFs,',result['total_physical_pages_actually_viewed'],'actually viewed physical pages; no blocking visual findings.')
