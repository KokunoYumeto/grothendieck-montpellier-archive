#!/usr/bin/env python3
"""Admit the checked finite-computation proposition without renumbering old results."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re,shutil
B=Path(__file__).resolve().parents[1]
S=B/'records/C3_FINITE_COMPUTATION_INDEPENDENT'
R=B/'records/C3_FINITE_COMPUTATION_ADMISSION'
A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
N=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:z=csv.DictReader(f,delimiter='\t');return z.fieldnames,list(z)
def save(p,data):
 if p.exists():
  q=R/'before'/p.relative_to(B);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 p.write_text(data)
def tsv(p,fields,rows):
 import io
 out=io.StringIO();z=csv.DictWriter(out,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows);save(p,out.getvalue())
assert not R.exists()
for sealname in ['FIRST_SEAL.json','POSTSEAL_PACKET_SEAL.json']:
 seal=json.loads((S/sealname).read_text())
 for name,x in seal['files'].items():assert sha(S/name)==x['sha256'] and (S/name).stat().st_size==x['bytes']
assert sha(S/'PUBLICATION_PROPOSITION.tex')=='a6efd761ee2f6e272afb92fe942caf9f3adc94dfd686ee9afdba5e42a852e972'
assert sha(S/'FIRST.tex')=='80fc033f7dc213e33d2d1c66028b2024028c38e1bed01027c52b6ffb1f9856d9'
assert sha(S/'POSTSEAL_PACKET_SEAL.json')=='df326800f9ce59847e0e92631b0f877be09c002de458a774f589db5716290e9b'
fragment=(S/'PUBLICATION_PROPOSITION.tex').read_text();label='prop:fg-computation';dest=B/'chapters/finite_computation.tex';assert not dest.exists()
assert fragment.count('\\begin{proposition}')==1 and fragment.count('\\begin{proof}')==1
body=re.search(r'\\label\{prop:fg-computation\}\s*(.*?)\\end\{proposition\}',fragment,re.S).group(1).strip()
body=' '.join(body.split())
fs,rows=read(B/'INVENTORY.tsv'); ef,events=read(B/'CHECK_EVENTS.tsv');pf,prov=read(B/'PROVENANCE.tsv');tf,tiers=read(B/'SOURCE_TIERS.tsv');mf,methods=read(B/'METHOD_CREDITS.tsv')
selected=[r for r in rows if r['row_id'] in {'B-01136','B-01159'}];assert len(selected)==2 and all(not r['status'] for r in selected)
assert not any(r['printed_label']==label for r in rows)
diff=[]
for old in selected:
 new=old.copy();new.update(statement=body,place='Chapter4, Proposition4.243, Finite computations',printed_label=label,status='proved',checks='Complete statement-only FIRST sealed before comparison; full publication proof, full post-seal comparison and exact original assertions checked by root. Exact Adian theorem and Hatcher inputs read at their recorded scopes. See records/C3_FINITE_COMPUTATION_ROOT and C3_FINITE_COMPUTATION_INDEPENDENT.',credited_to='Human inputs: S. I. Adian and Allen Hatcher; precise statements and locators in PROVENANCE.tsv. Inherited FINMON reduction expanded and independently derived in this session.',reason=r'Finite normalized nerve matrices through degree $n+1$ and compatible integral kernel coordinates compute $H_n$; a spanning tree and composition triangles give $\pi_1$. An explicit finite simplicial model and its face poset reduce finite-presentation triviality to connected finite posets, using Adian Theorem1. No algorithm for all homotopy questions is inferred.',processing_state='Individually adjudicated and full proof printed; production tracked separately.',source_title='Finite computations and an undecidable question',printed_components=label)
 diff.append({'before':old,'after':new});rows[rows.index(old)]=new
new={k:'' for k in fs};new.update(row_id='B-PRINTED-C3-COMPUTATION-1',source='printed statement',source_id=label,kind='proposition',statement=body,place='Chapter4, Proposition4.243',printed_label=label,status='proved',checks='Independent statement-only FIRST, complete subsequent comparison and full root check; exact source and proof hashes in records/C3_FINITE_COMPUTATION_ADMISSION.',credited_to='Human theorem inputs in PROVENANCE.tsv; explicit effective assembly and checks recorded separately.',reason=diff[0]['after']['reason'],processing_state='Admitted mathematical scope; matching production required.',source_title='Finite computations and an undecidable question',printed_components=label);rows.append(new)
for old in selected:events.append(dict(statement_id=old['row_id'],date=N,who=A+'; root',type='targeted proof and source-status check',outcome='Exact original assertion and full independent derivation, publication proof and post-seal comparison read. Integral kernel, path composition convention, finite triangulated mapping-cylinder construction, face poset and cited Adian input checked. No human review or claim to reprove the undecidability theorem. Evidence: records/C3_FINITE_COMPUTATION_ADMISSION.',original_statement_id=old['source_id']))
events.append(dict(statement_id=label,date='2026-12-12T09:55:44.695366Z',who=A+'; finite_computation_independent',type='independent reproof',outcome='Complete statement-only FIRST sealed before all project/source comparison; standard human realization, cellular and Adian inputs explicitly invoked. FIRST.tex SHA25680fc033f7dc213e33d2d1c66028b2024028c38e1bed01027c52b6ffb1f9856d9. No formal certificate or proof of Adian theorem claimed.',original_statement_id=''))
events.append(dict(statement_id=label,date=N,who=A+'; root',type='targeted proof check',outcome='Complete first proof, full publication proof and complete post-seal comparison checked; primary source scopes verified. Empty category, chosen component, degenerate composite faces and repeated/backtracking relators retained. Exact receipts in C3_FINITE_COMPUTATION_ROOT and C3_FINITE_COMPUTATION_ADMISSION.',original_statement_id=''))
st='Proposition4.243 (Finite computations and an undecidable question) ['+label+']'
common=dict(statement=st,read='Used primary statements and displayed proofs at the exact recorded loci read by finite_computation_independent and root after the independent seal. The long Adian supporting construction and full Hatcher book were not newly verified.',checked_by=A+'; finite_computation_independent and root at their separately recorded scopes',checked_at=N)
prov.append(dict(common,role='uses',names='Sergei I. Adian',sources='Unsolvability of Some Algorithmic Problems in the Theory of Groups, Proceedings of the Moscow Mathematical Society6(1957),231–298; English translation by Carl-Fredrik Nyberg-Brodda in The Adian–Rabin Theorem, arXiv:2208.08560v3,23October2024',locators='Theorem1, English translation pp.13 and73; preceding triviality paragraph on p.73.',new_and_whose='The human undecidability theorem is invoked at the trivial fixed group. Its long supporting construction is not reproved here.'))
prov.append(dict(common,role='uses',names='Allen Hatcher',sources='Algebraic Topology, Cambridge University Press,2002',locators='PropositionA.19 pp.537–538; Theorem2.35 pp.139–140; Proposition1.26(a)–(c) p.50; Proposition1A.2 p.84.',new_and_whose='The cited human realization, cellular-homology, graph and cell-attachment theorems are used.'))
prov.append(dict(common,role='new',names='',sources='',locators='',new_and_whose='Explicit effective reduction and finite category algorithm exposition by '+A+'; finite_computation_independent, with exposed root checks. The inherited FINMON argument and earlier independent_finmon_global record remain credited as earlier AI assembly. No historical novelty or priority claim.'))
assert all(not re.search(r'GPT|OpenAI|ChatGPT|Claude',r['names']+' '+r['sources']+' '+r['locators']) for r in prov[-3:])
tiers.append(dict(printed_label=label,tier='a',scope='Finite homology and fundamental-group presentation algorithms; undecidability already on finite posets.',human_inputs_access='a. Adian Theorem1, translation pp.13,73; Hatcher PropositionA.19, Theorem2.35, Propositions1.26 and1A.2.',basis='Exact used human statements personally read; explicit effective reduction checked in full.',search_record='Bounded exact primary-source comparison; no wide priority search claimed.'))
methods.append(dict(label=label,precedent='Sergei I. Adian; Allen Hatcher',locator='Adian translated Theorem1 pp.13,73; Hatcher A.19,2.35,1.26,1A.2.',method='Normalized nerve matrices, integral kernel Smith coordinates, spanning-tree relations, finite triangulated mapping cylinders and face poset.',status='Complete checked effective assembly with explicit human undecidability input.'))
master=(B/'TOME.tex').read_text();needle='\\input{chapters/path_localization}\n';assert master.count(needle)==1
assert '\\newlabel{thm:vii-cubes}{{4.242}' in (B/'records/C3_RUNTIME/builds/c3_production_12/source/TOME.aux').read_text()
master=master.replace(needle,needle+'\\input{chapters/finite_computation}\n')
needle='\\tableofcontents';assert master.count(needle)==1
master=master.replace(needle,r'''Finite category tables permit exact homology in each specified degree and
finite presentations of fundamental groups. Proposition~\ref{prop:fg-computation}
(p.~\pageref{prop:fg-computation}) gives the algorithms and the effective
finite-poset reduction proving that fundamental-group triviality remains undecidable.

'''+needle)
sp=B/'code/build_statement_status.py';status=sp.read_text();needle='\n"""\n\ndef read(path):';assert status.count(needle)==1
status=status.replace(needle,'\n'+label+'|o|The standard homology and presentation algorithms and Adian undecidability input are assembled with an explicit effective triangulated mapping-cylinder and face-poset reduction. Inherited and current AI assembly, with no novelty claim; human theorem inputs retain exact credits.'+needle)
bib=(B/'TOME_references.bib').read_text();assert 'Adian1957Translated,' not in bib;bib+='\n'+(S/'BIB_ADDITIONS.bib').read_text()
orig=[r for r in rows if r['source']=='index'];op=lambda r:any(s in r['status'].lower() for s in ('open','partial'))
counts=dict(determinate=sum(bool(r['status']) and not op(r) for r in orig),open_or_partial=sum(op(r) for r in orig),pending=sum(not r['status'] for r in orig),numbered=sum(r['source'] not in ('index','idea') and r['printed_label']!='not printed' and bool(r['status']) for r in rows))
assert counts==dict(determinate=2974,open_or_partial=28,pending=1621,numbered=1784),counts
R.mkdir();(R/'before').mkdir()
for p,fields,rs in [(B/'INVENTORY.tsv',fs,rows),(B/'CHECK_EVENTS.tsv',ef,events),(B/'PROVENANCE.tsv',pf,prov),(B/'SOURCE_TIERS.tsv',tf,tiers),(B/'METHOD_CREDITS.tsv',mf,methods)]:tsv(p,fields,rs)
for p,text in [(dest,fragment),(B/'TOME.tex',master),(B/'TOME_references.bib',bib),(sp,status)]:save(p,text)
gates=r'''
## Chapter4 finite-computation extension — Proposition4.243

This record concerns only the new complete end section; earlier Chapter4 checks retain their original scope.

| Gate | Decision and evidence |
|---|---|
| 0. Human provenance | Adian's exact trivial fixed-group theorem and Hatcher's realization, cellular, graph and attachment inputs are cited at inspected loci. Effective integer Smith reduction is the named standard algebraic algorithm. |
| 1. Use | Finite category tables give every requested integral homology group and a finite fundamental-group presentation, while the precise decision boundary is proved. |
| 2. Idea | Enumerate only through the requested degree plus one; preserve an integral kernel basis; replace each presentation relator by explicit finite mapping-cylinder strips and a cone. |
| 3. Decisive test | The immutable statement-only FIRST precedes all candidate/source exposure. Complete root checks verify the kernel coordinates and all strip intersections, including repeated or backtracking words. Finite tests support bookkeeping only. |
| 4. Scope | Finitely many morphisms including identities; arbitrary nonnegative degree; chosen component for the fundamental group; empty-category homology; nonempty connected finite posets for undecidability. |
| 5. Closest work | The result assembles classical algorithms and the exact cited Adian theorem. The inherited FINMON construction is separately credited; no novelty search or priority claim is made. |
| 6. Usability | A single English proposition states all three assertions and the input conventions. Its complete proof gives the actual matrices, relations, triangle lists and poset tables. |
| 7. Length | One proposition in a new source file at the actual end of Chapter4 preserves every previous number. No long proof of the imported undecidability theorem is repeated. |
| 8. Reader cost | The displayed construction is self-contained relative to its named standard inputs. The first, comparison and acquisition records remain outside the reader text; matching PDF production is a separate check. |
'''
save(B/'GATES.md',(B/'GATES.md').read_text()+gates)
save(B/'NOTATION.md',(B/'NOTATION.md').read_text()+r'''
### Finite-computation conventions

In Proposition4.243, finite means finitely many morphisms, identities included. Path products are read from left to right, so \(a_fa_g=a_{g\circ f}\). The last columns of \(V\) in \(UD_nV\) give the integral kernel basis; the next boundary is expressed using \(V^{-1}\). A finite poset includes its identity arrows as category-table entries.
''')
save(B/'DECISIVE_STEPS.md',(B/'DECISIVE_STEPS.md').read_text()+r'''
### Finite computations

The homology algorithm must reduce \(D_{n+1}\) in an integral basis of \(\ker D_n\), rather than infer a quotient from unrelated normal forms. The explicit relator model uses three graph edges per letter, fresh top vertices and an apex; adjacent image vertices are distinct, so the abstract triangles realize the mapping cylinder even with repeated or reversed edges. Its face poset is a terminating effective transformation. Undecidability then uses Adian's precisely cited theorem, not a finite numerical test.
''')
placeholder='Fresh matching production is required: Production06/build12 remains the accepted historical pair before this insertion.'
block=f'''## C3 finite-computation proposition integrated — {N}

Proposition4.243 gives the complete finite homology algorithm, the finite presentation of the fundamental group, and the explicit effective reduction proving undecidability on connected finite posets. Two original entries are now proved. The inventory contains {counts['determinate']} determinate, {counts['open_or_partial']} open or partial, and {counts['pending']} pending original entries out of4623; {counts['numbered']} numbered statements plus three open discussions;55of106ideas placed;40field-matched source findings. All earlier numbered results retain their numbers.

The independent FIRST, post-seal comparison and complete root checks are separately recorded. Adian and Hatcher retain their exact human theorem credits; the explicit reduction and exposition have separate AI contribution fields. No human review, new priority or general homotopy decision algorithm is claimed.

{placeholder} Tome B is incomplete; Tome A remains unopened. Records: C3_FINITE_COMPUTATION_INDEPENDENT, C3_FINITE_COMPUTATION_ROOT and C3_FINITE_COMPUTATION_ADMISSION. Earlier blocks below are historical states.

'''
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
 p=B/name
 if p.exists():save(p,block+p.read_text().replace(placeholder,'The production status in this older block is superseded by the current block above.'))
