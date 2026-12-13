#!/usr/bin/env python3
"""Admit the complete checked classification and both exact original aliases."""
from pathlib import Path
from datetime import datetime, timezone
import csv, difflib, hashlib, io, json, re, shutil
B=Path(__file__).resolve().parents[1]
S=B/'records/C3_S3_FOUR_INDEPENDENT'; P=S/'POST_SEAL'
R=B/'records/C3_S3_CLASSIFICATION_ADMISSION'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
at=datetime.now(timezone.utc).isoformat(); label='thm:seven-morphism-spheres'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t'); return z.fieldnames,list(z)
def save(p,data):
    if p.exists():
        q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    p.write_text(data)
def tsv(p,fields,rows):
    out=io.StringIO();w=csv.DictWriter(out,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);save(p,out.getvalue())
assert not R.exists()
assert sha(S/'SEAL.json')=='2af95745fe48f81e07062fa0464b0c6cf65a9b40e1c58a57d34d0344d30e73bb'
assert sha(P/'POST_SEAL_MANIFEST.json')=='58b63758cbe3daf3c5081f2eac8e24686a93f2c889af8f811c8baf460f2bba5f'
for base,name in [(S,'SEAL.json'),(P,'POST_SEAL_MANIFEST.json')]:
    seal=json.loads((base/name).read_text())
    for x in seal['payload']:
        q=base/x['file'];assert sha(q)==x['sha256'] and q.stat().st_size==x['bytes']
        assert q.stat().st_mode & 0o777 == 0o444
    assert (base/name).stat().st_mode & 0o777 == 0o444
assert sha(P/'seven_morphism_spheres.tex')=='52026221c422717b22ba5511f5a8458124e6e12bb48dab162236e996dd86f247'
assert sha(B/'records/C3_S3_FIRST_CODE_AUDIT/AUDIT_SEAL.json')=='406806eb7b45a7446c6d5ee9bd4dcc841de24d9a8d53ea9e1bd3d990dd98483d'
assert sha(B/'records/C3_S3_CANDIDATE_PRESENTATION/FINAL_RECEIPT.json')=='f9f1732f5ee0aa06f98d0885a3a5974f94fa1c2ec0f3161a204a1a24b3100151'
for folder,manifest in [('C3_S3_FIRST_CODE_AUDIT','SHA256SUMS'),('C3_S3_CANDIDATE_PRESENTATION','RECORD_SHA256SUMS'),('C3_S3_FIRST_PRESENTATION','RECORD_SHA256SUMS')]:
    q=B/'records'/folder
    for line in (q/manifest).read_text().splitlines():
        digest,rel=line.split(None,1);assert sha(q/rel.strip())==digest
