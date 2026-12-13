"""One-time exact placement of sixteen inspected classical Stacks results."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re

R=Path(__file__).resolve().parents[1]
C=R/'records/C2_INTEGRATION'
P=R.parent/'records/C2/KNOWN_STACKS_LOCAL_ALGEBRA'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
ROOT_WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root'
DEST=R/'chapters/07_known_local_algebra.tex'
assert not DEST.exists(), 'One-time integration already executed.'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text())
assert (state['printed_occurrences'],state['printed_units'])==(313,163)
assert state['current_exact_pair_visual_ready']
prior={n:sha(R/n) for n in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']}
sealed=json.loads((P/'ROOT_PACKET_01.seal.json').read_text())
for x in sealed['files']:
 p=P/x['file'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
proposal=json.loads((P/'ROOT_ADMISSION_PROPOSAL_01.json').read_text())
specs=proposal['rows'];assert len(specs)==16
ids={x['row_id'] for x in specs};assert len(ids)==16
source_items={x['source_id']:x for x in json.loads((P/'SOURCE_READ_MANIFEST_01.json').read_text())['items']}
assert set(source_items)==ids
csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
 raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==16
for x in specs:
 actual=hashlib.sha256(raw[x['row_id']]['text'].encode()).hexdigest()
 assert actual==x['source_text_sha256']==source_items[x['row_id']]['supplied_index_text_sha256']
iv,inventory=read(R/'INVENTORY.tsv');invmap={x['row_id']:x for x in inventory}
assert all(x in invmap and not invmap[x]['status'] and invmap[x]['printed_label']=='not printed' for x in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids&{x['row_id'] for x in ad};assert not ids&{x['row_id'] for x in human}

web={
 '00HC':('turn887947055view0','23–27'), '00HI':('turn887947055view1','23–25'),
 '00HO':('turn887947055view2','23–29'), '00HT':('turn887947055view3','23–41'),
 '00M6':('turn962493781view0','23–24'), '00MK':('turn962493781view1','23–33'),
 '051C':('turn962493781view2','23–51'), '051F':('turn962493781view3','22–31'),
 '051G':('turn154893238view0','23–30'), '0523':('turn154893238view1','23–37'),
 '059K':('turn154893238view2','23–38'), '05CZ':('turn154893238view3','23–35'),
 '05GH':('turn246501527view0','24–39'), '00ON':('turn246501527view1','23–28'),
 '031E':('turn246501527view2','23–32'), '033E':('turn246501527view3','23–30')}
limits={
 '00HT':'All seven clauses and the displayed proof of clauses (6) and (7) were read. The official page itself omits proofs of (1)–(5); no reading of omitted text is claimed.',
 '00M6':'The complete displayed remark was read. The adjacent prior Tor lemma was not newly read.',
 '05CZ':'The whole displayed proposition and proof were read. Chase Theorem 2.1 is credited through the inspected Stacks attribution; the original Chase paper was not newly read.'}
checks={
 '00HC':'The restricted module, both faithful-flat hypotheses and the composite-ring specialization are retained.',
 '00HI':'Base change is arbitrary; both flatness and faithful flatness are retained.',
 '00HO':'The criterion includes flatness and tests every module homomorphism, not only modules.',
 '00HT':'All seven source clauses survive the regrouping: localization, restriction, prime and maximal tests on the base, a finite principal cover on the algebra, and prime and maximal tests on the algebra.',
 '00M6':'The arbitrary-ideal kernel formula is the exact Tor long-exact-sequence statement; symmetry of Tor over a commutative ring accounts for the displayed order.',
 '00MK':'Both rings remain Noetherian local, the homomorphism local, and the module finite over the target. No omitted finiteness hypothesis.',
 '051C':'Both initial hypotheses, every infinitesimal quotient, every module killed by a power, and the nilpotent-ideal consequence are retained.',
 '051F':'The ring is local with nilpotent maximal ideal; the flat module and basis index set may be arbitrary. No Artinian or finite-rank strengthening is substituted.',
 '051G':'An arbitrary module over the specified local ring is flat, free or projective equivalently. Nilpotent maximal ideal does not require the ring to be Artinian.',
 '0523':'Both rings are Noetherian, the module is finite over the target, all positive powers are tested, and the localization is at primes containing the extended ideal. The conclusion is flatness over the original base.',
 '059K':'All four equivalent product tests are retained, including arbitrary constant families and the R^J test.',
 '05CZ':'The commutative-ring statement and finite-ideal definition of coherence are exact; all products and arbitrary index sets are retained.',
 '05GH':'The ideal is finitely generated and the quotient Noetherian. The base ring is not assumed Noetherian; both Noetherianity and ideal-adic completeness of its completion are asserted.',
 '00ON':'Both rings are Noetherian and going down is the actual hypothesis; flatness is a sufficient specialization. The localized fibre term is exact.',
 '031E':'The map is flat and local between Noetherian local rings. Regularity of the base and closed fibre is retained.',
 '033E':'Faithful flatness, not mere flatness, supplies contraction of ideals for descent of Noetherianity.'}
review_lines=[
 '# Distinct source and scope review: sixteen classical local-algebra results',
 '', 'Author: '+WHO+'.', 'Review completed and recorded: '+NOW+'.', '',
 '## Verdict and scope', '',
 'PASS for the sixteen exact E:stacks occurrences listed below. Each is a known human result, individually placed in tier (a), with an exact official tag and an explicit printed reference. This is a distinct source-aware reading and scope comparison, not a statement-blind reconstruction, a new theorem, a human-expert review, or an exhaustive priority search. No entry belongs in NewFindings.', '',
 'I read the complete proposed 8,859-byte section, the complete root scope review and all sixteen proposal rows. I compared each complete original statement block with the official page and proposed wording. The sixteen original index text payloads were individually SHA-256 checked against both the root proposal and its source manifest; those hashes bind the whole supplied text, but do not pretend that every original embedded proof was independently re-read. I read the complete mathematical statements and all displayed proof text on the sixteen official pages below. Linked prerequisite pages and whole Stacks chapters were not recursively read in this review.', '',
 'The root retrieval-cache hashes explicitly concern JSON web-tool responses, not publisher HTML or PDF bytes. Its actual reader and original times remain unchanged. The web references below identify this integrator\'s separate actual reads; the present timestamp is the completion/registration time, not an invented start time.', '',
 '## Individual comparisons', '',
 '| Occurrence | Exact human location | Distinct observed retrieval | Scope check |',
 '|---|---|---|---|']
for x in specs:
 t=x['tag'];item=source_items[x['row_id']];ref,lines=web[t]
 review_lines.append('| '+x['row_id']+' | '+item['locator']+'; '+item['url']+' | '+ref+', displayed lines '+lines+' | '+checks[t]+' |')
review_lines += ['', '## Reading limits', '']
review_lines += ['- '+tag+': '+text for tag,text in limits.items()]
review_lines += ['', 'No finite computation or independent re-proof is claimed for this known-result placement. The actual checks are the mathematical scope comparisons and exact-reference/source-identity checks.', '',
 '## Placement and preservation', '',
 'The two mathematical sections are inserted into the infinitesimal-lifting chapter before its power-series continuation. The existing complete argument constructing prescribed free quotients is retained. Its duplicate prose statement of Tag 051F is replaced by a reference to the new arbitrary-rank basis lemma, and the later invocation is updated to the same label. These two reference edits remove no mathematical step. The general statements of Tags 00MK and 0523 are printed explicitly even though they had previously occurred as proof inputs.', '',
 'The prior exact 313-occurrence/163-unit PDF pair and its 497-page visual PASS remain historical evidence for those hashes only. The new integration requires fresh builds and an all-page visual/geometry review. No chapter or tome completion is inferred.', '',
 '## Authorship and chronology', '',
 'Scientific credit is to The Stacks Project Authors, with Chase identified at Tag 05CZ. Root and integrator receive only the actual editorial/source-check credits described in their records. Root review completed '+proposal['review_finished_at_utc']+'; this distinct review completed at the timestamp above. The 578 inherited execution rows, dates and readers remain untouched. The two current grouped events preserve the sixteen individual scopes through the exact label mapping.', '']
review=C/'KNOWN_STACKS_LOCAL_01_A_DISTINCT_REVIEW.md';review.write_text('\n'.join(review_lines));review.chmod(0o444)
dump(C/'KNOWN_STACKS_LOCAL_01_A_DISTINCT_REVIEW.receipt.json',{'at':NOW,'who':WHO,'verdict':'PASS known and cited, exact 16 scopes','review_sha256':sha(review),'root_seal_sha256':sha(P/'ROOT_PACKET_01.seal.json'),'source_ids':sorted(ids),'official_page_reads':{t:{'url':'https://stacks.math.columbia.edu/tag/'+t,'web_reference':v[0],'displayed_lines_read':v[1],'limits':limits.get(t,'Complete displayed statement and proof read; linked prerequisites and whole chapter not claimed.')} for t,v in web.items()},'independent_reproof':False,'new_findings':False})

frozen=(P/'KNOWN_LOCAL_ALGEBRA.tex').read_text()
methods='\\emph{Methods: exactness of tensor functors, the local ideal criterion,\nArtin--Rees and dimension of local fibres.}\n\n'
book=frozen.replace('\\label{sec:known-local-algebra}\n\n','\\label{sec:known-local-algebra}\n\n'+methods)
DEST.write_text(book)
pattern=re.compile(r'\\begin\{(lemma|proposition)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(book)}
assert set(statements)=={x['proposed_label'] for x in specs}
for x in specs:assert statements[x['proposed_label']]==x['statement']
tome=(R/'TOME.tex').read_text();anchor='\\input{chapters/07_lifting.tex}\n';assert tome.count(anchor)==1
(R/'TOME.tex').write_text(tome.replace(anchor,anchor+'\\input{chapters/07_known_local_algebra.tex}\n'))
lifting=R/'chapters/07_lifting.tex';old_lifting=lifting.read_text();new_lifting=old_lifting
old="We shall use the arbitrary-rank basis lemma: over a local ring with nilpotent maximal ideal, any lifts of a residue-field basis of a flat module form a basis of the module. This is Stacks, Lemma 10.101.1, Tag 051F; its indexing set is arbitrary. \\footnote{The Stacks Project Authors, \\emph{The Stacks Project}, Lemma 10.101.1, Tag 051F, lifting an arbitrary residue basis of a flat module over a local ring with nilpotent maximal ideal. \\url{https://stacks.math.columbia.edu/tag/051F}.}"
assert old in new_lifting
new_lifting=new_lifting.replace(old,r'We use the arbitrary-rank basis lemma, Lemma~\ref{known-nilpotent-basis-lifting}, with its arbitrary indexing set.')
assert 'By Tag 051F, the family' in new_lifting
new_lifting=new_lifting.replace('By Tag 051F, the family',r'By Lemma~\ref{known-nilpotent-basis-lifting}, the family')
lifting.write_text(new_lifting)
(C/'KNOWN_STACKS_LOCAL_01_EXISTING_CROSSREFERENCE_DIFF.patch').write_text(''.join(difflib.unified_diff(old_lifting.splitlines(True),new_lifting.splitlines(True),fromfile='chapters/07_lifting.tex (prior)',tofile='chapters/07_lifting.tex (current)')))
(C/'KNOWN_STACKS_LOCAL_01_EDITORIAL_DIFF.patch').write_text(''.join(difflib.unified_diff(frozen.splitlines(True),book.splitlines(True),fromfile='root frozen KNOWN_LOCAL_ALGEBRA.tex',tofile=str(DEST.relative_to(R)))))
extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text());manifest=[];bindings=[]
for x in specs:
 rid=x['row_id'];tag=x['tag'];label=x['proposed_label'];cluster='C2 known Stacks local algebra: '+tag
 key='C2KnownStacksLocal'+tag;assert key not in extra['sources'];item=source_items[rid]
 credit=x['credit']+'. Known human result; source-aware placement and wording checks by '+ROOT_WHO+' and '+WHO+'. No new-result or independent-reproof claim.'
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':item['locator']+'; '+item['url'],'actual_reader':ROOT_WHO+'; '+WHO,'actual_scope_read':'Each reader separately inspected the complete displayed statement and all displayed proof text; exact original scope and printed wording compared.','access_boundary':limits.get(tag,'No whole-chapter or recursively linked source reading claimed.')+' Root actual record '+item['recorded_at_utc']+'; distinct integrator completion '+NOW+'.'}
 extra['sources'][key]=component
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known-and-cited','checked_scope':statements[label],'relation_to_input':checks[tag]+' Exact original payload hash and locator retained in KNOWN_STACKS_LOCAL_01_EXACT_BINDINGS.json.','proof_record':str(DEST.relative_to(R)),'comparison_record':str(review.relative_to(R)),'credited_to':credit,'human_source_placement':'Tier (a): exact named human statement at '+item['locator']+'.','remaining_admission_work':'This exact occurrence is admitted as a known cited result; whole-tome decisions and final reviews remain incomplete. New PDF gates are separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_LOCAL_01:ADMISSION:'+rid,'proof_sha256':sha(DEST),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human result, cited and individually placed in C2.','checked_scope':statements[label],'human_source_keys':key,'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'The exact original statement and corresponding current official human statement were compared; no priority or exhaustive literature-search claim.','evidence':str(review.relative_to(R))+'; records/C2_INTEGRATION/KNOWN_STACKS_LOCAL_01_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_STACKS_LOCAL_ALGEBRA/ROOT_SCOPE_REVIEW.md','printed_label':label})
 manifest.append([label,DEST.name,[cluster],[rid]])
 bindings.append({'row_id':rid,'label':label,'status':'known-and-cited','tier':'a','statement':statements[label],'original_text_sha256':x['source_text_sha256'],'original_statement_at':raw[rid]['statement_at'],'official_url':item['url'],'official_locator':item['locator'],'exact_scope_check':checks[tag]})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra)
dump(C/'UNIT_MANIFEST_KNOWN_STACKS_LOCAL_01.json',manifest)
links=';'.join(x['proposed_label'] for x in specs)
events=[
 {'statement_id':specs[0]['proposed_label'],'date':proposal['review_finished_at_utc'],'who':ROOT_WHO,'type':'used and rechecked in this run','outcome':'PASS sixteen exact known human results','scope':'Sixteen complete original statement scopes compared with official displayed statements/proofs and proposed manuscript wording. Condition 3 known-result placement, not independent re-proof.','evidence':'../records/C2/KNOWN_STACKS_LOCAL_ALGEBRA/ROOT_SCOPE_REVIEW.md; ROOT_ADMISSION_PROPOSAL_01.json; SOURCE_READ_MANIFEST_01.json; ROOT_PACKET_01.seal.json','independence':'Source-aware check of human known results; no statement-blind or new-result claim.','linked_statement_ids':links},
 {'statement_id':specs[0]['proposed_label'],'date':NOW,'who':WHO,'type':'distinct source and scope review','outcome':'PASS sixteen exact known human results','scope':'Full proposed section and all sixteen complete original statements compared; complete official displayed statements and proofs read; individual scope/identity checks retained. 051F duplicate prose replaced by an exact cross-reference without removing its proof use.','evidence':str(review.relative_to(R))+'; KNOWN_STACKS_LOCAL_01_A_DISTINCT_REVIEW.receipt.json; KNOWN_STACKS_LOCAL_01_EXACT_BINDINGS.json','independence':'Distinct source-aware review; no fresh independent proof, human expert review or formal certificate.','linked_statement_ids':links}]
write(C/'KNOWN_STACKS_LOCAL_01_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_STACKS_LOCAL_01_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'preintegration_census':[313,163],'expected_census':[329,179],'added_inventory_rows':0,'bindings':bindings,'prior_pdf_pair':prior,'prior_visual_receipt':state['matching_visual_receipt'],'chapter_sha256':sha(DEST),'root_seal_sha256':sha(P/'ROOT_PACKET_01.seal.json'),'distinct_review_sha256':sha(review),'new_check_events':2,'old_historical_events_preserved':578,'all_printed_statements_equal_root_proposal':True,'new_findings':False,'existing_051F_change':'Only duplicate statement prose and its invocation changed to a reference; complete surrounding proof retained.','new_pdf_gates':'pending; prior pass is not reused','whole_volume_complete':False})
print(json.dumps({'at':NOW,'expected_occurrences':329,'expected_units':179,'new_inventory_rows':0,'new_C2_check_events':2,'chapter_sha256':sha(DEST),'review_sha256':sha(review)}))
