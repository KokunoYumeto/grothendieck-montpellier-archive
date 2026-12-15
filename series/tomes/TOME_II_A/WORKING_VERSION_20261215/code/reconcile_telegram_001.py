#!/usr/bin/env python3
"""Read-only CP26 -> CP30 source intake. No master statuses are changed.

Output statements and provenance, never source proofs. Exact source payloads
remain under incoming_sources; only derived reconciliation records are emitted.
"""
from __future__ import annotations
import collections, csv, hashlib, importlib.util, json, re
from pathlib import Path

BASE=Path(__file__).resolve().parents[2]
D=BASE/'deliverables'; R=D/'records'
O=BASE/'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z'
N=BASE/'incoming_sources/telegram_001/extracted'
csv.field_size_limit(10**9)
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def sha(x):return hashlib.sha256(x if isinstance(x,bytes)else x.encode()).hexdigest()
def fsha(p):return sha(p.read_bytes())
def read(p):return list(csv.DictReader(p.open(encoding='utf-8'),delimiter='\t')) if p.exists()else []
def jlines(p):return [json.loads(l)for l in p.read_text().splitlines()if l.strip()]if p.exists()else []
def writej(name,rows):
    (R/name).write_text(''.join(compact(x)+'\n'for x in rows))
def writet(name,rows,cols):
    with (R/name).open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(rows)
def rel(p):return p.relative_to(BASE).as_posix()
def norm(s):return re.sub(r'\s+',' ',s).strip()
def historical_path(s):return any(x in s for x in ['/revisions/','/history/','/verification_history/','before_','/audit_root/final_acceptance_20261205/RESULTS_CITED_BEFORE_ACCEPTANCE'])
spec=importlib.util.spec_from_file_location('old_inventory',D/'code/build_inventory.py')
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
master=read(D/'INVENTORY.tsv');inv={x['source_id']:x for x in master};master_before=fsha(D/'INVENTORY.tsv')
master_by_text=collections.defaultdict(list);master_by_formal=collections.defaultdict(list);master_by_label=collections.defaultdict(list)
for x in master:
    master_by_text[norm(x.get('statement',''))].append(x['source_id'])
    master_by_formal[b.sha(b.normalized_statement(x['statement']))].append(x['source_id'])
    for label in x.get('source_labels','').split(' ; '):
        if label:master_by_label[label].append(x['source_id'])
old_events={x['history_event_id']:x for x in jlines(R/'INVENTORY_CHECK_PROVENANCE.jsonl')}
old_occ=jlines(R/'INVENTORY_STATEMENT_OCCURRENCES.jsonl')
collision={r['saved as']:r['zip entry']for r in read(N/'CASE_COLLISIONS.tsv')}
manifest={r['path']:r for r in read(N/'MANIFEST.tsv')}
old_file_hashes=collections.defaultdict(list)
for p in O.rglob('*'):
    if p.is_file():old_file_hashes[fsha(p)].append(rel(p))

canonical_bodies={
 'work/book/c_pcurvature_triviality.tex':'pcurvature',
 'work/book/c_period_derived_torsors.tex':'periods_torsors',
 'work/book/a10_operations_powers__CASE_COLLISION1.tex':'operations_powers',
}
canonical_ledgers={
 'work/book/c_pcurvature_triviality/RESULTS_CITED.tsv':'pcurvature',
 'work/book/c_period_derived_torsors/RESULTS_CITED.tsv':'periods_torsors',
 'work/book/unit_a10/RESULTS_CITED.tsv':'operations_powers',
}
files=[]
for path,m in sorted(manifest.items()):
    p=N/path;old=O/path
    state='new path'if not old.exists()else('identical bytes'if fsha(old)==fsha(p)else'changed bytes')
    if path in canonical_bodies:role='current canonical authored body'
    elif path in canonical_ledgers:role='current canonical result ledger'
    elif historical_path(path):role='preserved historical revision/support; never current by path alone'
    elif path in ['work/book/A10_OPERATIONS_POWERS.tex','work/book/A10_OPERATIONS_POWERS_WITH_HIS_TEXT.tex']:role='wrapper; exact embedded duplicate of canonical lower-case body'
    elif '/'not in path and p.suffix=='.tsv':role='current aggregate ledger; individual source provenance retained'
    elif p.name.startswith('NEW_FINDINGS')or path=='NEW_FINDINGS.md':role='current findings/source-scope register'
    else:role='source support, prior review or assembly record; no mathematical acceptance inferred'
    files.append({'path':path,'original_zip_path':collision.get(path,path),'cp30_location':rel(p),'cp30_sha256':fsha(p),'cp30_bytes':p.stat().st_size,'cp26_location':rel(old)if old.exists()else'','cp26_sha256':fsha(old)if old.exists()else'','byte_relation':state,'exact_cp26_byte_matches_elsewhere':';'.join(old_file_hashes.get(fsha(p),[])),'source_role':role,'source_selection':'CP30 is current for this supplied path; old bytes remain historical'if state=='changed bytes'else'CP30 newly supplies this path; omitted CP26 paths are carried forward, not deleted','manifest_declared_relation':m.get('new_or_changed','')})
