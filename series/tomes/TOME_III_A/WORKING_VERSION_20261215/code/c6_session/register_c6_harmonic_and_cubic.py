from pathlib import Path
from datetime import datetime, timezone
import csv,json,re,hashlib,collections,shutil
B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save(n,h,r):
 with (A/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(r)
relq='chapters/01aq_full_harmonic.tex'; relr='chapters/01ar_cubic_conjunction.tex'
pq=A/'records/work_in_progress/01aq_full_harmonic.tex'; pr=A/'records/work_in_progress/01ar_cubic_conjunction.tex'
assert hashlib.sha256(pq.read_bytes()).hexdigest()=='9ab4e9ddc6c1e9fecf33f8b18342e3756668d598f3e75bb6ed94f69c50e8b792'
assert hashlib.sha256(pr.read_bytes()).hexdigest()=='807139b00d623c5ba834196cfc61b1266ba801b5b1497526f6f4f04df6d4784b'
assert not (A/relq).exists() and not (A/relr).exists()
s=pq.read_text().replace('% POST-FREEZE CHAPTER PROPOSAL ONLY.  Not included in TOME_BODY.','% Integrated complete harmonic proofs; original frozen proposal retained in WIP.')
s=re.sub(r'(?<!\\)#e-',r'\\#e-',s)
s=s.replace(r'\subsection{The normalized word before specialization}',r'\subsection{The normalized word before specialization}'+'\n'+r'\label{sec:aq-normalized-GF1}')
s=s.replace(r'\label{prop:c6hmerge-normalized}',r'\label{prop:c6hmerge-normalized}'+'\n'+r'\label{prop:aq-normalized-GF1-from-dyadic}',1)
s=s.replace(r'{catalogue 152.105}]',r'{catalogue 152.105};'+'\n'+r'\href{https://kokunoyumeto.github.io/results-library/c/0152/3/index.html\#e-gt-after-h17-prop-normalized-gf1-from-dyadic}{catalogue 152.158}]',1)
# One actual AMS label, with the old external name emitted by the label wrapper.
a=r'\begin{equation}\label{eq:c6hmerge-frame}'
b=r'''\begingroup
\makeatletter
\let\cSixHarmonicLabel\ltx@label
\def\ltx@label#1{\cSixHarmonicLabel{#1}\cSixHarmonicLabel{eq:aq-GF1-frame}}
\begin{equation}\label{eq:c6hmerge-frame}'''
assert s.count(a)==1
s=s.replace(a,b,1)
i=s.index(b); j=s.index(r'\end{equation}',i)+len(r'\end{equation}')
s=s[:j]+'\n'+r'\makeatother'+'\n'+r'\endgroup'+s[j:]
start=s.index(r'\label{prop:c6hmerge-normalized}')
i=s.index(r'\begin{proof}',start)+len(r'\begin{proof}')
s=s[:i]+'\n'+r'\proofanchor{prop:aq-normalized-GF1-from-dyadic:proof}'+s[i:]
s=s.replace(r'\begin{lemma}[The fixed quartic-cover inclusion]',r'''In the following cover statement, \(R_0\) and \(G_4\) denote the
discrete orbifold groups; a hat denotes their full profinite completion.
The generator names agree with their completed versions above.

\begin{lemma}[The fixed quartic-cover inclusion]''',1)
# Give every complete proof a stable target; preserve old target as an alias.
count=0
def anchor(m):
 global count
 count+=1
 return m.group()+'\n'+r'\proofanchor{sec:c6hmerge-main:proof-'+str(count)+'}'
s=re.sub(r'\\begin\{proof\}(?:\[[^\n]*\])?',anchor,s)
t=pr.read_text();t=t.replace(r'\begin{proof}',r'\begin{proof}'+'\n'+r'\proofanchor{thm:c6cubic-conjunction:proof}',1)
(A/relq).write_text(s); (A/relr).write_text(t)
body=(A/'TOME_BODY.tex').read_text(); old=r'\input{chapters/01y_normalized_harmonic_braid.tex}'
assert body.count(old)==1
body=body.replace(old,'% The normalized harmonic proof is consolidated into 01aq below.')
needle=r'\input{chapters/02_relation_IV_outer_reduction.tex}'
assert body.count(needle)==1
body=body.replace(needle,r'\input{'+relq+'}\n'+r'\input{'+relr+'}\n'+needle)
(A/'TOME_BODY.tex').write_text(body)
oldp=A/'chapters/01y_normalized_harmonic_braid.tex'
oldp.write_text('% Retired from TOME_BODY: its whole method is contained in 01aq; retained source proof.\n'+oldp.read_text())
native={
'A-f5d575ccff2ecd0cee30':('cor:c6hmerge-main','101.4'),
'A-4e082b5cde7595e5bbe6':('thm:c6hmerge-primitive','101.17'),
'A-9dc3279bee8988823ed6':('prop:c6hmerge-normalized','101.33'),
'A-67e1a6b3cda3d70298d8':('prop:c6hmerge-refinement','101.61'),
'A-f0b9f63f1345253ef31a':('prop:c6hmerge-normalized','152.105'),
'A-9659d207a032dcb6a0cb':('thm:c6hmerge-harmonic-dyadic','152.266'),
'A-4866fe5d4fe5d877d743':('thm:c6hmerge-harmonic-beta-residue','152.268'),
'A-8d445b469f859e22f890':('thm:c6cubic-conjunction','152.267')}
aux=['lem:c6hmerge-swap','lem:c6hmerge-frame','c6hmerge:involution','c6hmerge:fourfactor','c6hmerge:beta-general','lem:c6hmerge-arithmetic','lem:c6hmerge-quartic-cover']
labels=list(dict.fromkeys([v[0] for v in native.values()]+aux)); stm={}
for label in labels:
 ms=[m for m in re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary)\}.*?\\end\{\1\}',s+'\n'+t,re.S) if r'\label{'+label+'}' in m.group()]
 assert len(ms)==1,label
 stm[label]=(ms[0].group(1),ms[0].group())