candidate=(P/'seven_morphism_spheres.tex').read_text()
assert candidate.count('\\begin{theorem}')==1 and candidate.count('\\begin{proof}')==1
assert candidate.index('\\label{sec:seven-morphism-spheres-end}')>candidate.index('\\end{proof}')
context=(B/'records/C3_SWEENEY_FINDINGS_ADMISSION/SOURCE_CONVENTIONS.tex').read_text()
assert sha(B/'records/C3_SWEENEY_FINDINGS_ADMISSION/SOURCE_CONVENTIONS.tex')=='4591a1af586c3af3a0e10c67d9a067640242caf6602a2940ac45b5d426416f4a'
needle='\\begin{theorem}[The four seven-morphism sphere categories]'
assert candidate.count(needle)==1
fragment=candidate.replace(needle,'\\label{par:sweeney-source-conventions}\n'+context+'\n'+needle)
body=re.search(r'\\label\{thm:seven-morphism-spheres\}\s*(.*?)\\end\{theorem\}',candidate,re.S).group(1).strip()
body=' '.join(body.split())
fs,rows=read(B/'INVENTORY.tsv'); ef,events=read(B/'CHECK_EVENTS.tsv');pf,prov=read(B/'PROVENANCE.tsv')
tf,tiers=read(B/'SOURCE_TIERS.tsv');mf,methods=read(B/'METHOD_CREDITS.tsv')
assert sha(B/'INVENTORY.tsv')=='d564f66f9e5f78f234f4ab2dca1e57fd21965168bb863d29e8e4a2b1aa692243'
selected=[x for x in rows if x['row_id'] in {'B-01157','B-01210'}]
assert len(selected)==2 and all(not x['status'] for x in selected)
assert not any(x['printed_label']==label for x in rows)
aux=(B/'records/C3_RUNTIME/builds/c3_production_15/source/TOME.aux').read_text()
labels=['prop:four-object-sphere','cor:four-object-integral-chains','thm:finite-sphere-minima','lem:seven-element-sphere','prop:fg-computation']
numbers={k:re.search(r'\\newlabel\{'+re.escape(k)+r'\}\{\{([^}]+)\}',aux).group(1) for k in labels}
assert numbers=={'prop:four-object-sphere':'1.9','cor:four-object-integral-chains':'1.10','thm:finite-sphere-minima':'6.8','lem:seven-element-sphere':'4.23','prop:fg-computation':'4.243'}
reason=r'The minimal-ideal factorization and two integral dimension shifts give an all-degree criterion over a rank-three quotient ring. Its character products force exactly \(P,P^{\mathrm{op}},Q,Q^{\mathrm{op}}\), with distinct intrinsic invariants. Retract and strongly connected reductions cover the other categories; complete typed composition enumeration and exact normalized boundaries exclude every remaining multiobject category. The separate audit reproduces the complete \(1363\)-table set and all Betti pairs. Finite-range homology is used only for the negative exclusion, not to infer the positive homotopy types.'
composite=r'The parallel-pair category has \(4\) arrows and type \(S^1\). The specified category \(Z\) of XII Appendix manuscript pp.10--11 has \(4\) objects, \(10\) arrows and \(BZ\cong S^2\), with \(\pi_1(BZ)=1\), \(\pi_2(BZ)\cong\mathbb Z\), and no retraction onto its parallel-pair subcategory. The minimum arrow counts for \(S^1,S^2,S^3\), identities included, are \(4,5,7\); at seven arrows the \(S^3\) models are exactly \(P,P^{\mathrm{op}},Q,Q^{\mathrm{op}}\) in Theorem~\ref{thm:seven-morphism-spheres}.'
diff=[]
for old in selected:
    new=old.copy();new.update(statement=composite if old['row_id']=='B-01157' else body,
        place='Chapters 1, 4 and 6; Proposition 1.9, Corollary 1.10, Theorems 4.244 and 6.8' if old['row_id']=='B-01157' else 'Chapter 4, Theorem 4.244, Seven arrows and the three-sphere',
        printed_label=label,status='proved',
        checks='Immutable statement-only FIRST, complete post-seal source comparison, full root mathematical review, exact primary citations and separate code audit. The original complete composite or classification scope is retained. Records: C3_S3_FOUR_INDEPENDENT, C3_S3_FIRST_CODE_AUDIT, C3_S3_FIRST_ROOT_REVIEW and C3_S3_CLASSIFICATION_ADMISSION.',
        credited_to='Human inputs have exact names, statements and locators in PROVENANCE.tsv. Inherited FINMON classification and present independent proof/verification are separately credited as AI work; no historical novelty claim.',
        reason=reason+(r' The other clauses retain the complete previously printed circle, four-object sphere, integral-chain and minimum-count proofs; source notation \(\pi_1=0\) is the same trivial group written here as \(\pi_1=1\).' if old['row_id']=='B-01157' else ''),
        processing_state='Individually adjudicated; full proof integrated. Fresh matching main production is tracked separately.',
        source_title='Small sphere categories and their exact minima' if old['row_id']=='B-01157' else 'The four seven-morphism sphere categories',
        printed_components='prop:four-object-sphere;cor:four-object-integral-chains;thm:finite-sphere-minima;'+label if old['row_id']=='B-01157' else label)
    diff.append(dict(before=old,after=new));rows[rows.index(old)]=new
