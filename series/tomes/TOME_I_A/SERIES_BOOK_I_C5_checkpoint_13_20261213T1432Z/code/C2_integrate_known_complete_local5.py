"""Place five individually reviewed complete-local known statements."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION'
P=R.parent/'records/C2/KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch03'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
AUTHOR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/fresh_full_boundary'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  d=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');d.writeheader();d.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text());assert(state['printed_occurrences'],state['printed_units'])==(386,234)
assert not (C/'UNIT_MANIFEST_KNOWN_COMPLETE_LOCAL5.json').exists()
sealpath=P/'BATCH_03_READ_ONLY_SEAL_V1.json';seal=json.loads(sealpath.read_text())
for x in seal['files']:
 p=P/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'];assert not p.stat().st_mode&0o222
specs=json.loads((P/'BATCH_03_OCCURRENCES_V1.json').read_text())['occurrences'];assert len(specs)==5
ids={x['eid'] for x in specs};csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
 raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==5
for x in specs:assert hashlib.sha256(raw[x['eid']]['text'].encode()).hexdigest()==x['provided_text_sha256']
iv,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv};assert all(not im[i]['status'] and im[i]['printed_label']=='not printed' for i in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert not ids&{x['row_id'] for x in ad}
web={'07NN':('turn718677324view0','23–40'),'07NP':('turn718677324view1','23–32'),
 '07NQ':('turn775271167view0','23–70; comments75–131'),
 '07NR':('turn495436432view0','22–32'),'07PM':('turn495436432view1','23–42')}
checks={
 '07NN':'Both given local rings are Noetherian and complete. The square has surjective horizontal maps; finite-variable power series presentations use fields in residue characteristic zero and Cohen rings in positive residue characteristic. Parameter inclusion, flatness and regular closed fibre retained, without claiming geometric regularity of that presentation fibre.',
 '07NP':'Local Noetherian rings, no completeness assumption, and formal smoothness for the maximal-ideal adic topology imply flatness. The complete-target lifting needed for the retract argument is supplied by07NJ, separately read.',
 '07NQ':'All three exact conditions are retained: flatness plus geometric regularity of the closed fibre, flatness plus its adic formal smoothness, and adic formal smoothness of the local map. No completeness or all-fibres conclusion added. The indexed statement is complete although its4000-character proof payload truncates; the complete official proof and all five comments were separately read. The corrected Nakayama step uses A-modules after scalar extension, not an unjustified R-flatness assertion.',
 '07NR':'Both A and the prescribed k-algebra B are Noetherian complete local rings. The conclusion is existence of a Noetherian complete local A-algebra C with the exact specified closed fibre and adic formal smoothness. No canonical choice, uniqueness, or finite-type property added.',
 '07PM':'Both rings are Noetherian and complete. The complete four-way equivalence includes regularity of every fibre, not only the closed fibre. Noetherianity of each fibre follows from the Noetherian target. The final scalar-extension step uses the already read07EG; the source07PM locator15.38.9 is not silently treated as that lemma.'}
lines=['# Distinct source and scope review: complete local rings','',
 'Author: '+WHO+'.','Actual completion: '+NOW+'.','','## Verdict and complete reading','',
 'PASS for exactly the five listed known human statements under Condition3. No independent reconstruction, novelty, human expert review, or formal certificate is claimed. The complete5222-byte proposed fragment, full7174-byte author review and exact occurrence objects were read. All five complete indexed mathematical statements were separately displayed and compared, and all five complete official tag pages were opened and their displayed statements and proofs read. Visible comments were read, including the withdrawn alternative argument at07NQ; it is not used as proof. Every original full-payload hash and author-packet hash is checked. This does not pretend that the truncated indexed07NQ proof was complete or that every other indexed proof was separately reread.','',
 'The complete07NJ statement and proof were separately read at turn775074630view0, mathematical lines23–36 and visible comments40–50: the lifting target is complete adic, the ideal is closed, and a power lies in an ideal of definition. The complete displayed Cohen structure section0323 was read at turn390782241view0, including the coefficient/Cohen-ring definitions, structure proof and finite regular-subring argument (mathematical lines20–118). The complete displayed regular-map section07BY was read at turn390782241view1, mathematical lines18–55, including the definition and its Noetherian-fibre qualification. Linked prerequisites beyond these actual readings were not recursively expanded.','',
 'The new statements append to the already reviewed ordinary-versus-adic preliminaries in07_known_formal_geometry.tex. The previously printed Artinian-target and discrete power-series statements have different hypotheses and conclusions. They remain intact. The intermediate386/234 build passed both LuaLaTeX runs for each edition, but received no visual PASS; its PDFs and build receipt are preserved once before this source addition.','',
 '## Individual comparisons','','| Exact occurrence | Primary source | Separate read | Scope |','|---|---|---|---|']
for x in specs:
 tag=x['eid'].split('-')[-1];lines.append('| '+x['eid']+' | '+x['primary_locator']+'; '+x['primary_url']+' | '+web[tag][0]+', '+web[tag][1]+' | '+checks[tag]+' |')
lines+=['','## Limits','','The source proof of07PM is read as the published complete-local theorem; the stronger qualified André theorem is not substituted. The repaired2021 argument and the2025 withdrawn comment of07NQ stay distinct. No conclusion about the unqualified04TU statement or0H94 is drawn by this batch. No known human statement is added to NewFindings. The new391/239 pair needs fresh compilation and every-page geometry/visual inspection; neither the prior353/202 visual PASS nor the intermediate386/234 compilation is reused as its visual evidence.','']
review=C/'KNOWN_COMPLETE_LOCAL5_DISTINCT_REVIEW.md';review.write_text('\n'.join(lines));review.chmod(0o444)
dump(review.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'sha256':sha(review),'ids':sorted(ids),'web':web,'status':'PASS exact Condition3 scopes','source_aware':True,'independent_reproof':False})
dest=R/'chapters/07_known_formal_geometry.tex';before=dest.read_text();addition=(P/'BATCH_03_COMPLETE_LOCAL_V1.tex').read_text();after=before+'\n'+addition
pattern=re.compile(r'\\begin\{(lemma|proposition)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(addition)};assert len(statements)==5
for x in specs:assert x['proposed_label'] in statements
dest.write_text(after)
(C/'KNOWN_COMPLETE_LOCAL5_ADDITION.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='07_known_formal_geometry.tex before local5',tofile='07_known_formal_geometry.tex after local5')))
extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text());manifest=[];bindings=[]
srcdate=seal['actual_sealed_at_utc']
for x in specs:
 rid=x['eid'];tag=rid.split('-')[-1];label=x['proposed_label'];statement=statements[label];cluster='C2 known COMPLETE_LOCAL: '+tag;key='C2KnownCompleteLocal'+tag
 assert key not in extra['sources']
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':x['primary_locator']+'; Tag '+tag+'; '+x['primary_url'],
  'actual_reader':AUTHOR+'; '+WHO,'actual_scope_read':checks[tag],
  'access_boundary':'Author packet completed '+srcdate+'; distinct review completed '+NOW+'. Full official printed proofs read; linked prerequisites not recursively expanded. Indexed07NQ proof is truncated and is not used as complete proof evidence.'}
 extra['sources'][key]=component
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known-and-cited','checked_scope':statement,
  'relation_to_input':checks[tag]+' Exact binding in KNOWN_COMPLETE_LOCAL5_EXACT_BINDINGS.json.','proof_record':'chapters/07_known_formal_geometry.tex',
  'comparison_record':str(review.relative_to(R)),'credited_to':'The Stacks Project Authors. Known human result; source-aware placement by '+AUTHOR+' and '+WHO+'. No new result or independent-proof claim.',
  'human_source_placement':'Tier (a): '+component['locator'],'remaining_admission_work':'Exact occurrence admitted; new exact PDF and whole-volume gates remain separate.',
  'who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_COMPLETE_LOCAL5:'+rid,
  'proof_sha256':sha(dest),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human statement, individually compared and cited.','checked_scope':statement,
  'human_source_keys':key,'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),
  'whole_statement_search':'Exact source and occurrence compared; no exhaustive priority claim.','evidence':str(review.relative_to(R))+'; records/C2_INTEGRATION/KNOWN_COMPLETE_LOCAL5_EXACT_BINDINGS.json',
  'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch03/BATCH_03_SOURCE_AWARE_REVIEW_V1.md','printed_label':label})
 manifest.append([label,dest.name,[cluster],[rid]])
 bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'original_text_sha256':x['provided_text_sha256'],'statement_at':raw[rid]['statement_at'],
  'proof_at':raw[rid]['proof_at'],'original_payload_characters':len(raw[rid]['text']),'scope':checks[tag]})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra);dump(C/'UNIT_MANIFEST_KNOWN_COMPLETE_LOCAL5.json',manifest)
links=';'.join(x['proposed_label'] for x in specs)
events=[{'statement_id':specs[0]['proposed_label'],'date':srcdate,'who':AUTHOR,'type':'source and scope review','outcome':'PASS exact known human scopes','scope':'Author packet seal time; original complete statements and official complete proofs read. Truncated07NQ indexed proof separately disclosed.','evidence':'../records/C2/KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch03/BATCH_03_SOURCE_AWARE_REVIEW_V1.md','independence':'Source-aware Condition3 review only.','linked_statement_ids':links},
 {'statement_id':specs[0]['proposed_label'],'date':NOW,'who':WHO,'type':'distinct source and scope review','outcome':'PASS exact known human scopes','scope':'Complete proposed statements, exact indexed statements and complete official printed proofs read and compared; explicit completeness/topology and proof-truncation boundaries retained.','evidence':str(review.relative_to(R))+'; KNOWN_COMPLETE_LOCAL5_EXACT_BINDINGS.json','independence':'Distinct source-aware review; no blind proof or novelty claimed.','linked_statement_ids':links}]
write(C/'KNOWN_COMPLETE_LOCAL5_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_COMPLETE_LOCAL5_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[386,234],'expected_after':[391,239],'new_inventory_rows':0,
 'new_occurrences':5,'new_units':5,'new_events':2,'source_seal_sha256':sha(sealpath),'chapter_sha256':sha(dest),'bindings':bindings,
 'all_input_payload_hashes_checked':True,'pdf_gate':'pending new exact pair','whole_volume_complete':False})
print(json.dumps({'at':NOW,'expected_occurrences':391,'expected_units':239,'review_sha256':sha(review)}))
