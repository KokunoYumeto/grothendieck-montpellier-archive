#!/usr/bin/env python3
"""Bind reviewed structural results, actual numbering, and human interfaces."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re,collections,shutil
A=Path(__file__).resolve().parents[1]
R=A/'records/C5_root/structural_integration_01'
S=A/'records/C5_workers/a_source_map/structural_review'
P=A/'records/C5_workers/a_fresh/structural/monograph_proposal'
def now():return datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(name):
    with (A/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(name,fields,rows):
    p=A/name;q=p.with_suffix('.next.tsv');assert not q.exists()
    with q.open('x',newline='') as f:
        w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
    q.replace(p)
def save(name,obj):
    with (R/name).open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
at=now();identity='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
assert not (R/'REGISTRY_BINDING.json').exists()
assert shutil.disk_usage(A).free>80*1024**2
builds={ed:json.loads((A/'records/C5_A_build'/f'{ed}_attempt8_BUILD.json').read_text()) for ed in ['TOME','TOME_WITH_HIS_TEXT']}
assert all(x['build_clean'] and x['source_unchanged_during_build'] for x in builds.values())
assert builds['TOME']['source_hashes']==builds['TOME_WITH_HIS_TEXT']['source_hashes']
for n,h in builds['TOME']['source_hashes'].items():assert sha(A/n)==h
labels={}
for ed in builds:
    text=(A/'records/C5_A_build'/f'{ed}_attempt8_support'/f'{ed}.aux').read_text()
    labels[ed]={m[1]:{'number':m[2],'page':m[3]} for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{([^{}]*)\}',text)}
primary=['prop:aq-schreier-coordinate-law','prop:aq-rho-two-parity','thm:aq-arithmetic-affine-quotient','thm:aq-marked-abelian-quotient']
assert all(labels['TOME'][k]==labels['TOME_WITH_HIS_TEXT'][k] for k in primary)
source=(A/'chapters/01b_structural_quotients.tex').read_text();blocks={}
for m in re.finditer(r'\\begin\{(proposition|theorem)\}.*?\\end\{\1\}',source,re.S):
    key=re.search(r'\\label\{([^}]+)\}',m[0])[1];blocks[key]=(m[1],m[0])
assert set(blocks)==set(primary)
names=['INVENTORY.tsv','CHECK_EVENTS.tsv','PROVENANCE.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv']
before={n:sha(A/n) for n in names}
ifields,inv=read('INVENTORY.tsv');efields,events=read('CHECK_EVENTS.tsv');pfields,prov=read('PROVENANCE.tsv');lfields,lit=read('LITERATURE.tsv');bfields,links=read('LIBRARY_LINKS.tsv')
assert efields==['statement_id','date','who','type','outcome','scope','record','check_id']
assert pfields==['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']
proposal=json.loads((S/'INVENTORY_PROPOSAL.json').read_text())
byid={r['row_id']:r for r in inv}
for r in proposal['rows']:assert byid[r['row_id']]==r['before_row_exact'],r['row_id']
save('NATIVE_ROWS_BEFORE_BINDING.json',{'at_utc':at,'inventory_sha256':before['INVENTORY.tsv'],'rows':[r['before_row_exact'] for r in proposal['rows']]})
new_events=[]
procedures=[('AUTHOR','2026-12-12T13:06:07.960075+00:00','a_fresh','independent re-proof','records/C5_workers/a_fresh/structural/STRUCTURAL_FREEZE_MANIFEST.json','One connected statement-first reconstruction C5-A-STRUCTURAL-FRESH-P1 covers S1–S4. Historical target proofs remained closed until the freeze; earlier thematic and interface exposures are preserved. Four label bindings are not four independent procedures.'),('SOURCE','2026-12-12T13:23:17.677181+00:00','a_source_map','targeted proof check','records/C5_workers/a_source_map/structural_review/NONWRITER_REVIEW.json','Complete source-aware nonauthor review of the 384-line proof, exact inherited statements and bounded human interfaces. The auxiliary parity proof is explicitly covered by the S2 review. No new reconstruction credit.'),('ROOT','2026-12-12T13:30:37.717938+00:00','root','targeted proof check','records/C5_root/structural_and_lowcentral_review_01/ROOT_REVIEW_RECEIPT.json','Complete source-aware root review of all four frozen proof bodies and code. No new independent reconstruction or full relative-factor vanishing claim.'),('EXPOSITION','2026-12-12T13:46:08.131429+00:00','root','used and rechecked in this run','records/C5_root/structural_integration_01/SOURCE_INTEGRATION.json','All 635 proposed lines, complete proof bodies, arithmetic sign comparison and source-aware additions personally read before integration. Subsequent fixed-number links and LaTeX escaping change no mathematics.'),('REPLAY','2026-12-12T13:25:30.265564+00:00','root','computation or formal certificate','records/C5_root/structural_and_lowcentral_review_01/REPLAY_RECEIPT.json','One actual structural replay: 41577 finite assertions and seven expected negative controls. Checks finite parity, Schreier-index permutations and dihedral quotient models only; no universal or arithmetic-interface proof follows from this execution.')]
for tag,date,who,typ,record,scope in procedures:
    for label in primary:
        new_events.append(dict(statement_id=label,date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / '+who,type=typ,outcome='PASS at the exact recorded scope; no human expert or proof-assistant verification',scope=scope,record=record,check_id='C5-A-STRUCTURAL-'+tag+'-'+label))
assert not ({e['check_id'] for e in events}&{e['check_id'] for e in new_events})
events+=new_events
native_map={'A-869274b4bb3245dcbc82':primary[0],'A-fa429ed694157cc7ffbf':primary[2],'A-9e89b5ee43e9afbd913f':primary[3]}
protected=['row_id','source','source_locator','source_id','id_namespace','source_statement','source_classification_as_received','inherited_check_count']
for old in proposal['rows']:
    r=byid[old['row_id']];updates=old['proposed_updates_after_actual_incorporation'];saved={k:r[k] for k in protected};priorchecks=json.loads(r['checks'])
    for k,v in updates.items():
        if k not in ['checks','printed_label','statement']:r[k]=v
    if r['row_id'] in native_map:
        key=native_map[r['row_id']];r['printed_label']=key;r['statement']=blocks[key][1];r['kind']=blocks[key][0]
        affected=[key];r['place']='Chapter 1, Section 1.2; '+r['kind'].capitalize()+' '+labels['TOME'][key]['number']+', printed p. '+labels['TOME'][key]['page']
        r['reason']='The native occurrence '+old['source_id']+' is printed once, with its complete checked proof, under '+key+'. Its original source statement and recorded checks are retained verbatim.'
    else:
        affected=primary[2:];r['printed_label']='not printed';r['statement']='\n\n'.join(blocks[k][1] for k in affected)
        r['place']='Chapter 1, Theorems '+labels['TOME'][primary[2]]['number']+' and '+labels['TOME'][primary[3]]['number']
        r['reason']='The introductory occurrence prop-aq-main-structural combines exactly the affine quotient and marked relative abelian decomposition. Both are printed in full under thm:aq-arithmetic-affine-quotient and thm:aq-marked-abelian-quotient; a second summary proposition would duplicate them. Its results-library number 101.32 is printed as a joint reference and bound to both actual theorem labels.'
    priorchecks.setdefault('this_run',[]).extend(e for e in new_events if e['statement_id'] in affected);r['checks']=json.dumps(priorchecks,ensure_ascii=False,separators=(',',':'))
    r['statement_faithfulness']='Every received clause is covered by the actual incorporated statement(s). Added explicit topology/marking and renamed symbols do not remove a clause. The introductory summary is accounted for by the two detailed statements.'
    r['publication_boundary']='Source and both attempt8 builds are present; actual visual acceptance is recorded separately. Whole chapter and tome admission remain incomplete.'
    assert all(r[k]==v for k,v in saved.items())
key=primary[1];sid='C5:TOME_III_A:'+key;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
r={k:'' for k in ifields};r.update(row_id=rid,source='paper',source_locator='chapters/01b_structural_quotients.tex',source_id=sid,id_namespace='C5 auxiliary checked statements',kind='proposition',statement=blocks[key][1],place='Chapter 1, Proposition '+labels['TOME'][key]['number']+', printed p. '+labels['TOME'][key]['page'],printed_label=key,status='proved',checks=json.dumps({'inherited_recorded_events':[],'inherited_other_check_metadata':[],'this_run':[e for e in new_events if e['statement_id']==key]},ensure_ascii=False,separators=(',',':')),credited_to='Human full-group and Schreier interfaces credited in PROVENANCE; explicit current finite calculation separately credited to GPT-6 Astra (OpenAI), ChatGPT Pro mode.',reason='An explicit parity proposition supports the native affine quotient. It is an auxiliary presentation of the checked S2 calculation, not a fourth distinct native theorem or a claim of external novelty.',origin='Tier (d): compound explicit derivation from cited human group and Schreier interfaces; no external novelty asserted.',statement_faithfulness='Exact current printed environment; full-group quantifier retained.',formal_or_ai_check='One connected fresh author procedure covering four targets; source-aware nonwriter/root reviews and bounded finite controls; no proof assistant.',human_expert_review='No human expert review recorded.',processing_state='incorporated with complete checked proof at the displayed scope',inherited_check_count='0',source_statement=blocks[key][1],source_classification_as_received='New auxiliary statement in this run; no received classification.',publication_boundary='Current partial tome; actual visual review and whole-tome gates are separately recorded.')
inv.append(r)
human_scope=' Writer actual later readings: NS author pp.6–11 plus images6,9,10; Milne CFT printed49–50 text/images; Milne FT pp.1–2,12–13,37–40,64–67,95–98. Exact limits and real dates are in monograph_proposal/HUMAN_READ_CONFIRMATION_01.json and _02.json. Root actually read NS6–11 and viewed p6; no root full-book reading claimed.'
with (S/'PROVENANCE_PROPOSED.tsv').open() as f:source_prov=list(csv.DictReader(f,delimiter='\t'))
for row in source_prov[:3]:
    native=row['statement'].split(' ')[0];key={'lem-aq-ihara-cocycle':primary[0],'prop-aq-arithmetic-affine':primary[2],'prop-aq-abelian-splitting':primary[3]}[native]
    row['statement']=blocks[key][0].capitalize()+' '+labels['TOME'][key]['number']+' ['+key+']';row['read']+=human_scope;row['checked_by']+='; root complete candidate and normalization review';row['checked_at']+='; root source integration '+at;prov.append(row)
prov.append(dict(statement='Proposition '+labels['TOME'][primary[1]]['number']+' ['+primary[1]+']',role='uses',names='Nakamura; Schneps; Ribes; Steinberg',sources='Nakamura and Schneps (2000); Ribes (2012); Ribes and Steinberg (2010)',locators='NS author version3.14 Section1 pp.1–2, relations(I)–(III); Ribes Theorem2.6.1 p.10; Ribes–Steinberg Theorems3.2.1/3.3.1 pp.57–59',new_and_whose='The exact order-32 parity calculation is the current explicit AI derivation by GPT-6 Astra (OpenAI), ChatGPT Pro mode, a_fresh; one connected structural procedure. These human texts supply the full-group and Schreier conventions; no human authorship of this exact finite calculation or external novelty is asserted.',read='Complete finite proof and exact program personally read by root and the nonwriter. Human interfaces actually read at the bounded earlier F61 scopes, not whole books.',checked_by=identity+'; a_source_map source-aware nonwriter review',checked_at=at))
prov.append(dict(statement='paper (additional structural scope)',role='rests_on',names='Ihara; Nakamura; Schneps; Kronecker; Weber; Milne',sources='Nakamura and Schneps (2000), Section2; Milne (2020), Class Field Theory',locators='NS Lemma2.3 and Proposition2.4, author pp.6–11, exact positive-root marking; Milne CFT TheoremI.4.16 and LemmaI.4.17, printed49–50',new_and_whose='The current arithmetic chapter is extended by the complete structural exposition by GPT-6 Astra (OpenAI), ChatGPT Pro mode, a_fresh, and root assembly. Earlier AI structural history is cited as C5AArithmeticQuotient2026; its older Gentle2026 splitting attribution remains in the exact source comparison and inventory history. No additional independent procedure is supplied by assembly.',read='Exact bounded source bodies and complete current exposition actually read as recorded; original Ihara/Belyi historical papers are not newly claimed read.'+human_scope,checked_by=identity+'; a_source_map nonwriter review',checked_at=at))
assert all(r['role'] in {'rests_on','question','completes','uses','idea','new'} for r in prov)
assert all(not any(s in r[k] for s in ['GPT-','ChatGPT','C5_workers','OpenAI']) for r in prov for k in ['names','sources','locators'])
patch=json.loads((S/'LITERATURE_EXISTING_SCOPE_PATCH_PROPOSED.json').read_text())
for item in patch['patches']:
    i=next(i for i,r in enumerate(lit) if r['identifier']==item['identifier']);assert lit[i]==item['before_row_exact'];lit[i]=item['after_row_proposed'];lit[i]['verification']+=human_scope
    if item['identifier']=='NS2000':lit[i]['how_used']+=' Additional structural use: exact tangential positive-root comparison and sign, not an unrestricted import of its Section5 extension.'
    else:lit[i]['how_used']+=' Additional structural use: the marked global Kronecker–Weber theorem.'
with (S/'LITERATURE_NEW_ROWS_PROPOSED.tsv').open() as f:newlit=list(csv.DictReader(f,delimiter='\t'))
assert not ({r['identifier'] for r in lit}&{r['identifier'] for r in newlit})
for r in newlit:
    if r['identifier']=='C5AMilneFT2022':r['verification']+=human_scope;r['locator']+='; cyclotomic Proposition5.8, Lemma5.9, Theorem5.10 pp.64–66, actually read by the writer.'
lit+=newlit
mapping=json.loads((R/'RESULTS_LIBRARY_EXACT_MAPPING.json').read_text())['exact_rows']
for old,key in [('lem-aq-ihara-cocycle',primary[0]),('prop-aq-arithmetic-affine',primary[2]),('prop-aq-abelian-splitting',primary[3]),('prop-aq-main-structural',primary[2]),('prop-aq-main-structural',primary[3])]:
    row=mapping[old];links.append(dict(eid=row['eid'],library_number=row['library_number'],tome='TOME_III_A',label=key,theorem_number=labels['TOME'][key]['number'],page=labels['TOME'][key]['page']))
assert len({r['row_id'] for r in inv})==len(inv)
assert len({r['check_id'] for r in events})==len(events)
write('INVENTORY.tsv',ifields,inv);write('CHECK_EVENTS.tsv',efields,events);write('PROVENANCE.tsv',pfields,prov);write('LITERATURE.tsv',lfields,lit);write('LIBRARY_LINKS.tsv',bfields,links)
record={'at_utc':at,'identity':identity,'native_occurrences_bound':4,'distinct_detailed_native_results':3,'introductory_summary_occurrences':1,'new_auxiliary_parity_rows':1,'auxiliary_row_id':rid,'new_printed_results':4,'total_printed_numbered_results':9,'source_author_connected_procedures':1,'new_events':len(new_events),'events_total':len(events),'inventory_rows':len(inv),'status_counts':dict(collections.Counter(r['status'] for r in inv)),'unassessed_rows':sum(not r['status'] for r in inv),'provenance_rows':len(prov),'literature_rows':len(lit),'library_links_rows':len(links),'before_hashes':before,'after_hashes':{n:sha(A/n) for n in names},'actual_numbering':{k:labels['TOME'][k] for k in primary},'protected_received_fields_preserved':True,'writer_invalid_provenance_proposal_preserved_not_merged':True,'all_printed_statement_tiers':'Nine tier-(d) compound/explicit results. No tier-(c) assignment, no novelty inference from an unsuccessful search. The source census outside the processed scope remains unassessed.','human_expert_review':False,'whole_chapter_admission':False,'whole_tome_admission':False,'full_B_zero_claim':False,'visual_acceptance':'Not implied by this binding; handled in separate actual-view receipts.'}
save('REGISTRY_BINDING.json',record)
with (A/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## '+at+': structural source and registry integration\n\nFour printed structural results, three distinct detailed native results and their overlapping introductory occurrence are bound to complete checked proofs. One auxiliary parity row is added. The four native occurrences retain their source statements, classifications, identities and earlier checks. Twenty actual per-label events are bound to one connected author reconstruction, source-aware reviews and the actual finite replay; they are not twenty independent proofs. The inventory now has '+str(len(inv))+' rows, of which '+str(record['status_counts'].get('proved',0))+' are proved and '+str(record['unassessed_rows'])+' remain unassessed. Whole-chapter admission and the full relative vanishing question remain open. Both source-frozen editions compiled; actual page views are recorded separately. This is actual section integration and native occurrence processing, not a periodic progress review.\n')
print(json.dumps(record,indent=2))
