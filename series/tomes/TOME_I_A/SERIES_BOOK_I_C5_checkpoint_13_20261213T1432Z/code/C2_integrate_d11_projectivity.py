from pathlib import Path
import csv,json,re,hashlib,datetime,difflib
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION';P=C/'FRESH_D11_PROJECTIVITY_COMPARISON_CP07'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat();WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
D=R/'chapters/07_known_projectivity.tex';assert not D.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
assert sha(P/'FINAL.md')=='2f659f523bf4503e8985cb994b7dd31b14363e1984a9c1873fb9b3ae74253968'
assert json.loads((C/'CURRENT_STATE.json').read_text())['printed_occurrences']==351
ids=['E:DOSSIER_EGA_SGA:D11-51034','E:DOSSIER_EGA_SGA:MP-D11-3027'];labels=['c2d11:principal-projectivity','c2d11:source-locality']
csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:raw={r['eid']:r for r in csv.DictReader(f,delimiter='\t') if r['eid'] in ids}
assert len(raw)==2
iv,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv};assert all(not im[x]['status'] for x in ids)
frozen=(P/'comparison/PLACEMENT_ENGLISH.tex').read_text()
book=frozen.replace('\\paragraph{Projectivity on a principal open cover.}',r'\begin{proposition}[Projectivity on a principal open cover]\label{c2d11:principal-projectivity}')
book=book.replace('then $M$ is projective over $A$. This is the known','then $M$ is projective over $A$. No finite-generation or finite-presentation assumption on $M$ is required.\n\\end{proposition}\nThis is the known')
book=book.replace('\\paragraph{Source locality.}',r'\begin{proposition}[Source locality]\label{c2d11:source-locality}')
book=book.replace('need not be finite, principal, or affine. This is the known locality','need not be finite, principal, or affine. Together with Proposition~\\ref{c2d11:principal-projectivity}, this gives affirmative answers to both the module and the scheme-theoretic locality questions.\n\\end{proposition}\nThis is the known locality')
book=book.replace('The full re-derivations and the explicit comparison record are retained\nwith the research materials, without a claim of a new theorem.\n','')
book=book.replace('\\label{sec:c2-d11-projectivity-source-locality}\n','\\label{sec:c2-d11-projectivity-source-locality}\n\\emph{Methods: faithfully flat descent of projectivity, projective differentials and the torsor of infinitesimal lifts.}\n\n')
D.write_text(book)
bib=(P/'comparison/BIBLIOGRAPHY_ADDITION.bib').read_text()
bib=bib.replace('Exact statements and proofs read on 11 December 2026; companion locator','Companion locator').replace('  note = {Exact relevant statements and proofs read on 11 December 2026}\n','')
bib=bib.replace('. Exact extracted PDF text read; no new image collation','')
bib=bib.replace('Author attribution follows the supplied archival package; autograph, signature and handwriting not newly collated','Attribution follows the supplied archival package')
with (R/'TOME_references.bib').open('a') as f:f.write('\n'+bib)
tome=(R/'TOME.tex').read_text();anchor='\\input{chapters/07_lifting.tex}\n';assert tome.count(anchor)==1
(R/'TOME.tex').write_text(tome.replace(anchor,anchor+'\\input{chapters/07_known_projectivity.tex}\n'))
statements={m[0]:m[1].strip() for m in re.findall(r'\\begin\{proposition\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{proposition\}',book,re.S)};assert set(statements)==set(labels)
review=C/'D11_PROJECTIVITY_DISTINCT_REVIEW.md'
review.write_text('''# Distinct review of projectivity and scheme-theoretic formal smoothness

Author: '''+WHO+'''.
Actual completion: '''+NOW+'''.

## Verdict and actual reading

PASS for exactly D11-51034 and MP-D11-3027, as known human results under Condition 3. I read all 277 lines / 37,692 bytes of FINAL in two bounded complete returns, the complete source log, full post-FINAL comparison including the symmetric-algebra reverse reduction, the complete proposed placement and bibliography, and both complete original index payloads. An earlier oversized cat call returned only a context-truncation error and supplied no reading credit; the two bounded reads replaced that failed attempt. I read the full root mathematical review. I separately opened official Stacks 05A9, 05JQ and 02GZ and read the displayed proofs and statements used here: 05A9 lines22–30; 05JQ lines23–32; 02GZ definition and convention lines19–30, restriction and affine equivalence42–50, lifting proof53–72, and projective-differential/Hom-vanishing/locality75–104. The return also displayed111–114; no whole chapter or recursively expanded prerequisite reading is claimed.

## Mathematical checks

The arbitrary-module proof is valid: localization detects every kernel/cokernel on the finite cover; countably generated local projectives produce a countable presentation; the explicit finite-free sequence kills each relation; the dual-basis stabilization argument uses finite basis images. Its tensor step uses the image of I tensor N and right exactness, not false injectivity. Stable images yield a surjective difference map by the pro-zero quotient and a recursive correction, hence split the telescope. Fixed local direct-sum decompositions make the transfinite limit step valid. The alternative finite product ring is faithfully flat and each component module projective, so exact known Stacks05A9 applies without a finiteness hypothesis.

For source locality, nilpotent immersions preserve the underlying topological space; finite principal refinements are taken on each affine test, not imposed on the arbitrary source cover. Differentials on affine source pieces are projective by lifting square-zero derivations. Hom from an arbitrary projective is not assumed quasi-coherent: the finite Cech complex for a free source is a product of exact complexes, and the projective case is a direct summand. The derivation torsor therefore glues. The source-phase conormal construction correctly repairs the INITIAL A/L gap; its local sections split the conormal map, finite-cover projectivity gives a global retraction and p minus r(dp) supplies the algebra section. This is explicitly not retroactive INITIAL credit.

The two-chart nonaffine test has its uncancellable z^{-1} coefficient, so it distinguishes all-test global lifting from the affine-test convention. It is not a counterexample to the source-locality theorem. The post-comparison reverse implication via Sym_A(M), projective differentials, and augmentation is valid in arbitrary rank. Both full research derivations remain frozen in records; these known human results are printed as exact statements and citations, not new findings or new human proofs.

## Exact occurrence and historical scope

The complete D11-51034 record asks exactly finite principal-cover projectivity of an arbitrary module. The compound MP-D11-3027 repeats that module question and adds source locality. Its two clauses are printed at c2d11:principal-projectivity and c2d11:source-locality respectively; its primary label is the latter and explicitly refers to the former. No other D11 occurrence is admitted. The earlier reviewer normalization and historical question remain distinct. Existing normalized 2026 wording is not credited as a new discovery.

The exact historical convention/date/attribution comparison relies on the supplied letter and EGA reading documented in the sealed comparison and root review. I have not newly collated the autograph, source page images, or those entire volumes. The printed reference preserves the uncertain 27/22 August1967 date and archive attribution. The old Deligne1966 bibliography key is not reused. The new derivative removes operational reading/re-derivation prose while retaining scientific locators, the full requested mathematical scopes and historical qualification. No sealed source is changed.

## Technical boundary

The prior 329/179 pair retains only its own exact PDF/visual receipt. Source census after this addition is expected353/202; no build or all-page inspection of it has occurred. Original578 check events and dates remain unchanged. Whole volume remains incomplete.
''')
review.chmod(0o444)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text());manifest=[];bindings=[]
for rid,label in zip(ids,labels):
 cluster='C2 D11 projectivity and formal smoothness: '+rid.split(':')[-1];key='C2D11Projectivity' if label==labels[0] else 'C2D11FormalSmoothness'
 loc='Stacks Tags05A9,05JQ' if label==labels[0] else 'Stacks section02GZ, Lemmas37.11.8–10; EGAIV4,17.1.1–2 and17.1.6(i)'
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project; EGA IV4 for the historical convention.','locator':loc,'actual_reader':WHO+'; fresh D11 author and root, as separately sealed','actual_scope_read':'Distinct full FINAL and comparison; complete official Stacks statements/proofs identified in D11_PROJECTIVITY_DISTINCT_REVIEW.md. Historical EGA/letter readings are those of the sealed packet and root, not new autograph reading.','access_boundary':'No exhaustive priority search, autograph reading or whole-volume reading claimed.'};extra['sources'][key]=component
 relation='Complete original normalized claim matches arbitrary-module principal-cover descent.' if label==labels[0] else 'Compound occurrence: module clause at c2d11:principal-projectivity, formal-smoothness clause at c2d11:source-locality. Affine-test global lifting convention identified by the post-FINAL letter/EGA comparison; no all-test global claim.'
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known-and-cited','checked_scope':statements[label],'relation_to_input':relation,'proof_record':str(D.relative_to(R)),'comparison_record':str(review.relative_to(R)),'credited_to':'The Stacks Project Authors; Grothendieck EGA for the stated historical convention. Current known-result placement by '+WHO,'human_source_placement':'Tier(a): '+loc,'remaining_admission_work':'Exact two known occurrences admitted; technical PDF gates pending.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:D11_PROJECTIVITY:'+rid,'proof_sha256':sha(D),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Known human result; exact compound clauses explicitly mapped.','checked_scope':statements[label],'human_source_keys':key,'human_exact_locations':json.dumps({key:loc}),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact supplied index and primary Stacks statements compared; historical interpretation from sealed source-aware comparison.','evidence':str(review.relative_to(R)),'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/D11_PROJECTIVITY_POSTCOMPARISON_ROOT_REVIEW.json','printed_label':label})
 manifest.append([label,D.name,[cluster],[rid]]);bindings.append({'row_id':rid,'label':label,'supporting_labels':labels if label==labels[1] else [label],'original_text_sha256':hashlib.sha256(raw[rid]['text'].encode()).hexdigest(),'statement_at':raw[rid]['statement_at'],'statement':statements[label],'relation':relation})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(extra_path,extra);dump(C/'UNIT_MANIFEST_D11_PROJECTIVITY.json',manifest)
