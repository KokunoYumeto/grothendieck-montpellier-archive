"""Bind only reviewed prescribed-axis occurrences after their visual acceptance."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,os,re,shutil
R=Path(__file__).resolve().parents[1]
OUT=R/'records/CH04_S7_PLACEMENT_2026-12-06';assert not OUT.exists()
NOW=datetime.now(timezone.utc).isoformat()
MODEL='GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_II_B; reasoning effort not separately exposed; no human verification'
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def table(p):
 data=p.read_bytes();lines=data.splitlines(keepends=True)
 reader=csv.DictReader(io.TextIOWrapper(io.BytesIO(data),encoding='utf-8',newline=''),delimiter='\t');fields=reader.fieldnames
 start=reader.line_num;header=b''.join(lines[:start]);rows=[];chunks=[]
 for row in reader:
  stop=reader.line_num;rows.append(row);chunks.append(b''.join(lines[start:stop]));start=stop
 assert header+b''.join(chunks)==data
 return data,fields,rows,header,chunks
def serial(rows,fields):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writerows(rows);return s.getvalue()
inv,fields,rows,header,chunks=table(R/'INVENTORY.tsv')
evbytes,efields,events,_,_=table(R/'CHECK_EVENTS.tsv')
assert len(rows)==9735 and sha(inv)=='57456ee8c26cb3d6e91d3924c408ae53cd66910c5761ff6124505bc3a0eb874d'
assert len(events)==18558 and sha(evbytes)=='fb7aca6170dd04257ff7583805e424e4977706d9109e2a4e8b299550e93afcb0'
master={r['row_id']:r for r in rows}
visual_path='records/CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json'
visual=json.loads((R/visual_path).read_text());assert visual['status'].startswith('PASS')
accepted=R/'records/history/ch04_before_surface_integral_extensions_20261206'
for stem,record in visual['editions'].items():
 assert sha((accepted/(stem+'.pdf')).read_bytes())==record['pdf_sha256']
# The accepted axis body has not been edited during the new surface build.
assert sha((R/'chapters/04_axes_geometry.tex').read_bytes())=='aa22cfefc4ac01d143d1293b9abfa22659e1628f8bfeabf755404e97f5357f6b'
files=['chapters/04_axes_geometry.tex','chapters/04_axes_monodromy.tex','chapters/04_axes_transfer.tex']
formal=[]
for file in files:
 text=(R/file).read_text()
 for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|example|remark)\}(?:\[[^\]]*\])?.*?\\end\{\1\}',text,re.S):
  label=re.search(r'\\label\{([^}]+)\}',m[0]);assert label
  formal.append({'kind':m[1],'label':label[1],'statement':m[0],'statement_sha256':sha(m[0].encode()),'file':file,'first_line':text[:m.start()].count('\n')+1})
assert len(formal)==27
bylabel={x['label']:x for x in formal}
packet='records/derivations/CH04_S7_INTEGRATION11_2026-12-06'
record_paths=[visual_path,'records/CH04_ROOT_AXES_INITIAL_FREEZE.json',
 'records/CH04_ROOT_S7_POSTCOMPARISON_FREEZE_2026-12-06.json',
 'records/derivations/CH04_S7_axes_clean_attempt03_2026-12-06.md',
 'records/derivations/CH04_S7_axes_clean_provenance03_2026-12-06.md',
 'records/derivations/CH04_S7_axes_inherited_comparison_sourcechecked06_2026-12-06.md',
 'records/derivations/CH04_S7_INTEGRATION_FREEZE11_2026-12-06.json',
 'records/derivations/CH04_S7_SUPPLEMENTAL_OCCURRENCES12_2026-12-06.json',
 'records/CH04_AXES_PRODUCTION_INTEGRATION_2026-12-06.json',
 'records/CH04_ROOT_KATZ_WEIGHT_CONTROL_2026-12-06.json',packet+'/PRODUCTION_RESULTS.json',packet+'/OCCURRENCE_CONCORDANCE.tsv']
record_hashes={p:sha((R/p).read_bytes()) for p in record_paths}
gram='prop:ch04-axes-gram-polynomial';coherent='prop:ch04-axes-coherent-full-orthogonal'
moment='prop:ch04-axes-moment-full-orthogonal';torus='lem:ch04-axes-maximal-torus-open'
density='prop:ch04-axes-density-and-spectrum';pairs='prop:ch04-axes-positive-diagrams'
selected='thm:ch04-selected-axes';hodge='thm:ch04-axes-hodge-transfer';tate='thm:ch04-axes-tate-transfer'
groups={
 'gram':([gram,'lem:ch04-axes-geometric-open','lem:ch04-axes-abelian-lowering'],
  'The exact signed normal-Chern polynomial, its positive leading term and a uniform sufficiently-large-degree bound are proved in the retained abelian setting.'),
 'monodromy':([coherent,moment,'prop:ch04-axes-blowup-vanishing','rem:ch04-axes-characteristic-two-normal-form'],
  'Both coherent-Frobenius and fourth-moment proofs give full orthogonal geometric monodromy; the residual rank and the characteristic-two reflection input are explicit.'),
 'torus':([torus,density],
  'The single joint maximal-torus open excludes mixed characters and roots of unity in every tensor degree; the spectral condition is coefficient-prime independent and persists under powers.'),
 'pairs':([pairs,'rem:ch04-axes-cm-trace-model'],
  'Algebraic paired tensors span all even balanced tensors; rational represented classes have rational coefficients and a positive rational Gram form; odd invariants vanish.'),
 'transfer':([selected,'lem:ch04-axes-lefschetz-all-powers',density,hodge,tate],
  'The density-one-half set has the unconditional kernel, Lefschetz and spectral conclusions. Hodge and Tate transfer retain their separate ambient hypotheses and positive rational product-polarization scope.'),
 'ambient':(['prop:ch04-axes-positive-ratio','prop:ch04-axes-common-family','lem:ch04-axes-common-operators','prop:ch04-axes-positive-string-comparison','rem:ch04-axes-positive-ratio-control'],
  'The common unmarked family and rational operator polynomial give a positive-spectrum ratio; represented algebraic classes then inherit the sign. The independent direct positive-multiplier proof is also retained.'),
 'parity':(['rem:ch04-axes-negative-component','prop:ch04-axes-blowup-vanishing',density],
  'The even-rank parity and determinant-negative component force the stated plus/minus eigenvectors; the sharp density assertion keeps its full-Tate qualification.')}
mapping={
 'IDX-05250':'gram','IDX-07418':'gram','IDX-05251':'monodromy','IDX-07420':'monodromy',
 'IDX-05258':'torus','IDX-07423':'torus','IDX-05265':'pairs','IDX-07422':'pairs','IDX-07884':'transfer',
 'SOURCE001-d91d3625e238e5d4':'ambient','SOURCE001-593f549a4f4ad2b6':'gram',
 'SOURCE001-e080fcd7af098e5e':'parity','SOURCE001-d77aa5cb0f2b1d27':'monodromy',
 'SOURCE001-e6cd92fe0711c909':'pairs','SOURCE001-bc0e6112474b758a':'torus'}
assert len(mapping)==15
# Exactly nine primary results are represented by these original packages.
represented={gram,coherent,moment,torus,density,pairs,selected,hodge,tate}
assert len(represented)==9
new_events=[];label_events={}
def event(label,suffix,typ,outcome,record,provenance):
 eid='TOME-II-B-CH04-S7-'+sha(label.encode())[:12]+'-'+suffix
 source_ids=[master[rid]['source_id'] for rid,g in mapping.items() if label in groups[g][0]]
 new_events.append(dict(event_id=eid,statement_id=label,date=NOW[:10],who=MODEL,type=typ,
  outcome=outcome,record=record,provenance=provenance,source_ids=';'.join(source_ids)))
 label_events.setdefault(label,[]).append(eid)
for f in formal:
 lab=f['label']
 event(lab,'production','targeted proof check','Complete production statement and proof reviewed at their exact printed hypotheses; classical inputs, signs, field scope and distinct methods retained.',
  'records/CH04_AXES_PRODUCTION_INTEGRATION_2026-12-06.json;'+packet+'/REVIEW_AND_HANDOFF.md',
  'Root initial freeze was partial. Full root review followed the separate source-assisted derivation; these are not represented as two wholly blind complete proofs.')
 event(lab,'comparison','used and rechecked in this run','Exact source/version and classical-credit comparison retained; no broader all-ample or critical-equivalence package admitted.',
  packet+'/OCCURRENCE_CONCORDANCE.tsv;records/derivations/CH04_S7_SUPPLEMENTAL_OCCURRENCES12_2026-12-06.json',
  'Post-derivation source-informed comparison; all inherited statements/check events remain unchanged.')
 event(lab,'visual','used and rechecked in this run','Accepted 400/405-page editions had every new axis page actually inspected, with no overflow above 2pt, missing character or unresolved reference.',
  visual_path,'Typesetting evidence for the unchanged axis body at the recorded accepted PDF hashes; the new surface/integral build has its own pending visual gate.')
for lab in [selected,hodge,tate,coherent,moment,pairs,torus]:
 event(lab,'separate-reproof','independent re-proof','Separate same-model worker developed the full candidate from the standalone target and classical primary sources before inherited project proof comparison; initial incomplete attempts are preserved.',
  'records/derivations/CH04_S7_axes_clean_attempt03_2026-12-06.md;records/derivations/CH04_S7_axes_clean_provenance03_2026-12-06.md',
  'Attempt03 frozen 00:20:20 UTC; subsequent source audits and disclosed incidental search exposures are not relabelled as pre-freeze blindness. No human check.')
event('prop:ch04-katz-moment-exponent','exact-control','computation or formal certificate',
 '64 exact BigInt cases retain geometric moment one and refute the printed general-weight exponent; the corrected exponent has the predicted decaying error.',
 'records/CH04_ROOT_KATZ_WEIGHT_CONTROL_2026-12-06.json','A numerical control of the explicit rank-one Tate-sheaf counterexample, not a proof of an unrestricted moment theorem.')
assert not({e['event_id'] for e in events}&{e['event_id'] for e in new_events})
amended={};bindings=[];amendments=[]
for rid,group in mapping.items():
 old=master[rid];new=dict(old);labs,reason=groups[group]
 try:checks=json.loads(old['checks'])
 except (ValueError,TypeError):checks={'retained_previous_checks':old['checks']}
 if not isinstance(checks,dict):checks={'retained_previous_checks':old['checks']}
 previous=checks.get('current_run_events',[])
 if not isinstance(previous,list):previous=[previous]
 assigned=list(dict.fromkeys(e for lab in labs for e in label_events.get(lab,[])))
 checks['current_run_events']=list(dict.fromkeys(previous+assigned))
 checks['chapter4_exact_labels']=labs
 checks['scope_boundary']='Only this complete retained statement in its specified context; broader specialization/clause-only rows remain unaltered.'
 new.update(place='Chapter 4: prescribed axes, orthogonal monodromy and conditional transfer',printed_label=labs[0],
  status='proved at the exact printed hypotheses; inherited checks retained',checks=canon(checks),
  credited_to='Our complete proof with classical ingredients credited at exact opened locators; separate same-model reproof; no priority claim',
  reason='For '+old['source_id']+': '+reason+' All source versions and earlier check records remain distinct; exact bindings are in records/CH04_S7_PLACEMENT_2026-12-06/OCCURRENCE_BINDINGS.json.')
 for key in ['row_id','source','source_id','kind','statement']:assert new[key]==old[key]
 amended[rid]=new
 bindings.append({'row_id':rid,'source_id':old['source_id'],'all_labels':labs,'statement_sha256':sha(old['statement'].encode()),
  'prior_checks_sha256':sha(old['checks'].encode()),'assigned_events':assigned,'decision':reason})
 amendments.append({'row_id':rid,'operation':'place exact reviewed prescribed-axis statement','before_sha256':sha(canon(old).encode()),
  'set':{k:new[k] for k in fields if new[k]!=old[k]},'applied_utc':NOW,'chapter_admission':False})
added=[];catalog=[]
for f in formal:
 lab=f['label']
 if lab in represented:dest=[rid for rid,g in mapping.items() if lab in groups[g][0]];assert dest
 else:
  rid='CUR-CH04-'+sha(lab.encode())[:16];assert rid not in master
  status='proved at the exact printed hypotheses'
  credit='Our checked statement and proof; classical inputs cited at exact locators; no priority claim'
  if lab=='lem:ch04-axes-abelian-lowering':status='known, cited; explicit normalization checked';credit='Kunnemann (1993), Theorems 5.1--5.2, p.96; normalization derived explicitly'
  if lab=='lem:ch04-axes-abelian-mod-p':credit='Oda and the classical degree-one crystalline comparison; exterior-power deduction and exact degreewise normalization proved here'
  if lab=='prop:ch04-katz-moment-exponent':status='printed general-weight bound refuted; corrected bound proved';credit='Correction of Katz (2004), Lemma 2.1.5, p.541; weight-zero application unchanged'
  if f['kind']=='remark':status='scope limitation or adverse control proved as printed'
  added.append(dict(row_id=rid,source=f['file']+':'+str(f['first_line']),source_id='CH04-CURRENT:'+lab,
   kind='correction' if lab=='prop:ch04-katz-moment-exponent' else f['kind'],statement=f['statement'],
   place='Chapter 4: prescribed-axis proof auxiliaries',printed_label=lab,status=status,
   checks=canon({'current_run_events':label_events[lab],'inherited_events':[]}),credited_to=credit,
   reason='Exact current '+lab+' statement, SHA256 '+f['statement_sha256']+'. Its complete proof and the distinct methods are printed; source and visual evidence are retained in the S7 placement packet. This catalogues the auxiliary, without asserting literature novelty.'))
  dest=[rid]
 catalog.append({**f,'inventory_destinations':dest})
assert len(added)==18
untouched=['IDX-00149','IDX-00173','IDX-00200','IDX-05336','IDX-06641','IDX-07140','IDX-07245','IDX-07246','IDX-07416','IDX-07552']
assert not(set(untouched)&set(amended))
new_inv=header+b''.join(serial([amended[r['row_id']]],fields).encode() if r['row_id'] in amended else chunk for r,chunk in zip(rows,chunks))+serial(added,fields).encode()
new_ev=evbytes+serial(new_events,efields).encode();assert new_ev.startswith(evbytes)
check=csv.DictReader(io.TextIOWrapper(io.BytesIO(new_inv),encoding='utf-8',newline=''),delimiter='\t')
for old in rows:
 new=next(check)
 assert old['statement']==new['statement']
 if old['row_id'] not in amended:assert old==new
tail=list(check);assert tail==added
new_count=len(rows)+len(tail)
OUT.mkdir();H=R/'records/history/ch04_axes_exact_placement_20261206';H.mkdir()
for rel in ['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl']:
 q=H/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/rel,q)
(OUT/'OCCURRENCE_BINDINGS.json').write_text(json.dumps({'utc':NOW,'bindings':bindings,'current_catalog':catalog,
 'prior_exact_packet':packet,'supplement':'records/derivations/CH04_S7_SUPPLEMENTAL_OCCURRENCES12_2026-12-06.json',
 'unmodified_partial_rows':untouched,'mixed_idea_whole_placement':False,'chapter_admission':False},indent=2,ensure_ascii=False)+'\n')
for name,data in [('INVENTORY.tsv',new_inv),('CHECK_EVENTS.tsv',new_ev)]:
 tmp=R/(name+'.s7.tmp');tmp.write_bytes(data);os.replace(tmp,R/name)
with (R/'records/INVENTORY_AMENDMENTS.jsonl').open('a') as f:
 for x in amendments:f.write(json.dumps(x,ensure_ascii=False)+'\n')
 for row in added:f.write(json.dumps({'row_id':row['row_id'],'operation':'append exact printed axis auxiliary','set':row,'applied_utc':NOW,'chapter_admission':False},ensure_ascii=False)+'\n')
with (R/'REPORT.md').open('a') as f:f.write('\n\n## Exact prescribed-axis placements\n\nAfter the accepted 400/405-page axis body passed the full selected-page visual gate, fifteen exact old/incoming statements were placed and eighteen missing printed auxiliaries catalogued. All 27 current formal results have exact inventory destinations. Three volume duplicates omitted by the earlier scoped search are included with their inherited checks. The ten broader specialization/clause-only rows and the mixed IDEA remain unpromoted. Prior check-event bytes are preserved as a prefix, and every new event names its printed label. The separate surface/integral build is in progress; this placement neither claims acceptance of that new layout nor admission of Chapter 4.\n')
with (R/'DECISIVE_STEPS.md').open('a') as f:f.write('\n\n## Prescribed-axis exact placement and controls\n\nThe full-orthogonal conclusion needs a reflection as well as irreducibility; finite reflection groups are the adverse control. The moment route requires four evaluations, not three. The joint torus is selected once, before all tensor degrees and coefficient primes are quantified. Positivity on represented classes uses a rational diagram Gram form and either explicit positive string multipliers or the common-family positive-spectrum ratio; the diagonal form (1,-1) against I rejects an inference from positivity of the comparison form alone. The Katz general-weight correction has 64 exact BigInt controls. These arguments and their prior review are bound to each printed label in the S7 placement packet.\n')
receipt={'utc':NOW,'old_inventory_rows':len(rows),'new_inventory_rows':new_count,'placed_old_rows':15,'new_auxiliary_rows':18,
 'formal_results':27,'prior_events':len(events),'added_events':len(new_events),'new_events':len(events)+len(new_events),
 'before_inventory_sha256':sha(inv),'after_inventory_sha256':sha(new_inv),'before_check_events_sha256':sha(evbytes),'after_check_events_sha256':sha(new_ev),
 'prior_check_event_bytes_preserved':True,'unmodified_row_bytes_preserved':True,'record_hashes':record_hashes,
 'accepted_axis_body_unchanged':True,'new_surface_build_acceptance':False,'chapter_admission':False}
(OUT/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='record_hashes'}))