writet('INVENTORY_TELEGRAM001_FILES.tsv',files,list(files[0]))
writej('INVENTORY_TELEGRAM001_SOURCE_SELECTION_PROPOSED.jsonl',[{'source_path':x['path'],'old_location':x['cp26_location'],'old_sha256':x['cp26_sha256'],'current_location':x['cp30_location'],'current_sha256':x['cp30_sha256'],'role':x['source_role'],'selection':x['source_selection'],'mathematical_status':'unchanged; no promotion','preserve_old_events':True}for x in files])

# Match canonical check-event content exactly, including dates/authors/outcomes.
# Full outcomes can contain source proof hints. They stay at immutable source
# locators; the review-facing register records their hashes, never those hints.
events={};event_by_sid=collections.defaultdict(set)
for p in sorted(N.rglob('*.tsv')):
    with p.open(encoding='utf-8')as handle:header=next(csv.reader(handle,delimiter='\t'),[])
    if not({'statement_id','date','who','type','outcome'}.issubset(header)or'check_events'in p.name.lower()or'historical_checks'in p.name.lower()):continue
    for line,e in enumerate(read(p),2):
        c={k:v for k,v in e.items()if k not in {'record','evidence'}};hid='H-'+sha(compact(c))[:16]
        x=events.setdefault(hid,{'history_event_id':hid,'canonical_event_sha256':sha(compact(c)),'statement_id':e.get('statement_id',''),'date':e.get('date',''),'who':e.get('who',''),'type':e.get('type',''),'outcome_sha256':sha(e.get('outcome','')),'locations':[],'already_in_master_history':hid in old_events,'preservation':'Exact full event remains at these source locators; historical source check, not a check performed in this tome. Outcome text intentionally withheld from blind statement packets.'})
        x['locations'].append(rel(p)+':'+str(line));event_by_sid[e.get('statement_id','')].add(hid)
writej('INVENTORY_TELEGRAM001_EVENT_PRESERVATION.jsonl',list(events.values()))

old_record_locations=collections.defaultdict(list);old_by_id=collections.defaultdict(list)
for p in sorted(O.rglob('RESULTS_CITED.tsv')):
    for line,row in enumerate(read(p),2):
        old_record_locations[sha(compact(row))].append(rel(p)+':'+str(line));old_by_id[row.get('id','')].append((row,rel(p)+':'+str(line)))
all_current=[]
for p in [N/'RESULTS_CITED.tsv']+[N/k for k in canonical_ledgers]:
    for line,row in enumerate(read(p),2):all_current.append((p,line,row))
current_groups={}
for p,line,row in all_current:
    h=sha(compact(row));g=current_groups.setdefault(h,{'row':row,'locations':[],'family':canonical_ledgers.get(p.relative_to(N).as_posix(),'aggregate')})
    g['locations'].append(rel(p)+':'+str(line))
    if p.relative_to(N).as_posix()in canonical_ledgers:g['family']=canonical_ledgers[p.relative_to(N).as_posix()]

occurrences=[]
for p in sorted(N.rglob('RESULTS_CITED.tsv')):
    for line,row in enumerate(read(p),2):
        h=sha(compact(row));sid=row.get('id','')
        occurrences.append({'kind':'result','location':rel(p)+':'+str(line),'recorded_id':sid,'record_sha256':h,'statement_sha256':sha(norm(row.get('statement',''))),'role':'historical revision'if historical_path(p.relative_to(N).as_posix())else('current selected'if h in current_groups else'source record; current authority requires scoped review'),'exact_old_occurrences':';'.join(old_record_locations.get(h,[])),'current_record_locations':';'.join(current_groups.get(h,{}).get('locations',[]))})

