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



for local,t in [('coefficients30','Chapter 8, stable coefficients, 8.30–8.41'),('fibration30','Chapter 8, fibrations, 8.42–8.53')]:
 D=B/'records'/('independent_'+local)
 for f in ['DECISIVE_STEPS','NOTATION','HOW_THE_RUN_WORKED']:
  add(('records/' if f=='HOW_THE_RUN_WORKED' else '')+f,t,'\n'.join((D/(f+'.md')).read_text().splitlines()[1:]))
add('DECISIVE_STEPS','Chapter 8, the spectral test, 8.54–8.60',r"""
GPT-6 Astra (OpenAI), ChatGPT Pro mode. TOME_VI_B. See records/fibrations29/controls30.py, controls30.json and records/independent_fibrationblind29 for the comparisons. The computations challenge finite parts of the arguments.

| Statement | Argument at risk | Positive and negative controls |
|---|---|---|
| 8.54 | Types over the actual finite arrow, rather than the number of its simplices, control the kernels of homology. A single occurrence suffices even with very many coefficients. | 784 relabellings of finite maps preserve the kernel. Maps of a two-point set to itself can be constant or bijective at the same sizes. For the cardinal bound, the telescope of multiplication by p on the p-adic two-type disproves preservation of all filtered colimits. |
| 8.55 | A nonzero kernel splits off a circle, and locality of that circle would force the diagonal into the product of the completions to admit a retraction. | Chinese remaindering and finite powers check simultaneous division. A single p-adic factor instead of all of them has q-torsion in the quotient for every q different from p. The zero theory is deliberately excluded, since the circle then gives no contradiction. |
| 8.56–8.57 | Rational detection and a nonzero transition distinguish the two rows. One must also keep the extension contribution to ordinary cohomology. | 238 finite Hom and Ext tests include the vanishing coprime case and nonzero p-torsion. Finite Prüfer levels detect the failure of unique division at p. A field-only Hom test would miss the extension term of a cyclic p-group. The all-infinite endpoint gives the ordinary class. |
| 8.58 | Two arithmetic pieces must cover the rational group, including mixed denominators. | 4,340 fractions and 765 mixed cases counted with repetitions over the five finite levels. A denominator divisible by p and another prime cannot be handled by either region alone. The integral circle is a check on the pullback. |
| 8.59 | Connectedness after looping the unit fibre matters. | 5,145 level and division checks. The shifted p-adic inclusion has nontrivial cokernel, while the identity has trivial fibre. Rationalizing the single-prime quotient would lose torsion. |
| 8.60 | The modified section projects away from torsion. It must leave torsion in the kernel, including at 2. | 144 finite product calculations, 132 separated from the ordinary section. Test the stable congruence at eleven primes and keep the exceptional 2-primary degree. The unmodified section loses this witness. The second proof uses the integral Adams splitting, directly checked in the journal on p. 692. |
""")
add('NOTATION','Chapter 8, spectral properness',r"""
REVLOC E.6 uses the fibre of the localization unit, here \(F_EX\) for local systems and \(L^E\) for their localization of spaces. \(P_E\) denotes ordinary homological localization of spaces, not the reflector to the local-system class. \(L_E\mathrm{Sp}\) denotes the localized coefficient category. \(U\) is a wedge of representatives of countable simply connected pointed simplicial sets, with one basepoint. \(E/p\) is a homotopy cofiber, \(E_{(p)}\) is p-localization, \(D_p=C_{p^\infty}\), and \(n_p\) is the last detected degree for the field at p, possibly infinite. \(L_1\) means height-one localization in the category specified. In E.9 use the basepoint component of the infinite loop space and the modified second section with the torsion subgroup divided out. E.7 and E.9 print as ce:spec30-morava and ce:spec30-ku. The seven numbers and the corresponding statement fields are in records/spectral30/statements.json.
""")
add('records/HOW_THE_RUN_WORKED','The common source and the prime test', (B/'records/spectral30/COMPARISON.md').read_text().split('## Comparison, evidence')[0].split('## What was derived and by whom')[1]+r"""

The alternate Adams splitting is in the opening display of Baker and Richter, printed p. 692. The printed title continues beyond the short catalog title. We retained this proof together with the rational and residue test. The exact address and digests of both readings are in records/fibrations29/br30.tsv.
""")
add('REFEREE','Focused checks for 8.30–8.60, before whole-volume review',r"""
* The direct sum over components is additive. Does it prove an ordinary tensor product decomposition of algebras? No. See the projective plane action in rem:coeff30-components. In this and rem:coeff30-toen we separated the proofs from the printed assertions, preserved their identifiers and made both counterexamples explicit.
* Does the loop comparison in thm:fib30-loop use an enhancement? The pointwise Kan comparisons on a Thomason fibration suffice. The terminal case must be removed before using detection of components. See records/fibrations30/COMPARISON.md and the independent WONE and BARE_LOOP notes.
* Can a homology theory with a large coefficient group invalidate the common bound? The extension types, relative to each finite subdiagram, are countable. The procedure never enumerates the possibly larger collection of classes.
* Is the remaining failure of properness implied by finite transition alone? We have not established that implication. The last section of Chapter 8 states the exact missing implication. Only equality of the relevant homology tests is used to transfer the height-one example.
* Does the primary calculation use a version of Bousfield valid only away from 2? We used the full low-degree table and the modified section. An injection in the later discussion on p. 2412 would not supply this calculation. See the exact printed references at ce:spec30-ku.
""")
add('TOME_PLAN','Chapter 8, further coefficient tests',r"""
8.30–8.41 cover GALOIS C.6–15. 8.42–8.53 cover GALOIS B.6–8 and both bare questions of B.14 together with REVLOC E.6. 8.54–8.60 include E.7 and E.9 and the spectral question of B.14. Only that last part of B.14 is still open. GALOIS D belongs immediately before the open section. The next chapter will treat higher coefficients, change of derivator and reconstruction. Proof work is in progress. The records of unadmitted work carry no inventory decision.
""")
add('OPEN_DECISIONS','Scope of the spectral comparison and record of typesetting changes',r"""
Only one status is recorded for GALOIS B.14, which has three questions. Its earlier receipt records the first two solutions. The subsequent receipt supersedes its wording and records an exact obstruction test on a fixed space. The open classification of finite transitions is the reason to keep the combined row partial. In counting changes take the union by original identifier. The public identifier 615.4 has no listed successor and opens an empty anchor. We retained its assigned URL and made no assertion about the contents of the target.
 
The completion checker identified two arguments written inside remarks without separate proof environments. Both now print as counterexamples with separate proofs, retaining their labels and mathematical status. The two finite presentations in the full-faithfulness example are already proved in the stable-coefficient example. We use that proof at the second occurrence. The restored direct Adams splitting proof compares the same tests by an additional method. The 11 December date on the two editions is the UTC day of the new text.
""")
add('REPORT','Corrections and scope, 8.30–8.60', (B/'records/independent_coefficients30/CREDIT.md').read_text().split('The four proof qualifications')[1].replace(' are tied to exact sources.','Version-specific comparisons.')+'\n\nSee records/fibrations30/COMPARISON.md for the B.6, B.7, B.8 and B.14 comparisons and for the correction of the reference at B_loc67.tex line 633. See records/spectral30/COMPARISON.md for E.7, E.9 and the exact unresolved point. The split proof diagnostics are preserved in build/tome_done_checkpoint30_before.txt. No proof event is inferred from the typography check.')
print(NOW)
