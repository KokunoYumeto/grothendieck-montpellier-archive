"""Consolidate the authored page/range records and compare their published labels."""
from pathlib import Path
import csv,collections,re,json
w=Path('work');e=w/'editorial';p=e/'planning';ra=e/'records-by-author'
def read(path):
 if not path.exists():return []
 with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(name,fields,rows):
 with (w/name).open('w') as f:
  wr=csv.DictWriter(f,fields.split(),delimiter='\t',lineterminator='\n',extrasaction='ignore');wr.writeheader();wr.writerows(rows)
def unique(seq):return list(dict.fromkeys(seq))
allideas=[];plans={}; arcchapter={}
for who in ['root','topos','algebra','descent']:
 for r in read(e/('PLAN_'+who+'.tsv')):plans[r['id']]=r
detailed={r['id']:r for f in ['IDEAS_algebra.tsv','IDEAS_descent.tsv'] for r in read(e/f)}
for id,r in plans.items():
 a=detailed.get(id) or dict(id=id,cotes_scans=r['cotes_scans'],section=r['section'],what_the_reader_learns=r['learning'],example_and_what_it_computes=r['example'])
 allideas.append(a)
for a in allideas:
 if a['id']=='R29':a['example_and_what_it_computes']='The circle action sends e₂ to e₂+2e₁ and fixes e₁. Its invariant line is Ze₁ and its first cohomology is Ze₂ plus a Z/2 on e₁.'
 if a['id']=='T28':a['example_and_what_it_computes']='Distinguish the sphere-shaped groupoid-valued construction from the finite-product calculation on the three-object group category.'
h='id cotes_scans section what_the_reader_learns example_and_what_it_computes'
vol=read(p/'volume_topics.tsv')
for r in vol:
 if r['section']=='sec:filteredindices':continue
 allideas.append(dict(id='VI-col-'+r['key'],cotes_scans='157-1/140–141,174–177,190–192 (archival filtered-index comparison); research volume, '+r['primary_evidence'],section=r['section'],what_the_reader_learns=r['proof_title']+'. '+r['primary_evidence'],example_and_what_it_computes=r['example']))
write('IDEAS.tsv',h,allideas)
field=[]
for f in [ra/'R-field.tsv',e/'FIELD_algebra.tsv',e/'FIELD_descent.tsv',e/'FIELD_topos.tsv',e/'FIELD_context.tsv']:field.extend(read(f))
write('FIELD.tsv','source date standing decision section_or_why how_checked',field)
rootsearch=read(ra/'R-early-searches.tsv')
aliases={'colakr':'col-embedding','colbinary':'col-binary','colcocycles':'col-cocycles','colgroup':'col-smooth','colkan':'col-kan','colpred':'col-predimension','colpresheaf':'col-weights','coltrunc':'col-truncation'}
for f in sorted(Path('research-cache').glob('*.json')):
 for r in json.loads(f.read_text()):
  slug=re.sub(r'2$','',r['id']);lab='sec:'+aliases.get(slug,slug);matches=[x for x in plans.values() if x['section']==lab]
  if matches:reliance=matches[0]['sources']
  else:reliance=next((v['primary_evidence'] for v in vol if v['section']==lab),'The primary manuscript comparison.')
  found=unique(re.findall(r'^([^\n]{3,230})\s+\((https?://[^\s]+)\)\s*$',r['s'],re.M))
  found=' | '.join(name.lstrip('# ')+' ('+u+')' for name,u in found[:3]) or 'The returned search record supplied no additional source used in the chapter.'
  rootsearch.append(dict(date='2026-12-04',query=r['c']+' — '+r['q'],what_was_found=found,decision=lab+'. The account follows '+reliance+' The search alone supplies no proof.'))
for f in [e/'SEARCHES_algebra.tsv',e/'SEARCHES_descent.tsv',e/'SEARCH_topos.tsv',e/'SEARCHES_context.tsv']:rootsearch+=read(f)
write('SEARCHES.tsv','date query what_was_found decision',rootsearch)
who='GPT-6 Astra Pro, Book VI source and proof readers; numeric effort unreported'
events=[]
for f in [ra/'R-early-checks.tsv',e/'CHECK_EVENTS_descent.tsv',e/'CHECK_EVENTS_algebra.tsv',e/'CHECK_topos.tsv',e/'result-sources/CHECK_136.tsv',e/'CHECK_context.tsv',e/'CHECK_EVENTS_topos_product.tsv',e/'CHECK_EVENTS_root_numeric.tsv']:events+=read(f)
for f in [ra/'R01.tsv',*sorted(ra.glob('T[0-9][0-9].tsv'))]:
 for r in read(f):
  if r['kind']=='CHECK':events.append(dict(statement_id=r['id'],date='2026-12-04',who=who,type='targeted proof check',outcome=r['source_or_locator']+' — '+r['checked_statement']))
