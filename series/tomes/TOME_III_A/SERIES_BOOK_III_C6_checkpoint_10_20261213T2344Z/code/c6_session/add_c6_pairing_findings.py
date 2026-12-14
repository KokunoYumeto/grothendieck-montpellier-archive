from pathlib import Path
from datetime import datetime, timezone
import csv,hashlib,shutil,json
A=Path('SERIES_BOOK_III_C6/TOME_III_A'); now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save(n,fields,rows):
 with (A/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t'); w.writeheader(); w.writerows(rows)
items=[
('sutherland-cardinality','S','p.11, first sentence of the proof of Theorem 23.23',r'The third cardinality assertion is printed \(E[mn]=m^2n^2\), without a cardinality symbol.','typographical omitted cardinality symbol',r'The two preceding assertions have cardinality symbols, and the cited torsion theorem gives the number of torsion points.',r'Write \(\#E[mn]=m^2n^2\).'),
('sutherland-alternation','S','p.11, Theorem 23.23 proof, Alternating paragraph',r'The displayed-function argument omits the exponent \(n\) in the translated identity, then writes \(F_P=G_P^n\) and \(n\operatorname{div}G_P=\operatorname{div}F_P\), omitting pullback by \([n]\).','incorrect intermediate identities; complete repair',r'The defining identity is \(f_P\circ[n]=g_P^n\). Translation gives \(F_P\circ[n]=G_P^n\), not the printed identity. Independently \(\operatorname{div}F_P=0\) by cyclic permutation of the orbit of \(P\).',r'First conclude that \(F_P\) is constant. The correct identity implies that \(G_P^n\), hence \(G_P\), is constant. Comparing \(G_P\) with \(G_P\circ\tau_R\), where \(nR=P\), gives \(g_P=g_P\circ\tau_P\) and therefore \(e_n(P,P)=1\).'),
('sutherland-isogeny-domain','S','p.12, Theorem 23.23 proof, Isogenies paragraph, case n=ell m',r'The chain starts \(e_n(P,\widehat\phi Q)=e_m(\ell P,\widehat\phi Q)=e_m(P,\widehat\phi Q)^\ell\).','out-of-domain intermediate expressions; gap in this proof',r'For \(P\in E[n]\), \(Q\in E^{\prime}[n]\), neither \(P\) nor \(\widehat\phi Q\) need belong to \(E[m]\). In the case \(n=\ell\) and \(m=1\), choose \(Q\) with \(\widehat\phi Q\ne0\), and choose \(P\) pairing nontrivially with it. The displayed \(e_1\) expressions are not defined on those arguments.',r'The chain cannot establish isogeny adjointness as written. No replacement proof of this unused property is claimed here; the four pairing properties used in the chapter are separately proved, with the alternation repair just given.'),
('milne-minimal-polynomial','M','p.119, proof of Corollary 12.11',r'The characteristic polynomial of \(\alpha\in K\setminus\mathbb Q\) is called its minimum polynomial over \(K\).','typographical base-field error',r'The minimum polynomial over \(K\) has degree one; the displayed degree-two characteristic polynomial is its minimum polynomial over \(\mathbb Q\).',r'Replace over \(K\) by over \(\mathbb Q\).'),
('milne-tate-module-symbol','M','p.119, Proposition 12.13, displayed scalar action formula',r'The formula uses \(x\in V_\ell A\), although the elliptic curve in the statement is \(E\).','typographical object-symbol error',r'The proposition and its proof concern the rational Tate module of \(E\); no abelian variety \(A\) has been introduced.',r'Replace \(V_\ell A\) by \(V_\ell E\).')]
ff,findings=load('SOURCE_FINDINGS.tsv'); ef,events=load('CHECK_EVENTS.tsv')
assert not any(r['finding_id']=='err:sutherland-alternation' for r in findings)
for slug,src,loc,claim,kind,evidence,repair in items:
 fid='err:'+slug; checks=[]
 actors=['root'] if src=='S' else ['root','cubic_independent']
 for actor in actors:
  cid='C6-A-'+slug.upper()+'-'+('ROOT' if actor=='root' else 'PEER');checks.append(cid)
  scope=('Primary PDF text and actual pp.11--12 images inspected. ' if src=='S' else 'Bounded primary PDF text passage inspected; no page-image review claimed. ')+evidence+' '+repair
  events.append(dict(statement_id=fid,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type='targeted proof check',outcome='PASS: bounded finding checked',scope=scope,record='SOURCE_FINDINGS.tsv; chapters/99_source_findings.tex',check_id=cid))
 findings.append(dict(finding_id=fid,source=('Andrew V. Sutherland; C6ASutherlandWeil2025' if src=='S' else 'James S. Milne; C6AMilneMF1997'),version=('MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 '+hashlib.sha256(Path('sources_checked/Sutherland2025_23.pdf').read_bytes()).hexdigest() if src=='S' else 'Modular Functions and Modular Forms, version 1.10 (1997), author PDF MF110.pdf'),locator=loc,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,unaffected_results=('The first four Weil-pairing properties used in the chapter remain valid with the full alternation repair. Isogeny adjointness is not disproved by this finding and is not used. No whole-lecture review.' if src=='S' else 'The statements of Corollary 12.11 and Proposition 12.13 are unchanged. No whole-course proof review.'),check_events='; '.join(checks),check_scope=('Root alone, same-model source-aware bounded check; actual PDF pages viewed.' if src=='S' else 'Root and cubic_independent separately checked the bounded primary text; same-model source-aware checks.')))
save('SOURCE_FINDINGS.tsv',ff,findings);save('CHECK_EVENTS.tsv',ef,events)
chapter=r'''

\section{The Weil-pairing lecture}
\label{sec:source-weil-pairing-findings}
The following findings concern Sutherland's Lecture~23 of the
Fall~2025 elliptic-curves course, dated 4~December~2025
\cite[Theorem~23.23, pp.~11--12]{C6ASutherlandWeil2025}.
One AI reader checked the actual primary text and both page images.
The check is confined to the stated passages; it is not an independent
review of the complete lecture.

\paragraph{The cardinality symbol.}\label{err:sutherland-cardinality}
The first sentence of the proof, p.~11, gives the third torsion
cardinality as \(E[mn]=m^2n^2\). Insert the cardinality symbol:
\(\#E[mn]=m^2n^2\), under the stated characteristic restriction.
The two preceding cardinality assertions already have the symbol.

\paragraph{The alternation argument.}\label{err:sutherland-alternation}
In the paragraph headed ``Alternating'', p.~11, the translated
identity omits an \(n\)-th power. The subsequent equalities
\(F_P=G_P^n\) and
\(n\operatorname{div}G_P=\operatorname{div}F_P\) omit
composition or pullback by \([n]\). Here is a complete repair
with the lecture's notation. Choose \(R\) with \(nR=P\), and put
\[
 F_P=\prod_{i=0}^{n-1}(f_P\circ\tau_{iP}),\qquad
 G_P=\prod_{i=0}^{n-1}(g_P\circ\tau_{iR}).
\]
The defining identity \(f_P\circ[n]=g_P^n\) and
\([n]\circ\tau_{iR}=\tau_{iP}\circ[n]\) give
\[
 f_P\circ\tau_{iP}\circ[n]=(g_P\circ\tau_{iR})^n,
 \qquad F_P\circ[n]=G_P^n.
\]
Since \(\operatorname{div}f_P=n[P]-n[0]\), the divisor
of \(F_P\) is zero: translating the finite orbit by \(P\)
permutes that orbit, because \(nP=0\). Thus \(F_P\) is a
nonzero constant. The correct composed identity shows that \(G_P^n\),
and hence \(G_P\), is constant. Consequently
\[
 \prod_{i=0}^{n-1}(g_P\circ\tau_{iR})
 =\prod_{i=1}^{n}(g_P\circ\tau_{iR}).
\]
Cancel the common factors in the function field. We obtain
\(g_P=g_P\circ\tau_{nR}=g_P\circ\tau_P\), and therefore
\(e_n(P,P)=1\). The alternating property is unchanged, and the
other three properties used in the eight-division argument retain
their separate proofs.

\paragraph{The isogeny argument at a dividing prime.}
\label{err:sutherland-isogeny-domain}
The ``Isogenies'' paragraph, p.~12, treats an isogeny
\(\phi:E\to E'\) of prime degree \(\ell\). When \(n=\ell m\),
it begins the chain
\[
 e_n(P,\widehat\phi Q)
 =e_m(\ell P,\widehat\phi Q)
 =e_m(P,\widehat\phi Q)^\ell.
\]
The second argument \(\widehat\phi Q\) need not lie in
\(E[m]\), and the later first argument \(P\) need not lie
there either. For a concrete domain obstruction take \(n=\ell\)
and \(m=1\). The image of \(\widehat\phi\) on \(E'[\ell]\)
is a nonzero subgroup of \(E[\ell]\). Choose \(Q\) with
\(\widehat\phi Q\ne0\), and then choose \(P\) with
\(e_\ell(P,\widehat\phi Q)\ne1\), using nondegeneracy.
The displayed \(e_1\) expressions are not defined on these arguments.
Thus this chain does not prove the asserted adjointness. The
adjointness statement is not refuted, and no replacement proof of
it is claimed here. Our use of the lecture is restricted to
bilinearity, alternation, nondegeneracy and Galois equivariance;
none requires this isogeny step.

\section{Two literal corrections in the modular-functions notes}
\label{sec:source-milne-mf-findings}
These findings concern version~1.10 of Milne's notes
\cite[p.~119]{C6AMilneMF1997}. Two separate AI readers checked
the bounded primary text. No whole-course proof review is claimed.

\paragraph{The field of the minimum polynomial.}
\label{err:milne-minimal-polynomial}
In the proof of Corollary~12.11, the degree-two characteristic
polynomial of \(\alpha\in K\setminus\mathbb Q\) is called
its minimum polynomial over \(K\). The minimum polynomial over
\(K\) has degree one. The intended field is \(\mathbb Q\),
and this replacement preserves the argument and the corollary.

\paragraph{The Tate-module symbol.}
\label{err:milne-tate-module-symbol}
The displayed action formula in Proposition~12.13 has
\(x\in V_\ell A\), whereas the elliptic curve in the statement
and proof is \(E\). Replace \(V_\ell A\) by \(V_\ell E\).
No assertion of the proposition changes.
'''
with (A/'chapters/99_source_findings.tex').open('a') as f:f.write(chapter)
bib=A/'TOME_references.bib';s=bib.read_text();assert 'C6AMilneMF1997,' not in s
s+=r'''

@misc{C6AMilneMF1997,
 author = {Milne, James S.},
 title = {Modular Functions and Modular Forms},
 year = {1997},
 howpublished = {Course notes, version 1.10},
 url = {https://www.jmilne.org/math/CourseNotes/MF110.pdf},
 note = {Corollary 12.11 and Proposition 12.13, p.119; ray-class theorem, Theorem 12.27, p.124},
 annote = {The bounded primary text at Corollary 12.11 and Proposition 12.13, including their proofs, was read. The exact ray-class theorem and the outline accompanying it were read; no complete proof of complex multiplication is claimed to have been read. Two literal corrections are printed in the source-findings appendix.}
}

@misc{C6AGonzalezLozano2021,
 author = {Gonz{\'a}lez-Jim{\'e}nez, Enrique and Lozano-Robledo, {\'A}lvaro},
 title = {Elliptic curves with abelian division fields},
 year = {2021},
 eprint = {1511.08578v2},
 archivePrefix = {arXiv},
 url = {https://arxiv.org/abs/1511.08578v2},
 note = {Version 2, 18 June 2021; Proposition 2.4 and Corollary 2.5, pp.3--4},
 annote = {The bounded primary four-division field formula, its root-difference method and its proof were read by the root reader. No exact eight-division theorem, GT comparison, or whole-paper proof is imported.}
}
'''
s=s.replace('The cited properties and their bounded proof text were inspected by C6 proof_programs and inspect_attachments.','The cited properties and their bounded proof text were inspected by C6 proof_programs, inspect_attachments and root. Root additionally viewed pp.11--12; the complete alternation repair and the bounded isogeny-domain finding are printed in the appendix.')
bib.write_text(s)
p=A/'chapters/01ah_cubic_eight_field.tex';s=p.read_text();needle='\\subsubsection{The four-division field}\n';assert needle in s
s=s.replace(needle,needle+r'''
The general square-root-of-root-differences description is also
proved by Gonz\'alez-Jim\'enez and Lozano-Robledo
\cite[Proposition~2.4 and Corollary~2.5, pp.~3--4]{C6AGonzalezLozano2021}.
We give the full specialization below, since the coordinate signs
will also determine the next division field.
''',1)
needle='\\subsection{First proof: all halving radicals}'
# Keep the repair at the point where the pairing input is actually used.
pos=s.find('C6ASutherlandWeil2025')
if pos>=0:
 end=s.find('\n\n',pos)
 s=s[:end]+r'''
The alternation proof in that lecture needs the explicit pullback
repair printed in \hyperref[err:sutherland-alternation]{the source
findings}; the four stated pairing properties remain valid.
'''+s[end:]
p.write_text(s)
for f in [Path('SERIES_BOOK_III_C6/README.md'),Path('SERIES_BOOK_III_C6/REPORT.md')]:
 if not f.exists():continue
 s=f.read_text().replace('10,526 inventory rows:141 proved,23 known and cited, and10,362','10,528 inventory rows:145 proved,23 known and cited, and10,360').replace('17 newly decided native occurrences in C6 and15 new supporting rows','19 newly decided native occurrences in C6 and17 new supporting rows')
 s=s.replace('The eighth-root field-coordinate interpretation and the universal relative abelian quotient remain separate.','The cubic eight-division field and its arithmetic radical sign are proved by two complete methods. The common radical–CM quotient map and the universal relative abelian quotient remain separate.')
 f.write_text(s)
with (A/'REPORT.md').open('a') as f:f.write('\n\n## Cubic eight-division calculation, 13 December 2026\n\nBoth complete proofs are printed in01ah. Native101.104 and152.244 and two supporting lemmas are decided. The actual scalar actions and the signed arithmetic comparison identify the radical bit. Current census:10528 rows,145 proved,23 known and cited,10360 unprocessed blank;397 actual CHECK events. The source-findings appendix now has24 individually bounded findings, including the complete Weil-pairing alternation repair. The scheduled checkpoint build will include these sections.\n')
with Path('SERIES_BOOK_III_C6/PROGRESS_LEDGER.md').open('a') as f:f.write('\n\n## C6 checkpoint03 prebuild — '+now+'\n\nTelegram folder checked: no message after C6 001. Current source includes the two normalized cubic proofs, global finite-defect vanishing, both cubic eight-division proofs and24 bounded source findings. The next fresh radical–CM proof is frozen but not yet integrated or counted. Preparing the scheduled18:07UTC build.\n')
O=Path('build_C6_checkpoint_03');O.mkdir(exist_ok=True)
for n in ['build_editions.py','check_pdfs.py']:
 (O/n).write_text((Path('build_C6_checkpoint_02')/n).read_text().replace('build_C6_checkpoint_02','build_C6_checkpoint_03'))
resources={'time':now,'disk_free':shutil.disk_usage('.').free,'meminfo':Path('/proc/meminfo').read_text()}
(O/'resources_prebuild.json').write_text(json.dumps(resources,indent=2)+'\n')
hashes={str(p.relative_to(A)):hashlib.sha256(p.read_bytes()).hexdigest() for p in A.rglob('*') if p.is_file() and p.suffix in ['.tex','.bib','.cls','.sty'] and 'records' not in p.parts}
(O/'source_hashes_prebuild.json').write_text(json.dumps(hashes,indent=2)+'\n')
print('Added',len(items),'findings; CHECK',len(events),'total findings',len(findings),'source freeze',now,flush=True)
