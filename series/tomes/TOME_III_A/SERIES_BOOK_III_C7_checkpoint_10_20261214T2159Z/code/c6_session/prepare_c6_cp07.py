from pathlib import Path
from datetime import datetime,timezone
import csv,collections,shutil
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat()
def rows(n):
 with (A/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
inv=rows('INVENTORY.tsv');c=collections.Counter(r['status'] for r in inv)
assert len(inv)==10559 and c=={'':10295,'proved':237,'known, cited':27}
text=r'''# SERIES_BOOK_III_C6 — checkpoint 07 outgoing note

Prepared AT for the scheduled 21:07 UTC checkpoint on 13 December 2026. This is a working continuation, not a final. Tome III.A remains active in Chapter 1 and incomplete. Tome III.B retains its legitimate C5 two-review progress stop, incomplete, with unchanged 1,416/1,417-page editions; it has not been restarted.

## Messages, schedule and retained work

Messages 001–005 are applied. The authenticated folder was rechecked at 20:58 UTC; message 005 remained the latest. Its retention rule preserves all useful proofs, drafts, work in progress, mathematical programs and outputs, proof checks/reproofs and source-reading notes, including the recovered historical mathematical payloads. Attached/source copies, old PDF builds, images, caches and purely operational duplicates remain external. Exactly the four current canonical tome PDFs and four latest compiler logs are included. No earlier saved checkpoint is deleted or replaced.

The third fresh hourly review was recorded at 20:53:33 UTC for its 20:52 schedule. It found qualifying mathematical movement, with no-movement streak zero. The next review and next scheduled checkpoint are both at 21:52 UTC. This checkpoint does not stop or reset that work. Builds, checking layout, source-credit maintenance and saving do not count as separate mathematical movement.

## Exact source and inventory state

The inventory contains **10,559 rows: 237 proved, 27 known and cited, and 10,295 blank/unprocessed**. C6 has decided 84 whole native occurrences (82 proved deductions and two known/cited occurrences), and added 48 supporting rows (46 proved and two known/cited). The restored baseline had 109 proved rows. There are 478 check events, 236 human-access rows, 327 provenance rows, 127 result-library links, 83 literature entries and 45 source findings. Blank entries remain unprocessed. No human expert review or whole-tome completeness is claimed.

Since checkpoint 06, **16 whole native occurrences** and **seven supporting rows** have been decided or integrated. The new printed source includes 01aq, 01ar and 01as, together with exact strengthening and occurrence links in existing sections. Native source_statement cells remain unchanged. Identical results share the same strongest printed statement, with their original checking history retained.

### Full harmonic word: two complete methods

Section 01aq integrates native101.4, 101.17, 101.33, 101.61, 152.105, 152.266 and 152.268. The exact universal and signed formulas are
\[
P_g(W,X,Y)=Y^{-2\rho_2(g)}F_g(W,X,Y),\qquad
\beta_g(A,B)=A^{-2\rho_2(g)}F_g(B,1,A),
\]
\[
\beta_g(u^2,v^2)^{-1}=f_g(u^2,uvu)u^{4\rho_2(g)}
\quad(g\in M).
\]
The direct proof derives the rank-three involution from the complete signed IV identity, retaining its central factor, then derives the four-factor relation by injective Schreier substitution and every ordered cancellation. Herfort–Ribes provides the exact uniqueness statement, and the zero middle exponent removes the braid centre inside the full braid group. No matrix quotient is used to suppress an undetermined central power.

The second method uses the normalized identity on N and the arithmetic GF1 theorem on H∩M. It compares two distinct cocycles and their two actions before identifying their values, then uses the actual product M=N(H∩M). The central discrepancy is killed by its signed degree, since 6e=0 in the torsion-free profinite integers. These are different complete methods: the direct proof requires no Galois calibration or NH product.

The signed refinement is printed in full, including its indispensable last factor:
\[
f_g(u,v^2)=v^{4\rho_2(g)}f_g(u^2,v^2)
                 u^{2\rho_2(g)}(uv^2)^{-2\rho_2(g)}.
\]
Its modular consequence is derived with the same factor order. The procyclic centralizer and an explicit abelian character determine the otherwise possible exponent; the full signed degree then restores the central factor.

The old normalized proof in 01y contains the same factorization and central specialization now strengthened in 01aq. Its input has therefore been retired. Its four externally used section, proposition, proof and frame-equation names survive; native152.158 is rebound to the stronger proposition and retains its prior checks. No distinct proof was discarded and no duplicate mathematical result or independent procedure was manufactured.

### The additional sixteen-point scalar proof

The previously established integral harmonic marking theorem retains its original six-point proof. Section01aq adds the complete distinct sixteen-point/quartic-cover proof of the same theorem, without creating a second inventory theorem for native101.106.

The construction labels all sixteen torsion points, forms the specified quotient by minus one, fixes the four branch points and the two marked infinities of the next cover, and computes the quartic and its marked cubic model. The orbifold injection is a fixed degree-two inclusion from C2*Z into C4*C2, and its compact homology is an actual integral lattice of index two.

The proof retains the full induced profinite topology, the finite translation-group normalization, the seventeenth-point argument determining orientation, the completed normalizer and descent interfaces, and the faithful five-point projection that identifies the actual GT parameter. It constructs an actual intertwiner rather than postulating equivariance of an arbitrary geometric map. The affine homology calculation determines the beta scalar, and a single common diagonal fourth-root rotation is eliminated modulo four. No prime-dependent choice of marking is allowed.

The deep geometric interfaces retain their prior credits and human locators. This sixteen-point proof was read after the fresh word-proof freeze; it is source-aware and receives no retroactive statement-led independence credit.

### Exact finite and harmonic residue characters

The signed normalized word gives w=eta on the full radical kernel D. Hence the uniquely arithmetic-trivial harmonic defect vanishes on G, and
\[
\epsilon_h=0,\qquad \chi_3=\epsilon_c,
\qquad \chi_3(dh)=\epsilon_c(dh)=\tau_3(d)+\eta(d).
\]
The raw signs in the final expression are evaluated on D; only the specified combinations extend globally. The proof checks independence of factorization, multiplicativity, compact-quotient continuity and uniqueness.

The integral scalar has one fixed Gaussian identification at all coefficient primes. The half-order residue sign in the actual norm-one torus is continuous and G-invariant. Its arithmetic correction by the half-Kummer coordinate yields the unique continuous quadratic character that is zero on H. On D its vanishing is exactly the harmonic square condition. The split and inert cases use the norm-one torus itself, not an unrelated ambient multiplicative group. No universal vanishing or nonvanishing is asserted.

Root read the entire 1,199-line source proof, 919-line fresh derivation, final 1,677-line synthesis and substantive comparison, all seven native statements, and both complete programs at their recorded scopes. The separate same-model derivation froze at 20:21:48 UTC with fullIV, fullKn, the coordinate identification, the already proved integral marking and the stated finite/arithmetic residue interfaces supplied explicitly. The direct fullM word, finite consequence and relative extension are its reconstructed parts. The later refinement, arithmetic two-cocycle proof and sixteen-point method remain source-aware. Fresh controls passed all26 groups after root rerun, with signed central and factor-order adverse cases. These are finite definition checks, not tests of GT membership.

LNS2004 is used only at its actual Galois domain: theorem2/GF1, pp41–42, with conventions pp71–73. Root read those passages and personally viewed pp41/42. Herfort–Ribes theoremB and theoremB-prime were rechecked at pp155/159: arbitrary profinite factors and any nonidentity factor element, including the procyclic generator needed by the refinement. No new human erratum was found and no wider full-paper reading is claimed.

### Complete cubic conjunction and the remaining gate

Section01ar decides the whole native152.267. The fixed signed cubic word holds on precisely M∩ker rho3. Its modulo-eight image passes through the actual finite interchange to give tau=eta, while the harmonic comparison gives w=eta. Thus the two relative cubic defects vanish on all G; the three raw signs are not asserted individually zero.

The actual field comparison d3 mod4=2chi3 then settles compatibility on the specified positive eighth root of three. The complete coordinate-two theorem is retained. For the actual common field
\[
I=k(q^{1/12}:q\text{ prime},2^{1/8},3^{1/8}),
\qquad k=\mathbb Q^{\rm ab},
\]
one arithmetic element matches the actual pair (T_x,W_x). After the exceptional eighth roots have been settled, fixedness on I is exactly
\[
T_x\in N_3(4)^3,\qquad W_x\in N_4(4)^2.
\]
The proof checks both directions through the actual component fields and their infinite compositum. The cyclic residue orders and pro-prime principal kernels then give precisely the remaining cube and square exponents at every prime at least five. All four omitted small coefficient factors are treated explicitly. Coordinatewise roots assemble in the compact product, with closed power images.

A single common cubic orientation epsilon=±1 is retained before replacing actual scalar tests by beta specializations. The finite control's S is the negative of canonical S=ULU, exactly as required by the canonical interchange; central signs disappear because the actual word has both abelian exponent sums zero. The word and its ordered braid arguments are not re-marked.

A separate 733-line whole-conjunction reconstruction froze at20:32:50UTC using the stated deep word, CM, class-field and local-bound components. Root read all of it, the216-line program, the434-line synthesis and406-line comparison. The finite control verifies a192-to24 group map with kernel8 and all768 generator edges, plus18split/inert norm-one groups with312elements. The exposure and common-orientation correction are explicit. This is separate reconstruction of the assembly; it gives no new independent proof of the accepted deep components, and the same finite-to-field-to-power mechanism is printed once.

The universal result remains an equivalence:
\[
a=b\text{ on }G
\quad\Longleftrightarrow\quad
\text{all stated tame cube and square tests hold for every }x\in D.
\]
The right-hand side is not proved universally by this work.

### Eight additional exact arithmetic occurrences

Native152.184 is the exact central cyclic derived image modulo16 already proved in the complete coordinate-two section. The statement now explicitly displays its generator C, with C²=9I, C⁴=I and centrality; its derived group has exact order four. No gentle normalization hypothesis is inferred from this finite group calculation.

Seven further native occurrences were integrated at20:55:34UTC:101.6,101.21,101.43,101.51,101.53,101.86 and152.149. Arithmetic multiplication101.21 is known and cited, sharing the existing full all-integer theorem; normal-factor replacement and cubic Magnus divisibility share their existing stronger results. The boundary Fox congruence is moved intact out of a larger proof into its own native lemma, preserving one printing.

The logarithmic cubic character uses the exact trace-zero lattice4delta Z2, its actual full-group conjugation law, and the fact that an odd coefficient topologically generates Z2. The actual parity-restricted affine image has closed derived translations2Zhat and the next commutators4Zhat; hence odd-prime-power quotients are abelian and profinite class-two quotients have derived order at most two. The six-modulus definition control rejects the wrong translation one. General character gluing retains agreement on N∩H, a possibly nonzero arithmetic character, full compact continuity and uniqueness, without choosing a continuous section.

These elementary whole-occurrence decisions do not invent independent main-theorem procedures, decide a general uniform Magnus bound or identify an unresolved gentle frame coordinate.

## Work in progress retained at this cutoff

The harmonic formal non-implication has a complete root source-aware proof using a coefficient idempotent and an actual arithmetic seed. A separate 544-line fresh proof froze at20:56:14UTC and uses the distinct full tame-Teichmuller construction at coefficient five. Root has read that whole proof and its242-line program and rerun the2,205Schreier-word/finiteCRT controls successfully. The post-freeze comparison and lossless chapter synthesis are in progress. Both proofs concern full integral formal Alexander data, not a new actual GT element. They are retained as WIP, with no native decision at this build cutoff.

The tame cubic cocycle theorem101.8 has a complete source-aware assembly and a374-line fresh proof, frozen at20:56:49UTC. Root has read the complete proof and283-line definition-control program and rerun it:234torus elements,6,318cocycle triples,6,444character pairs,54nonunique factorizations,324crossed-law pairs and eight rejected adverse cases. The arithmetic sign uses the exact integral prime-index Anderson quotient, with roots adjoined before reduction. Its synthesis and related occurrence comparisons are pending canonical integration. The initial parent-supplied E_n quotient was mistranscribed; both fresh notes preserve that error and its statement-only correction to the actual canonical definition. No false source finding against a human author is inferred.

The larger gentle parity theorem has a complete source-aware assembly from expressly gentle peripheral and universal cyclic-cover interfaces; its separate whole-statement proof is still required. The gentle harmonic modulo16 occurrence has a precise unresolved coordinate/interface boundary and remains blank. It is not inferred by enlarging a full-GT theorem's domain.

The universal tame conditions, a GT realization of the formal examples, actual nonvanishing of the odd character and the ordinary relative quotient remain undecided. The actual radical–CM discrepancy has d2=d3=0 and remaining coordinates in the product of Z/6 over rational primes other than2,3. Neither tome is complete.

## Compilation, visual review and transport

BUILD_SCOPE_PENDING

The checkpoint is streamed into parts of at most95MiB with per-part and concatenatedSHA256 and a complete memberCRC pass. Part(s), reassembly helper and this outgoing note are saved at both prescribed destinations. Exact capture/save results are recorded only after success. No old build, input copy, primary-source PDF or render substitutes for the current full work.
'''.replace('AT',now,1)
(B/'SERIES_BOOK_III_C6_checkpoint_07_out.md').write_text(text)
summary='Tome III.A remains incomplete and active in Chapter1. Current inventory10559:237proved,27known/cited,10295blank/unprocessed;478checks,236human-access,327provenance,127links,83literature and45sourcefindings. C6 has decided84whole native occurrences and added48supporting rows. Full harmonic word with two distinct methods, sixteen-point additional integral scalar proof, complete cubic conjunction and exact elementary arithmetic occurrences are integrated through01as. The actual common-field discrepancy still has d2=d3=0; universal remaining tame tests and the whole ordinary relative quotient remain undecided. Fresh harmonic formal and cubic tame proofs are retained with actual freeze/read/control scopes, pending canonical synthesis. CP07 dual build is running from20:58:30UTC. Messages001–005 applied; third fresh review20:53:33UTC foundmovement/streak0; nextreview andcheckpoint21:52UTC. TomeIII.B retains its legitimate incomplete C5stop with unchanged1416/1417pageeditions.'
(B/'README.md').write_text('# SERIES_BOOK_III_C6 — continuation in progress\n\n'+summary+'\n\nUseful historical/current proof work is retained under message005. Restore attached inputs separately. Current TeX and inventory are the source of record; checkpoint notes give exact build and save scopes.\n')
p=B/'REPORT.md';s=p.read_text();m='## Historical reports retained below';assert m in s;p.write_text('# SERIES_BOOK_III_C6 — current report\n\nINCOMPLETE\n\n'+summary+'\n\n'+s[s.index(m):])
p=A/'REPORT.md';s=p.read_text();m='# Tome III.A — actual opening';assert m in s;p.write_text('INCOMPLETE\n\n## Current C6 state — '+now+'\n\n'+summary+'\n\n'+s[s.index(m):])
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print('CP07 outgoing note and current report headers prepared. Replace BUILD_SCOPE_PENDING with actual validated results before packing.')
