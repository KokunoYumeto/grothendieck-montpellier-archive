"""Integrate already reviewed Chapter 4 proofs, preserving the accepted edition."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re, shutil

R=Path(__file__).resolve().parents[1]
H=R/'records/history/ch04_before_surface_integral_extensions_20261206'
assert not H.exists(), 'This integration is single-use.'
H.mkdir(parents=True)
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
before={}
preserve=['TOME_references.bib','LITERATURE.tsv','NOTATION.md','NEW_FINDINGS.md',
 'chapters/04_standard_conjectures.tex','chapters/04_surface_reduction.tex',
 'chapters/00_ch04_new_findings.tex','records/BUILD_REPORT.json']
preserve += [f'{stem}.{ext}' for stem in ['TOME','TOME_WITH_HIS_TEXT']
             for ext in ['pdf','log','aux','toc','bbl']]
for rel in preserve:
 p=R/rel
 if p.exists():
  q=H/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  before[rel]=sha(p)

remap={'CH04surfSGA1':'CH04-SGA1','CH04surfSGA2':'BCE-SGA2',
 'CH04surfSGA6':'CH03-BlochSGA6Core1971','CH04surfSGA7II':'CH04-SGA7II'}
def public(s):
 lines=s.splitlines()
 while lines and (not lines[0].strip() or lines[0].lstrip().startswith('%')): lines.pop(0)
 s='\n'.join(lines)+'\n'
 for old,new in remap.items():s=s.replace('{'+old+'}','{'+new+'}')
 return s.replace('Definition~1.1.1','Conjecture~1.1.1')

outputs=[]
for src,dest in [
 ('chapters/04_surface_reduction.tex','chapters/04_surface_reduction.tex'),
 ('code/ch04_surface_primaryonly_hilbert_alternative_postfreeze.tex','chapters/04_surface_hilbert_alternative.tex'),
 ('code/ch04_surface_primaryonly_geometric_tate_postfreeze.tex','chapters/04_surface_geometric_tate.tex')]:
 p=R/dest
 if src!=dest:assert not p.exists()
 p.write_text(public((R/src).read_text()));outputs.append(dest)

p=R/'chapters/04_integral_universal_action.tex';assert not p.exists()
s=(R/'records/derivations/ch04_integral_universal_action_production_candidate_2026-12-06.tex').read_text()
s=s.replace('Suppose that \\(L\\) has degree two and that','Suppose that \\(L\\) is an \\(R\\)-linear endomorphism of degree two and that')
s=s.replace('Put\n\\[\n P^i=', 'For \\(0\\leq i\\leq n\\), put\n\\[\n P^i=')
old='Conversely, in every standard block the power \\(L^{n-i}\\)\nidentifies its position in degree \\(i\\) with its position in degree\n\\(2n-i\\).  Taking the direct sum proves the required isomorphism.'
new='Conversely, fix \\(0\\leq j\\leq n\\).  Every standard block meeting\ndegree \\(j\\) also meets degree \\(2n-j\\), and \\(L^{n-j}\\)\nidentifies those two positions.  Other blocks contribute zero in both\ndegrees.  Taking the direct sum proves the required isomorphism.'
assert old in s;s=s.replace(old,new);p.write_text(s);outputs.append(str(p.relative_to(R)))

p=R/'chapters/04_integral_tate_isogeny.tex';assert not p.exists()
s=(R/'records/derivations/ch04_integral_tate_production_candidate_v2_2026-12-06.tex').read_text()
old='\\(p\\): etale local coordinates reduce this to the relative\nFrobenius of the affine line.  Put \\(V=\\widehat F\\).  Then'
new='\\(p\\) \\citep[Lemmas~33.36.6 and 33.36.10, Tags~0CCB and 0CCF]{CH04-Stacks0CCB,CH04-Stacks0CCF}.\nEtale local coordinates reduce the degree calculation to the relative\nFrobenius of the affine line\n\\citep[Lemma~41.14.3, Tag~0EBS]{CH04-Stacks0EBS}.\nPut \\(V=\\widehat F\\).  Then'
assert old in s;s=s.replace(old,new);p.write_text(s);outputs.append(str(p.relative_to(R)))

def entries(s):
 out={}
 for m in re.finditer(r'(?m)^@\w+\{([^,]+),',s):
  start=m.start();brace=s.index('{',start);depth=0
  for j in range(brace,len(s)):
   if s[j]=='{':depth+=1
   elif s[j]=='}':
    depth-=1
    if depth==0:out[m.group(1)]=s[start:j+1];break
 return out
def setnote(block,note):
 m=re.search(r'\bnote\s*=\s*\{',block)
 if not m:return block[:-1].rstrip().rstrip(',')+',\n  note = {'+note+'}\n}'
 start=m.end()-1;depth=0
 for j in range(start,len(block)):
  if block[j]=='{':depth+=1
  elif block[j]=='}':
   depth-=1
   if depth==0:return block[:start+1]+note+block[j:]
 raise ValueError('Unbalanced note')
notes={
 'CH04surfPoonen2004':'verified: Theorems 1.1--1.3, author pp.2--3. The smooth Bertini statements, including imposed subscheme conditions, are used over the stated finite field.',
 'CH04surfTate1966':'verified: Theorem 5.2, printed p.436, and its proof, p.437. This Bourbaki exposition is distinct from the paper on endomorphisms of abelian varieties.',
 'CH04surfUlmer2014':'verified: Author lecture version titled CRM lectures on curves and Jacobians over function fields; Proposition 5.1.2, pp.28--29; Theorem 6.1.2, p.36; Proposition 6.2.4, p.41; Theorem 6.3.1 and equation (6.3.2), p.43. These locators use author-version pagination.',
 'CH04surfYuan2021':'verified: Theorem 1.1, p.2; Theorem 1.6, p.5; Lemma 4.2 and Theorem 4.3, p.33; Theorem 4.5, pp.33--34; Section 4.2, pp.34--36. Locators refer to the 38-page author manuscript.',
 'CH04surfEGAIII':'verified: III, Theorem 2.2.1, p.100, and Theorems 4.3.1--4.3.2, p.131, in the primary LaTeX edition; original pagination.',
 'CH04surfSGA7I':'verified: Expose IX, 1.1, p.321, and 3.5--3.5.1, pp.350--351, in the primary LaTeX edition; original pagination.',
 'CH04surfEGAII':'verified: Corollary 4.6.12 and Proposition 4.6.13(ii), p.91; Corollary 6.6.3 and its norm argument, pp.131--132, in the primary LaTeX edition; original pagination.',
 'CH04surfBiswasHogadi2015':'verified: arXiv:1311.6086v1, Theorems 1.1--1.2 and Corollary 1.3, author pp.1--2. The statements apply in arbitrary characteristic.',
 'CH04surfMorrow2019':'verified: arXiv:1408.6783v2, Proposition 4.1, author pp.24--26, and Lemma 4.2 with Theorem 4.3 and its proof, pp.26--28. Locators use author-version pagination.',
 'CH04surfAmbrosi2021':'verified: Corrected author version dated 10 May 2021, arXiv:1810.06480v3. Conjecture 1.1.1 and Theorem 1.2.1, p.1; Corollary 1.2.3, p.2; Section 2.1 and Lemma 2.2.1, p.3.'}
bib=(R/'TOME_references.bib').read_text();oldentries=entries(bib)
candidates=entries((R/'code/ch04_surface_primaryonly_references.bib').read_text()+'\n'+(R/'code/ch04_surface_primaryonly_postfreeze_references.bib').read_text())
newentries={k:setnote(v,notes[k]) for k,v in candidates.items() if k not in remap}
assert len(newentries)==10 and not(set(newentries)&set(oldentries))
extra_notes={
 'CH04-SGA1':' Surface reduction: V, 6.9, pp.138--139; IX, 5.5, p.249, and 6.1, p.253; X, 1.7, p.265, and 3.1, 3.3--3.4, pp.275--278; XI, 2.1, pp.287--289; verified in the primary LaTeX edition.',
 'BCE-SGA2':' Surface reduction: XII, 1.1, 1.4 and 3.5, verified in the primary LaTeX edition. For XII, 3.5, original pp.152--154 correspond to pp.120--121 in the recomposed edition.',
 'CH03-BlochSGA6Core1971':' Surface reduction: VIII, 3.6, pp.485--486; XII, 1.2, p.596; XIII, 4.7, pp.647--648, and 5.1, pp.650--651; verified in the primary LaTeX edition. The full Chow-valued Riemann--Roch formula is separately cited to Borel and Serre.',
 'CH04-SGA7II':' Surface pencils: XVII, 1.1--1.2, pp.213--214, and 2.2--2.5.1, pp.215--217, verified in the primary LaTeX edition.'}
for k,extra in extra_notes.items():
 block=oldentries[k];m=re.search(r'\bnote\s*=\s*\{',block);assert m
 # All four existing note fields are the final field.
 end=block.rfind('}');inner=block.rfind('}',0,end)
 changed=block[:inner]+extra+block[inner:];bib=bib.replace(block,changed)
for tag,num,title,scope in [
 ('0CCB','33.36.6','Relative Frobenius as a universal homeomorphism','Full statement and proof: relative Frobenius is a universal homeomorphism, integral, with purely inseparable residue extensions.'),
 ('0CCF','33.36.10','Degree of relative Frobenius','Full statement and proof: relative Frobenius of a geometrically reduced variety over a field is finite dominant of degree p to the dimension.'),
 ('0EBS','41.14.3','Etale morphisms and relative Frobenius','Full statement and proof: relative Frobenius of an etale morphism is an isomorphism.')]:
 k='CH04-Stacks'+tag
 newentries[k]='@misc{'+k+',\n author={{The Stacks Project Authors}},\n title={'+title+'}, year={2026},\n howpublished={The Stacks Project, Lemma '+num+', Tag '+tag+'},\n url={https://stacks.math.columbia.edu/tag/'+tag+'},\n note={verified: '+scope+'}\n}'
assert not(set(newentries)&set(oldentries))
bib+='\n\n'+'\n\n'.join(newentries.values())+'\n'
(R/'TOME_references.bib').write_text(bib)

litpath=R/'LITERATURE.tsv'
with litpath.open(newline='') as f:reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
for row in rows:
 if row['identifier'] in extra_notes:row['how_used']+=extra_notes[row['identifier']]
 if row['identifier']=='MilneAV2022':row['how_used']+=' Chapter 4: Proposition 8.1 and isogeny factorization, p.12; Theorem 8.2, pp.13--14; Remark 8.4, p.14; Section 11, p.17; Theorem 11.1, p.18; Remark 13.1, p.25. Full finite kernel, prime-to-characteristic Tate lattice and elliptic dual isogeny; no use of the general split p-torsion display in Remark 8.5.'
def field(block,key):
 m=re.search(r'\b'+key+r'\s*=\s*\{',block)
 if not m:return ''
 start=m.end();depth=1
 for j in range(start,len(block)):
  if block[j]=='{':depth+=1
  elif block[j]=='}':
   depth-=1
   if depth==0:return block[start:j]
 return ''
for k,block in newentries.items():
 rows.append(dict(identifier=k,authors=field(block,'author') or field(block,'editor'),title=field(block,'title'),
  date=field(block,'year'),where_used='Chapter 4: surface reduction' if k.startswith('CH04surf') else 'Chapter 4: integral Tate lattice and relative Frobenius',
  how_used=field(block,'note'),url=field(block,'url'),verification='verified; exact opening scope and primary-source hashes retained in the source ledgers'))
with litpath.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)

wrapper=R/'chapters/04_standard_conjectures.tex';s=wrapper.read_text()
s=s.replace('see Theorem~\\ref{thm:ch04-integral-lefschetz-algebra}.','see Theorem~\\ref{thm:ch04-integral-lefschetz-algebra}.\nWith prescribed degree projectors, this gives the unique canonical\naction on a hard-Lefschetz module over any commutative ring;\nsee Theorem~\\ref{thm:ch04-integral-universal-action}.')
s=s.replace('see Proposition~\\ref{prop:ch04-isogeny-inverse-denominator}.','see Proposition~\\ref{prop:ch04-isogeny-inverse-denominator}.\nThe integral Tate cokernel retains the prime-to-characteristic\npart of that kernel and its Galois action; see\nProposition~\\ref{prop:ch04-integral-tate-isogeny}.\n\\par\\smallskip\n\\textbf{Surface tests over the original finite field.}\nDivisor Tate for surfaces is equivalent to its restriction to\nsimply connected surfaces with vanishing coherent first cohomology,\nvery ample canonical class and the stated numerical growth.\nTwo geometric constructions preserve the original finite field;\nsee Theorem~\\ref{thm:ch04-surface-original-field-tate-reduction}\nand Proposition~\\ref{prop:ch04-surface-hilbert-correspondence}.')
s=s.replace('\\end{enumerate}\n\n\\input{chapters/04_integral_operators}', '\\item A section-defined cover of an abelian fibration, or a\nHilbert-square construction, removes the geometric fundamental group.\nFinite-field Bertini, divisor correspondences and numerical\namplification give the surface tests over the original field.\n\\end{enumerate}\n\n\\input{chapters/04_integral_operators}')
s=s.replace('\\input{chapters/04_integral_operators}','\\input{chapters/04_integral_operators}\n\\input{chapters/04_integral_universal_action}')
s=s.replace('\\input{chapters/04_isogeny_denominators}','\\input{chapters/04_isogeny_denominators}\n\\input{chapters/04_integral_tate_isogeny}')
s=s.replace('\\input{chapters/04_incidence_picard}','\\input{chapters/04_surface_reduction}\n\\input{chapters/04_surface_hilbert_alternative}\n\\input{chapters/04_surface_geometric_tate}\n\\input{chapters/04_incidence_picard}')
wrapper.write_text(s)
front=R/'chapters/00_ch04_new_findings.tex'
front.write_text(front.read_text()+r'''
\paragraph{Surface tests over the original finite field.}
Proved: divisor Tate for all smooth projective surfaces over a fixed
finite field is equivalent to divisor Tate for the stated simply
connected test surfaces, with vanishing coherent first cohomology,
very ample canonical class and arbitrarily large numerical invariants.
The two proofs retain the original field and allow characteristic two.
See Theorem~\ref{thm:ch04-surface-original-field-tate-reduction} and
Proposition~\ref{prop:ch04-surface-hilbert-correspondence},
pages~\pageref{thm:ch04-surface-original-field-tate-reduction} and
\pageref{prop:ch04-surface-hilbert-correspondence}.
Their inputs are credited to Yuan, Poonen, Tate, Ulmer,
and Biswas and Hogadi. The geometric consequence over finitely
generated fields uses Morrow and Ambrosi separately; see
Corollary~\ref{cor:ch04-surface-geometric-tate}.

\paragraph{Integral actions and integral inverse denominators.}
Proved: prescribed degree projectors determine the canonical string
action over every commutative ring, without a flatness hypothesis.
The exact integral Tate cokernel is the prime-to-characteristic kernel,
with its Galois action; its order and exponent determine different
integrality obstructions. Explicit ordinary elliptic curves distinguish
a geometric multiplicative kernel from a split kernel over the original
field. See Theorem~\ref{thm:ch04-integral-universal-action},
Proposition~\ref{prop:ch04-integral-tate-isogeny} and
Example~\ref{ex:ch04-ordinary-frobenius-original-field}.
''')
with (R/'NEW_FINDINGS.md').open('a') as f:f.write('\n\n## Chapter 4 surface and integral extensions, 6 December 2026\n\nThe complete checked original-field surface reduction, its distinct Hilbert-square proof, and its separately quantified geometric-Tate consequence are now included in the production wrapper. The new general-ring action includes both primitive-decomposition methods and both projector counterexamples. The integral Tate lattice proof and the full-kernel Frobenius examples are included with the verified Stacks locators. This is production integration after mathematical/source review; both new editions still require compilation and actual visual review. It does not admit Chapter 4 or any broader all-ample claim. The earlier selected-axis visual gate was closed at 04:32:38 UTC, as recorded in CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json.\n')
with (R/'NOTATION.md').open('a') as f:f.write('\n\n## Chapter 4: surface tests and integral extensions\n\nT_l(X/F) means actual Frobenius-fixed divisor Tate over F, with divisors defined over F; it differs from geometric Tate over the union of finite extensions. D(F) is the class with trivial geometric etale fundamental group and H^1(O)=0. Phi_n^str(R) is the product of matrix rings on strings whose degree-i bottoms are P^i=ker L^(n-i+1). Pi_j is the abstract degree projector and pi_j its prescribed image; requiring the latter is essential. Lambda_N has unit lowering coefficients. The Tate cokernel of u:B→A is K(k_sep)[l^infinity], l different from char(k); its order gives the index and its exponent gives the l-part of the inverse denominator.\n')
with (R/'REPORT.md').open('a') as f:f.write('\n\n## Chapter 4 surface and integral production integration\n\nThe accepted 400/405-page sources, PDFs and build evidence were preserved before this integration. The full surface and Hilbert alternative manuscripts, previously read and mathematically accepted by the root, are now active, together with the separate geometric-Tate corollary. Ambrosi 1.1.1 is corrected to Conjecture; four duplicate classical bibliography keys are mapped to their existing entries, ten distinct surface sources and three opened relative-Frobenius tags are registered. Public bibliography notes omit internal phase language. The general-ring operator proof applies the separate reviewer’s R-linearity, primitive-range and degree-index precision suggestions; the Tate proof gains the exact primary Frobenius citations. New build and visual gates are pending. No inventory row is promoted by this script.\n')
with (R/'records/HOW_THE_RUN_WORKED.md').open('a') as f:f.write('\n\n## 6 December 2026: combining the checked surface and integral proofs\n\nThe independently developed original-field surface proof uses the section of Yuan’s regular abelian model to remove a finite prime-to-characteristic fundamental group; the subsequently source-informed Hilbert-square proof preserves a genuinely different geometric mechanism. Both were fully read before integration. The general-ring action comes from explicit split primitive kernels, with the independent outermost-string construction retained. The integral Tate exact sequence uses the rational inverse boundary, so no false separable-point surjectivity is assumed for an inseparable isogeny. Source and check histories remain separate from the public prose.\n')
receipt={'utc':datetime.now(timezone.utc).isoformat(),'kind':'production integration after complete mathematical and source reviews; no new mathematical admission',
 'before':before,'outputs':{rel:sha(R/rel) for rel in outputs+['chapters/04_standard_conjectures.tex','chapters/00_ch04_new_findings.tex','TOME_references.bib','LITERATURE.tsv']},
 'new_bibliography_keys':list(newentries),'deduplicated_keys':remap,'literature_rows':len(rows),
 'remaining_gates':['new dual build','rendered-page visual review','exact occurrence placements','Chapter 4 remaining targets'],
 'no_human_check':True,'review_records':['records/derivations/CH04_AUXILIARY_PRODUCTION_REVIEW01_2026-12-06.json','records/derivations/ch04_surface_primaryonly_postfreeze_root_review_v1.json']}
(R/'records/CH04_SURFACE_INTEGRAL_PRODUCTION_INTEGRATION_2026-12-06.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'utc':receipt['utc'],'new_production_files':outputs,'literature_rows':len(rows),'new_bibliography_entries':len(newentries)}))
