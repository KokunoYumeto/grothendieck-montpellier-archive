"""One-time placement of the five separately reviewed known etale results."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1]; C=R/'records/C2_INTEGRATION'
P=R.parent/'records/C2/KNOWN_STACKS_ETALE'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
SOURCE_WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; known-etale packet author (identity as recorded in the frozen packet)'
D=R/'chapters/05_known_etale.tex'
assert not D.exists(), 'One-time integration already executed'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text());assert (state['printed_occurrences'],state['printed_units'])==(329,179)
sealed=json.loads((P/'BATCH_A_READ_ONLY_SEAL_V1.json').read_text())
for x in sealed['files']:
 p=P/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
specs=json.loads((P/'BATCH_A_OCCURRENCES_V1.json').read_text())['occurrences'];assert len(specs)==5
ids={x['eid'] for x in specs};assert len(ids)==5
csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
 raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==5
for x in specs:assert hashlib.sha256(raw[x['eid']]['text'].encode()).hexdigest()==x['input_text_sha256']
iv,inventory=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inventory}
assert all(x in im and not im[x]['status'] and im[x]['printed_label']=='not printed' for x in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids&{x['row_id'] for x in ad};assert not ids&{x['row_id'] for x in human}
checks={
 '03QP':'Arbitrary finite morphism, finite product of set stalks, finite direct sum for abelian coefficients and vanishing in every positive degree for all abelian sheaves. No torsion, finite-presentation or Noetherian restriction.',
 '0959':'Every base change and every set-valued etale sheaf. The natural map has the correct pullback-to-direct-image direction; the cartesian square identifies the geometric-fibre indexing sets.',
 '04FX':'Every closed immersion; outside the closed subscheme the stalk is the singleton terminal set, not the empty set. Inside, the geometric point factors uniquely and the original stalk is recovered.',
 '04CA':'Full faithfulness in both categories, terminal restriction for sets, zero restriction for abelian sheaves, and the counit isomorphism are all retained.',
 '095L':'Every abelian sheaf and every open-closed pair. The canonical short exact sequence uses extension by zero on the left and closed direct image on the right; no set-valued short-exact-sequence claim.'}
web={'03QP':('turn401233042view0','23–37'),'0959':('turn401233042view1','24–33'),'04FX':('turn401233042view2','23–40'),'04CA':('turn401233042view3','23–40'),'095L':('turn401233042view4','23–29')}
review=C/'KNOWN_ETALE_A_DISTINCT_REVIEW.md'
lines=['# Distinct source and scope review: five finite-map and closed-immersion results','', 'Author: '+WHO+'.','Actual completion/registration: '+NOW+'.','','## Verdict','','PASS for exactly five known human results under Condition 3. This is a source-aware reading and exact-scope comparison, not a statement-blind reconstruction, new result or human-expert review. The other five entries in the common ten-row source manifest are not admitted by this packet.','','I read the entire 4,433-byte proposed fragment, its complete source-aware review and all five occurrence objects. I read the complete original supplied statement-and-proof payloads for these five entries, then rechecked their exact SHA-256 against the original input index. I separately opened and read each of the five official tag pages, including every displayed mathematical statement, complete displayed proof and visible comments. Linked prerequisites and whole Stacks chapters were not recursively read. The packet author\'s source timestamps are retained as their own evidence; this record does not backdate the present reading.','','## Scope comparisons','','| Occurrence | Exact primary locator | Actual distinct read | Scope |','|---|---|---|---|']
for x in specs:
 tag=x['eid'].split('-')[-1];ref,ranges=web[tag]
 lines.append('| '+x['eid']+' | '+x['primary_url']+'; '+x['primary_locator']+' | '+ref+', mathematical lines '+ranges+' | '+checks[tag]+' |')
lines+=['','## Definitions, versions and placement','','The common geometric-point domain is explicitly an algebraically closed field. This supplies the correct lift set even over purely inseparable residue extensions. Empty finite products are terminal sets and finite abelian sums include the zero group. The current 04FX proof uses X minus Z, as does the supplied payload; the public historical comment correcting that phrase is not treated as a new discovery.','','The complete original payloads were also compared with the existing printed use of 04FX in the henselian proof and the bounded closed-immersion/counit use in the finite-cover material. Those uses do not state all five unrestricted results. This section supplies the exact general statements once, with the original proof uses retained. The fragment is placed as a mathematical section following the henselian comparison chapter. Existing bibliography key Stacks supplies all five sources. No new-result heading is changed.','','## Evidence limits','','Source credit belongs to The Stacks Project Authors. The printed prose is an authored statement and short explanation of the cited mechanism; the primary proofs remain explicitly cited. No finite computation or independent re-proof event is claimed. The earlier 329/179 PDF pair and its full visual PASS remain evidence only for their exact hashes; this integration needs a new build and all-page review. The 578 historical check events remain unchanged.','']
review.write_text('\n'.join(lines));review.chmod(0o444)
frozen=(P/'BATCH_A_FINITE_CLOSED_V1.tex').read_text()
book='\\section{Classical inputs for étale comparison}\n\\label{sec:known-etale-inputs}\n\n\\emph{Methods: geometric stalks, strict henselization and the adjunctions\nfor open and closed immersions.}\n\n'+frozen
D.write_text(book)
pattern=re.compile(r'\\begin\{(lemma|proposition)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(book)};assert set(statements)=={x['label'] for x in specs}
anchor='\\input{chapters/05_henselian.tex}\n';tome=(R/'TOME.tex').read_text();assert tome.count(anchor)==1
(R/'TOME.tex').write_text(tome.replace(anchor,anchor+'\\input{chapters/05_known_etale.tex}\n'))
(C/'KNOWN_ETALE_A_EDITORIAL_DIFF.patch').write_text(''.join(difflib.unified_diff(frozen.splitlines(True),book.splitlines(True),fromfile='frozen BATCH_A_FINITE_CLOSED_V1.tex',tofile=str(D.relative_to(R)))))
extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text());manifest=[];bindings=[]
for x in specs:
 rid=x['eid'];tag=rid.split('-')[-1];label=x['label'];cluster='C2 known etale finite and closed: '+tag
 key='C2KnownEtale'+tag;assert key not in extra['sources']
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':x['primary_locator']+'; '+x['primary_url'],'actual_reader':SOURCE_WHO+'; '+WHO,'actual_scope_read':'Each reader inspected the complete original statement and proof and the whole displayed official statement and proof. Exact proposed scope compared.','access_boundary':'No recursive prerequisite or whole-chapter reading claimed. Source packet sealed '+sealed['actual_sealed_at_utc']+'; distinct current review completed '+NOW+'.'}
 extra['sources'][key]=component
 credit='The Stacks Project Authors. Known human result; source-aware placement by '+SOURCE_WHO+' and '+WHO+'. No new-result or independent-proof claim.'
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known-and-cited','checked_scope':statements[label],'relation_to_input':checks[tag]+' Exact original payload and locator retained in KNOWN_ETALE_A_EXACT_BINDINGS.json.','proof_record':str(D.relative_to(R)),'comparison_record':str(review.relative_to(R)),'credited_to':credit,'human_source_placement':'Tier (a): exact human statement at '+component['locator'],'remaining_admission_work':'Exact known occurrence admitted; whole-volume decisions and technical PDF gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_ETALE_A:ADMISSION:'+rid,'proof_sha256':sha(D),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human result, cited and individually placed in C2.','checked_scope':statements[label],'human_source_keys':key,'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Original exact statement and current official human result compared; no exhaustive priority search claimed.','evidence':str(review.relative_to(R))+'; records/C2_INTEGRATION/KNOWN_ETALE_A_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_STACKS_ETALE/BATCH_A_SOURCE_AWARE_REVIEW_V1.md','printed_label':label})
 manifest.append([label,D.name,[cluster],[rid]])
 bindings.append({'row_id':rid,'printed_label':label,'status':'known-and-cited','tier':'a','statement':statements[label],'original_text_sha256':x['input_text_sha256'],'original_statement_at':raw[rid]['statement_at'],'primary_url':x['primary_url'],'primary_locator':x['primary_locator'],'scope_check':checks[tag]})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra)
dump(C/'UNIT_MANIFEST_KNOWN_ETALE_A.json',manifest)
links=';'.join(x['label'] for x in specs)
events=[{'statement_id':specs[0]['label'],'date':sealed['actual_sealed_at_utc'],'who':SOURCE_WHO,'type':'source and scope review','outcome':'PASS five exact known human results','scope':'Full original and official statements/proofs and proposed wording compared. Condition 3 known-result placement. This timestamp is the source-packet seal, not a fabricated first-read time.','evidence':'../records/C2/KNOWN_STACKS_ETALE/BATCH_A_SOURCE_AWARE_REVIEW_V1.md; BATCH_A_READ_ONLY_SEAL_V1.json; EXACT_INPUT_BINDINGS_R1.json','independence':'Source-aware known-result review; no independent main proof.','linked_statement_ids':links},{'statement_id':specs[0]['label'],'date':NOW,'who':WHO,'type':'distinct source and scope review','outcome':'PASS five exact known human results','scope':'Complete original payloads, five official displayed statements and proofs, full proposed fragment and exact hypotheses compared; individual full scopes in the distinct review.','evidence':str(review.relative_to(R))+'; KNOWN_ETALE_A_EXACT_BINDINGS.json','independence':'Distinct source-aware review; no statement-blind reproof or human expert certificate.','linked_statement_ids':links}]
write(C/'KNOWN_ETALE_A_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_ETALE_A_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'preintegration_census':[329,179],'expected_census':[334,184],'added_inventory_rows':0,'bindings':bindings,'chapter_sha256':sha(D),'source_seal_sha256':sha(P/'BATCH_A_READ_ONLY_SEAL_V1.json'),'distinct_review_sha256':sha(review),'prior_pdf_pair':{n:sha(R/n) for n in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']},'prior_visual_receipt':state['matching_visual_receipt'],'new_check_events':2,'old_historical_events_preserved':578,'pdf_gate':'pending new build and all-page visual inspection','whole_volume_complete':False})
dump(C/'KNOWN_ETALE_A_DISTINCT_REVIEW.receipt.json',{'at':NOW,'who':WHO,'verdict':'PASS exact five known scopes','review_sha256':sha(review),'chapter_sha256':sha(D),'source_ids':sorted(ids),'web_reads':{t:{'url':'https://stacks.math.columbia.edu/tag/'+t,'ref':x[0],'mathematical_lines':x[1]} for t,x in web.items()},'source_aware':True,'independent_reproof':False,'new_findings':False})
print(json.dumps({'at':NOW,'expected_occurrences':334,'expected_units':184,'chapter_sha256':sha(D),'review_sha256':sha(review)}))