ih,inv=load('INVENTORY.tsv'); by={r['row_id']:r for r in inv}
raw_before={r['row_id']:r['source_statement'] for r in inv}
for rid in native: assert not by[rid]['status'],rid
eh,es=load('CHECK_EVENTS.tsv'); added=[]
qh=[l for l in labels if l!='thm:c6cubic-conjunction']; existing=['thm:aq-harmonic-integral-marking','prop:aq-schreier-coordinate-law']
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in es)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid)
 es.append(e);added.append(e)
event('C6-A-HARMONIC-FULL-SOURCE','proof_programs','targeted proof check','PASS: complete source-aware harmonic word, calibration, refinement and sixteen-point method',qh+existing,'The1199-line source-aware derivation reconstructs the free frame, normalized word, the two distinct cocycles, GF1 calibration on H intersect M only, exact M=N(H intersect M) extension and signed central degree. It gives the full refined braid word including (uv^2)^(-2rho2), and the complete sixteen-point quartic-cover method, integral index-two lattice, full topology, orientation, actual GT parameter, intertwiner, scalar and common rotation removal. The356-line occurrence assembly preserves every harmonic finite/residue clause. Received proof exposure precedes this procedure; no statement-led independence is claimed.','records/work_in_progress/C6_full_harmonic_source_aware.tex; records/work_in_progress/C6_arithmetic_conjunction_proofs.tex; '+relq)
freshq=[l for l in qh if l not in {'prop:c6hmerge-refinement','lem:c6hmerge-arithmetic','lem:c6hmerge-quartic-cover'}]
event('C6-A-HARMONIC-FULL-INDEPENDENT','full_harmonic_fresh','independent re-proof','PASS: separate whole supplied harmonic statements at expressly shared interfaces',freshq,'The919-line proof and266-line control program froze20:21:48.489733UTC before either target proof. Starting with the five literal main statements and accepted fullIV, fullKn, frame coordinate identification, integral marking and finite/arithmetic residue interfaces, the worker derives P=Y^(-2rho2)F, the exact rank-three involution, every four-factor substitution, beta=A^(-2rho2)F(B,1,A), its full signed specialization, w=eta, exact global extension and the relative square character. The broad web discovery exposed an IV abstract and HR snippet but no target proof. The integral scalar marking was an accepted theorem, not independently reconstructed by this procedure. The later occurrence152.105 was not specifically read before freeze, though its full mathematical formula was already derived. Refinement, arithmetic two-cocycle proof and sixteen-point method are source-aware additions with no retroactive independence.','records/work_in_progress/C6_full_harmonic_fresh.tex; records/work_in_progress/C6_full_harmonic_fresh_exposure.md','2026-12-13T20:21:48.489733+00:00')
event('C6-A-HARMONIC-FULL-COMPARISON','full_harmonic_fresh','targeted proof check','PASS: exact source/fresh comparison and lossless full synthesis',qh+existing,'After freeze, all1199 source lines and the harmonic parts of the356-line assembly were compared. The1677-line synthesis retains the direct fullM and distinct arithmetic-cocycle methods, the entire refinement and all sixteen-point geometry. The universal frame factors and their order agree. Both raw signs in the final global shorthand remain functions on D; only the combined relative characters are extended. The scalar proof is additional to the already printed six-point theorem. All original frozen proof/program/output files remain unchanged.','records/work_in_progress/C6_full_harmonic_postfreeze_comparison.md; records/work_in_progress/01aq_full_harmonic.tex','2026-12-13T20:43:43.347667+00:00')
event('C6-A-HARMONIC-FULL-ROOT','root','targeted proof check','PASS: complete proofs, native clauses and canonical consolidation checked',qh+existing,'Root read every line of the1199-line source,919-line fresh proof,1677-line final synthesis (including the revised complete header and comparison), the356-line assembly and all seven native cells. Exact braid central factors and rank-three substitutions, the two actions before cocycle comparison, GF1 arithmetic domain, procyclic centralizer, refinement degree, quartic change of variables, fixed integral index2 lattice, finite-group/point-pushing topology, orientation determinant, faithful five-point parameter and diagonal rotation removal were rederived. Both finite and residue extensions are checked by compact quotient continuity. Entire old01y was compared: its normalized factorization and central erasure are the same method now strengthened, so its input is retired while old external labels and prior checks are preserved. No new proof of accepted geometric interfaces or universal square-test truth is inferred.','chapters/01y_normalized_harmonic_braid.tex; '+relq+'; records/work_in_progress/C6_full_harmonic_postfreeze_comparison.md')
event('C6-A-HARMONIC-FULL-CONTROLS','root','computation or formal certificate','PASS: source and fresh controls at their exact mathematical scopes',qh+existing,'Root previously read and reran the source definition-based quartic, braid and modular controls, then read all266 lines of the frozen fresh program and reran its26 groups at20:26:21UTC. Checks retain the exact signed central-amalgam coordinates and free-word reductions, the rank-three substitutions and all ordered factors, and reject altered or omitted central/Kummer factors. The arithmetic/geometry steps are full proofs, not certified by finite matrices. No repeat optional run is counted.','code/c6_full_harmonic_fresh_control.py; code/c6_full_harmonic_fresh_control.json; records/work_in_progress/C6_full_harmonic_source_aware.tex')
event('C6-A-HARMONIC-FULL-PRIMARY','root','targeted proof check','PASS: inspected exact human domains and locators, no new erratum',qh+existing,'Root read LNS2004 pp39–42 and71–73, actually viewed pp41/42 between20:26–20:28UTC; GF1 is Galois-only, with gF=beta^-1 and positive NS convention. Root reread the primary Herfort–Ribes full article introduction TheoremsA/B,p155 and Section4 TheoremB-prime,p159: arbitrary profinite factors and any nonidentity factor element, including the procyclic generator needed by the refinement. Furusho and Enriquez reading scopes are the previously recorded bounded primary readings; geometric human inputs retain their original scope and locators. No full LNS paper or new original Anderson/Ihara proof reading is claimed.','LITERATURE.tsv; '+relq+'; records/work_in_progress/C6_full_harmonic_postfreeze_comparison.md')
cl=['thm:c6cubic-conjunction']
event('C6-A-CUBIC-CONJUNCTION-SOURCE','proof_programs','targeted proof check','PASS: source-aware complete cubic conjunction',cl,'The complete356-line occurrence assembly proves the full signed cubic clause, finite interchange, actual eighth-root comparison and exact remaining tame gate from the accepted signed, CM, class-field and small-prime components. Source proof exposure is explicit. Raw signs are equal, not individually asserted zero; the actual paired arithmetic lift is retained.','records/work_in_progress/C6_arithmetic_conjunction_proofs.tex; '+relr)
event('C6-A-CUBIC-CONJUNCTION-INDEPENDENT','full_duplication_fresh','independent re-proof','PASS: separate statement-led reconstruction of the whole conjunction assembly',cl,'The733-line proof froze20:32:50UTC before the356-line target assembly or current target proof. Shared component statements included the full signed word, finite interchange, harmonic sign, actual common/CM quotient and low-exponent fields, exceptional coordinate comparisons and local bounds. The worker explicitly derived both exact field-to-power implications, compact extension, residue lift and every small prime, products and both quantifier orders. Prior duplication-task exposure included a short use of the already accepted global cubic comparison. No independent proof of the deep shared components is claimed. Its supplied prefreeze T=B convention was subsequently broadened honestly to one common epsilon=±1; all power tests are inversion-invariant.','records/work_in_progress/C6_cubic_conjunction_fresh.tex; code/c6_cubic_conjunction_fresh_controls.py','2026-12-13T20:32:50+00:00')
event('C6-A-CUBIC-CONJUNCTION-COMPARISON','full_duplication_fresh','targeted proof check','PASS: whole clause comparison and exact scalar/matrix conventions',cl,'Complete356-line source and164-line whole-occurrence note were read after freeze. The434-line synthesis and406-line substantive comparison retain the actual fixed epsilon orientation, canonical S=ULU and controlS=-S, kappa(X)=-S, central erasure from both zero exponent sums, actual matched CM lift and exact small-prime citations. The common finite-to-field-to-powers mechanism is printed once, not counted as two distinct methods.','records/work_in_progress/C6_cubic_conjunction_postfreeze_comparison.tex; '+relr,'2026-12-13T20:46:02+00:00')
event('C6-A-CUBIC-CONJUNCTION-ROOT','root','targeted proof check','PASS: complete literal conjunction, both derivations and entire synthesis checked',cl,'Root read all733 fresh lines, the216-line program, the complete356-line source assembly, every434 synthesis line and all406 comparison lines. Verified the full signed domain ker(lambda,rho3), tau=eta=w and only combined defects zero, compact exact DH extension, actual d3mod4=2chi3, common field decomposition using q^(1/12)=q^(1/3)/q^(1/4), the same actual paired lift, all four small coefficient factors, residue power lifting and cyclic exponents, arbitrary compact products and universal quantifier order. Universal residual-test truth is deliberately not inferred.','records/work_in_progress/C6_cubic_conjunction_postfreeze_comparison.tex; '+relr)
event('C6-A-CUBIC-CONJUNCTION-CONTROLS','root','computation or formal certificate','PASS: exact finite interchange and residue controls rerun',cl,'At20:34:47UTC root reran the complete216-line frozen program after reading it: source group192 maps ontoSL2(F3) of order24, kernel8, all768 generator edges and5I maps to−I;18split/inert norm-one groups with312elements at nine primes5–31 validate powers, exponent tests, inversion and adverse cases. Output retained its original hash. The control matrix S is exactly negative canonicalS and the printed central erasure proves compatibility. Finite tests assert no GT membership or universal tame condition.','code/c6_cubic_conjunction_fresh_controls.py; code/c6_cubic_conjunction_fresh_controls.json')
for label in aux:
 sid='C6:TOME_III_A:'+label; rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20]
 assert rid not in by
 row={k:'' for k in ih};row.update(row_id=rid,source='ours',source_locator=relq,source_id=sid,id_namespace='C6',kind=stm[label][0],source_statement=stm[label][1],source_classification_as_received=json.dumps({'supporting_result':True,'scope':'complete harmonic derivation; exact prior/human interfaces retained'}),inherited_check_count='0',checks=json.dumps({'this_run':[]}))
 inv.append(row);by[rid]=row;native[rid]=(label,'')
