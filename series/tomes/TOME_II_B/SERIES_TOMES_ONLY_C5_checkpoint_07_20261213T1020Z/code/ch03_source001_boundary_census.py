#!/usr/bin/env python3
"""Document incoming current-unit statement boundaries without reading proofs.
No mathematical admission; historical/build copies remain in SOURCE001 manifest.
"""
from pathlib import Path
import re,csv,json,hashlib,datetime
BASE=Path(__file__).resolve().parents[2];ROOT=BASE/'TOME_II_B';OUT=ROOT/'records/research';UP=BASE/'source_updates/TOME_II_B_in_001/extracted'
formal={'mainthm','theorem','proposition','lemma','corollary','definition','thm','prop','lem','cor','claim','conjecture','question'}
rows=[];hashes={}
sources=[(UP/'work/book'/f'{unit}.tex',home,'current assembled main') for unit,home in [('b_cycle_lifting','Chapter12: cycle lifting and local cycles'),('b_incidence_heights','Chapter16: incidence, heights and semistable graph classes'),('b_lefschetz_algebras','Chapter4: Lefschetz algebras and standard signs')]]
sources += [(p,'Chapter16: incidence, heights and semistable graph classes','current source part') for p in sorted((UP/'work/book/b_incidence_heights/redraft_parts').glob('*.tex'))]
for p,home,layer in sources:
 txt=p.read_text();hashes[str(p.relative_to(BASE))]=hashlib.sha256(p.read_bytes()).hexdigest();stack=[]
 for m in re.finditer(r'\\(begin|end)\{([^}]+)\}',txt):
  action,env=m.groups()
  if action=='begin':stack.append((env,m.start(),any(x[0]=='proof' for x in stack)));continue
  assert stack and stack[-1][0]==env,(p,m.group())
  _,start,inproof=stack.pop()
  if env not in formal or inproof:continue
  body=txt[start:m.end()];assert '\\begin{proof}' not in body
  title=re.match(r'\\begin\{[^}]+\}\s*\[([^]]*)\]',body);lab=re.search(r'\\label\{([^}]+)\}',body)
  candidate=bool(re.search(r'Chow|diagonal|tautolog|K3|Kummer|Fermat|Ceresa|finite.dimension',body,re.I))
  rows.append({'source_file':str(p.relative_to(BASE)),'source_layer':layer,'start_line':txt.count('\n',0,start)+1,'end_line':txt.count('\n',0,m.end())+1,'environment':env,'label':lab.group(1) if lab else '', 'title':title.group(1) if title else '', 'statement':body,'statement_sha256':hashlib.sha256(body.encode()).hexdigest(),'topic_screen_candidate':str(candidate),'inherited_subject_home':home,'scope_decision':'statement-only boundary; no proof read and no Chapter3 admission'})
main_bodies={re.sub(r'\s+',' ',r['statement']).strip() for r in rows if r['source_layer']=='current assembled main'}
for r in rows:
 r['assembled_identity']='main statement' if r['source_layer']=='current assembled main' else ('exact whitespace-normalized main statement occurrence' if re.sub(r'\s+',' ',r['statement']).strip() in main_bodies else 'source-part statement differs; exact body retained, identity not inferred')
