"""Admit the single checked original quotient-coherence occurrence."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION'
P=R.parent/'records/C2/FRESH_COHERENT_QUOTIENT';D=C/'COHERENT_QUOTIENT_A_DISTINCT'
SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode';WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat();RID='AG:modules-lemma-coherent-change-rings';LABEL='known-ag-fac-coherent-quotient'
csv.field_size_limit(10000000)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_text())
def dump(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def read(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=j(C/'CURRENT_STATE.json');assert (state['printed_occurrences'],state['printed_units'])==(469,308)
assert not (C/'UNIT_MANIFEST_COHERENT_QUOTIENT.json').exists()
gates={P/'FINAL/SEAL.json':'44e294243062a9bc0537e9b093b4df3af042fe5c0c80986c9ad6302facf5fb9d',P/'FINAL/FINAL_ANALYSIS.md':'9d08c1e74313edba11e2510c7247be9dddeb5bcb2ce38aa6b6091ef42d046eec',P/'COMPARISON/SEAL.json':'d297e630f5142daa9d58d751a58f1665ba78e4e259bc6d2fa0f3a8057e617eb6',P/'COMPARISON/COMPARISON.md':'da28495b6893abd1f20638ece65d72f6f09074efb182e4dae7e67864b165ce1d',D/'DISTINCT_REVIEW_R1_MATH_MODE.md':'67ced25d30ee038972081665a1006056c5e84f4b6d3965180f959737eb6752ae',D/'DISTINCT_REVIEW_R2_AFTER_COMPARISON.md':'4b9cce3e9d9f397b30818a97d1f01082587e6bd3b28cbe8f0e3da41586f5311b',D/'COHERENT_QUOTIENT_PRINTABLE_DERIVATIVE.tex':'b9d905b47634e7e2152ded004ff534a8eae6ed95160ffe3fa2d5cbe9bca8441a'}
assert all(sha(p)==h for p,h in gates.items())
approval=j(P/'ROOT_DERIVED_FRAGMENT_PRINT_APPROVAL.json')
assert approval['verdict']=='PASS' and approval['integration_authorized'] and approval['status_authorized']=='proved' and approval['tier_authorized']=='d'
assert approval['sha256']==gates[D/'COHERENT_QUOTIENT_PRINTABLE_DERIVATIVE.tex']
proposal=j(P/'COMPARISON/REVIEW_PROPOSAL.json');assert proposal['exact_existing_occurrence']==RID
assert proposal['original_statement_sha256']=='0603dbe2fb55a1a49682026be88d0a3795b0ed6d86aff60e60a2aad500437565'
source=Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
original=None
with source.open() as stream:
    for n,line in enumerate(stream,1):
        v=json.loads(line)
        if v.get('id')=='modules-lemma-coherent-change-rings':original={'line':n,'value':v,'raw_line_sha256':hashlib.sha256(line.encode()).hexdigest()};break
assert original and original['line']==417
assert hashlib.sha256(original['value']['statement'].encode()).hexdigest()==proposal['original_statement_sha256']
assert original['value']['origin']=='known'
_,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv};assert im[RID]['status']=='' and im[RID]['printed_label']=='not printed'
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert RID not in {x['row_id'] for x in ad}

fragment=(D/'COHERENT_QUOTIENT_PRINTABLE_DERIVATIVE.tex').read_text()
m=re.search(r'\\begin\{proposition\}\[[^\]]*\]\s*\\label\{'+re.escape(LABEL)+r'\}(.*?)\\end\{proposition\}',fragment,re.S);assert m
statement=m[1].strip();chapter='chapters/03_coherent_quotients.tex';assert not (R/chapter).exists()
host='chapters/03_known_analytic_geometry.tex';oldhost=(R/host).read_text();anchor=r'\subsection{Coherent analytic sheaves and local analytic structure}'
assert oldhost.count(anchor)==1
newhost=oldhost.replace(anchor,r'\input{chapters/03_coherent_quotients.tex}'+'\n\n'+anchor)
oldbib=(R/'TOME_BIBLIOGRAPHY.tex').read_text();assert r'\bibitem{C2AGBasic02FAC}' in oldbib and r'\bibitem{c2agCoherentHarris1967}' not in oldbib
bib=r'''\bibitem{c2agCoherentHarris1967}
M.~E.~Harris, \emph{Some results on coherent rings II},
Glasgow Mathematical Journal \textbf{8} (1967), no.~2, 123--126.
Theorem~1 and Corollary~1.1, pp.~123--124.
\url{https://doi.org/10.1017/S0017089500000185}.
'''
newbib=oldbib.replace(r'\end{thebibliography}',bib+'\n'+r'\end{thebibliography}')
before=C/'COHERENT_QUOTIENT_BEFORE';assert not before.exists();before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:(before/name).write_bytes((C/name).read_bytes())
dump(before/'AFFECTED_INVENTORY_ROWS.json',{RID:im[RID]})
(R/chapter).write_text(fragment);assert sha(R/chapter)==gates[D/'COHERENT_QUOTIENT_PRINTABLE_DERIVATIVE.tex']
for rel,old,new in [(host,oldhost,newhost),('TOME_BIBLIOGRAPHY.tex',oldbib,newbib)]:
    (R/rel).write_text(new)
    (C/('COHERENT_QUOTIENT_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
dump(C/'COHERENT_QUOTIENT_BIBITEMS.json',{'c2agCoherentHarris1967':bib})

scope=r'Unital associative ring sheaves; unital left modules and two-sided ideals, with neighbourhood-wise local finite type and coherence on the chosen side. The original coherent-base assertion is printed in full, the stronger module comparison over arbitrary \(\mathcal A\) is proved, and the right counterpart is proved through opposite sheaves. Current conventions are explicit; the historical upstream convention remains unrecovered.'
evidence='records/C2_INTEGRATION/COHERENT_QUOTIENT_A_DISTINCT/DISTINCT_REVIEW_R1_MATH_MODE.md; records/C2_INTEGRATION/COHERENT_QUOTIENT_A_DISTINCT/DISTINCT_REVIEW_R2_AFTER_COMPARISON.md; ../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_COMPARISON_ADMISSION_REVIEW.md; ../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_DERIVED_FRAGMENT_PRINT_APPROVAL.json'
extra=j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json')
components={
'C2CoherentFAC':{'tier':'a','full_source':'Jean-Pierre Serre, Faisceaux algébriques cohérents, Annals of Mathematics 61 (1955), 197–278','locator':'Chapter I, Section 2, commutative convention p.207; no.12 Proposition3 p.208; no.13 Theorem2 p.209; no.15 Proposition8 and no.16 Theorem3 p.211','actual_reader':SIGN+'; TOME_I_A; /root/fresh_coherent_quotient, /root, /root/integrate_tome_a','actual_scope_read':'Exact commutative sheaf theorem and coherence closure statements at the listed passages; complete bounded proofs, with precise individual access receipts.','access_boundary':'FAC is not credited with the full noncommutative sheaf theorem. Proposition3 locator corrected in a derivative; old proposal and historical proof preserved.'},
'C2CoherentHarris':{'tier':'a','full_source':'Morton E. Harris, Some results on coherent rings II, Glasgow Mathematical Journal 8 (1967), 123–126, DOI 10.1017/S0017089500000185','locator':'Theorem1 and Corollary1.1, pp.123–124','actual_reader':SIGN+'; TOME_I_A; /root/fresh_coherent_quotient, /root, /root/integrate_tome_a','actual_scope_read':'Associative one-ring coherence comparison with a two-sided ideal finitely generated on the selected side; exact definition and full proof passage.','access_boundary':'Ring/module statement only. No arbitrary-space sheaf attribution to Harris; the neighborhood-wise proof and opposite-sheaf proof are written in full.'}}
for key,value in components.items():assert key not in extra['sources'];extra['sources'][key]=value
cluster='C2 associative quotient coherence:'+RID
ad.append({k:'' for k in af}|{'row_id':RID,'cluster':cluster,'mathematical_status':'proved','checked_scope':statement,'relation_to_input':scope,'proof_record':chapter,'comparison_record':evidence,'credited_to':'Jean-Pierre Serre (commutative sheaf case); Morton E. Harris (associative ring case). Full associative sheaf proof and selected-side local closure exposition: '+SIGN+'. Historical origin known retained in original records; no claim of novelty.','human_source_placement':'Tier(d) for the full selected-side associative sheaf formulation; exact FAC and Harris components tier(a).','remaining_admission_work':'Exact existing occurrence admitted with both complete methods; new exact-pair build and visual gates pending. Documentary historical convention limit retained.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':LABEL,'recorded_at':NOW,'event_id':'C2:COHERENT_QUOTIENT:'+RID,'proof_sha256':sha(R/chapter),'comparison_sha256':gates[D/'DISTINCT_REVIEW_R2_AFTER_COMPARISON.md']})
human.append({k:'' for k in hf}|{'row_id':RID,'whole_entry_tier':'d','placement_status':'Full exact occurrence under current explicit conventions; independent main reconstruction, complete target comparison, and two distinct reviews passed.','checked_scope':statement,'human_source_keys':';'.join(components),'human_exact_locations':json.dumps({k:v['locator'] for k,v in components.items()},ensure_ascii=False),'human_component_tiers':json.dumps(components,ensure_ascii=False),'whole_statement_search':'FAC covers commutative sheaves, Harris covers a single associative ring. No inspected source is assigned the complete arbitrary-space selected-side sheaf formulation. The complete local proof and both methods are printed; no priority claim.','evidence':evidence,'original_reader':SIGN+'; TOME_I_A; /root/fresh_coherent_quotient, /root, /root/integrate_tome_a','root_approval_record':'../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_DERIVED_FRAGMENT_PRINT_APPROVAL.json','printed_label':LABEL})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra)
dump(C/'UNIT_MANIFEST_COHERENT_QUOTIENT.json',[[LABEL,Path(chapter).name,[cluster],[RID]]])

event_specs=[
('/root/fresh_coherent_quotient',j(P/'FINAL/SEAL.json')['sealed_at_utc'],'independent re-proof','Complete own associative sheaf proof, all local quantifiers and side-specific counterexamples sealed before historical proof release.','../records/C2/FRESH_COHERENT_QUOTIENT/FINAL/FINAL_ANALYSIS.md; ../records/C2/FRESH_COHERENT_QUOTIENT/INITIAL/INITIAL_ANALYSIS.md; ../records/C2/FRESH_COHERENT_QUOTIENT/FINAL/SEAL.json'),
('/root/integrate_tome_a',j(D/'DISTINCT_REVIEW_R1.receipt.json')['at_utc'],'targeted proof check','Distinct full FINAL/INITIAL review, all sheaf-versus-stalk and left-versus-right arguments checked before target comparison.','records/C2_INTEGRATION/COHERENT_QUOTIENT_A_DISTINCT/DISTINCT_REVIEW_R1_MATH_MODE.md'),
('/root',j(P/'ROOT_FINAL_PRECOMPARISON_REVIEW.receipt.json')['actual_recorded_at_utc'],'targeted proof check','Distinct full INITIAL/FINAL and primary-source scope review; historical comparison still separate at this phase.','../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_FINAL_PRECOMPARISON_REVIEW.md; ../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_FINAL_PRECOMPARISON_MATHMODE_CORRECTION.json'),
('/root/fresh_coherent_quotient',j(P/'COMPARISON/SEAL.json')['sealed_at_utc'],'targeted proof check','Complete authorized post-FINAL comparison with the exact historical proof and explanatory check; known human scopes kept separate.','../records/C2/FRESH_COHERENT_QUOTIENT/COMPARISON/COMPARISON.md'),
('/root/integrate_tome_a',j(D/'DISTINCT_REVIEW_R2.receipt.json')['at_utc'],'targeted proof check','Distinct full historical proof comparison and complete stronger printed kernel proof; original convention remains documentary, not a mathematical gap.','records/C2_INTEGRATION/COHERENT_QUOTIENT_A_DISTINCT/DISTINCT_REVIEW_R2_AFTER_COMPARISON.md'),
('/root',approval['recorded_at_utc'],'targeted proof check','Complete comparison and exact final 9650-byte derivative reviewed, including both methods and all associative local closure justifications.','../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_COMPARISON_ADMISSION_REVIEW.md; ../records/C2/FRESH_COHERENT_QUOTIENT/ROOT_DERIVED_FRAGMENT_PRINT_APPROVAL.json')]
events=[{'statement_id':LABEL,'date':date,'who':SIGN+'; TOME_I_A; '+actor,'type':typ,'outcome':'PASS exact selected-side scope; known-source and historical-context limits retained','scope':s,'evidence':ev,'independence':('Statement-only reconstruction before primary-source and later target phases, as the immutable phase records specify.' if typ=='independent re-proof' else 'Distinct/source-aware proof check; no new blind reconstruction claimed.')} for actor,date,typ,s,ev in event_specs]
write(C/'COHERENT_QUOTIENT_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence'],events)
dump(C/'COHERENT_QUOTIENT_EXACT_BINDING.json',{'at_utc':NOW,'who':WHO,'before':[469,308],'expected_after':[470,309],'row_id':RID,'printed_label':LABEL,'original_statement_sha256':proposal['original_statement_sha256'],'original_line':original['line'],'original_rawline_sha256':original['raw_line_sha256'],'historical_origin':original['value']['origin'],'new_inventory_rows':0,'new_occurrences':1,'new_units':1,'actual_new_phase_review_events':6,'status':'proved','tier':'d','current_conventions':scope,'historical_convention_recovered':False,'printed_proofs':['Complete local-kernel method with opposite-sheaf counterpart','Complete coherent-presentation/cokernel method with local closure lemmas'],'boundary_tests_printed':False,'all_boundary_tests_retained_in_complete_sealed_records':True,'source_novelty_claim':False,'pdf_gate':'Pending exact new pair; former 457 review does not transfer.','gates_verified':{str(p.relative_to(R.parent)):h for p,h in gates.items()}})
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C/('COHERENT_QUOTIENT_'+name+'.diff')).write_text(''.join(difflib.unified_diff((before/name).read_text().splitlines(True),(C/name).read_text().splitlines(True),fromfile=name+' before',tofile=name+' after')))
print(json.dumps({'at_utc':NOW,'expected_after':[470,309],'actual_new_phase_review_events':6,'chapter':chapter,'build_status':'pending'}))
