"""One-time reviewed placement: twelve regular/graded and five etale scopes."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION';P=R.parent/'records/C2'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
ROOT_WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root'
ET_WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; known-etale packet author'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  d=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');d.writeheader();d.writerows(rows)
regp=P/'KNOWN_STACKS_REGULAR';etp=P/'KNOWN_STACKS_ETALE'
dest=R/'chapters/07_known_regular.tex';assert not dest.exists()
state=json.loads((C/'CURRENT_STATE.json').read_text());assert (state['printed_occurrences'],state['printed_units'])==(334,184)
for folder,name in [(regp,'ROOT_PACKET_01.seal.json'),(etp,'FULL_AUTHOR_PACKET_SEAL_V1.json')]:
 for x in json.loads((folder/name).read_text())['files']:
  f=folder/x.get('file',x.get('path'));assert f.stat().st_size==x['bytes'] and sha(f)==x['sha256']
reg=json.loads((regp/'ROOT_ADMISSION_PROPOSAL_01.json').read_text())['rows'];assert len(reg)==12
et=sum([json.loads((etp/f'BATCH_{b}_OCCURRENCES_V1.json').read_text())['occurrences'] for b in ['B','C']],[]);assert len(et)==5
regsources={x['tag']:x for x in json.loads((regp/'SOURCE_READ_MANIFEST_01.json').read_text())['items']}
specs=[]
for x in reg:
 specs.append({'id':x['row_id'],'tag':x['tag'],'label':x['proposed_label'],'hash':x['source_text_sha256'],'locator':regsources[x['tag']]['locator'],'url':x['url'],'check':x['root_comparison'],'family':'REGULAR'})
etchecks={
 '03SA':'All three qcqs assertions are retained: arbitrary set sheaves, torsion abelian sheaves, and modules over a Noetherian coefficient ring. Filtered colimit does not mean a union or require monomorphic transitions.',
 '09Z7':'All three coefficient categories, finitely many factors, finite and finitely presented maps, and finite versus finite-type constants are retained. The maps need not be etale. SGA IX 2.14 is attributed through Stacks, not newly claimed directly read.',
 '09ZH':'Exact affine specialization Y=Spec(A) of proposition-proper-henselian-comparison, using the printed H0 definition for every sheaf of sets on the small etale site. No Noetherian assumption. This binding does not assert that 09ZH alone proves the broader proper/cohomological clauses.',
 '0A0B':'Every sheaf of sets on the underlying Zariski topological space of an arbitrary proper scheme over a henselian pair; no Noetherian assumption or silent change to the etale site.',
 '0AY8':'Proper map to a normal integral base, reduced source, every component dominant, and canonical equality of generic global functions. Both direct-image structure-sheaf equality and all geometrically connected fibres retained.'}
for x in et:
 tag=x['eid'].split('-')[-1];specs.append({'id':x['eid'],'tag':tag,'label':x['label'],'hash':x['input_text_sha256'],'locator':x['primary_locator'],'url':x['primary_url'],'check':etchecks[tag],'family':'ETALE_BC'})
ids={x['id'] for x in specs};assert len(ids)==17
csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
 raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==17
for x in specs:assert hashlib.sha256(raw[x['id']]['text'].encode()).hexdigest()==x['hash']
iv,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv};assert all(not im[x]['status'] and im[x]['printed_label']=='not printed' for x in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids&{x['row_id'] for x in ad};assert not ids&{x['row_id'] for x in human}
web={
 '00LG':('turn531928917view0','22'),'00LH':('turn531928917view1','22'),'00LJ':('turn531928917view2','23–30'),'09CC':('turn531928917view3','23–34'),
 '07DV':('turn310474299view0','23–31'),'062H':('turn310474299view1','23–28'),'0663':('turn310474299view2','23–25'),'066A':('turn310474299view3','23–33'),
 '068N':('turn378546632view0','23–31'),'0BBZ':('turn378546632view1','23–28'),'0EKB':('turn378546632view2','23–32'),'07Z4':('turn378546632view3','22–24'),
 '03SA':('turn416346690view0','23–39'),'09Z7':('turn416346690view1','24–46'),'09ZH':('turn416346690view2','23–25'),'0A0B':('turn416346690view3','22–25'),'0AY8':('turn416346690view4','24–39')}
reviews={}
for family in ['REGULAR','ETALE_BC']:
 selected=[x for x in specs if x['family']==family]
 lines=['# Distinct source and scope review: '+family,'','Author: '+WHO+'.','Actual completion/registration: '+NOW+'.','','## Verdict and actual reading','','PASS for exactly '+str(len(selected))+' individually listed known human results under Condition 3. This is a distinct source-aware comparison, not a statement-blind reconstruction, new result, human review or formal certificate. No item belongs in NewFindings.','']
 if family=='REGULAR':
  lines+=['The entire 6,536-byte proposed section and root scope review were read. Each of the twelve complete supplied statement blocks was separately displayed, read and compared. Every original full payload hash was checked against the proposal and source manifest; this does not claim re-reading every embedded original proof. All twelve official pages were separately opened, and their complete displayed statements and all displayed proofs/comments read. The two example pages have no displayed proof; no nonexistent proof reading is claimed. Linked prerequisites and omitted details were not recursively expanded.','', 'The section explicitly fixes the nonzero final quotient in ordinary regularity, all four module regularity conventions, and local generation in the ideal convention. In particular module quasi-regularity does not require M/JM to be free. The 062I auxiliary page was also separately opened and its full displayed proof and comments read (turn888326602view0, mathematical lines24–52). The root wording check is confirmed: with R=k[s,t], M=R/(s), J=(t), multiplication by t on M is injective, but JM/J²M is k as a k[s]-module, nonzero and killed by s, hence not free. The displayed degree-one identification is valid; its freeness phrase is not needed for the coefficient argument. The last m_I in J is module-valued m_I in JM. This is a bounded source-version wording check, not a counterexample to the theorem, priority claim, new inventory entry or new proof event.','']
 else:
  lines+=['Both complete proposed fragments (2,811 and 1,818 bytes), both source-aware reviews, and all five occurrence objects were read. The five complete original statement-and-proof payloads were displayed and read, then their bytes rechecked against the original index. The five official tag pages were separately opened and all mathematical statements, complete displayed proofs and visible comments read. Definition59.71.1 was separately read in full at 03RW (turn888326602view1, mathematical lines23–26, including its visible coefficient-category comment). Linked prerequisites, the whole constructibility section and the original SGA IX passage were not newly read in this review.','', 'The supplied packet preserves distinct finite-set, finite-abelian-group and finite-type module notions of constructibility. Its filtered presentations need not be unions. The existing H0 definition at 05_henselian.tex36–45 and the full proper-henselian proposition124–130 were read. Its adjacent paragraph108–123 already cites 09ZH. Taking Y=Spec(A), proper over itself, gives exactly the indexed affine sections theorem. That occurrence joins the existing printed unit; no duplicate theorem or extra unit is counted. This does not use the human affine tag as evidence for every broader clause of the existing proposition.','']
 lines+=['## Exact comparisons','','| Occurrence | Primary locator | Actual separate read | Scope |','|---|---|---|---|']
 for x in selected:
  ref,ranges=web[x['tag']];lines.append('| '+x['id']+' | '+x['locator']+'; '+x['url']+' | '+ref+', mathematical lines '+ranges+' | '+x['check']+' |')
 lines+=['','## Preservation and limits','','All scientific credit is to the cited human sources. The original sealed source packets, exact historical readers and timestamps remain unchanged. Root cache hashes concern serialized web responses where so labelled, while the etale manifest separately identifies publisher HTML cache hashes. Source bodies stay outside the authored project. The printed fragments give full statements and exact citations with brief mechanisms; no long proof of a known result is substituted or falsely credited as independent.','', 'The prior 329/179 exact PDF pair has its own frozen visual receipt. The source census after these placements is351/200 and needs fresh compilation and complete visual/geometry checks. No previous PDF pass is inherited by a new pair, and whole-volume completeness is not asserted.','']
 review=C/f'KNOWN_{family}_DISTINCT_REVIEW.md';review.write_text('\n'.join(lines));review.chmod(0o444);reviews[family]=review
 dump(review.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'status':'PASS exact known scopes','sha256':sha(review),'ids':[x['id'] for x in selected],'web_reads':{x['tag']:web[x['tag']] for x in selected},'source_aware':True,'independent_reproof':False,'new_findings':False})
reg_frozen=(regp/'KNOWN_REGULAR.tex').read_text();reg_book=reg_frozen.replace('\\label{sec:known-regular-sequences}\n\n','\\label{sec:known-regular-sequences}\n\n\\emph{Methods: Koszul homotopies, local finite-module criteria, faithfully\nflat descent and induction on graded degree.}\n\n')
dest.write_text(reg_book)
etdest=R/'chapters/05_known_etale.tex';etold=etdest.read_text();etbook=etold+'\n'+(etp/'BATCH_B_CONSTRUCTIBLE_V1.tex').read_text()+'\n'+(etp/'BATCH_C_HENSELIAN_CONNECTED_V1.tex').read_text();etdest.write_text(etbook)
tome=(R/'TOME.tex').read_text();anchor='\\input{chapters/07_known_local_algebra.tex}\n';assert tome.count(anchor)==1
(R/'TOME.tex').write_text(tome.replace(anchor,anchor+'\\input{chapters/07_known_regular.tex}\n'))
(C/'KNOWN_REGULAR_EDITORIAL_DIFF.patch').write_text(''.join(difflib.unified_diff(reg_frozen.splitlines(True),reg_book.splitlines(True),fromfile='frozen KNOWN_REGULAR.tex',tofile='chapters/07_known_regular.tex')))
(C/'KNOWN_ETALE_BC_ADDITION_DIFF.patch').write_text(''.join(difflib.unified_diff(etold.splitlines(True),etbook.splitlines(True),fromfile='chapters/05_known_etale.tex before BC',tofile='chapters/05_known_etale.tex after BC')))
pattern=re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|example)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
text_by_file={str(p.relative_to(R)):p.read_text() for p in [dest,etdest,R/'chapters/05_henselian.tex']}
statements={m[1]:(m[2].strip(),f) for f,t in text_by_file.items() for m in pattern.findall(t)}
for x in reg:assert statements[x['proposed_label']][0]==x['statement']
extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text());newmanifest=[];bindings=[]
hens_manifest=C/'UNIT_MANIFEST_HENSELIAN.json';hens_old=hens_manifest.read_text();hens=json.loads(hens_old)
for x in specs:
 rid=x['id'];tag=x['tag'];label=x['label'];family=x['family'];cluster='C2 known '+family+': '+tag;statement,file=statements[label]
 key='C2KnownRegular'+tag if family=='REGULAR' else 'C2KnownEtale'+tag;assert key not in extra['sources']
 source_who=ROOT_WHO if family=='REGULAR' else ET_WHO
 sealdate='2026-12-11T09:45:01.790087+00:00' if family=='REGULAR' else '2026-12-11T09:44:59.759037+00:00'
 boundary=('Two examples have no source proof. Complete original statements and all official displayed proofs read; embedded original proofs not all reread.' if family=='REGULAR' else 'Complete original payloads and official displayed proofs read; SGA credit through Stacks only.')+' No recursive source-reading claim. Packet seal '+sealdate+'; distinct completion '+NOW+'.'
 if tag=='09ZH':boundary+=' Printed unit is broader; this source placement covers only its exact affine H0 specialization.'
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':x['locator']+'; '+x['url'],'actual_reader':source_who+'; '+WHO,'actual_scope_read':x['check'],'access_boundary':boundary};extra['sources'][key]=component
 credit='The Stacks Project Authors. Known human result; source-aware placement by '+source_who+' and '+WHO+'. No new theorem or independent-proof claim.'
 review=reviews[family]
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known-and-cited','checked_scope':statement,'relation_to_input':x['check']+' Original source hash and exact relation retained in KNOWN_REGULAR_ETALE_BC_EXACT_BINDINGS.json.','proof_record':file,'comparison_record':str(review.relative_to(R)),'credited_to':credit,'human_source_placement':'Tier (a): '+x['locator']+'; '+x['url'],'remaining_admission_work':'This exact occurrence admitted; whole-volume and new PDF gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_REG_ETALE_BC:ADMISSION:'+rid,'proof_sha256':sha(R/file),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human result, cited and individually placed.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact original and official scope compared; no exhaustive priority claim.','evidence':str(review.relative_to(R))+'; records/C2_INTEGRATION/KNOWN_REGULAR_ETALE_BC_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_STACKS_REGULAR/ROOT_SCOPE_REVIEW.md' if family=='REGULAR' else '../records/C2/KNOWN_STACKS_ETALE/BATCH_C_SOURCE_AWARE_REVIEW_V1.md','printed_label':label})
 if tag=='09ZH':
  found=[u for u in hens if u[0]==label];assert len(found)==1 and len(found[0])==3;found[0][2].append(cluster)
 else:newmanifest.append([label,Path(file).name,[cluster],[rid]])
 bindings.append({'row_id':rid,'label':label,'printed_statement':statement,'original_text_sha256':x['hash'],'original_statement_at':raw[rid]['statement_at'],'primary_locator':component['locator'],'scope_relation':x['check'],'new_unit':tag!='09ZH'})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra);dump(hens_manifest,hens)
(C/'KNOWN_09ZH_EXISTING_UNIT_MANIFEST_DIFF.patch').write_text(''.join(difflib.unified_diff(hens_old.splitlines(True),hens_manifest.read_text().splitlines(True),fromfile='prior UNIT_MANIFEST_HENSELIAN.json',tofile='current UNIT_MANIFEST_HENSELIAN.json')))
dump(C/'UNIT_MANIFEST_KNOWN_REGULAR_ETALE_BC.json',newmanifest)
for family in ['REGULAR','ETALE_BC']:
 sel=[x for x in specs if x['family']==family];links=';'.join(x['label'] for x in sel);srcdate='2026-12-11T09:45:01.790087+00:00' if family=='REGULAR' else '2026-12-11T09:44:59.759037+00:00';srcwho=ROOT_WHO if family=='REGULAR' else ET_WHO
 srcpath='../records/C2/KNOWN_STACKS_REGULAR/ROOT_SCOPE_REVIEW.md' if family=='REGULAR' else '../records/C2/KNOWN_STACKS_ETALE/BATCH_B_SOURCE_AWARE_REVIEW_V1.md; BATCH_C_SOURCE_AWARE_REVIEW_V1.md'
 events=[{'statement_id':sel[0]['label'],'date':srcdate,'who':srcwho,'type':'source and scope review','outcome':'PASS exact known human scopes','scope':'Source-aware packet completed/sealed at the stated time. Exact statements and official proofs compared, with individual read limits. No first-exposure timestamp or independent proof invented.','evidence':srcpath,'independence':'Known human result, source-aware only.','linked_statement_ids':links},{'statement_id':sel[0]['label'],'date':NOW,'who':WHO,'type':'distinct source and scope review','outcome':'PASS exact known human scopes','scope':'Full proposed section, exact original statements and complete official displayed proofs compared. Individual coefficient/locality and existing-label specialization limits in distinct review.','evidence':str(reviews[family].relative_to(R))+'; KNOWN_REGULAR_ETALE_BC_EXACT_BINDINGS.json','independence':'Distinct source-aware review; no independent main proof or novelty claimed.','linked_statement_ids':links}]
 write(C/f'KNOWN_{family}_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_REGULAR_ETALE_BC_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[334,184],'after':[351,200],'added_inventory_rows':0,'bindings':bindings,'all_hashes_checked_against_exact_original_index':True,'new_events':4,'new_units':16,'new_occurrences':17,'source_seal_hashes':{'regular':sha(regp/'ROOT_PACKET_01.seal.json'),'etale':sha(etp/'FULL_AUTHOR_PACKET_SEAL_V1.json')},'chapter_hashes':{f:sha(R/f) for f in text_by_file},'pdf_gate':'pending new exact pair','whole_volume_complete':False})
print(json.dumps({'at':NOW,'expected_occurrences':351,'expected_units':200,'new_events':4,'reviews':{f:sha(p) for f,p in reviews.items()}}))