result_delta=[];proposals=[]
for h,g in current_groups.items():
    if h in old_record_locations:continue
    row=g['row'];sid=row.get('id','');old=old_by_id.get(sid,[]);master_matches=[]
    if sid in inv:master_matches=[sid]
    elif 'DRAFT_RESULT:'+sid in inv:master_matches=['DRAFT_RESULT:'+sid]
    else:master_matches=master_by_text.get(norm(row.get('statement','')),[])
    same_statement=[loc for r,loc in old if norm(r.get('statement',''))==norm(row.get('statement',''))]
    relation='new source record for exact existing indexed identity'if sid in inv else('same mathematical ledger statement, changed historical status/reference metadata'if same_statement else('changed statement under same source result identifier'if old else'newly supplied result identifier; not a novelty verdict'))
    family=g['family']
    if family=='aggregate':family='other_tome'if sid.startswith(('B-','IIB-','E:IIIA_','E:AXES:','E:C44_POS:','E:RESEARCH_SA14_SA19:'))or any('incidence'in loc or'lefschetz_algebras'in loc for r,loc in old)else'aggregate_unrouted'
    x={'source_record_id':sid,'proposed_source_id':sid if sid in inv else'CP30_RESULT:'+sid,'family':family,'statement':row.get('statement',''),'source_recorded_status':row.get('status',''),'source_paper':row.get('paper',''),'source_identifier':row.get('identifier',''),'source_theorem_locator':row.get('theorem',''),'source_section':row.get('section',''),'cp30_locations':g['locations'],'cp30_record_sha256':h,'cp26_same_id_versions':[{'location':loc,'record_sha256':sha(compact(r)),'statement':r.get('statement',''),'source_recorded_status':r.get('status','')}for r,loc in old],'exact_existing_inventory_matches':master_matches,'identity_relation':relation,'historical_event_ids':sorted(event_by_sid[sid]),'current_check_status':'Source intake and statement comparison only; current proof and placement review remain pending. A prior source check is not erased or relabelled unchecked.'}
    result_delta.append(x)
    proposals.append({'operation':'append source version to existing identity'if master_matches else'register pending source result','source_id':x['proposed_source_id'],'existing_inventory_matches':master_matches,'record_locator':g['locations'],'statement':x['statement'],'source_recorded_status':x['source_recorded_status'],'source_statement_sha256':sha(norm(x['statement'])),'source_version':'CP30 via telegram001; current source text, separate from CP26','preserve_existing_statement_and_checks':True,'append_historical_event_ids':x['historical_event_ids'],'proposed_current_status':None,'reason':relation+'; no accepted mathematical status or printed placement is proposed by this intake.'})
writej('INVENTORY_TELEGRAM001_RESULT_DELTAS.jsonl',result_delta)

old_ideas=collections.defaultdict(list);old_idea_ids=collections.defaultdict(list)
for p in O.rglob('IDEAS.tsv'):
    for line,row in enumerate(read(p),2):old_ideas[sha(compact(row))].append(rel(p)+':'+str(line));old_idea_ids[row.get('id','')].append({'location':rel(p)+':'+str(line),'record_sha256':sha(compact(row)),'record':row})
idea_delta=[]
for p in sorted(N.rglob('IDEAS.tsv')):
    for line,row in enumerate(read(p),2):
        h=sha(compact(row));sid=row.get('id','');path=p.relative_to(N).as_posix();hist=historical_path(path)
        occurrences.append({'kind':'idea','location':rel(p)+':'+str(line),'recorded_id':sid,'record_sha256':h,'statement_sha256':sha(norm(row.get('what_the_reader_learns',''))),'role':'historical revision'if hist else'current physical idea record','exact_old_occurrences':';'.join(old_ideas.get(h,[])),'current_record_locations':''})
        if hist:continue
        idea_delta.append({'proposed_source_id':'IDEA:telegram001/cp30/'+path+':'+str(line)+':'+sid,'source_record_id':sid,'source_location':rel(p)+':'+str(line),'record_sha256':h,'statement':row.get('what_the_reader_learns',''),'example_statement':row.get('example_and_what_it_computes',''),'cotes_scans':row.get('cotes_scans',''),'source_section':row.get('section',''),'exact_cp26_records':old_ideas.get(h,[]),'cp26_same_id_versions':old_idea_ids.get(sid,[]),'relation':'exact unchanged mathematical record at a new physical aggregate/version occurrence'if h in old_ideas else('revised idea under existing identifier'if sid in old_idea_ids else'newly supplied idea identifier'),'current_status':'pending placement/check; historical source record and every old occurrence remain retained'})
