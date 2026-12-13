"""Install the completely read geometric proof, preserving each candidate and prior public text."""
from pathlib import Path
import datetime,difflib,hashlib,json,shutil
R=Path(__file__).resolve().parents[1];W=R.parent
S=W/'offline_exact_20261206/s2/post_checkpoint26'
D=R/'records/CH04_GEOMETRIC_PUBLIC_INSTALL_V2_20261206'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ident(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)}
assert not D.exists();D.mkdir()
retained=[]
for v in (1,2,3):
 src=S/f'geometric_public_draft_v{v}';m=src/f'MANIFEST_V{v}.json';d=json.loads(m.read_text())
 if v==2:assert sha(m)=='59c668ca9cf4165d028d46fb84f868553933599ac37721a4f10180598a561157'
 if v==3:assert sha(m)=='c31c1ca3330922fb99d8bfc7038657fe11eb4e0a036febc7b5ef726069571f0d'
 rows=d['files_excluding_manifest']
 if v==1:
  assert len(rows)==5 and sum(x['bytes'] for x in rows if x['relative_path'].endswith('.tex'))==38358
 else:assert sum(x['bytes'] for x in rows)==d['total_tex_bytes']
 dst=D/f'candidate_v{v}';dst.mkdir()
 for x in rows:
  p=src/x['relative_path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'];shutil.copy2(p,dst/p.name)
 shutil.copy2(m,dst/m.name);retained.append({'version':v,'manifest_sha256':sha(m),'files_including_manifest':len(rows)+1})
names=('chapters/04_standard_conjectures.tex','chapters/00_ch04_new_findings.tex','tools/resultslinks.sty','TOME_references.bib')
before={}
for name in names:
 p=R/name;q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);before[name]=p.read_text()
new={}
for name in json.loads((S/'geometric_public_draft_v3/MANIFEST_V3.json').read_text())['input_order']:
 p=R/'chapters'/name;assert not p.exists();s=(S/'geometric_public_draft_v3'/name).read_text()
 if name.endswith('_setup.tex'):
  s=s.replace('\\label{thm:ch04-axes-all-ample}\n','\\label{thm:ch04-axes-all-ample}\n\\axesallampleresultlink{}\n')
  s=s.replace('\\label{thm:ch04-axes-real-mixed}\n','\\label{thm:ch04-axes-real-mixed}\n\\axesmixedresultlink{}\n')
 s=s.replace('Kunneth','K\\\"unneth').replace('Poincare','Poincar\\\'e')
 new['chapters/'+name]=s
s=before['chapters/04_standard_conjectures.tex']
old='\\ref{thm:ch04-axes-tate-transfer}.\n\\par\\smallskip'
assert s.count(old)==1
s=s.replace(old,'\\ref{thm:ch04-axes-tate-transfer}. Every real ample marking on every\nselected power satisfies numerical Hodge--Riemann and mixed Lefschetz\nrelations, and each rational ample divisor has a rational algebraic\nordinary inverse on full cohomology; see\nTheorems~\\ref{thm:ch04-axes-all-ample} and\n\\ref{thm:ch04-axes-real-mixed}.\n\\par\\smallskip')
old='give transfer. Explicit Lefschetz multipliers and a common-family\npositive-ratio argument separately verify the ambient sign.'
assert s.count(old)==1
s=s.replace(old,'give transfer. A simultaneous Rosati model, the actual surface\nmiddle-space extension and the geometric ample segment give all\nmarkings; a positive ratio of stars transfers the sign to actual\nalgebraic classes. Rational product adjoints give ordinary inverses.')
s+='\n'+''.join('\\input{chapters/'+n[:-4]+'}\n' for n in json.loads((S/'geometric_public_draft_v3/MANIFEST_V3.json').read_text())['input_order'])
new['chapters/04_standard_conjectures.tex']=s
s=before['chapters/00_ch04_new_findings.tex']
anchor='\\paragraph{The weight in an approximate moment estimate.}'
assert s.count(anchor)==1
s=s.replace(anchor,r'''\paragraph{Every ample marking on the selected powers.}
Proved: the same selected axes satisfy the Hodge standard conjecture
for every rational ample divisor on every power, with arbitrary
supersingular multiplicity and prescribed curves on surface axes.
The real numerical algebra satisfies mixed Lefschetz and
Hodge--Riemann relations, and ordinary inverses for a rational ample
divisor are rational algebraic on full cohomology. The separate
ambient Hodge premise is retained and holds in the stated abelian
setting. See Theorems~\ref{thm:ch04-axes-all-ample} and
\ref{thm:ch04-axes-real-mixed},
pages~\pageref{thm:ch04-axes-all-ample} and
\pageref{thm:ch04-axes-real-mixed}.

'''+anchor)
new['chapters/00_ch04_new_findings.tex']=s
new['tools/resultslinks.sty']=before['tools/resultslinks.sty']+r'''
\newcommand{\axesallampleresultlink}{\resultlibrary{465.39}{https://kokunoyumeto.github.io/results-library/c/0465/index.html\#e-vol-iii-a-motives-papers-cor-axes-unrestricted-markings}}
\newcommand{\axesmixedresultlink}{\resultlibrary{465.40}{https://kokunoyumeto.github.io/results-library/c/0465/index.html\#e-vol-iii-a-motives-papers-cor-axes-unrestricted-mixed}}
'''
assert 'ax-bcr1998,' not in before['TOME_references.bib'] and 'ax-liu2026spectral,' not in before['TOME_references.bib']
bcr=(R/'records/CH04_GEOMETRIC_S1_AUDIT_AND_PRIMARY_V1_20261206/real_closed_primary_v1_20261206/BCR1998_BIBLIOGRAPHY_CANDIDATE_V1.bib').read_text()
new['TOME_references.bib']=before['TOME_references.bib']+'\n'+bcr+r'''
@misc{ax-liu2026spectral,
  author = {Liu, Vincent},
  title = {Alien Hodge Motives IV: Spectral Transfer and the Hodge Standard Conjecture in Positive Characteristic},
  year = {2026},
  howpublished = {hexagon:2612.00362v1, version 1.0.0, 3 December 2026},
  url = {https://hexagonmath.org/pdf/2612.00362v1},
  doi = {10.5281/zenodo.24789188},
  note = {Verified: primary version opened; Lemma 8.2, pp. 39--40, and Proposition 16.1 with proof, p. 59. Cited for the related elementary spectral comparison, not for the selected-axis theorem}
}
'''
for name,s in new.items():
 p=R/name;p.write_text(s)
 if name in before:(D/(p.name+'.diff')).write_text(''.join(difflib.unified_diff(before[name].splitlines(True),s.splitlines(True),fromfile='before/'+name,tofile=name)))