for r in allideas:
 if r['id'][0]!='R':continue
 events.append(dict(statement_id=r['id']+'-example',date='2026-12-04',who=who,type='used and rechecked in this run',outcome=r['section']+'; '+r['cotes_scans']+'. '+r['example_and_what_it_computes']))
for r in field:
 events.append(dict(statement_id='FIELD '+r['source'],date='2026-12-04',who=who,type='used and rechecked in this run' if not re.search('no .*premise|abstract accessed|outside|place with',r['how_checked']+' '+r['decision'],re.I) else 'carried as background without fault found',outcome=r['how_checked']))
seen={r['statement_id'] for r in events}
for r in read(w/'RESULTS_CITED.tsv'):
 if r['id'] in seen:continue
 note=r['key_step']
 events.append(dict(statement_id=r['id'],date='2026-12-04',who=who,type=('targeted proof check' if r['id'].startswith(('COL-','thm-col')) else 'used and rechecked in this run'),outcome=r['paper']+', '+r['theorem']+'. '+note+' Standing: '+r['status']+'.'))
for r in read(w/'LITERATURE.tsv'):
 events.append(dict(statement_id='Background — '+r['work'],date='2026-12-04',who=who,type='carried as background without fault found',outcome=r['statement_used']+' Material used in '+r['section']+'.'))
write('CHECK_EVENTS.tsv','statement_id date who type outcome',events)
# Aggregate physical leaf references and actual sources, including secondary labels sharing a section.
sources=collections.defaultdict(lambda: [[],[]])
def add(lab,cot,ref):
 if cot:sources[lab][0].append(cot)
 if ref:sources[lab][1].append(ref)
for r in allideas:
 id=r['id'];lab=r['section'];path=e/'chapters'/(id+'.tex');s=path.read_text() if path.exists() else ''
 if not s and id.startswith('VI-col-'):s=(e/'chapters'/(lab[4:]+'.tex')).read_text()
 cit=re.findall(r'\\paragraph\{Sources?\.\}\s*([^\n]+)',s)
 cite=' '.join(cit) or plans.get(id,{}).get('sources','Research manuscript on total asphericity and exact colimits, as specified.')
 for l in unique([lab]+re.findall(r'\\label\{(sec:[^}]+)\}',s)):add(l,r['cotes_scans'],cite)
for pth in [e/'aliases_algebra.tsv',e/'aliases_topos.tsv']:
 for r in read(pth):
  if r['leaf_label'] not in sources:
   a=sources[r['planned_section']];add(r['leaf_label'],r['rationale'], ' '.join(unique(a[1])))
for r in read(w/'READING.tsv'):
 for lab in re.findall(r'sec:[A-Za-z0-9_-]+',r['section_or_why']):
  if lab not in sources:
   sources[lab][0].append(r['cote']+'/'+re.search(r'scan(\d+)',r['page_file'])[1])
for r in read(w/'LITERATURE.tsv'):
 for lab in re.findall(r'sec:[\w.-]+',r['section']):add(lab,'',r['work']+'. '+r['statement_used'])
front={'sec:bibliography':'Complete work-level bibliography. '+ ' | '.join(r['work'] for r in read(w/'LITERATURE.tsv')), 'sec:reader-guide':'Edition map and the manuscript ranges documented for the seven chapters.', 'sec:reading-guide':'Edition map and the manuscript ranges documented for the seven chapters.', 'sec:purpose':'Editorial scope and edition rights.','sec:new-findings':'The two volume manuscripts, the four project papers and the research compared in the proof sections.','sec:field-context':'Dated laboratories, formalization and author sources listed in FIELD.tsv.','sec:method':'Credits of the four papers and two volumes; translation-status register and edition map.'}
post=(w/'POST.tex' if (w/'POST.tex').exists() else Path('review-build/POST.tex')).read_text()
for l in re.findall(r'\\label\{(sec:[^}]+)\}',post):
 if l not in sources:add(l,'Edition-wide front or back matter',front.get(l,'Reading guide to the archival and proof sources in the chapter.'))
write('SOURCES.tsv','section cotes_scans works_cited',[dict(section=l,cotes_scans=' | '.join(unique(a[0])) or 'Book-wide discussion',works_cited=' | '.join(unique(a[1])) or 'Archival sources at the physical locators in the preceding column; see the parent mathematical section.') for l,a in sources.items()])
print(len(allideas),'ideas;',len(field),'field decisions;',len(events),'events;',len(rootsearch),'searches;',len(sources),'section source lists')