printed={k:'' for k in fs};printed.update(row_id='B-PRINTED-C3-S3-CLASSIFICATION-1',source='printed statement',source_id=label,kind='theorem',statement=body,
    place='Chapter 4, Theorem 4.244',printed_label=label,status='proved',
    checks='Complete statement-only FIRST sealed before comparison; full root proof and code read; separate exact replay and independently written enumeration/boundaries; complete source comparison and primary-input verification. Admission receipts retain exact scopes.',
    credited_to='Human standard inputs and the known positive model retain their precise credits. The exhaustive proof and current verification are separately recorded AI contributions.',reason=reason,
    processing_state='Full proof admitted; fresh main production required.',source_title='The four seven-morphism sphere categories',printed_components=label)
rows.append(printed)
for old in selected:
    events.append(dict(statement_id=old['row_id'],date=at,who=ATTR+'; root',type='targeted proof and source-status check',outcome='Exact complete original assertion compared with all required printed proofs and the full new classification. Every positive model, ordinary isomorphism distinction and multiobject exclusion checked. The composite source retains all circle, sphere and minimum clauses. No human or proof-assistant verification claimed. Evidence: records/C3_S3_CLASSIFICATION_ADMISSION.',original_statement_id=old['source_id']))
events.extend([
    dict(statement_id=label,date='2026-12-12T10:53:49.578188Z',who=ATTR+'; s3_four_independent',type='independent reproof',outcome='Complete statement-only first derivation and five programs sealed before source/project comparison. Analytic all-degree monoid proof and exhaustive directed-category coverage. FIRST SHA256 f1560e25313cb72e698da6611c80367c4234953132fed6cc19c00664a9b82b49. Standard human inputs were identified and checked after the seal.',original_statement_id=''),
    dict(statement_id=label,date='2026-12-12T11:10:01.583177+00:00',who=ATTR+'; s3_first_code_audit',type='targeted proof check and exact computation',outcome=r'Post-FIRST audit, not a second blind derivation. All five programs replayed; a different labeled-monoid implementation gives exactly the same \(1363\) category tables and all exact Betti pairs. Sparse integer boundaries and all \(5452\) ranks checked. Broader monoid loop checks \(614656\) assignments. Audit seal and precise exposure are retained.',original_statement_id=''),
    dict(statement_id=label,date=at,who=ATTR+'; root',type='targeted proof check',outcome='Entire FIRST and original code, entire later mathematical candidate, complete comparison and complete code-audit report read. Minimal-corner group factorization, change-of-rings endpoint, all-degree resolution, all category reductions and enumeration coverage checked. Final presentation-only differences and exact primary inputs checked. Root had prior source exposure; no new root blind derivation or root rerun of the separate auditor implementation claimed.',original_statement_id='')])
