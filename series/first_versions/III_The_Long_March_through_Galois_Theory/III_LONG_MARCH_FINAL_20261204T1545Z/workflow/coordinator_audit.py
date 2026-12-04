"""The coordinating reader's evidence and dispositions for the cross-author mathematics."""
import csv,hashlib,re
from pathlib import Path
base=Path(__file__).resolve().parents[1];d=base/'deliver'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,rows):
 with p.open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields);w.writerows(rows)
checks=dict(x.split('|',1) for x in """G-142-06|The opposite arcs of neighbouring flag cells cancel. Eliminating their generators leaves the stated groupoid presentation.
G-144-04|Compared both ways of forgetting a pants seam with the stable-graph contractions; their different bookkeeping is explicit.
G-144-05|If the commutator is central, induction gives [x³,y]=[x,y]³. The proposed infinite central generator cannot have this exponent.
G-144-06|Checked which quotient of the path torsor retains the constants embedding. A splitting of the arithmetic extension is additional data.
G-144-07|An odd number of side crossings at a vertex transposes the two remaining labels. A cyclic obstruction can persist after fixing orientation.
G-144-08|Subtracting one from the displayed dihedral rational function produces the square of zⁿ+1 divided by −4zⁿ. The two poles both have order n.
G-144-09|Tracked residues through the index-two subgroup. The four lifted peripheral loops map to 2 modulo 4.
E:RESEARCH_SA22:A1-global-refutation|Two normalized omitted-value disks each have one-end radius strictly below four. Product bound excludes length sixteen; the one-parameter diagonal calculation realizes the open disk.
SH-B|Collected exponent ranges 9,9,3,3 multiply to 729. Compared the central third commutator, its two cycle checks and the distinct finite versus arithmetic orbit counts in Theorem B.
SH-C|The dihedral inverse branch contains 4 to the negative reciprocal degree at zero. Its Kummer displacement gives twice the coordinate for roots of two. The parity condition survives for even degree.
SH-D|The M-sheeted cyclic cover has one long generator and M conjugates of the second free generator. Reduction modulo odd n feeds the cyclotomic differences into Kummer theory; unit/distribution relations restrict the genuine group.
TOWER-13|Checked Jansen's opposite exit convention and the actual BGH nerve on chains; added the precise theorem and the reason mapping spaces to finite targets determine the comparison.
TOWER-14|Normalized one arrow after the other. Checking the last representative gives the full flag automorphism group modulo the smallest twist lattice, and the cofinality/goodness input is independently named.
PER-D|Compared the multidegrees (4,2) and (2,4) under the label transposition and the centralizer of X+Y. Read separately the four-point normalizer and odd-degree elliptic obstruction; profinite scope excludes the torus.
IM-18|Computed sixth powers of order-four elements in the nonsplit torus at five. The pullback of C4 along sign has the quaternion obstruction; 5 is a norm whereas −1 is not.
AI-15|Checked that p is split and at least five, K has class number one and E has full CM. The common character kernel uses the elliptic-unit radicals; the separate class-two comparison retains its finite-plus hypothesis.
AQ-11|The sign action on ζ₈+ζ₈⁻¹ gives parity (u₂²−1)/8; checked quotient by K makes nh independent of the decomposition.
AQ-12|The five-term obstruction maps to the global Brauer group. For l=3 the Legendre symbol of 2 is −1, so the term from the square of a lift cannot be omitted.
AQ-13|The translation-dual row vanishes by averaging at −1 for odd p. Compared the displayed signed local Frobenius corrections and the p=3,l=7 example with the arithmetic target module.
AQ-14|In radical_normalization.tex the cubic coefficient is (5³−5)m₃ of the chosen commutator. Division by eight gives an odd coefficient; the proof separates quadratic and pro-odd quotients.
AQ-15|Conjugating the test commutator by complex conjugation reverses its Kummer translation while doubling its surviving odd cup coordinate. This argument fails at two.
AQ-16|Corrected the coefficient ring to the full tensor of integral cyclotomic integers with the two-adic integers. The proof's norm-one condition must retain factors exchanged by conjugation. Verified determinants and the 29/113/163 examples at the source loci.
AQ-17|Checked the distinction between a local image condition and vanishing of the relative central-extension class. Finite-support cochains and independent cyclotomic coordinates account for the direct sum over primes.
AQ-18|The signed braid equality uses multiplier one and the vanishing third Kummer coordinate. Removing the rotation uses the three winding coordinates, whereas exponent sum removes the last central braid ambiguity.
AQ-19|The Fox derivative of x² contributes 1+X. For j=2 the repeated-duplication exponent is −8ρ₂. The argument clears factors before specializing finite characters.
AQ-110|Pairing reciprocal characters makes the first-unit sum even before dividing by two; changing the cubic model introduces a twist of odd order.
AQ-111|At l=5 the inert norm-one line has order dividing six, and the exponent (5+1)/3 is two. Checked the arithmetic sign and the crossed-homomorphism descent.
AQ-112|The factor of four comes from the winding about a doubled cusp. The index-two square lattice forces the integral identification before taking the beta value.
AQ-113|The rank-two relative defect contributes the quaternion class. Compared the square law on the three nonzero vectors, and distinguished existence of a marked lift from its surjectivity.
AQ-C07|The central winding is divisible by nine before dividing by three. The normalization supplies one Bockstein correction on the order-seven factor with mod-three coefficients; no general odd-prime lifting conclusion follows.""".splitlines())
sources={
'Furusho':'Read the y-coordinate convention in sections 2.2–2.3 and Remark 2.4. A positive real radical fixes the sign of the Kummer coordinate in duplication.',
'Enriquez':'Read Theorem 8.1, equation (50) and Remark 8.6, pp. 30–32. The additive law for multiplicative indices explains the factor j in the dyadic exponent.',
'Jansen':'Compared the pinch poset and opposite category in Corollary 6.6, and connected the flag-level nerve comparison to BGH.',
'Ishii':'Checked the rational Lie algebra, admissible CM bidegrees and stated cohomological vanishing hypotheses in Theorem 1.2.',
'Kerckhoff':'Read the realization section with the finite-subgroup and negative Euler characteristic conditions; distinguished geometric realization from freeness of a deck action.',
'Luo':'Checked the cross-reference to the generic pointed family and its equivalence relation. Constant-field markings in the manuscript address a different question.'}
fields={
'2611.00419v1':'Verified that a loop character must vanish for a global change of scale. The Q-prime swap cannot arise from the discrete divisor data.',
'arXiv:2308.09551':sources['Jansen'],'arXiv:2602.00615':sources['Ishii'],'Steven Kerckhoff, The Nielsen realization problem':sources['Kerckhoff'],'arXiv:2610.24986':sources['Luo'],
'arXiv:2106.06645':'The source comparison concerns a shadow acting on its compatible finite target. The example of three degree-nine dessins distinguishes it from arithmetic transport.',
'arXiv:2405.11725':'The preceding dihedral-shadow result provides a bound. The exact arithmetic field in the relevant section is attributed to the later project Theorem C.',
'Sergei Chmutov and Fabien Vignes-Tourneret, Partial duality of hypermaps':'Checked the ordinary flag construction in the cellular section; the separate partial duality theorem serves as literature comparison only.',
'arXiv:2609.19053':'Compared the three marked branch values to the permutation triples and finite ramification. No further theorem from this search lead is required for the example.',
'hexagon:2611.01423':'The boundary discussion retains the outgoing lift category on forgetting a point; the broader assertion in the catalogue is background comparison.'}
group={r['label']:r['chapter'] for r in read(d/'planning/sequence.tsv')}
rows=[]
for n in ['IDEAS','RESULTS_CITED','LITERATURE','FIELD']:
 for r in read(d/'planning/galois'/(n+'.tsv')):
  sec=r.get('section',r.get('section_or_why',''));key=next(iter(r.values()))
  if group.get(sec) not in {'III.3','III.4','III.5','III.8'}:continue
  if n=='LITERATURE':why=next(v for k,v in sources.items() if k in key)
  elif n=='FIELD':why=fields[key]
  else:why=checks[key]
  rows.append([n,key,sec,'GPT-6 Astra Pro, coordinating independent reader',why])
write(d/'audits/galois-middle-rows-coordinator.tsv',['register','row','section','reviewer','mathematical_check'],rows)
print(len(rows),'independent dispositions')