writej('INVENTORY_TELEGRAM001_IDEA_OCCURRENCE_PROPOSALS.jsonl',idea_delta)
writet('INVENTORY_TELEGRAM001_LEDGER_OCCURRENCES.tsv',occurrences,list(occurrences[0]))

# Explicit formal statements. Wrappers are not extra mathematical units.
body_deltas=[];body_occurrences=[]
for path,family in canonical_bodies.items():
    p=N/path;op=O/collision.get(path,path)
    old=list(b.statement_records(op,O))if op.exists()else[]
    new=list(b.statement_records(p,N))
    by_label={x['labels'][0]:x for x in old if x.get('labels')}
    for x in new:
        label=x['labels'][0]if x.get('labels')else'L'+str(x['start_line']);prior=by_label.get(label)
        body_occurrences.append({'family':family,'source_location':rel(p)+':'+str(x['start_line'])+'-'+str(x['end_line']),'source_label':label,'statement_sha256':x['statement_hash'],'cp26_statement_sha256':prior['statement_hash']if prior else'','relation':'identical normalized formal statement'if prior and prior['statement_hash']==x['statement_hash']else('revised formal statement'if prior else'newly supplied formal statement')})
        if prior and prior['statement_hash']==x['statement_hash']:continue
        matches=sorted(set(master_by_label.get(label,[])+master_by_formal.get(x['statement_hash'],[])))
        statement=x['statement'];kind='new source formal statement'
        if label=='lem:c13-affine-envelope':
            kind='restructuring: extension assertion moved immediately before lemma; full mathematical content retained'
            lines=p.read_text().splitlines();statement='\n'.join(lines[755:778])
        body_deltas.append({'proposed_source_id':'S:telegram001/cp30/'+collision.get(path,path)+':'+label,'family':family,'source_location':rel(p)+':'+str(x['start_line'])+'-'+str(x['end_line']),'source_label':label,'statement':statement,'cp30_statement_sha256':x['statement_hash'],'cp26_statement':prior['statement']if prior else'','cp26_location':rel(op)+':'+str(prior['start_line'])+'-'+str(prior['end_line'])if prior else'','exact_label_or_statement_candidates':matches,'relation':kind,'current_status':'source version retained; no mathematical status promotion'})
writej('INVENTORY_TELEGRAM001_BODY_STATEMENT_DELTAS.jsonl',body_deltas)
writet('INVENTORY_TELEGRAM001_BODY_COMPARISON.tsv',body_occurrences,list(body_occurrences[0]))
for x in body_deltas:
    proposals.append({'operation':'append physical body statement version; do not assume semantic merger from label alone','source_id':x['proposed_source_id'],'existing_inventory_candidates':x['exact_label_or_statement_candidates'],'record_locator':x['source_location'],'statement':x['statement'],'old_physical_statement':x['cp26_statement'],'old_location':x['cp26_location'],'source_version':'CP30 via telegram001','preserve_existing_statement_and_checks':True,'proposed_current_status':None,'reason':x['relation']})
writej('INVENTORY_TELEGRAM001_INVENTORY_DELTA_PROPOSED.jsonl',proposals)

# Aggregate row provenance makes Chapter2's unchanged inputs independently
# checkable; new aggregate additions do not silently replace unit2 statements.
aggregate=[]
for fn in ['IDEAS.tsv','RESULTS_CITED.tsv','CHECK_EVENTS.tsv']:
    old=read(O/fn);new=read(N/fn);oc=collections.Counter(compact(x)for x in old);nc=collections.Counter(compact(x)for x in new)
    aggregate.append({'ledger':fn,'cp26_rows':len(old),'cp30_rows':len(new),'exact_added_records':sum((nc-oc).values()),'exact_old_records_missing':sum((oc-nc).values()),'cp26_sha256':fsha(O/fn),'cp30_sha256':fsha(N/fn)})
