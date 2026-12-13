"""Integrate the separately reviewed exact 0H94 disposition and five known results."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re
R=Path(__file__).resolve().parents[1]; C=R/'records/C2_INTEGRATION'
P=C/'FRESH_PRINCIPAL_PARTS_0H94'; G=R.parent/'records/C2/KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch04'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO=SIGN+'; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def difference(a,b,name):return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=name+' before',tofile=name+' after'))
state=json.loads((C/'CURRENT_STATE.json').read_text());assert (state['printed_occurrences'],state['printed_units'])==(391,239)
assert not (C/'UNIT_MANIFEST_PRINCIPAL_REPAIR_COTANGENT.json').exists()
for directory,manifest in [(P/'post_final','DERIVED_MANIFEST.json'),(G,'BATCH_04_READ_ONLY_SEAL_V1.json')]:
 for item in json.loads((directory/manifest).read_text())['files']:
  f=directory/item['path'];assert f.stat().st_size==item['bytes'] and sha(f)==item['sha256'];assert not f.stat().st_mode&0o222
fs=json.loads((P/'packet/FINAL.seal.json').read_text())
for k in ['initial_file','final_file','statement_file','manifest']:
 x=fs[k];f=P/'packet'/x['path'];assert f.stat().st_size==x['bytes'] and sha(f)==x['sha256']
initial=(P/'packet/INITIAL.md').read_text();final=(P/'packet/FINAL.md').read_text()
stored=(P/'packet/INITIAL_to_FINAL.diff').read_text()
actual=list(difflib.unified_diff(initial.splitlines(True),final.splitlines(True),fromfile='INITIAL.md',tofile='FINAL.md'))
assert ''.join(actual).splitlines()[2:]==stored.splitlines()[2:]
csv.field_size_limit(10000000)
specs=json.loads((G/'BATCH_04_OCCURRENCES_V1.json').read_text())['occurrences']
ids={x['eid'] for x in specs}|{'E:stacks:tag-0H94'}
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
 raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==6
for x in specs:assert hashlib.sha256(raw[x['eid']]['text'].encode()).hexdigest()==x['provided_text_sha256']
assert hashlib.sha256(raw['E:stacks:tag-0H94']['text'].encode()).hexdigest()=='28d81bb64b15aa7ef4ead681815e65f3efc6c915ccc17e6a9ab13269228a1c15'
_,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv};assert all(not im[i]['status'] and im[i]['printed_label']=='not printed' for i in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert not ids&{x['row_id'] for x in ad}

review0=r'''# Distinct review of the literal principal-parts tensor base

Author: AUTHOR.
Actual completion: NOW.

## Verdict and exact reading

PASS for exactly the split disposition of E:stacks:tag-0H94. The supplied R-tensor principal-parts formula and finite-order uniqueness assertion are false. Existence remains true. The corrected S-tensor theorem is known and cited. No other occurrence or scientific priority is inferred.

The full 21,855-byte FINAL, 5,769-byte human-source log, 7,648-byte fragment, 8,155-byte post-FINAL comparison, 1,409-byte preservation map and exact admission proposal were read. The original index row was separately displayed and compared, including its actual headings: the fifth field is in_volume_inventory, not a mathematical verdict. All derivative-manifest payloads and original FINAL/INITIAL seals were verified. The actual unified diff was recomputed; this diff check does not claim a new full independent reading of INITIAL. The earlier full FINAL read remains part of this same review. The root's 6,276-byte distinct review was also read after my mathematical assessment.

My current official-page reads include the complete literal0H94 statement/proof (turn789667972view0), 0H90 (turn310566891view3), 0H93 (turn185779044view3), 09CK (turn185779044view0), and now full0H95 (turn766448878view0,21–22), 00UQ (turn766448878view1,22–26), and0H92 (turn766448878view2,23–25). These are primary HTML reads, not PDF-image collation or recursive checking of all dependencies. Earlier readings retain their actual chronology. No unavailable screenshots receive viewing credit.

## Mathematical checks

1. For R=Q and S=S'=Q[t], identity is formally etale and P^0(M)=M. The literal sides have localized dimensions1 and infinity. At order n the two exact presentations are Q[t,h]/h^(n+1) and Q[t,h,v]/h^(n+1), with the correct right-action balancing; their localized dimensions are n+1 and infinity. Both arguments are retained in print.
2. The proposed E0 is R-balanced for every R-linear D and is uniquely determined among S'-linear maps by the tensors1 tensor m. Its order is at most zero, so literal existence is valid without formal etaleness. No general injectivity of the natural module maps is assumed.
3. The family E_lambda on Q[x,y] has commutator lambda a' mu, which is S'-linear in the argument. Thus every member has order at most1 and restricts to d/dt on g(y). The values E_lambda(x)=lambda distinguish the family. E0 is linear and E1=d mu/dx. The non-S-linear natural inclusion explains why this is consistent.
4. For the repaired theorem, right exactness gives C=(S' tensor_R S)/J^(n+1), with nilpotent augmentation kernel and two S-actions. Formal etaleness uniquely lifts the right S'-map. The reverse map of diagonal algebras is well defined and both composites fix all generators; the second composite uses unique lifting. No tensor-injectivity, flatness or finite-presentation assumption is smuggled in. Tensoring with arbitrary M through the right S-action proves the module formula.
5. The universal differential symbol generates principal parts over S'. This proves extension and uniqueness for each order, and comparison at the larger of two finite bounds proves uniqueness among all finite-order extensions. Applying the repaired result to S tensor_R M gives the separate formula retaining the literal domain. The printed corollary includes this short argument.

The literal source's fourth tensor-associativity step requires S-balancing; its last paragraph also changes tensor bases. The following0H95 explicitly uses the S-tensor domain. These are bounded source-text observations, not a claim that the corrected known theorem was newly discovered or refuted. No external source was altered or notified.

## Preservation, placement, and limits

All five mathematical environments are printed, but only the single supplied occurrence is counted. Its primary binding is the explicit formula counterexample, with the uniqueness counterexample, true existence proposition, corrected known theorem and literal-domain corollary enumerated as supporting labels. The complete known-theorem re-derivations stay in the immutable independent packet under Condition3; no valid method is discarded. The printed derivative changes only etale/etaleness typography. It follows the existing diagonal-algebra lemma in06_natural_bundles.tex, not the stale proposed07_lifting location. No addition to NewFindings or novelty claim is made. The whole occurrence is tier(d) for its present counterexample disposition; the exact known repair and its human inputs have separate tier(a) source components. Current compilation and every-page visual checks remain separate gates.
'''.replace('AUTHOR',WHO).replace('NOW',NOW)
checks={
'0817':'Quasi-compact and quasi-separated X; integral means integral over the structure sheaf, not a domain. Both the finite-subalgebra directed colimit and finite-module/finitely-presented-algebra filtered colimit are retained; the latter need not consist of subalgebras.',
'08QQ':'Arbitrary commutative square, with canonical derived tensor product quasi-isomorphic to the degree-zero target. This includes the full Tor-vanishing condition and is not reduced to a flat special case.',
'08QX':'All composable ring maps and all four arrows of the canonical distinguished triangle; the final shift applies to the whole first term. No finiteness or flatness assumption.',
'08RG':'Surjectivity A to B=A/I is restored from the explicit referenced theorem. Full E1 indexing, vanishing region, first and cotangent columns, exterior diagonal, both edge maps and the complete low-degree sequence are preserved. Symmetric powers are degreewise simplicial before normalized homology, not naive symmetric powers of cochain complexes.',
'08SF':'Both compatible localizations are specified; the target-localization tensor is ordinary because that localization is flat. No Noetherian assumption.'}
web={'0817':['turn740245868view0','22–41'],'08QQ':['turn740245868view1','23–30'],'08QX':['turn740245868view2','22–34'],'08RG':['turn305337504view0','22–28'],'08SF':['turn305337504view1','23–25']}
review5=['# Distinct review: integral approximation and cotangent operations','', 'Author: '+WHO+'.','Actual completion: '+NOW+'.','',
'PASS for exactly five known human occurrences under Condition3. The full5786-byte fragment, full7524-byte author review and all occurrence objects were read, as were all five complete original indexed statement blocks. Every original full-payload hash and every author-file hash was verified. The complete five official main pages were opened and their displayed statements/proofs or remark read. The first combined output truncated part of the author review; that entire review and the fragment ending were reopened, so no hidden text receives reading credit. Full indexed proof bodies were not separately reread merely because their hashes matched.','',
'Auxiliary sources actually read: 08QM square (turn969312658view0,17–19);086N full statement/proof (turn969312658view1,23–32);08PN definition (turn964468965view0,23–27);08RF full statement and published proof (turn964468965view1,22–71);08SG complete remark (turn964468965view2,22–25);entire92.4 section08PQ (turn681874233view0,17–87, with comments92–97). The two explicit omissions in the published Quillen/sign exposition remain omissions, not independently supplied proofs. The claimed derived identifications are established human results. Linked prerequisites beyond these actual reads are not recursively expanded.','',
'The0817 application already in05_henselian.tex uses only its first assertion; the full two-part statement is placed once with the existing proof retained and its citation changed to a local reference. The four cotangent results form a separate section in the derived chapter, with full notation preceding the Quillen computation. No auxiliary tag becomes a new occurrence.04TU stays held.','',
'| Occurrence | Actual primary read | Exact scope |','|---|---|---|']
for x in specs:
 t=x['eid'].split('-')[-1];review5.append('| '+x['eid']+' | '+x['primary_url']+'; '+str(web[t])+' | '+checks[t]+' |')
review5+=['','No new result, statement-blind reproof, human expert review or formal certificate is claimed. No result in this batch is added to NewFindings. The prior353 visual receipt and intermediate386 build are not reused for the new exact pair.','']
rp0=C/'PRINCIPAL_PARTS_0H94_A_DISTINCT_REVIEW.md';rp5=C/'KNOWN_COTANGENT5_DISTINCT_REVIEW.md'
for p,body in [(rp0,review0),(rp5,'\n'.join(review5))]:
 if p.exists():
  old_receipt=json.loads(p.with_suffix('.receipt.json').read_text())
  assert sha(p)==old_receipt['sha256'] and p.read_text()==body.replace(NOW,old_receipt['at'])
 else:
  p.write_text(body);p.chmod(0o444);dump(p.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'sha256':sha(p),'source_aware':True,'independent_reproof':False,'verdict':'PASS exact stated scope'})

frag=(P/'post_final/PRINCIPAL_PARTS_0H94_FRAGMENT.tex').read_text().replace(' etale',r" \'etale")
g=(G/'BATCH_04_COTANGENT_APPROXIMATION_V1.tex').read_text();split=g.index('\\subsection{Functorial operations')
approx=g[:split];cotangent='\\section{Cotangent complexes and Quillen homology}\n\\label{sec:known-cotangent-complexes}\n\\emph{Methods: polynomial resolutions, derived base change, transitivity,\nlocalization and the augmentation-ideal filtration.}\n\n'+g[split:]
staged={}
def stage(rel,content):
 p=R/rel;staged[rel]=(p.read_text() if p.exists() else '',content)
p=R/'chapters/06_natural_bundles.tex';old=p.read_text();anchor='\\section{Coordinate frames and natural bundles}';assert old.count(anchor)==1
stage('chapters/06_natural_bundles.tex',old.replace(anchor,frag+'\n'+anchor))
p=R/'chapters/05_known_limits.tex';stage('chapters/05_known_limits.tex',p.read_text()+'\n'+approx)
stage('chapters/08_known_cotangent.tex',cotangent)
p=R/'chapters/05_henselian.tex';old=p.read_text();anchor=r'By \citet[Tag~0817(1)]{Stacks}, its integral quasi-coherent';assert old.count(anchor)==1
stage('chapters/05_henselian.tex',old.replace(anchor,r'By Lemma~\ref{c2knowngeom:integral-algebra-colimit}(1), its integral quasi-coherent'))
p=R/'TOME.tex';old=p.read_text();anchor='\\chapter{Derived and divided-power constructions}\n';assert old.count(anchor)==1
stage('TOME.tex',old.replace(anchor,anchor+'\\input{chapters/08_known_cotangent.tex}\n'))
pattern=re.compile(r'\\begin\{(lemma|proposition|example|corollary)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(frag+g)};assert len(statements)==10
primary='example-principal-parts-literal-base';support=['proposition-principal-parts-literal-existence','example-principal-parts-literal-nonuniqueness','known-formally-etale-module-principal-parts','corollary-principal-parts-literal-domain']
for label in [primary]+support+[x['proposed_label'] for x in specs]:assert label in statements
for rel,(before,after) in staged.items():
 (R/rel).write_text(after);(C/('PRINCIPAL_COTANGENT_'+Path(rel).stem+'.diff')).write_text(difference(before,after,rel))

extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text());manifest=[];bindings=[]
date0=fs['sealed_at_utc'];dateg=json.loads((G/'BATCH_04_READ_ONLY_SEAL_V1.json').read_text())['actual_sealed_at_utc']
for item in [{'eid':'E:stacks:tag-0H94','proposed_label':primary,'primary_url':'https://stacks.math.columbia.edu/tag/0H94','primary_locator':'Lemma10.150.8, with explicit S-tensor repair;0H90,0H93,0H95'}]+specs:
 rid=item['eid'];tag=rid.split('-')[-1];label=item['proposed_label'];is0=tag=='0H94';review=rp0 if is0 else rp5
 chapter='06_natural_bundles.tex' if is0 else ('05_known_limits.tex' if tag=='0817' else '08_known_cotangent.tex')
 key='C2PrincipalRepair0H94' if is0 else 'C2KnownCotangent'+tag;assert key not in extra['sources']
 scope=('Literal principal-parts formula and finite-order uniqueness false; existence true. Complete counterexamples, corrected known S-tensor theorem and literal-domain corollary printed. '+', '.join(support)) if is0 else checks[tag]
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':item['primary_locator']+'; '+item['primary_url'],
 'actual_reader':WHO+(' and the separately recorded fresh0H94 worker' if is0 else '; '+SIGN+'; TOME_I_A; /root/fresh_full_boundary'),
 'actual_scope_read':scope,'access_boundary':'Exact bounded primary HTML reads and author chronology in '+str(review.relative_to(R))+'. No PDF-image or recursive-dependency claim.'}
 extra['sources'][key]=component;cluster='C2 exact principal repair:0H94' if is0 else 'C2 known COTANGENT:'+tag
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'false as stated, with the counterexamples and the corrected statement' if is0 else 'known-and-cited','checked_scope':statements[label],
 'relation_to_input':scope+' Exact occurrence and all supporting labels are in PRINCIPAL_REPAIR_COTANGENT_EXACT_BINDINGS.json.','proof_record':'chapters/'+chapter,'comparison_record':str(review.relative_to(R)),
 'credited_to':('Known repair: The Stacks Project Authors; counterexamples and full exposition: '+SIGN+'. No novelty or priority claim.' if is0 else 'The Stacks Project Authors. Known human result; distinct source-aware placement by '+WHO+'.'),
 'human_source_placement':('Whole counterexample disposition tier(d), known repair and components tier(a): ' if is0 else 'Tier(a): ')+component['locator'],
 'remaining_admission_work':'Exact occurrence admitted; current PDF pair and whole-volume gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,
 'recorded_at':NOW,'event_id':'C2:PRINCIPAL_COTANGENT:'+rid,'proof_sha256':sha(R/'chapters'/chapter),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'d' if is0 else 'a','placement_status':'Exact counterexample disposition with separately cited known repair.' if is0 else 'Exact known human statement, individually compared and cited.',
 'checked_scope':scope,'human_source_keys':key,'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),
 'whole_statement_search':'Bounded exact source comparison; no exhaustive priority claim.','evidence':str(review.relative_to(R))+'; records/C2_INTEGRATION/PRINCIPAL_REPAIR_COTANGENT_EXACT_BINDINGS.json',
 'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/PRINCIPAL_PARTS_0H94_ROOT_DISTINCT_REVIEW.md' if is0 else '../records/C2/KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch04/BATCH_04_SOURCE_AWARE_REVIEW_V1.md','printed_label':label})
 manifest.append([label,chapter,[cluster],[rid]])
 bindings.append({'row_id':rid,'printed_label':label,'supporting_labels':support if is0 else [],'statement':statements[label],'supporting_statements':{x:statements[x] for x in support} if is0 else {},
 'original_text_sha256':hashlib.sha256(raw[rid]['text'].encode()).hexdigest(),'statement_at':raw[rid]['statement_at'],'proof_at':raw[rid]['proof_at'],'scope':scope})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra);dump(C/'UNIT_MANIFEST_PRINCIPAL_REPAIR_COTANGENT.json',manifest)
rootreceipt=json.loads((R.parent/'records/C2/PRINCIPAL_PARTS_0H94_ROOT_DISTINCT_REVIEW.receipt.json').read_text())
events=[]
def event(label,when,actor,typ,outcome,scope,evidence,independence,links):
 events.append({'statement_id':label,'date':when,'who':SIGN+'; TOME_I_A; '+actor,'type':typ,'outcome':outcome,'scope':scope,'evidence':evidence,'independence':independence,'linked_statement_ids':';'.join(links)})
links0=[primary]+support
event(primary,date0,'fresh principal-parts0H94 worker','independent reconstruction','PASS split exact scope','Statement-only INITIAL before primary sources, FINAL before project target; false formula and uniqueness, true existence, full known repair and literal-domain formula.',str((P/'packet/FINAL.md').relative_to(R)),'Fresh reconstruction chronology sealed; same-model check, not human review.',links0)
event(primary,'2026-12-11T10:12:56.587415Z','fresh principal-parts0H94 worker','post-FINAL exact comparison','PASS exact supplied occurrence','Exact indexed row and complete derivative compared after FINAL; no additional occurrence.',str((P/'post_final/EXACT_COMPARISON.md').relative_to(R)),'Post-target source-aware comparison.',links0)
event(primary,rootreceipt['completed_at_utc'],'/root','distinct mathematical review','PASS split exact scope','Full INITIAL, FINAL and source log read; repaired theorem and both counterexamples checked. Derivative not yet part of this original root review.','../records/C2/PRINCIPAL_PARTS_0H94_ROOT_DISTINCT_REVIEW.md','Distinct source-aware review, not fresh blind reconstruction.',links0)
event(primary,json.loads(rp0.with_suffix('.receipt.json').read_text())['at'],'/root/integrate_tome_a','distinct proof and source review','PASS exact integrated scope','Full FINAL, derivative, source log, comparison and exact occurrence checked; all five mathematical units preserved, one original ID counted.',str(rp0.relative_to(R)),'Source-aware check; no separate blind proof or novelty claim.',links0)
links5=[x['proposed_label'] for x in specs]
event(links5[0],dateg,'/root/fresh_full_boundary','source and scope review','PASS exact known human scopes','Five exact occurrence statements and complete official published texts read; explicit omitted-verification limits.','../records/C2/KNOWN_STACKS_FOLLOWUP_GEOMETRY/batch04/BATCH_04_SOURCE_AWARE_REVIEW_V1.md','Condition3 source-aware placement, no independent proof.',links5)
event(links5[0],json.loads(rp5.with_suffix('.receipt.json').read_text())['at'],'/root/integrate_tome_a','distinct source and scope review','PASS exact known human scopes','All five statements, complete published primary texts and specified contexts read; original hashes and exact scope compared.',str(rp5.relative_to(R)),'Condition3 source-aware placement, no independent proof.',links5)
write(C/'PRINCIPAL_REPAIR_COTANGENT_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'PRINCIPAL_REPAIR_COTANGENT_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[391,239],'expected_after':[397,245],'new_inventory_rows':0,'new_occurrences':6,'new_units':6,'new_events':6,
 'all_source_payload_hashes_verified':True,'actual_initial_final_diff_recomputed':True,'bindings':bindings,'held04TU':'unchanged','new_findings_claimed':False,'pdf_gate':'pending exact new pair','whole_volume_complete':False})
print(json.dumps({'at':NOW,'expected_occurrences':397,'expected_units':245,'new_events':6,'review0_sha256':sha(rp0),'review5_sha256':sha(rp5)}))