actual=datetime.datetime.now(datetime.timezone.utc).isoformat()
result={'actual_installed_utc':actual,'retained_versions':retained,'public_files':[ident(R/n) for n in new],'scope':'Full proof text installed after root full reading, root pre-source derivations, S2 separate same-model derivation, S1 exposed audit and exact controls. Build, visual review and master application remain pending. No new chapter admission.','root_changes_from_v3':'Two exact source-library hooks and conventional accented names; mathematical body unchanged.','worker':'GPT-6 Astra (OpenAI), ChatGPT Pro; effort not separately exposed; TOME_II_B; no human verification'}
(D/'INSTALLATION_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
notes={
 'NOTATION.md':r'''## All ample markings on selected powers

The source h remains the ambient polarization; eta is its product restriction, D an arbitrary real ample marking, and C a mixed product. A^i_R is the real scalar extension of the actual rational numerical space, identified with algebraic classes only through the accepted Hodge-transfer premise. The whole surface middle space is K with a conjugation fixing its actual algebraic vectors; this is not an ordinary polarized real degree-one model. R=t^(-2) Lambda_X^2 i_* uses normalized lowering and is an inverse only on surviving string positions. The all-degree rational star uses epsilon_k=(-1)^(k(k-1)/2); the older i^k bookkeeping convention agrees only in even degree. In the surface extension, I is the ambient top integral and tau_Omega(x)=I(Omega x) the quotient trace. Positive hyperbolic eigenvalues are the negatives of the polynomial zeros. Z_D,k is an ordinary inverse of a single rational marking and has codimension k on Y×Y. The mixed numerical assertion is separate.
''',
 'NEW_FINDINGS.md':'''## All ample markings and mixed numerical relations on the selected powers

Public full proofs are installed at thm:ch04-axes-all-ample and thm:ch04-axes-real-mixed, with the original cubic surface, real-algebraic determinant/signature and full-Tate rational-descent alternatives. The ambient Hodge premise is explicit and is known in the stated abelian setting by the opened Milne Theorem3.6. Root and S2 written derivations, source comparisons and exact controls are retained. The elementary spectral transport and real-closed transfer are credited to their opened literature. Final dual-build, visual and inventory acceptance is recorded separately; this entry alone does not promote a row.
''',
 'DECISIVE_STEPS.md':'''## Geometric all-marking theorem: actual middle space and actual algebraic real form

The indispensable steps are the physical-prefix embedding of the entire negative surface middle space, the ample segment staying in the same nonzero-volume component, and the positive-spectrum star ratio on the actual algebraic real subspace. None is replaced by assuming cycle classes are j-fixed or by rational-point determinant nonvanishing. Root's definition-level exterior/primitive/adjoint controls pass1839 assertions; S2's independent rational implementation passes897. The controls reject omitted reference positivity, positive endpoint volume in the wrong component, the old odd-degree i^k convention, wrong auxiliary signs and omitted middle signs. The all-degree adjoint/characteristic-polynomial construction supplies a full ordinary inverse without assuming the new star algebraic. Finite tests corroborate the separately written complete proofs and do not replace them.
''',
 'records/HOW_THE_RUN_WORKED.md':'''## Geometric all-marking completion

The unresolved assumption that actual cycle classes should be fixed by a comparison quaternionic structure led to the positive-ratio reconstruction: reference positivity on the actual rational space is enough once the full model supplies positive spectrum. Compact Rosati averaging makes all ambient divisors simultaneously real; explicit physical-prefix surface extensions handle every middle direction. Both root and S2 wrote their full derivations before the two target inherited proof bodies were read, with prior route announcements and other earlier exposure retained exactly. The later source comparison confirmed the original cubic invariant, determinant/signature and full-Tate descent alternatives, which are all printed. S1's subsequent exposed referee reading corrected a hyperbolic-root terminology error without changing the cone argument. Liu's scoped spectral criterion was opened after the derivations and credited as a related known mechanism. The proof does not depend on his mixed-characteristic theorem.
''',
 'REPORT.md':'''## All ample geometric application: public text installed

The complete all-marking/mixed-numerical proof and ordinary full-cohomological inverse are now in the public source, including all three distinct inherited alternatives. The ambient Hodge premise remains explicit and known for the specified abelian setting. Exact source/library identities465.39 and465.40 are printed. Root/worker derivations and controls are retained. Build and visual acceptance and the narrowly scoped inventory application are still separate gates. The chapter and tome remain INCOMPLETE.
'''
}
for name,s in notes.items():
 with (R/name).open('a') as f:f.write('\n\n'+s)
print(json.dumps(result,indent=2))
