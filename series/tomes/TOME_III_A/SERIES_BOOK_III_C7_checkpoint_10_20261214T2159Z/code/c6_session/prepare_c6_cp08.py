from pathlib import Path
from datetime import datetime, timezone
import csv, collections, shutil
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat()
with (A/'INVENTORY.tsv').open(newline='') as f:inv=list(csv.DictReader(f,delimiter='\t'))
c=collections.Counter(r['status'] for r in inv)
assert len(inv)==10560 and c=={'':10280,'proved':253,'known, cited':27}
note=r'''# SERIES_BOOK_III_C6 — checkpoint 08 outgoing note

Prepared AT for the scheduled 21:52 UTC checkpoint on 13 December 2026. This is a working continuation, not a final. Tome III.A remains active in Chapter 1 and incomplete. Tome III.B retains its legitimate C5 two-review progress stop, incomplete, with unchanged 1,416/1,417-page editions; it has not been restarted.

## Messages, actual review and retained work

Messages 001–005 are applied. The authenticated folder was rechecked at 21:58 UTC; message 005 remained the latest. Its retention rule preserves all useful proofs, drafts, work in progress, mathematical programs and outputs, proof checks/reproofs and source-reading notes, including recovered historical mathematical payloads. Attached/source copies, old PDF builds, images, caches and purely operational duplicates remain external. Exactly the four current canonical tome PDFs and four latest compiler logs are included. No earlier saved checkpoint is deleted or replaced.

The fourth fresh hourly review was recorded at **21:57:48 UTC**, for its **21:52** schedule, after continued proof reading and context restoration. It found qualifying mathematical movement, with no-movement streak zero. Its inventory census preceded the seven joint-image decisions integrated at 21:59:41 UTC. The next review remains **22:52 UTC**, and the next scheduled checkpoint is **22:37 UTC**. The late completion of this checkpoint does not reset either schedule or stop mathematical work. Builds, checking layout, source-credit maintenance and saving do not count as separate mathematical movement.

## Exact source and inventory state

The inventory contains **10,560 rows: 253 proved, 27 known and cited, and 10,280 blank/unprocessed**. C6 has decided **99 whole native occurrences** (97 proved deductions and two known/cited occurrences), and added **49 supporting rows** (47 proved and two known/cited). The restored native baseline had 109 proved and 23 known/cited rows. There are **509 check events, 245 human-access rows, 337 provenance rows, 142 result-library links, 83 literature entries and 48 source findings**. Blank entries remain unprocessed. No human expert review or whole-tome completeness is claimed.

Since checkpoint 07, **15 whole native occurrences and one supporting proposition** have been decided and integrated. The new printed sections are 01at (cubic tame characters and exact kernel), 01au (formal harmonic nonimplication), 01av (both gentle frames and their dyadic congruences), and 01aw (exact joint odd CM image). The general Kummer parity theorem in 01i is strengthened in place, and three bounded human-source findings are added to the appendix. Native source_statement cells remain unchanged. Identical results share their strongest printed statement, and every distinct complete method is retained.

## The exact joint odd CM image

Seven native occurrences, 152.89, 101.26, 152.236, 152.114, 101.41, 152.162 and 101.54, now have one strongest main theorem and two lemmas. Write
\[
D=M\cap\bigcap_q\ker\rho_q,\qquad
P_D=D\cap\bigcap_p\ker\Phi_p,
\]
\[
T_D=P_D\cap\ker d_{(3)},\qquad
U_D=T_D\cap\ker W_{\rm odd},\qquad
V_D=U_D\cap\ker T_{\rm odd}.
\]
The native tame-class map d_(3) is preserved. With
\[
\mathcal C_3=\prod_{\ell\ge5}(\mathcal N_{3,\ell,\rm odd})^3,
\qquad \mathcal A_4=N_4(4)_{\rm odd},
\]
the new theorem proves
\[
(T_{\rm odd},W_{\rm odd})(T_D)
=(T_{\rm odd},W_{\rm odd})(T_D\cap H)
=\mathcal C_3\times\mathcal A_4,
\]
\[
T_{\rm odd}(U_D)=T_{\rm odd}(U_D\cap H)=\mathcal C_3.
\]
It also proves the topological quotient isomorphisms
\[
T_D/V_D\simeq\mathcal C_3\times\mathcal A_4,
\qquad U_D/V_D\simeq\mathcal C_3,
\]
and the internal factorizations
\[
T_D=V_D(T_D\cap H),\qquad U_D=V_D(U_D\cap H).
\]
The entire coefficient-three cubic frame is the identity on the larger group P_D. This is a full integral identity, not only a residue or cube-class statement. The coefficient-two level-four factor is pro-two and consequently has trivial odd projection. These coefficient restrictions are explicitly distinguished from the primary order of a group element.

The proof uses actual arithmetic elements, with every rational Kummer coordinate and every primary action checked simultaneously. At each coefficient prime ell at least five, local Eisenstein inertia realizes every prescribed value in the cyclic three-primary norm-one group of exact order
\[
3^{v_3(\ell-\chi_{-3}(\ell))}.
\]
The constructed element is pro-three; its uncorrected Tate value and full corrected cubic frame agree because the possible correction is two-primary. For the exceptional primary order three, an arithmetic element a with full multiplier 1+3e_3 cancels the Kummer coordinates. The separately reconstructed order uses
\[
b_1=[j_3,b_0],\qquad g=ab_1a^{-1}b_1^{-4}.
\]
The received order first forms
\[
y=ab_0a^{-1}b_0^{-\kappa},\qquad g'=[j_3,y].
\]
Both yield the full pair (v^6,1), with all required kernels imposed. Their words are not asserted equal. The proof does not assume b_1 itself is pro-three. At the end, compactness of the actual arithmetic image supplies one preimage for every infinite tuple; no convergence of an ordered noncommuting infinite product is assumed.

The separately frozen 590-line whole-theorem derivation was completed at 21:40:14 UTC before its worker read the target proof. Its shared established interfaces and prior related exposure are expressly recorded. Root read that entire derivation, all 907 lines of the final synthesis, its full comparison, all seven exact native statements and the complete surrounding received proof. Comparison identifies the same mathematical method, so it is printed once with both fully calculated filter orders. The arbitrary local order expansion written after comparison is not retroactively included in the independent freeze.

The finite definition controls were rerun by root at 21:41:46 UTC with identical output: 189 harmonic cases, 108 non-three cubic cases, 81 exceptional-three correction cases, 78 split/inert local norm preimages and three adverse examples. These check finite algebra, not actual Galois existence or an infinite-image assertion.

### Human inputs and the single global root ambiguity

Hain and Matsumoto (2003, §8.5, printed p.151) state the tangentially based pro-p action and its unramifiedness outside p in the specialization used here. The pro-unipotent passage begins on p.152; no outer-to-based lifting inference is substituted for the actual source statement. Root read and viewed both full pages. The source checker additionally read its precisely recorded contextual pages.

Milne (1997, MF110 v1.10 of 22 May 1997, Theorem 12.27, p.124) supplies the finite torsion/ray-class reciprocity theorem. Its subsequent adelic heading is explicitly omitted, and the short accompanying proof is not described as a complete new proof of complex multiplication. Milne (2020, CFT v4.03) supplies local reciprocity at I.1.1 and I.1.8–1.11, finite ray classes at V.1.7 and V.3.5–3.6/Remark 3.8, and local/global compatibility at **Proposition V.5.2**, with V.5.3, V.5.5 and Remark V.5.7(a).

The chapter proves the intervening elementary steps in full: cofinal integer moduli, compact lifting of compatible ray-class conditions, the exact **single diagonal global mu_6** kernel, injectivity of one supported local unit subgroup and the multiplicative normalization section modulo 2(1−omega). A separate local mu_6 quotient is not taken at each coefficient. The actual raw Tate normalization remains the previously established geometric/arithmetic input; it is not inferred merely from a CM class modulo global units. Root's exact current source text/image scopes and the source checker's larger bounded scope are separately recorded, with no transferred reading or human expert review.

The full finite Heisenberg counterexample is retained. It shows why the internal factorizations alone do not identify ordinary relative coinvariants: extension of a character from the smaller subgroup can fail invariance under cross-conjugation of the arithmetic intersection. That counterexample does not, by itself, settle the additional relative-pro-two/X2 clause of the native internal-factorization remark; the original row remains blank.

## Cubic tame characters and the complete closed kernel

Native 101.8, 101.50 and 101.62 share the complete strongest cubic theorem in 01at; native 101.81 has the arithmetic-vanishing lemma. The full actual tame cube-class map is retained, including all closed-kernel equalities, the global cube quotient, the actual discrepancy comparison and the specified R_D restrictions. Both small coefficient primes are treated separately. Arithmetic vanishing has two complete proofs: the exact integral Anderson-character identity and the actual cubic division-field inclusion in the radical field.

The character proof froze separately at 20:56:49 UTC; the whole-main reconstruction froze at 21:20:10 UTC using the already established character theorem and stated actual CM/local interfaces. Root read both complete derivations and both programs, and reran their controls at their recorded times. The independent character and assembly scopes are distinct; neither is credited with reproving the supplied deep components. The final 560-line chapter also explicitly supplies the compact cubic-cover homology comparison, the local quotient identifications and compact-product topology.

The result does not prove that the remaining tame cubic characters vanish universally on GT. Their exact kernel and arithmetic restriction are established, while the actual universal vanishing question remains open in this work.

## Formal harmonic nonimplication: both full methods

Native 152.146 is proved in 01au. The formal Alexander data satisfy every specified integral Kummer vanishing and logarithmic Anderson condition and all dyadic identities, while a designated harmonic square residue condition fails. Two genuinely different complete constructions are retained: the source method uses an arithmetic coefficient projection at a prescribed prime at least five; the separate method uses a full tame Teichmueller construction at coefficient five. Nontrivial Anderson constants are retained rather than lost by taking derivatives.

The separate 544-line proof froze at 20:56:14 UTC. Root read it and its complete 242-line program and reran the 2,205-word/finite-CRT controls. The exact integral prime-index Anderson quotient is used with roots adjoined before reduction. An initial parent-supplied formula transcription was corrected before the freeze and remains honestly disclosed; it is not a finding against a human source. These are formal integral examples. No actual GT realization is asserted.

## Whole gentle parity and the two genuine gentle frames

Native 152.254 strengthens the existing all-Kummer-parity theorem in 01i on the entire gentle group, in both signed conventions and for every positive integer. The complete universal cyclic-cover symmetry proof, gentle peripheral NS calculation, arithmetic normalization and already established full-GT joint-image suffix are retained. The proof obtains the full crossed law from the abelian action on the universal cyclic cover and does not import the pentagon. Reflection and transition calculations retain their exact signs. A genuinely statement-led 278-line whole proof froze before target-proof comparison; the separate source-aware 339-line reconstruction is not counted as blind independent work. Root read both entire proofs and programs and reran both controls.

Section 01av decides native 152.168 and 152.190 and adds one necessary signed-action proposition. The original H17 frame definition is preserved:
\[
[\beta_h^{-1}]=(\rho_2^{\rm fr}(h),\rho_2^{\rm fr}(h)).
\]
The actual gentle signed braid action is constructed before taking matrix quotients. The signed degree kills the possible central exponent; the distinct square/cube central tests are also retained. The braid relation and actual surjectivity determine the unique normalized upper-unipotent intertwiner D. The proof establishes both full integral frame homomorphisms T and W, their signed centralizers and their dyadic level-four targets.

The cubic level-four assertion has both complete proofs: the finite centralizer intersection with V_4, and the integral abelianization argument with determinant 3. The trace-one generator Rcal=UL has determinant form a²+ab+b²; the Eisenstein generator R=−Rcal has determinant form a²−ab+b². The corresponding sign slip in an AI source is corrected without attributing it to a human paper.

For the original frame kernel, the modulo-sixteen lemma proves beta lies in gamma_3 F integrally before reduction, followed by q_16(beta)=D mod16=W mod16=I. A reinterpretation using a gentle Schreier/Ihara kernel requires exactly the additional inclusion ker rho_sch ⊆ ker rho_fr. No equality of those coordinates on the full gentle group is silently asserted.

### Three bounded Harbater–Schneps findings

The primary 37-page author version was read at the exact relevant passages, with the full images of pp.14–15 actually inspected. The appendix now records three repaired typographical steps: the inverse conjugator in Proposition 3, the terminal negative x exponent in the displayed F(sigma_2) calculation, and the inverse central braid factor in the F(z) calculation. Each repair is derived in full. The propositions' conclusions and formula (7) remain unchanged. These are source-aware same-model readings, not an independent human expert review.

## Useful work retained but not yet decided at this source cutoff

Whole native 152.206, the gentle eighth-root-of-two compatibility theorem, remains **blank**. Its full source-aware arithmetic matching proof has been read and checked by root and has two actual CHECK events. The required separate target-unseen whole-main reconstruction is now in progress with only literal native statement cells and explicitly accepted components supplied.

A second useful whole derivation froze at 21:55:34 UTC. It is correctly classified **outline-informed**, because an agent-status response unexpectedly disclosed a target-related proof summary before the worker began. That incident does not receive independent target-unseen credit. The resulting 511-line proof develops the stronger direct calculation
\[
W_h\bmod16=\Theta_{16}(\rho_2^{\rm fr}(h)/2),\qquad
\Theta_{16}(t)=(1+8t^2)I+4tS.
\]
It derives the integral symmetric class-two normal form of beta, proves D mod16=I for every gentle multiplier-one element, constructs nu_2 on the whole actual norm-one group using k(E_4[16])=k(2^(1/8)), proves the exact congruence kernel and the positive arithmetic sign, and gives the full-GT discrepancy consequence under the full-GT-only coordinate comparison.

Root read all 511 proof lines, the complete exposure note and all 219 program lines, rederived the mathematics and reran the controls at **22:00:24 UTC** with identical output. The finite controls exhaust the 256-element matrix image, all 65,536 pair commutators and 1,024 next commutators, and test 257 integral half-exponents and nine adverse examples. In particular q_32([x,[x,y]]) is nonidentity, so the modulus-sixteen argument cannot be extended to modulus32 by the same claim. Both the earlier arithmetic matching method and this distinct direct method are being preserved in the full proposal. They remain useful WIP during the CP08 canonical build freeze.

The universal tame conditions, a GT realization of the formal examples, actual nonvanishing of the odd character and the whole ordinary relative quotient remain undecided. The actual radical–CM discrepancy already has its exceptional coordinates at two and three settled on full GT, and the remaining coordinates lie in a product of Z/6 over the other rational primes. The larger gentle native theorem is not marked proved merely by enlarging that full-GT result's domain. Neither tome is complete.

## Compilation, visual review and transport

BUILD_SCOPE_PENDING

The checkpoint is streamed into parts of at most95MiB with per-part and concatenated SHA256 and a complete member-CRC pass. Part(s), the reassembly helper and this outgoing note are saved at both prescribed destinations. Exact capture/save results are recorded only after success. No old build, input copy, primary-source PDF or render substitutes for the current full work.
'''.replace('AT',now,1)
(B/'SERIES_BOOK_III_C6_checkpoint_08_out.md').write_text(note)
summary='Tome III.A remains incomplete and active in Chapter1. Current inventory10560:253proved,27known/cited,10280blank/unprocessed;509checks,245human-access,337provenance,142links,83literature and48sourcefindings. C6 has decided99whole native occurrences and added49supporting rows. Full cubic tame characters/kernel, both formal harmonic nonimplication methods, whole gentle parity, both gentle integral frames and exact joint odd CM images are integrated through01aw. The actual common-field discrepancy still has its exceptional two/three coordinates settled on fullGT; universal remaining tame tests and the whole ordinary relative quotient remain undecided. Whole gentle eighth-root compatibility stays blank pending a genuinely separate target-unseen main proof; its source-aware matching proof and distinct outline-informed direct modulo16 proof are useful checked WIP. CP08 canonical sources froze21:59:41UTC for the scheduled21:52UTC build. Messages001–005 applied; fourth fresh review21:57:48UTC foundmovement/streak0; nextreview22:52UTC and checkpoint22:37UTC. TomeIII.B retains its legitimate incomplete C5stop with unchanged1416/1417pageeditions.'
(B/'README.md').write_text('# SERIES_BOOK_III_C6 — continuation in progress\n\n'+summary+'\n\nUseful historical/current proof work is retained under message005. Restore attached inputs separately. Current TeX and inventory are the source of record; checkpoint notes give exact build and save scopes.\n')
p=B/'REPORT.md';s=p.read_text();m='## Historical reports retained below';assert m in s;p.write_text('# SERIES_BOOK_III_C6 — current report\n\nINCOMPLETE\n\n'+summary+'\n\n'+s[s.index(m):])
p=A/'REPORT.md';s=p.read_text();m='# Tome III.A — actual opening';assert m in s;p.write_text('INCOMPLETE\n\n## Current C6 state — '+now+'\n\n'+summary+'\n\n'+s[s.index(m):])
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print('CP08 outgoing note and current report headers prepared. Replace BUILD_SCOPE_PENDING with actual validated results before packing.')
