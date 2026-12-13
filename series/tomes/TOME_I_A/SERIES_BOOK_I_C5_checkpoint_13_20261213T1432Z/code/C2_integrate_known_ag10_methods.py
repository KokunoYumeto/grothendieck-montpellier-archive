"""Authorized BASIC10 integration and current method/locator derivatives."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re, subprocess
R=Path(__file__).resolve().parents[1]; C=R/'records/C2_INTEGRATION'
Q=R.parent/'records/C2/KNOWN_AG_BASIC_10'; A=Q/'AUTHOR_FINAL'
D=C/'KNOWN_AG10_A_DISTINCT'; P=Path('/tmp/series_book_i_c2/message_011_012_audit')
SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode'; WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat(); csv.field_size_limit(10000000)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p): return json.loads(p.read_text())
def dump(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def diff(a,b,old,new): return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=old,tofile=new))
assert (j(C/'CURRENT_STATE.json')['printed_occurrences'],j(C/'CURRENT_STATE.json')['printed_units'])==(481,320)
assert not (C/'UNIT_MANIFEST_KNOWN_AG10.json').exists()
assert sha(A/'AUTHOR_PACKET_SEAL.json')=='eec6db770e4a902ae36721d86b545c6d61d2691e79e4c1705fb9f06f7cfdb789'
assert sha(Q/'ROOT_ADMISSION_APPROVAL.json')=='75fcd43f315e4516b1365de2db9d47af8941b1c3b4d532472432bc82ee0bf0ee'
assert sha(D/'DISTINCT_REVIEW_R2.md')=='d7a5f6315815fc11377c02e59b563b8f9b4ffd775903a64ef01ee55189f8b1cb'
for x in j(A/'AUTHOR_PACKET_SEAL.json')['files']:
 p=A/x['path']; assert sha(p)==x['sha256'] and p.stat().st_size==x['bytes']
rows=j(A/'ADMISSION_PROPOSAL.json')['rows']; ids={x['row_id'] for x in rows}; assert len(ids)==8
_,inv=read(R/'INVENTORY.tsv'); im={x['row_id']:x for x in inv}
assert all(not im[x]['status'] and im[x]['printed_label']=='not printed' for x in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids & {x['row_id'] for x in ad}
B=C/'KNOWN_AG10_METHODS_BEFORE';assert not B.exists();B.mkdir()
targets=['chapters/03_known_analytic_geometry.tex','chapters/03_coherent_quotients.tex','PROVENANCE.tsv','LITERATURE.tsv','TOME_references.bib','TOME_BIBLIOGRAPHY.tex','records/C2_INTEGRATION/C2_EXTRA_HUMAN_SOURCE_KEYS.json','records/C2_INTEGRATION/C2_ADJUDICATIONS.tsv','records/C2_INTEGRATION/C2_HUMAN_ENTRY_CENSUS.tsv','code/C2_refresh_metadata.py']
before={x:(R/x).read_text() for x in targets}
for x,s in before.items(): (B/x.replace('/','__')).write_text(s)
dump(B/'AFFECTED_INVENTORY_ROWS.json',{x:im[x] for x in sorted(ids)})

# Apply the authorized exact proposal before any current tables are regenerated.
for x in j(P/'HARRIS_CURRENT_LOCATORS_PRECONDITIONS_V1.json')['actions']:
 assert sha(Path(x['path']))==x['sha256_before']
assert sha(R/'chapters/03_coherent_quotients.tex')==j(P/'COHERENT_DIFF_PRECONDITIONS.json')['target_sha256']
patch=P/'METHOD_PROVENANCE_COMBINED_PROPOSED_V1.diff'
subprocess.run(['patch','--dry-run','--batch','-p0','-i',str(patch)],cwd=R.parent,check=True,capture_output=True)
subprocess.run(['patch','--batch','-p0','-i',str(patch)],cwd=R.parent,check=True,capture_output=True)
assert sha(R/'chapters/03_coherent_quotients.tex')==j(P/'COHERENT_DIFF_PRECONDITIONS.json')['proposed_sha256']
for x in j(P/'HARRIS_CURRENT_LOCATORS_PRECONDITIONS_V1.json')['actions']:
 assert sha(Path(x['path']))==x['sha256_proposed']

sealed=(A/'PRINTABLE_FRAGMENT.tex').read_text()
fragment='\n'.join(x for x in sealed.splitlines() if not x.lstrip().startswith('%'))+'\n'
for old,new in [('c2agbasic10:GAGA','C2AGBasic02GAGA'),('c2agbasic10:SGA1','C2AGBasic02SGA1XII'),('c2agbasic10:Stacks','Stacks')]:fragment=fragment.replace(old,new)
fragment=fragment.replace('closed-ideal proposition.','closed-ideal Proposition~\\ref{c2agbasic07:closed-ideal}.')
credits=[
('Assembly for faithfulness and reflection of exactness',r'The argument combines Serre\'s stalkwise injection with the Jacobson closed-point detection criterion. \cite[\S3, no.~9, Proposition~10(b), p.~17]{C2AGBasic02GAGA} \cite[Tag 0478]{Stacks}'),
('Assembly and identification of the constructions',r'The method combines the derived-adjunction and injective-resolution constructions with Serre\'s covering construction and the \v{C}ech double-complex comparison. \cite[Tags 079W, 02N5, 02N6; Lemma~20.11.2 in Tag 01EO]{Stacks} \cite[\S3, no.~11, pp.~18--19]{C2AGBasic02GAGA}'),
('Assembly for arbitrary modules',r'This uses the derived-adjunction and resolution method for compatibility with connecting morphisms. \cite[Tags 079W, 01F7 and 02N6]{Stacks}')]
for title,credit in credits:
 needle='\\begin{proof}['+title+']';assert fragment.count(needle)==1
 fragment=fragment.replace(needle,credit.replace("\\'s","'s")+'\n'+needle)
fragment=fragment.replace('Č',r'\v{C}')
pattern=re.compile(r'\\begin\{(lemma|proposition|theorem)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
blocks={m[2]:m[3].strip() for m in pattern.finditer(fragment)}
assert set(blocks)=={x['fragment_label'] for x in rows}
assert fragment.count('\\begin{proof}')==3 and fragment.count('\\end{proof}')==3
chapter='chapters/03_known_analytic_geometry.tex'
old=(R/chapter).read_text(); (R/chapter).write_text(old+'\n\\subsection{Exactness and projective comparison}\n\n'+fragment)
(C/'KNOWN_AG10_PRINTABLE_DERIVATIVE.tex').write_text(fragment)
(C/'KNOWN_AG10_PRINTABLE_DERIVATIVE.diff').write_text(diff(sealed,fragment,'sealed/PRINTABLE_FRAGMENT.tex','printed/KNOWN_AG10_PRINTABLE_DERIVATIVE.tex'))

# Current bibliography overrides preserve old sealed bibliographic receipts.
bib=(R/'TOME_BIBLIOGRAPHY.tex').read_text()
bib=bib.replace(r'\S2, nos.~5--8, pp.~7--15;',r'\S2, nos.~5--8, pp.~7--15; \S3, nos.~9--14, pp.~16--23;')
bib=bib.replace(r'pp.~317--318; 3.1--3.2, pp.~320--325 of the original pagination.',r'pp.~317--318; 3.1--3.2, pp.~320--325; 4.1--4.4, pp.~326--330 of the original pagination.')
(R/'TOME_BIBLIOGRAPHY.tex').write_text(bib)
bp=re.compile(r'(\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}[\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})')
bb={m[2]:m[1].strip() for m in bp.finditer(bib)}
over=j(C/'C2_BIBITEM_OVERRIDES.json') if (C/'C2_BIBITEM_OVERRIDES.json').exists() else {}
for key in ['c2agCoherentHarris1967','C2AGBasic02GAGA','C2AGBasic02SGA1XII']:over[key]=bb[key]
dump(C/'C2_BIBITEM_OVERRIDES.json',over)
code=(R/'code/C2_refresh_metadata.py').read_text()
needle='items=[];literature=[]'
assert code.count(needle)==1
code=code.replace(needle,"# Current dated derivatives override immutable historical bibliography records.\n_override_path=REC/'C2_BIBITEM_OVERRIDES.json'\nif _override_path.exists():bib.update(json.loads(_override_path.read_text()))\n"+needle)
(R/'code/C2_refresh_metadata.py').write_text(code)

extra=j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json');manifest=[];maps=[]
_,clauses=read(A/'CLAUSE_MATRIX.tsv');assert len(clauses)==51
meta={x['row_id']:x for x in j(A/'ORIGINAL_METADATA.json')['rows']}
evidence='../records/C2/KNOWN_AG_BASIC_10/AUTHOR_FINAL/INDIVIDUAL_SCOPE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_10/ROOT_MATHEMATICAL_REVIEW.md; records/C2_INTEGRATION/KNOWN_AG10_A_DISTINCT/DISTINCT_REVIEW_R2.md'
for x in rows:
 rid,label,tier=x['row_id'],x['fragment_label'],x['whole_formulation_access_tier']
 loc='; '.join(z['human_source']+': '+z['exact_locator'] for z in x['sources'])
 names='; '.join(dict.fromkeys(z['author']+', '+z['human_source'] for z in x['sources']))
 key='C2KnownAG10_'+rid.split(':',1)[1].replace('-','_'); assert key not in extra['sources']
 component={'tier':'a','full_source':names,'locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root/fresh_substack_04tu, /root, /root/integrate_tome_a','actual_scope_read':'The complete exact formulation and all linked clauses in BASIC10; bounded original primary readings, no historical proof/check reading.','access_boundary':'Five direct formulations tier(a), three full assemblies tier(d). Source-aware Condition3, no independent re-proof or novelty claim.'}
 extra['sources'][key]=component;cluster='C2 known AG10:'+rid;statement=blocks[label]
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':x['tier_reason'],'proof_record':chapter,'comparison_record':evidence,'credited_to':names+'. Known human results and cited full assemblies; method credits are printed at the three assemblies. No novelty claim.','human_source_placement':'Tier('+tier+') whole; ingredients(a): '+loc,'remaining_admission_work':'Exact formulation admitted; current build and visual gates pending.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_AG10:'+rid,'proof_sha256':sha(R/chapter),'comparison_sha256':sha(D/'DISTINCT_REVIEW_R2.md')})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':tier,'placement_status':'Complete known formulation, author and two distinct reviews PASS.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':x['tier_reason'],'evidence':evidence,'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_AG_BASIC_10/ROOT_ADMISSION_APPROVAL.json','printed_label':label})
 manifest.append([label,Path(chapter).name,[cluster],[rid]])
 maps.append({'row_id':rid,'printed_label':label,'tier':tier,'original_binding':meta[rid],'printed_statement_sha256':hashlib.sha256(statement.encode()).hexdigest()})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra);dump(C/'UNIT_MANIFEST_KNOWN_AG10.json',manifest)
labels=[x['fragment_label'] for x in rows]
events=[]
for actor,date,ev in [('/root/fresh_substack_04tu',j(A/'AUTHOR_PACKET_SEAL.json')['sealed_at_utc'],'../records/C2/KNOWN_AG_BASIC_10/AUTHOR_FINAL/INDIVIDUAL_SCOPE_REVIEW.md'),('/root',j(Q/'ROOT_ADMISSION_APPROVAL.json')['actual_finalized_at_utc'],'../records/C2/KNOWN_AG_BASIC_10/ROOT_MATHEMATICAL_REVIEW.md'),('/root/integrate_tome_a',j(D/'REVIEW_RECEIPT_R2.json')['actual_finalized_at_utc'],'records/C2_INTEGRATION/KNOWN_AG10_A_DISTINCT/DISTINCT_REVIEW_R2.md')]:
 events.append({'statement_id':labels[0],'date':date,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS eight complete known scopes; five tiers(a), three(d); all51clauses and three assemblies retained','scope':'One actual batch source-aware review with eight linked scopes; all-module Cech-derived comparison remains qualified.','evidence':ev,'independence':'No independent re-proof or novelty claim.','linked_statement_ids':';'.join(labels)})
write(C/'KNOWN_AG10_CHECK_EVENTS.tsv',list(events[0]),events)
methodrows=[{'method_id':'C2METHOD:coherent:relations','printed_anchor':'known-ag-fac-coherent-quotient / Kernel method','chapter':'chapters/03_coherent_quotients.tex','credit':'Harris, Lemma1 proof, pp123–124','relationship':'Ring precedent; current sheafwise adaptation remains separately authored.'},{'method_id':'C2METHOD:coherent:presentation','printed_anchor':'known-ag-fac-coherent-quotient / Coherent-presentation method','chapter':'chapters/03_coherent_quotients.tex','credit':'Serre FAC I§2 no16 Theorem3 proof p211','relationship':'Commutative sheaf precedent; associative local closure arguments retained.'}]
for title,credit in credits:methodrows.append({'method_id':'C2METHOD:AG10:'+title,'printed_anchor':title,'chapter':chapter,'credit':credit.replace("\\'s","'s"),'relationship':'Exact methods explicitly used in the full current assembly; no historical derivation of earlier independent work asserted.'})
write(C/'METHOD_CREDITS_CURRENT.tsv',list(methodrows[0]),methodrows)
dump(C/'METHOD_CREDIT_CENSUS_CURRENT.json',{'at_utc':NOW,'verified_printed_method_credit_families':len(methodrows),'whole_book_audit_complete':False,'scope':'Two coherent-quotient methods and three BASIC10 assemblies only; other printed chapters remain under separate method audit.','no_mathematical_movement_from_credit_repair':True})
outcome='PASS: full two-method proof reread, both source precedents match only their stated ring/commutative scopes, associative local lifting and opposite-side deductions remain justified; five current Harris locators repaired to Lemma1, not Theorem1. NEW_FINDINGS explicitly disclaims priority, so no artificial removal.'
write(C/'METHOD_PROVENANCE_REPAIR_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence'],[{'statement_id':'known-ag-fac-coherent-quotient','date':NOW,'who':WHO,'type':'targeted proof check','outcome':outcome,'scope':'Actual rereading of the complete printed two-method proof and its dependent coherence/quotient/side conclusions; source precedents previously read in distinct coherent review and independently reread by audit/root. No new original admitted.','evidence':'records/C2_INTEGRATION/METHOD_PROVENANCE_REPAIR_RECEIPT.json; ../records/C2/MESSAGE_011_012_METHOD_REPAIRS/ROOT_APPROVAL.json','independence':'Source-aware reexamination, not independent re-proof.'}])
dump(C/'METHOD_PROVENANCE_REPAIR_RECEIPT.json',{'at_utc':NOW,'who':WHO,'authorization':'Parent explicit message plus ../records/C2/MESSAGE_011_012_METHOD_REPAIRS/ROOT_APPROVAL.json','exact_proposal_sha256':sha(patch),'current_proof_read_in_full':True,'result':outcome,'proof_mathematics_unchanged':True,'new_original_or_unit_count':0,'method_credit_count':5,'census_scope':'Two coherent methods plus three new BASIC10 assemblies, not whole tome.','sealed_historical_bibitems_unchanged':True,'persistent_bibliography_override':'C2_BIBITEM_OVERRIDES.json','NEW_FINDINGS_header_read':'Inclusion is not a claim of priority; tier(d) expressly not novelty. No removal warranted.'})
for rel,old in before.items():
 new=(R/rel).read_text()
 if old!=new:(C/('KNOWN_AG10_METHODS_'+rel.replace('/','__')+'.diff')).write_text(diff(old,new,rel+' before',rel+' after'))
dump(C/'KNOWN_AG10_INTEGRATION_RECEIPT.json',{'at_utc':NOW,'who':WHO,'before':[481,320],'expected_after':[489,328],'new_printed_occurrences':8,'new_units':8,'new_inventory_rows':0,'clauses':51,'tiers':{'a':5,'d':3},'complete_short_assemblies':3,'actual_batch_review_events':3,'bindings':maps,'author_seal_preserved':True,'local_filtered_admitted':False,'current_visual_gate':'Pending exact new source-matched pair; old481PASS stays with its hashes.'})
print(json.dumps({'at_utc':NOW,'expected_after':[489,328],'methods_bounded_census':5,'build':'pending'}))