oldrid='A-a633cad0530bcc29b320';assert by[oldrid]['status']=='proved';native[oldrid]=('prop:c6hmerge-normalized','152.158')
for rid,(label,num) in native.items():
 row=by[rid]; cubic=label in cl; rel=relr if cubic else relq; known=label=='lem:c6hmerge-arithmetic'
 row.update(statement=stm[label][1],printed_label=label,status='known, cited' if known else 'proved',place='Chapter1; '+rel+'; '+r'\pageref{'+label+'}; pending scheduled CP07 build.',credited_to='Human results and methods at exact chapter citations; received arithmetic-quotient derivations; source-aware, separate same-model and root checking actors individually named in CHECK_EVENTS.',reason='Whole native assertion and all stated domains established; distinct methods retained, shared mechanisms printed once.',origin=row['origin'] or ('Known arithmetic GF1 transported in the exact marking.' if known else 'Complete deduction from cited human and earlier explicitly accepted results.'),statement_faithfulness='Immutable source_statement unchanged for every received native. Full signed groups, exact actual arithmetic images, integral markings and quantifier scopes retained.',formal_or_ai_check='Complete source-aware/root check and separate statement-led main assembly or word proof at its declared shared interfaces. No retroactive independence for refinement or sixteen-point construction.',human_expert_review='No human expert review of the manuscript claimed.',processing_state='Integrated; scheduled CP07 build pending.',publication_boundary='Residual tame characters are constructed and their kernels characterized; their universal vanishing, the whole relative quotient and whole-tome completion are not asserted.')
  # Append exact actual events while preserving all inherited/history records.
 c=json.loads(row['checks']) if row['checks'] else {};arr=c.setdefault('this_run',[]);seen={e.get('check_id') for e in arr};arr.extend(e for e in added if label in e['statement_id'].split('; ') and e['check_id'] not in seen);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