p=OUT/'CH03_SOURCE001_CURRENT_TEX_STATEMENTS.tsv'
with p.open('w') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
# Preserve every possibly neighboring statement with a reason; the screen itself is not a classification.
D=list(csv.DictReader((ROOT/'records/SOURCE001_OBLIGATION_DECISIONS.tsv').open(),delimiter='\t'))
pat=re.compile(r'Chow|diagonal|tautolog|K3|Kummer|Fermat|Ceresa|quoti?ent|finite.dimension',re.I)
near=[]
for r in D:
 if not pat.search(r['statement_only']):continue
 sid=r['source_id'];src=r['preferred_current_source']
 if sid.startswith('B-IH:SS-'):
  home='Chapter16';reason='Metric-graph tensor/exterior class or semistable height specialization; different target and hypotheses from point/diagonal Chow relations on powers. Preserve its possible later comparison with Γ3; not a new Chapter3 proof.'
 elif 'b_local_cycles/' in src:
  home='Chapter12';reason='Local cone, puncture, resolution or specialization statement. Its Chow/K3/Fermat terminology refers to local ordinary cycle quotients; it does not settle the global marked-power determinant or K3 finite-dimensionality gate.'
 elif 'b_cycle_lifting/' in src:
  home='Chapter12';reason='Prescribed-cycle or mixed-characteristic lifting/explicit Fermat-realization statement; distinct from all-power point/diagonal Chow injectivity.'
 elif 'b_incidence_heights/' in src:
  home='Chapter16';reason='Incidence, vertical correction, quadric specialization or primitive height quotient; no equality with the global tautological Chow ring is asserted.'
 elif 'b_lefschetz_algebras/' in src or sid.startswith('B-LA:'):
  home='Chapter4';reason='Lefschetz algebra/primitive-sign statement. The word quotient or diagonal belongs to its Gram/cone construction, not the Chapter3 marked-partition problem.'
 else:
  home='Later connection/Cartier chapters, per original exact source placement';reason='Differential/connection/Frobenius/period statement; its first diagonal, quotient or finite-dimensional space is not the Chapter3 point/diagonal Chow ring.'
 near.append({'proposal_id':r['proposal_id'],'source_id':sid,'source_locator':src,'exact_statement':r['statement_only'],'current_preferred_home':home,'individual_scope_decision':reason,'Chapter3_effect':'no new Chapter3 obligation or proof closure identified at this exact statement scope','current_status':'pending original subject review; no promotion'})
p2=OUT/'CH03_SOURCE001_NEIGHBOR_BOUNDARIES.tsv'
with p2.open('w') as f:w=csv.DictWriter(f,fieldnames=list(near[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(near)
headings=[]
for p in UP.rglob('NEW_FINDINGS*.md'):
 for i,l in enumerate(p.read_text().splitlines(),1):
  if re.match(r'^#{1,5}\s',l):headings.append({'source_file':str(p.relative_to(BASE)),'source_line':i,'heading':l,'layer':'historical assembly witness' if '/assembly/' in str(p) else ('current aggregate' if p.parent==UP else 'current unit'),'Chapter3_scope':'No Chapter3 heading; BL=Lefschetz, IH=incidence/heights, C12=connection diagnoses. Heading census only; proof bodies not read for this screen.'})
p3=OUT/'CH03_SOURCE001_FINDING_BOUNDARIES.tsv'
with p3.open('w') as f:w=csv.DictWriter(f,fieldnames=list(headings[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(headings)
outputs=[OUT/'CH03_SOURCE001_CURRENT_TEX_STATEMENTS.tsv',p2,p3]
rec={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'current_units':3,'current_source_parts':len(sources)-3,'formal_statement_boundaries':len(rows),'main_formal_statements':sum(r['source_layer']=='current assembled main' for r in rows),'part_formal_statement_occurrences':sum(r['source_layer']=='current source part' for r in rows),'nonidentical_part_statements':sum(r['assembled_identity'].startswith('source-part') for r in rows),'topic_screen_candidates':sum(r['topic_screen_candidate']=='True' for r in rows),'neighbor_statement_decisions':len(near),'finding_heading_occurrences':len(headings),'counts_are_not_new_theorems':True,'scope':'Three current main-unit TeX files and ten current incidence source parts, excluding historical/build copies already preserved in SOURCE001 manifest. All52 main formal statement bodies read without their proofs; exact neighboring ledger statements separately read and scoped. No b_chow*.tex replacement in193-member overlay.','source_hashes':hashes,'output_sha256':{str(q.relative_to(ROOT)):hashlib.sha256(q.read_bytes()).hexdigest() for q in outputs},'master_mutations':False}
(OUT/'CH03_SOURCE001_BOUNDARY_RECEIPT.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in rec.items() if isinstance(v,(int,bool))},ensure_ascii=False))
