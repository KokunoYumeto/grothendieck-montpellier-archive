"""Assemble the authored mathematical plans and an exact five-record assignment index."""
from pathlib import Path
import csv,re,json
b=Path(__file__).resolve().parents[1]
def read(p):return list(csv.DictReader(p.open(newline=''),delimiter='\t'))
def labs(s):return re.findall(r'(?<!\w)sec:[A-Za-z0-9._:-]*[A-Za-z0-9_-]',s)
chapters=[('Front','Scope and current findings','field-boundary'),('V.1','Tame topology','tame-functions tame-structures cellular-partitions canonical-strata regular-partitions risostrata tame-localization local-partitions equisingularity equisingular-partitions tame-models tame-descent coordinate-axioms tame-gluing ind-tame-spaces triangulation metric pl collar-spaces cone-germs collar-topology tubular-collapse collapse-automorphisms pseudoisotopy-stability stable-cycles concordances low-dimensional-concordance'),('V.2','Jordan, immersions and pseudolines','jordan cuttings noncrossing pseudolines deployment gluing'),('V.3','Stratified spaces and stratified topoi','euler stratified word-types stratified-topoi hypercoverings recollement tubes collars resolved-strata foliation-topoi topos-coordinates charney-lee crystals-placement'),('V.4','Towards a geometry of forms','orientation networks network-cuttings realization figures forms-realization figures-and-strata forms-order forms-lattices forms-refinement forms-loci forms-compatibility forms-morphisms workshops workshop-morphisms'),('V.5','Analysis situs: testing the earlier axiom systems','atelier-axioms atelier-examples atelier-reconstruction atelier-supports atelier-realization forms-gluing forms-supports forms-subdivision')]
units={};titles={};owners={}
for own in ['root','v2','forms','v3']:
 p=b/f'records_parts/{own}_OUTLINE.tsv'
 if not p.exists():raise ValueError(f'outline not yet ready:{own}')
 for r in read(p):
  sec=r['section'];units.setdefault(sec,[]).append((own,r));titles.setdefault(sec,r.get('title',sec));owners.setdefault(sec,own)
records={name:read(b/f'{name}.tsv') for name in ['READING','IDEAS','RESULTS_CITED','LITERATURE','FIELD']}
assigned={l for c,t,ss in chapters for s in ss.split() for l in ['sec:'+s]}
mentioned={l for name,rr in records.items() for r in rr for l in labs(r.get('section',r.get('section_or_why','')))}
missing=sorted(mentioned-assigned)
if missing:raise ValueError(('unassigned labels',missing))
lines=['# Book V: global mathematical outline','', '**Plan fixed after the complete primary reading and manuscript/source comparison; first-section writing and independent audit are the next gate.**', '', 'The five chapters retain the map’s subject progression. Within them the exposition follows mathematical prerequisites. The final chapter returns to the earlier drafts to test gluing, support detection and extension; it does not restate the complete final support theorems. All sections have one responsible primary reader. Classical proof checks can be supplied by another named reader and retain their actual scope.', '', 'The source records contain 1,257 distinct supplied primary pages. The 56 anchor relations refer to 18 distinct result identifiers; all are present. The following section index assigns every row of the five required records, followed by the detailed authored unit plans. Documentary pages with an explicit exclusion remain excluded and are listed at the end.','']
manifest=[]
for chapter,title,ss in chapters:
 lines += [f'## {chapter}. {title}','']
 for s in ss.split():
  sec='sec:'+s; own=owners.get(sec)
  if own is None:raise ValueError(('no authored plan',sec))
  filename=f'{own}_{s}.tex';manifest.append({'chapter':chapter,'chapter_title':title,'section':sec,'owner':own,'file':'sections/'+filename})
  lines += [f'### {titles[sec]}',f'\nLabel: `{sec}`. Responsible reader: `{own}`.\n']
  for name,rr in records.items():
   hits=[]
   for idx,r in enumerate(rr,2):
    if sec in labs(r.get('section',r.get('section_or_why',''))):
     identity=r.get('id',r.get('work',r.get('source',f"{r.get('cote','')}/{r.get('page_file','')}")))
     hits.append((idx,identity))
   if hits:
    if name=='READING':
     grouped={}
     for idx,identity in hits:
      cote,p=identity.split('/',1);sc=re.search(r'scan(\d+)',p);grouped.setdefault(cote,[]).append(sc.group(1) if sc else p)
     text='; '.join(c+': '+','.join(pages) for c,pages in grouped.items())
    else:text='; '.join(f'{identity} [row {idx}]' for idx,identity in hits)
    lines += [f'**{name}:** {text}.','']
  for uown,r in units[sec]:
   lines += [f"**Unit {r.get('unit',r.get('id',r.get('title',sec)))}.**",'']
   for k,v in r.items():
    if k not in ['section','chapter','unit','id','title'] and v and v.lower()!='none':lines += [f'**{k.replace("_"," ")}:** {v}','']
excluded=[]
for idx,r in enumerate(records['READING'],2):
 if not labs(r['section_or_why']):excluded.append((idx,r))
lines += ['## Explicit documentary or scope exclusions','']
for idx,r in excluded:lines += [f"- READING row {idx}, {r['cote']}/{r['page_file']}: {r['section_or_why']}"]
(b/'OUTLINE.md').write_text('\n'.join(lines)+'\n')
(b/'sections_support/section_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(b/'audit/outline_assignment.json').write_text(json.dumps({'sections':len(manifest),'missing_labels':missing,'documentary_exclusions':len(excluded),'rows':{k:len(v) for k,v in records.items()}},indent=2)+'\n')
print({'sections':len(manifest),'unassigned_labels':missing,'documentary_exclusions':len(excluded)})