chapter2_ids={x['source_id']for x in read(R/'CHAPTER_02_STATEMENT_SOURCE_MAP.tsv')}
changed_intersection=sorted({x['source_record_id']for x in result_delta}&chapter2_ids)
ch2files=['work/book/01_infinitesimal_transport.tex','work/book/02_infinitesimal_sites.tex','work/book/unit2/RESULTS_CITED.tsv','work/book/unit2/IDEAS.tsv','work/book/unit2/NEW_FINDINGS_UNIT2.md']
ch2={'intake_scope':'statement-only source reconciliation; no source proof is sent to the root or blind reviewer','direct_existing_189_source_id_changes':changed_intersection,'canonical_source_paths':[{'path':x,'cp26_sha256':fsha(O/x),'incoming_replacement':x in manifest,'current_source_rule':'carry forward CP26 unchanged because no replacement is in this delta'}for x in ch2files],'aggregate_row_comparison':aggregate,'cross_topic_statement_boundaries':[{'id':'C-PCT:STRATIFIED-FULLNESS','statement':'In characteristic p, multiplication by x^p is horizontal on (k[x],d) but is not a morphism for its full ordinary Taylor stratification.','chapter2_relation':'Supports the distinction between ordinary stratification/full D-action and a connection; does not contradict the horizontal-Hom theorem for actual stratified morphisms.'},{'id':'C-DER:BASECHANGE-BOUNDARY','statement':'Applying Rf_* transports the constructed additive derived isomorphism; identifying its pullbacks with cohomology requires a separate base-change theorem.','chapter2_relation':'Consistent with CI1b and the explicit CI1Q gate; it does not prove flatness-only sufficiency.'},{'id':'C-DER:COHERENCE-BOUNDARY','statement':'An isomorphism in D(A) alone does not encode multiplicative compatibility or all higher homotopies.','chapter2_relation':'Do not infer a full ordinary crystal or coherent multiplication solely from the additive derived datum.'},{'id':'E:RESEARCH_SA08:sa08:A022','statement':'The specified quadratic cosimplicial divided-power comparison is a simplexwise quasi-isomorphism but not a cochain homotopy equivalence in simplicial modules; underived sections fail to preserve it.','chapter2_relation':'A later operations result; no replacement for the completed totalization hypotheses in CI1–3.'}],'conclusion':'No direct Chapter2 statement replacement in this payload. New inline results and source diagnoses retain their own proof-check gates.'}
(R/'INVENTORY_TELEGRAM001_CHAPTER02_IMPACT.json').write_text(json.dumps(ch2,indent=2,ensure_ascii=False)+'\n')

# The proof-free packet takes result statements, not key_step/proof columns.
for family,title in [('pcurvature','P-curvature and triviality'),('periods_torsors','Periods and additive derived torsors'),('operations_powers','Coherent operations and powers')]:
    items=[x for x in result_delta if x['family']==family]
    lines=['# CP30 statement-only intake: '+title,'','These are the current incoming source statements, not newly accepted results. The source authors\' earlier checks and their physical versions are retained separately. No proof, key-step column or source-review argument is included here.','']
    for x in items:
        lines+=['## '+x['source_record_id'],'','Source: '+ '; '.join(x['cp30_locations'])+'. Locator: '+x['source_theorem_locator']+'.','',x['statement'],'']
    for x in body_deltas:
        if x['family']==family:lines+=['## Exact formal source statement: '+x['source_label'],'',x['relation']+'.','','Current location: '+x['source_location']+'.','','```tex',x['statement'],'```','']
    (R/('INVENTORY_TELEGRAM001_'+family.upper()+'_STATEMENTS.md')).write_text('\n'.join(lines))

counts={'files':len(files),'byte_relations':dict(collections.Counter(x['byte_relation']for x in files)),'physical_ledger_occurrences':len(occurrences),'result_delta_records':len(result_delta),'result_delta_families':dict(collections.Counter(x['family']for x in result_delta)),'result_delta_relations':dict(collections.Counter(x['identity_relation']for x in result_delta)),'current_physical_ideas':len(idea_delta),'current_idea_relations':dict(collections.Counter(x['relation']for x in idea_delta)),'incoming_unique_history_events':len(events),'already_known_history_events':sum(x['already_in_master_history']for x in events.values()),'new_history_events':sum(not x['already_in_master_history']for x in events.values()),'body_formal_statement_occurrences':len(body_occurrences),'body_formal_statement_deltas':len(body_deltas),'direct_chapter2_source_identity_changes':changed_intersection,'master_inventory_unchanged':fsha(D/'INVENTORY.tsv')==master_before,'master_inventory_sha256':master_before,'source_policy':'CP30 current source for supplied canonical paths; CP26 unchanged paths carried forward. Historical revisions/wrappers and aggregate copies do not become independent results. No current mathematical status promotion.'}
(R/'INVENTORY_TELEGRAM001_COUNTS.json').write_text(json.dumps(counts,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(counts,indent=2))
