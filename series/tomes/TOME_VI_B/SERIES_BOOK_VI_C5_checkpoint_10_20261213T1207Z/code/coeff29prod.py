from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')


V=B/'records/coefficients28';F=B/'records/independent_coeffblind28';G=B/'records/independent_galoisblind29'
rec=json.loads((V/'COEFFICIENTS_RECEIPT.json').read_text());ex=rec['original_changes']
title='Chapter 8. Locally constant coefficients and tests in groups'
review=(V/'COMPARISON.md').read_text().split('\n',1)[1].strip()
add('TOME_PLAN',title,'The indexing universe is fixed throughout. Constant, fully faithful and equivalence tests have separate statements. The enhanced settings of E:GALOIS:B.4 remain a separate task.\n\n'+'\n'.join('- 8.'+j+' '+l+' — '+(', '.join(k for k,z in ex.items() if z['label']==l) or 'Auxiliary lemma or correction.') for j,l in rec['labels'].items()))
add('REFEREE',title,'Targeted comparison. Separate referee review of the complete tome is pending.\n\n'+re.sub(r'^## ',r'### ',review,flags=re.M)+'\n\n'+re.sub(r'^#',r'###',(F/'COMPARISON.md').read_text(),flags=re.M))
add('DECISIVE_STEPS',title,re.sub(r'^#',r'###',(F/'DECISIVE_STEPS.md').read_text(),flags=re.M)+r"""

### Theorem 8.5

The two senses of accessibility must be separated. Test the proof on the terminal coefficient theory, for which all three classes are all arrows. A filtered colimit of products of the infinite cyclic group can fail to be reduced. If we replace it by a product alone the coordinate projections detect the constant vector of ones and the desired failure disappears. In the comparison by bounded reflectors, all addition relations in a subgroup have to hold simultaneously after deletion of exceptional coordinates. The program in records/coefficients28/checks.py lifts the nine points of the two-dimensional vector space over the field of three elements, introducing a nonlinear coordinate. Additivity fails on this coordinate and nowhere else. Deleting it preserves all nine values distinctly. A test with singleton supports already fails additivity on a finite indexing set. Regularity is used to unite exceptional sets in the theorem. The two degree tests have distinct effects. The projection of the group nerve fails the equivalence test because the nontrivial regular action survives, while the simply connected test needs a second homotopy group. The positive argument uses finite free tests and the pushouts identifying two representatives, since mere elementwise coverage cannot detect injectivity.

### Other controls

Independent finite checks in records/coefficients28/checks.json and records/independent_coeffblind28/controls.json record the action of the cosets, failure of treating orbits as unrestricted sets, the kernel test on the two coordinates of a wreath product, the cover and stabilizer counts, and four Heisenberg groups. The zero nilpotence bound would make every homomorphism to a test group trivial. A direct relative square into the cyclic group nerve has exactly m endpoint-fixed classes but only one after free endpoint motions, for m from 2 through 10. The reduced cellular boundary of the cone on the identity of the sphere has zero kernel. For its collapse that kernel has rank one. The actual sphere calculation, the word laws and the extension example are integral or group-theoretic arguments in the text. Finite controls do not certify a universal property, closure at unbounded size or a large cardinal principle.
""")
add('NOTATION',title,r"""The small and value universes are \(\mathcal U,\mathcal V\). The localizer of equivalences on locally constant diagrams is \(W_{\mathbb D}^{\rm lc}\), the full-faithfulness class \(W^1_{\mathbb D}\), and the test on Hom sets of constants \(W^{\rm c}_{\mathbb D}\). Thus a superscript 1 differs from \(W_1\), the fundamental groupoid test. \(W_0\) denotes the test on components. The truncation subscripts in this chapter are local to it. \(B\) means the classifying space, \(\mathbf B G\) the one-object groupoid and \(A_\lambda\) the small-support quotient of the integer power. \(P_{\mathcal A}\) is reflection of vertex groups and \(L,L_\rho\) denote reflections of spaces. The latter bounds the index strictly by \(\rho\). Write \(W_{\mathfrak a}\) for a component bijection passing the indicated group tests. The prime is \(\ell\) and the class bound \(c\) is positive. For Heisenberg coordinates use \(12,23,13\) in that order and \([x,y]=xyx^{-1}y^{-1}\). Deck coordinates \(X,Y\) refer to the free generators in that order. \(D_j(h,\theta)\) is the stabilizer with conjugation by \(h\) on the right representation. For the source correspondence see records/coefficients28/PLACEMENT.tsv.

| Number | Label | Original |
|---|---|---|
""" +'\n'.join('| 8.'+j+' | '+l+' | '+(', '.join(k for k,z in ex.items() if z['label']==l) or 'Auxiliary lemma or correction')+' |' for j,l in rec['labels'].items()))
add('OPEN_DECISIONS',title,'The general accessibility question receives two conditional answers. This is not a theorem of independence or a resolution of intermediate cardinal regimes. The original positive enhanced settings are indexed at B.4. The group test is discrete orthogonality with the stated targets. In particular no assertion about forgetting a topology on a completed group is used. The fold, the map from the empty space, and the circle have been kept separate.')
add('records/HOW_THE_RUN_WORKED',title,r"""The full-faithfulness comparison in the relative descent theorem suggested testing the right Kan mate for constants on each slice of the base. The issue in XVI §5.3, scans 351–355, is the size of the arrow category. A solution family alone gives maps to each desired object, so we added pushouts of the finite tests to force the equalities too. This supplies a filtered presentation. Taking the colimits of its bounded filtered subdiagrams supplies a common presentability rank.

Christensen, §6.1, and the coefficient question in H.3 led to the use of the integer powers modulo small supports. On the core the sign action has to be retained to recover the degree-two information from isomorphism classes of diagrams. On constants the obstruction instead occurs in degree one. The group closure argument of H5.9 suggested using the same filtered quotient directly on the category of arrows. Separately, the worker on B.13 replaced the full list of test groups by a bounded part of it. Taking a witness for each bad quotient of each group makes this change invisible to any given list of arrows. The pointwise Kan comparisons say exactly which groups on that list matter.

H5.4 asks for a bound on the groups in the generating arrows. The obstruction is extending a representation on a growing subgroup. For a finite target a finite inconsistent assignment suffices, suggesting a countable list of tests. The finite quotient in a virtually abelian group then led to the translation action on that quotient and abelianization on its kernel. Compactness is still needed on the space of finite quotients because there can be many maps of a countable group to a finite one. The finite-rank argument for H5.9 is simplified by looking at one coordinate of the Heisenberg matrices. Taking its logarithm already gives a subspace of finite codimension, and the commutator turns that subspace into an ideal. The mapping problem following Definition 10 of Przeździecki led to the interval with fixed endpoints, retaining the paths omitted by the ordinary square.""")
add('REPORT',title,review)
print('Proof and notation records reconciled.')
if not (H/'root_production_review/v29a/sheet_index.json').is_file():quit()
v=json.loads((H/'root_production_review/v29a/sheet_index.json').read_text())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in rec['labels'].items():assert r'\newlabel{'+l+'}{{8.'+n+'}' in a,l
 assert sha(B/(stem+'.pdf'))==v['after'][stem]['pdf_sha256']
v.update(at_check=datetime.now(timezone.utc).isoformat(),who=WHO,review='Examined both editions at the sampled pages and across Chapter 8. Checked the coefficient tests, the new theorem and the fibration formulas. Annotation destinations checked by equality of sets.',final_source_sha256={k:sha(B/k) for k in ['chapters/coefficient_tests.tex','HIS_PASSAGES.tsv','READING_FLAGS.tsv','TOME.tex','TOME_references.bib']})
js(V/'PRODUCTION.json',v)
print({k:[r['length'],r['count']] for k,r in v['reviewed'].items()})