st='Theorem 4.244 (The four seven-morphism sphere categories) ['+label+']'
common=dict(statement=st,checked_by=ATTR+'; s3_four_independent and root at their recorded primary scopes',checked_at=at)
prov.append(dict(common,role='uses',names='Dennis Sweeney',sources='Homotopy Types of Small Semigroups, arXiv:2502.05276v1 (7 February 2025) and v2 (13 June 2026)',locators='v1 Definition 2.3 p.4 and Example 8.2 pp.13–14; v2 Section 2.1 p.4 and Section 2.3 Proposition 2.2/Corollary 2.3 p.6.',new_and_whose='The known positive model is credited to the source. Finite minimal-ideal structure is credited there to Suschkewitsch and Rees, and the local-coefficient input to Nunes; those original papers were not newly read. The four-class classification is not attributed to this example.',read='Both model workers directly read the exact v1 and v2 loci after the first seal. Root additionally checked the primary PDF images for the three v2 corrections. No whole-paper audit claimed.'))
prov.append(dict(common,role='uses',names='Allen Hatcher',sources='Algebraic Topology, Cambridge University Press, 2002',locators='Theorem 4.32 pp.366–367; Corollary 4.33 pp.367–368.',new_and_whose='Hurewicz and the simply connected homological Whitehead theorem are the imported human topological inputs.',read='Both workers directly read the statements and their complete displayed proofs at these loci.'))
prov.append(dict(common,role='uses',names='Daniel Quillen',sources='Higher Algebraic K-Theory I, Lecture Notes in Mathematics 341 (1973), pp.85–147',locators='Theorem A, book p.93; scan p.85, including the comma-category definition.',new_and_whose='The human comma-contractibility theorem is used for deleting a retract object.',read='Both workers directly read the definition and full statement; no fresh full-proof reading of Theorem A in this phase is claimed.'))
prov.append(dict(common,role='idea',names='Zbigniew Fiedorowicz',sources='A counterexample to a conjecture of D. McDuff, Algebraic & Geometric Topology 2 (2002), pp.33–35',locators='Lemma and its projective-resolution proof, pp.33–34.',new_and_whose='The rectangular-band-plus-identity sphere example supplies the explicitly credited precedent.',read='Root read the entire official three-page publisher PDF output; the first author read the previously checked printed coverage and received the exact root scope.'))
prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Inherited FINMON four-class statement and direct model resolutions, independently derived and expanded by '+ATTR+'; s3_four_independent. Exact separate code audit by s3_first_code_audit and exposed root mathematical checks. The analytic rank-three extension classification and complete categorical coverage are the recorded contributions; no historical novelty or priority claim.',read='All source-exposure boundaries, immutable first proof, later source comparison, program versions and exact checks are preserved in the admission packet.'))
assert all(not re.search(r'GPT|OpenAI|ChatGPT|Claude',r['names']+' '+r['sources']+' '+r['locators']) for r in prov[-5:])
tiers.append(dict(printed_label=label,tier='a',scope=r'Exact classification of all seven-morphism categories with classifying space \(S^3\).',human_inputs_access='Exact Sweeney, Hatcher and Quillen inputs read; root directly read Fiedorowicz. Mediated Rees/Suschkewitsch/Nunes credit is explicit.',basis='Complete analytic proof plus a finite computation with proved coverage, exact arithmetic and a separately written table-set audit.',search_record='Bounded exact primary-source checking; no wide priority search or human verification claimed.'))
methods.append(dict(label=label,precedent='Dennis Sweeney; Zbigniew Fiedorowicz; Daniel Quillen; Allen Hatcher',locator='Sweeney v1 Example 8.2 and v2 Sections 2.1/2.3; Fiedorowicz2002 Lemma; Quillen A; Hatcher 4.32/4.33.',method='Finite minimal-ideal factorization, integral dimension shifts and rank-three character algebra, retract/comma reductions, complete typed category enumeration and normalized exact chains.',status='Complete checked classification with explicit known inputs and independent computational audit.'))
master=(B/'TOME.tex').read_text();insert='\\input{chapters/finite_computation}\n';assert master.count(insert)==1
master=master.replace(insert,insert+'\\input{chapters/seven_morphism_spheres}\n')
toc='\\tableofcontents';assert master.count(toc)==1
master=master.replace(toc,r'''At the seven-arrow bound, Theorem~\ref{thm:seven-morphism-spheres}
(p.~\pageref{thm:seven-morphism-spheres}) classifies all four categorical
models of the three-sphere, with the complete monoid proof and an exhaustive
exact exclusion of categories having several objects.

'''+toc)
status_path=B/'code/build_statement_status.py';status=status_path.read_text();marker='\n"""\n\ndef read(path):';assert status.count(marker)==1
status=status.replace(marker,'\n'+label+'|o|Inherited FINMON classification independently proved with a full minimal-ideal and quotient-ring argument and a covered finite multiobject exclusion. Exact separate code audit and primary inputs are recorded; no historical novelty claim.'+marker)
orig=[x for x in rows if x['source']=='index'];opened=lambda x:any(v in x['status'].lower() for v in ['open','partial'])
counts=dict(determinate=sum(bool(x['status']) and not opened(x) for x in orig),open_or_partial=sum(opened(x) for x in orig),pending=sum(not x['status'] for x in orig),numbered=sum(x['source'] not in ('index','idea') and x['printed_label']!='not printed' and bool(x['status']) for x in rows),findings=len(read(B/'SOURCE_FINDINGS.tsv')[1]))
assert counts==dict(determinate=2985,open_or_partial=28,pending=1610,numbered=1785,findings=44),counts
dest=B/'chapters/seven_morphism_spheres.tex';assert not dest.exists()
R.mkdir();(R/'before').mkdir()
for p,fields,data in [(B/'INVENTORY.tsv',fs,rows),(B/'CHECK_EVENTS.tsv',ef,events),(B/'PROVENANCE.tsv',pf,prov),(B/'SOURCE_TIERS.tsv',tf,tiers),(B/'METHOD_CREDITS.tsv',mf,methods)]:tsv(p,fields,data)
for p,data in [(dest,fragment),(B/'TOME.tex',master),(status_path,status)]:save(p,data)
(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2,ensure_ascii=False)+'\n')
(R/'CANDIDATE_TO_CORE.diff').write_text(''.join(difflib.unified_diff(candidate.splitlines(True),fragment.splitlines(True),fromfile='sealed candidate',tofile='admitted chapter with checked source conventions')))
for name in ['ROOT_REVIEW.tex','FIRST_REVIEW_RECEIPT.json']:shutil.copy2(B/'records/C3_S3_FIRST_ROOT_REVIEW'/name,R/name)
root_final=dict(at_utc=at,checked_by=ATTR+'; root',first_review='FIRST_REVIEW_RECEIPT.json',full_mathematical_review='ROOT_REVIEW.tex',
    final_candidate_delta='The only post-checkpoint08 candidate changes are proof-paragraph initialization and removal of one redundant empty heading. Exact diff read; all mathematics, code and citations unchanged.',
    primary_followup='Root directly read official Sweeney v1 PDF pages 4,13,14, including exact Definition2.3 and Example8.2 proof, and the explicit model relabeling. Earlier root Hatcher/Quillen/Sweeneyv2/Fiedorowicz scopes are preserved.',
    complete_postseal_comparison_sha256=sha(P/'COMPARISON.tex'),candidate_sha256=sha(P/'seven_morphism_spheres.tex'),
    postseal_manifest_sha256=sha(P/'POST_SEAL_MANIFEST.json'),code_audit_sha256=sha(B/'records/C3_S3_FIRST_CODE_AUDIT/AUDIT.tex'),
    core_difference='Only the separately checked source-conventions paragraph and its unnumbered label were added to the sealed candidate.',
    underlying_existing_composite_proofs='Complete printed sphere/integral-chain/minimum proofs were read in the bounded source reconciliation and root review at their separately recorded times; this admission does not claim another fresh read of every old page.',
    human_review=False,new_blind_root_derivation=False)