review=r'''\section*{Root admission of finite computations}
The complete immutable first proof, complete publication fragment and complete post-seal source comparison were read. The earlier root verification in \texttt{C3\_FINITE\_COMPUTATION\_ROOT/ROOT\_FIRST\_REVIEW.tex} supplies the full mathematical check. The publication fragment retains every decisive construction and all three assertions. Its two new boundary labels only identify the production-review span.

Root personally read the used Adian statements and displayed page-73 argument, and the supplied Hatcher text at Proposition~A.19, Theorem~2.35, Propositions~1.26 and~1A.2, including their displayed proofs. These are bounded source reads, not whole-book or full-Adian-construction reproofs. The exact original index entries and retrieved \texttt{F.tex}, 277--304, were compared; the source's actual retrieval hash is distinguished from the older historical input hash. The explicit simplicial reduction fills out the original effective-conversion outline.

The actual master input order was checked before insertion. \texttt{compact\_tests.tex} occurs in the middle of Chapter~4, so appending there would change later numbers. The new source is instead included after \texttt{path\_localization.tex}, whose last existing theorem is 4.242, and before the next chapter. Thus the new proposition is 4.243 and all old numbers are retained. The final compiled number is a separate production check.
'''
(R/'ROOT_ADMISSION_REVIEW.tex').write_text(review)
primary=Path('inputs/TOME_VI_B/library/C2_Hatcher2002/C2_Hatcher2002.txt')
(R/'ROOT_PRIMARY_RECEIPT.json').write_text(json.dumps({'at_utc':N,'checked_by':A+'; root','hatcher_path':str(primary.resolve()),'hatcher_sha256':sha(primary),'exact_newline_ranges':[[2933,3011],[4707,4743],[8190,8219],[37945,38055]],'scope':'Used statements and displayed proofs at their cited loci; not a whole-book review.','adian_receipt':'records/C3_FINITE_COMPUTATION_ROOT/ROOT_FIRST_REVIEW.json'},indent=2)+'\n')
receipt=dict(at_utc=N,attribution=A,source_rows=[r['row_id'] for r in selected],printed_labels=[label],numbered_added=1,chapter_number_range='4.243',scope='Complete effective computation proposition; no changes to previous numbering or open gates.',first_proof_sha256=sha(S/'FIRST.tex'),postseal_packet_sha256=sha(S/'POSTSEAL_PACKET_SEAL.json'),candidate_sha256=sha(S/'PUBLICATION_PROPOSITION.tex'),core_source_path='chapters/finite_computation.tex',core_source_sha256=sha(dest),inventory_sha256=sha(B/'INVENTORY.tsv'),counts=counts,human_review=False,production='Fresh matching build required.')
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n');(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
entry='\n## C3 finite computation admitted — '+N+'\n\n'+block+'\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write(entry)
(R/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.relative_to(R)}\n' for p in sorted(R.rglob('*')) if p.is_file()))
print(json.dumps(receipt,indent=2))