for row in inv:
 if row['printed_label'] in existing:
  c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(e for e in added if row['printed_label'] in e['statement_id'].split('; '));row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
assert all(by[r]['source_statement']==v for r,v in raw_before.items())
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,es)
th,tiers=load('HUMAN_ACCESS_TIERS.tsv');ph,prov=load('PROVENANCE.tsv')
for label in labels:
 if not any(r['statement_id']==label for r in tiers):tiers.append(dict(statement_id=label,tier='a' if label=='lem:c6hmerge-arithmetic' else 'd',scope='Exact known human GF1 on arithmetic image, not fullGT.' if label=='lem:c6hmerge-arithmetic' else 'Checked deduction using cited human and accepted internal inputs; no priority or newly inspected whole human proof claim.',evidence=(relr if label in cl else relq)+'; CHECK_EVENTS.tsv',recorded_at=now))
for label in labels+existing:
 prov.append(dict(statement=label,role='Results, proof methods and precise reconstruction scope',names='Nakamura–Schneps; Furusho; Enriquez; Lochak–Nakamura–Schneps; Herfort–Ribes; accepted geometric/CM/class-field authors named at each use; current AI procedures',sources='NS2000; C5AFurusho2003; C5AEnriquez2007; C6ALochakNakamuraSchneps2004; C5AHerfortRibes1985; prior accepted component references',locators='NS relationIV/Lemma1.5/Section5; Furusho Lemmas4.1–4.2pp105–106; EnriquezThm8.1eq50; LNS2004Thm2/GF1pp41–42 and conventionspp71–73; Herfort–RibesThmB p155/B-primeSection4p159; geometric/CM locators printed at exact uses.',new_and_whose='Direct fullM rank-three reconstruction and distinct arithmetic-cocycle proof; source-aware full refinement and sixteen-point additional scalar proof; separate whole cubic assembly using previously proved deep components. Old normalized proof consolidated without loss; no repeated-result or shared-mechanism independence added.',read='Complete source/fresh/synthesis/comparison readings and actual human-page scopes detailed in CHECK_EVENTS. No new full human source or expert review claim.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / individual actors in CHECK_EVENTS',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',th,tiers);save('PROVENANCE.tsv',ph,prov)
lh,links=load('LIBRARY_LINKS.tsv')
for rid,(label,num) in native.items():
 if not num:continue
 oldlinks=[r for r in links if r['eid']==by[rid]['source_id']]
 if oldlinks:
  assert rid==oldrid and len(oldlinks)==1;oldlinks[0].update(label=label,theorem_number='',page='')
 else:links.append(dict(eid=by[rid]['source_id'],library_number=num,tome='TOME_III_A',label=label,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
lh,lit=load('LITERATURE.tsv')
for row in lit:
 if row['identifier'] in {'C5AFurusho2003','C5AEnriquez2007','C6ALochakNakamuraSchneps2004','C5AHerfortRibes1985'}:
  row['where_used']+=' | '+relq
  if row['identifier']=='C5AHerfortRibes1985':
   row['where_used']='Existing full-IV/free-product uses; '+relq
   row['verification']+=' C6 root inspected full primary introduction pp155 TheoremsA/B and Section4p159 B-prime, confirming arbitrary profinite factors and any nonidentity factor element. No page-image inspection claimed for this article.'
  if row['identifier']=='C6ALochakNakamuraSchneps2004':row['verification']+=' C6 root read pp39–42 and71–73, personally viewed pp41/42 between20:26–20:28UTC. GF1 arithmetic-only scope and positive normalization preserved.'
save('LITERATURE.tsv',lh,lit)
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{Full harmonic words and the complete cubic consequence.}
Theorem~\ref{thm:c6hmerge-primitive} gives the full signed harmonic word
on the multiplier kernel. The direct rank-three proof and the distinct
arithmetic-cocycle proof are both printed. Proposition~\ref{prop:c6hmerge-refinement}
retains the central factor in the second signed word. The sixteen-point
quartic-cover argument supplies an additional complete proof of
Theorem~\ref{thm:aq-harmonic-integral-marking}, with one integral marking.
Theorems~\ref{thm:c6hmerge-harmonic-dyadic} and
\ref{thm:c6hmerge-harmonic-beta-residue} give the exact global relative
characters. Theorem~\ref{thm:c6cubic-conjunction} joins the signed cubic
comparison to the actual eighth root of three and the remaining tame
cube and square tests. Their universal truth is not inferred.
''')
with (A/'DECISIVE_STEPS.md').open('a') as f:f.write(r'''

## C6: full harmonic word and exact cubic conjunction

The direct harmonic proof uses \(P=Y^{-2\rho_2}F\) and derives its rank-three involution from the exact central factors of IV. The two ordinary three-cycles give the ordered four-factor relation by injective Schreier substitution. Herfort–Ribes supplies uniqueness, and zero middle exponent removes the braid centre before matrix evaluation. The alternative proof compares the two actions and two cocycles before using the actual arithmetic calibration and \(M=N(H\cap M)\). The signed refinement retains \((uv^2)^{-2\rho_2}\); omitting it fails the signed degree. The sixteen-point proof determines orientation with the seventeenth point, keeps an actual integral index-two lattice and removes one common rotation modulo four. Its geometric interfaces remain explicitly imported.

The cubic assembly uses the actual simultaneous CM lift, not unrelated lifts of the two projections. It retains \(d_3\bmod4=2\chi_3\) before concluding actual eighth-root agreement. Its finite interchange is \(X\mapsto-S\), equal to the frozen control convention; zero abelian word exponents erase the central sign. The power tests are in the norm-one group and include every small coefficient factor. A fixed common inversion of the cubic scalar preserves those tests. The finite controls reject altered central factors and wrong residue power criteria, and do not test GT membership. The result is a pointwise and universal equivalence with the remaining tests, not a proof of their universal truth.
''')
with (A/'NOTATION.md').open('a') as f:f.write(r'''

## C6 full harmonic and cubic synthesis

\(P_g(W,X,Y)=Y^{-2\rho_2(g)}F_g(W,X,Y)\), with canonical positive NS coordinates; \(\beta_g(A,B)=A^{-2\rho_2(g)}F_g(B,1,A)\) on \(M\). In the quartic-cover paragraph, un-hatted orbifold groups are discrete and hats denote full profinite completions. The cubic scalar orientation is one common \(\varepsilon=\pm1\); the actual paired CM lift is matched before replacing scalar tests by beta values. \(S=ULU\), while the finite control uses \(-S\). Raw \(\tau,\eta,w\) live on \(D\); only the stated combined relative characters extend to all \(G\).
''')
msg='\n## Full harmonic and complete cubic conjunction integrated — '+now+'\n\nEight whole native occurrences are decided proved, with seven supporting statements (six proved and the known arithmetic GF1). The old152.158 normalized statement is rebound to the stronger proposition; its identical method is consolidated without losing any distinct proof, old external reference, or prior check. Both fullM word methods, full refinement, sixteen-point additional scalar proof, finite/residue character constructions and complete cubic actual-field/power equivalence are now canonical. All received source_statement cells are unchanged. The remaining universal tame tests and ordinary relative quotient remain undecided. Scheduled CP07 will compile these sources.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'REPORT.md',A/'NEW_FINDINGS.md']:
 with p.open('a') as f:f.write(msg)
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(es),'tiers':len(tiers),'provenance':len(prov),'links':len(links),'literature':len(lit),'new_harmonic_proof_anchors':count},indent=2))