events=[]
for date,who,kind,evidence,scope in [('2026-12-11T09:35:18.658184Z','GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; fresh D11 projectivity checker','reconstruction and human-source check',str((P/'FINAL.md').relative_to(R)),'Full arbitrary-module and affine-test locality proofs; A/L equivalence added after primary-source reading, no retroactive INITIAL credit.'),(NOW,WHO,'distinct source and scope review',str(review.relative_to(R)),'Full FINAL, source log, complete comparison, exact two original payloads and primary Stacks statements/proofs read; known-result placement under Condition3.')]:
 events.append({'statement_id':labels[0],'date':date,'who':who,'type':kind,'outcome':'PASS exact two known human results','scope':scope,'evidence':evidence,'independence':'Independent derivation chronology only as sealed; known human results, no novelty or human-expert credit.','linked_statement_ids':';'.join(labels)})
write(C/'D11_PROJECTIVITY_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'D11_PROJECTIVITY_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'bindings':bindings,'source_census_before':[351,200],'expected_after':[353,202],'inventory_rows_added':0,'pdf_gate':'pending','chapter_sha256':sha(D),'review_sha256':sha(review),'FINAL_sha256':sha(P/'FINAL.md'),'old_events_preserved':578})
(C/'D11_PROJECTIVITY_EDITORIAL_DIFF.patch').write_text(''.join(difflib.unified_diff(frozen.splitlines(True),book.splitlines(True),fromfile='frozen placement',tofile=str(D.relative_to(R)))))
dump(C/'D11_PROJECTIVITY_DISTINCT_REVIEW.receipt.json',{'at':NOW,'review_sha256':sha(review),'chapter_sha256':sha(D),'web_refs':['turn617430488view0','turn617430488view1','turn617430488view2'],'source_aware':True,'human_known':True,'new_findings':False})
print(NOW,'353/202 source, PDF pending')