(R/'ROOT_FINAL_READ.json').write_text(json.dumps(root_final,indent=2)+'\n')
gates=r'''
## The four seven-morphism sphere categories — Theorem 4.244

| Gate | Decision and evidence |
|---|---|
| Human provenance | The known positive model, finite-ideal account, bar--Tor input, comma theorem, Hurewicz and homological Whitehead retain their exact human sources and bounded read scopes. |
| Use | The formerly missing final clause of the original sphere-model entry is now supplied at its full ordinary-category scope. |
| Decisive argument | The integral rank-three quotient forces exactly two extension forms and their opposites; every remaining multiobject case is reduced to a covered finite list with no required homology survivor. |
| Check | Immutable statement-only FIRST; complete later source comparison and root review; separate exact replay and independently written table-set/boundary audit. No human or proof-assistant certificate is asserted. |
| Scope | Seven morphisms including identities; ordinary isomorphism, with opposites kept distinct; all categories, including multiple objects. Positive homotopy types follow from all-degree integral resolutions, not finite-range ranks. |
| Length and placement | One complete theorem at the actual end of Chapter 4 preserves all earlier formal numbers. Auxiliary arguments remain inside its full proof. |
| Reader access | Exact complete programs, dependencies, command order and deterministic result hashes accompany the mathematical coverage proof. The code links are relative to the distributed tome folder. |
'''
save(B/'GATES.md',(B/'GATES.md').read_text()+gates)
save(B/'NOTATION.md',(B/'NOTATION.md').read_text()+r'''
### Seven-morphism classification

In Theorem 4.244, \(0\) labels the identity in the two displayed multiplication tables; ordinary proof notation uses \(1\) for that identity. In the quotient ring \(A=\mathbb ZM/\mathbb ZI\), \(0\) denotes additive zero. Table rows multiply columns; opposites are transposed. Category counts include identities, and accepted-table census counts are not counts of category-isomorphism classes.
''')
save(B/'DECISIVE_STEPS.md',(B/'DECISIVE_STEPS.md').read_text()+r'''
### Four seven-morphism sphere categories

The endpoint of the second dimension shift uses \(eR\otimes_R\mathbb Z_\chi=0\). The projective ideal factorization justifies change of rings. Integral surjectivity of \(\delta\), not rational surjectivity alone, is required. Vanishing \(d_2\) supplies a projective resolution in all degrees. The multiobject computation is a necessary-condition exclusion and its complete coverage is proved before the numerical output is used. A second implementation agrees on the entire category-table set.
''')
block=f'''## C3 current state — {at}

The complete four-class seven-morphism sphere theorem is integrated at the end of Chapter 4, expected number 4.244; its compiled number will be checked in the fresh production. Both original entries B-01157 and B-01210 are proved at full scope. The original inventory has {counts['determinate']} determinate, {counts['open_or_partial']} open or partial, and {counts['pending']} pending entries out of 4,623. There are {counts['numbered']} numbered statements plus three registered open discussions; 55 of 106 ideas are placed; {counts['findings']} source findings have matching appendix fields.

The immutable first derivation, complete post-seal comparison, full root proof review and separate code audit are preserved. The two independent category implementations agree on all 1,363 accepted tables and every relevant Betti pair. The positive models have all-degree integral proofs. Human inputs and the known positive model have precise source credits; no human verification or historical priority claim is made.

Fresh matching main production is required for the new chapter and source corrections. Production07 remains the accepted historical pair, at 2,092 and 2,119 pages. The separate 15-page FIRST and 11-page final candidate companions have their own exact source/layout seals. The unchanged completion gate last reported six unresolved inventory-field problems after the page-link repair; the tome is INCOMPLETE. Tome A remains unopened. The next checkpoint is 12:03:51 UTC and the next formal review 12:18:51 UTC. Earlier blocks below are historical.

'''
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
    p=B/name
    if p.exists():save(p,block+p.read_text())
receipt=dict(at_utc=at,attribution=ATTR,source_rows=[x['row_id'] for x in selected],printed_labels=[label],numbered_added=1,chapter_number_range='4.244',counts=counts,
    scope='Complete ordinary-category classification at seven morphisms, plus the full original composite sphere assertion; no restricted-census substitution.',
    first_proof_sha256=sha(S/'FIRST.tex'),postseal_packet_sha256=sha(P/'POST_SEAL_MANIFEST.json'),candidate_sha256=sha(P/'seven_morphism_spheres.tex'),
    core_source_path='chapters/seven_morphism_spheres.tex',core_source_sha256=sha(dest),inventory_sha256=sha(B/'INVENTORY.tsv'),
    context_paragraph_label='par:sweeney-source-conventions',source_findings=['C3-SF-SWEENEY-001','C3-SF-SWEENEY-002','C3-SF-SWEENEY-003'],
    production='Fresh matching main build and page review required.',human_review=False)
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with p.open('a') as f:f.write('\n## C3 seven-morphism classification admitted — '+at+'\n\n'+block+'\n')
(R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in sorted(R.rglob('*')) if p.is_file()))
print(json.dumps(receipt,indent=2))
