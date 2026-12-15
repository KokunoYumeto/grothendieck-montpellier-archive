from pathlib import Path
from datetime import datetime, timezone
import csv, collections, shutil

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'
now=datetime.now(timezone.utc).isoformat()
def count(name):
    with (A/name).open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
inv=count('INVENTORY.tsv'); c=collections.Counter(r['status'] for r in inv)
assert len(inv)==10560 and c=={'proved':268,'known, cited':27,'':10265},c
assert len(count('CHECK_EVENTS.tsv'))==524
assert len(count('LIBRARY_LINKS.tsv'))==155
assert len(count('PROVENANCE.tsv'))==349
assert len(count('HUMAN_ACCESS_TIERS.tsv'))==249

note=r'''# SERIES_BOOK_III_C6 — checkpoint 09 outgoing note

Prepared AT for the scheduled **22:37 UTC, 13 December 2026** checkpoint. This is a working continuation, not a final. Tome III.A remains active and incomplete in Chapter 1. Tome III.B retains its legitimate C5 two-review progress stop, incomplete, with unchanged 1,416/1,417-page editions; it has not been restarted.

## Current mathematical and review state

The inventory contains **10,560 rows: 268 proved, 27 known and cited, and 10,265 blank/unprocessed**. C6 has decided **114 whole native occurrences**, comprising 112 proved and two known/cited occurrences, and added **49 supporting rows**, comprising 47 proved and two known/cited. The restored native baseline had 109 proved and 23 known/cited rows. Current records have **524 check events, 155 catalogue links, 349 provenance rows, 249 human-access rows, 83 literature entries and 48 source findings**.

Since the CP08 canonical source cutoff, **15 whole native occurrences** have been decided: the whole gentle eighth-root compatibility theorem; eight complete occurrences now bound to the exact existing arithmetic/frame results; the two full native scope remarks; and four complete odd-CM relative/image assertions collected in one strongest theorem. No new auxiliary inventory row was created in this interval. All immutable native source_statement cells remain unchanged.

The fourth fresh hourly review was performed at **21:57:48 UTC**, for its **21:52 UTC** schedule. It found qualifying mathematical movement, with no-movement streak zero. The next fresh review remains **22:52 UTC**, and the next scheduled checkpoint is **23:22 UTC**. The late completion of a checkpoint does not reset either schedule or suspend mathematical work. Building, layout checking, saving and maintaining source credits do not count as separate mathematical movement.

The authenticated message folder was checked again at **22:33:07 UTC**. Messages 001–005 were present and applied; 005 remained the latest. Its retention rule preserves all useful proofs, drafts, WIP, mathematical programs and outputs, proof checks/reproofs and source-reading notes, including recovered historical mathematical payloads. Attached/source copies, old PDF builds, render images, caches and purely administrative duplicates remain outside the package. Exactly four current canonical tome PDFs and four latest compiler logs are included.

CP08 was captured at 22:19:56 UTC and saved at both prescribed destinations at 22:21:58 UTC. Its 52,796,452-byte archive/part had SHA-256 bb6cc946b446f97116d4eb6c21645d1b7ed2ab2999a67ddae108a61c682758e6, with all 3,633 member CRCs checked. The present checkpoint continues that state; no earlier checkpoint is replaced.

## Whole gentle eighth-root-of-two compatibility

Native **152.206** is proved in the strengthened section 01av. The source's original frame coordinate is preserved:
\[
 [\beta_h^{-1}]=(\rho_2^{\rm fr}(h),\rho_2^{\rm fr}(h)).
\]
On the entire multiplier-one gentle group \(M_0\), this coordinate is even. The proof constructs the continuous character
\[
 \nu_2:N_4(4)\longrightarrow\mathbb Z/4
\]
on the full actual Gaussian norm-one group, with
\[
 \ker\nu_2=\{w:w\equiv1\pmod{16}\},\qquad
 \nu_2(W_h)=\rho_2^{\rm fr}(h)/2\pmod4.
\]
Its arithmetic normalization is the positive Kummer coordinate of two divided by two. The actual field identity \(k(E_4[16])=k(2^{1/8})\) fixes this sign and the exact kernel. The exceptional eighth-root-of-two discrepancy therefore vanishes on full GT, where the already proved comparison with the relevant Kummer coordinate applies.

Two complete methods are retained. The arithmetic matching proof uses a same-coordinate arithmetic lift and the already established normalized-kernel result. The direct method proves, for \(m=\rho_2^{\rm fr}(h)/2\),
\[
 W_h\bmod16=\Theta_{16}(m),
 \qquad
 \Theta_{16}(m)=(1+8m^2)I+4mS.
\]
It derives the integral symmetric class-two form of the harmonic conjugator, obtains \(D_h\equiv I\bmod16\) on all \(M_0\), and then calibrates the actual norm-one character arithmetically. It does not merely select a character on every solution of a coarse norm congruence: only the residues lifting to the actual norm-one group are used.

The separate complete 640-line proof froze at **22:10:07 UTC**, with its accepted component interfaces and exposure explicitly recorded. Root read that entire derivation, its full exposure note and all 244 program lines, and reran the finite controls at **22:11:57 UTC**, obtaining the same output. A distinct earlier 511-line reconstruction remains classified outline-informed: an agent-status response had disclosed a target-related outline, so it is not credited as target-unseen work. Its mathematics and the arithmetic matching proof are both retained.

The final 813-line synthesis was read in full at its new passages and against its complete 178-line comparison; all preceding 699 lines remained in their original order, and the original 432-line frame section remained intact. The direct finite unitriangular argument gives a separate concrete way to obtain the class-two relation without importing a full free-profinite centralizer theorem. With
\[
 A=I+E_{12},\quad B=I+E_{23}+E_{34},\quad
 K=[A,B]=I+E_{13}-E_{14},
\]
one has \([K^a,B]=I+aE_{14}\). The frame relation forces
\(\rho^2+2e=0\), whence \(\rho=2m\) and \(e=-2m^2\).
That subargument is credited at its own scope; it is not described as an additional independent whole main theorem.

Seven existing/completed check events record source reading, the two accurately qualified proof procedures, root derivation, finite controls and the final comparison. Integration occurred at **22:21:32 UTC**. No equality between the original frame coordinate and a gentle Schreier/Ihara coordinate is asserted on the whole gentle group.

## Relative pro-two quotients after both odd CM restrictions

The new section **01ax** contains one strongest theorem covering native **152.3, 152.4, 152.224 and 152.174**. Its 500 lines were read in full together with the complete comparison and were integrated at **22:37:32 UTC**.

Retain the original groups and characters:
\[
 R=R_D=D\cap\ker\Phi_2,\quad
 P_D=D\cap\bigcap_p\ker\Phi_p,\quad
 T_D=P_D\cap\ker d_{(3)},
\]
\[
 U_D=T_D\cap\ker W_{\rm odd},\qquad
 V_D=U_D\cap\ker T_{\rm odd},\qquad
 X_2=\operatorname{Hom}_{\rm cts}(N_{\rm ar},\mathbb F_2)^G.
\]
The native \(d_{(3)}\) remains the specified local cube-class map. For each
\(E=P_D,T_D,U_D,V_D\), the subgroup is closed and \(G\)-normal, the entire quotient \(R/E\) is pro-odd, and inclusion induces a topological isomorphism
\[
 \left(E/\overline{[G,E](E\cap H)}\right)_{\max2}
       \xrightarrow{\sim} B_{\rm rel}^{(2)}=B_{\max2}.
\]
All these maps are compatible with the subgroup inclusions.

The original restriction kernels are unchanged:
\[
 \ker\bigl(X_2\to H^1(E,\mathbb F_2)\bigr)
  =\ker\bigl(X_2\to H^1(R_D,\mathbb F_2)\bigr)
  =\bigoplus_{q\ {\rm odd}}\mathbb F_2\psi_q
       \oplus\mathbb F_2\eta_3.
\]
The sums have finite support. This statement concerns the original character space on \(N_{\rm ar}\); it is not replaced by a relative character space on a later subgroup.

The exact joint CM image proved in 01aw gives
\[
 W_{\rm odd}(T_D)=W_{\rm odd}(T_D\cap H)=\mathcal A_4,
\quad
 T_D/U_D\simeq(T_D\cap H)/(U_D\cap H)\simeq\mathcal A_4,
\]
\[
 T_{\rm odd}(U_D)=T_{\rm odd}(U_D\cap H)=\mathcal C_3,
\quad
 U_D/V_D\simeq(U_D\cap H)/(V_D\cap H)\simeq\mathcal C_3.
\]
Matching the same actual harmonic value yields the internal factorization
\[
                         T_D=U_D(T_D\cap H).
\]
Both pairs of indices are infinite, already on the arithmetic intersections.

### Exact hypotheses of the relative extension argument

The proof uses the complete finite character-extension argument already printed in 01k, with \(E_r\) replaced by \(E\). It uses only closed \(G\)-normal inclusions \(E\subset R\) and a pro-odd quotient. The extension to \(R\) is unique, hence \(G\)-invariant. Its restriction to \(R\cap H\) factors through the compact closed pro-odd subgroup
\[
                         (R\cap H)/(E\cap H)\hookrightarrow R/E,
\]
so its value in any finite abelian two-group is zero. Finite characters then identify the relative pro-two quotients.

The finite transversal-transfer formula and the averaged central-cocycle construction are both already fully printed, at their precise references in 01k and 01g. They give the same unique extension. The displayed general lemma in 01g has an additional product hypothesis because it also descends the extension to the ambient \(G\). This descent is not used here. The new section explicitly records this scope and cites the original residual quotient identification to the complete theorem in 01l. No hypothesis \(G=P_DH\), \(G=U_DH\), or \(G=RH\) is inserted.

The separate whole 607-line reconstruction froze at **22:26:54 UTC** before target-proof comparison. Its previously shared components and incidental broad-metadata uncertainty are disclosed in the unchanged 108-line exposure note. No identified target proof was used; no independence is transferred to the accepted deep components. Root read all 607 proof lines, the entire exposure note and all 217 program lines, and reran the controls at **22:28:12 UTC** with identical output.

After that freeze, all four complete indexed records were compared, including the empty individual proof field of the aggregate main statement, and the full relevant available standalone and canonical proofs were read. The 500-line synthesis and complete comparison preserve every native clause and all distinct arithmetic constructions. Five events record the actual source, independent, root, comparison and computation scopes.

### Complete infinitude arguments and the retained native witnesses

In the full quadratic orders at coefficient five, take \(j_4=i\), \(j_3=1+2\omega\), with \(j_4^2=-1\), \(j_3^2=-3\). The maps
\[
       t\longmapsto (1+t j_a)(1-t j_a)^{-1},
       \qquad t\in5\mathbb Z_5,\ a=3,4,
\]
are well-defined norm-one maps and are injective: equality implies \(2j_a(t-s)=0\), and \(2j_a\) is a unit. The principal norm-one subgroups are pro-five. The Gaussian subgroup embeds in \(\mathcal A_4\); cubing is an automorphism on the abelian Eisenstein pro-five subgroup, which therefore embeds in the specified cube target \(\mathcal C_3\). This proves the infinitude of both full targets.

The original split-prime arithmetic witnesses are also fully retained: \((6,6^{-1})\) at coefficient five for the harmonic restriction and \((14,14^{-1})\) at coefficient thirteen for the joint restriction. Actual primary lifts followed by the appropriate pro-two selectors give commutators with every rational Kummer coordinate and every primary action trivial. Their surviving CM values are the negative squares of the specified infinite-order local values. The cubic correction is removed only after its two-primary scope is checked. A complete binomial valuation calculation proves infinite order.

The harmonic corollary's whole-odd organization is retained as well: for an actual arithmetic lift \(m\), take \(a=m^{1-e_2}\) and \(w=[j_2,a]\). Every rational Kummer coordinate cancels, every primary action is trivial, and \(W_{\rm odd}(w)=v^{-2}\). The negative-square map is an automorphism of the entire pro-odd target. This is the same primary-power/commutator method organized on the whole odd part; it is not credited as another independent method.

Finite definition controls keep one original character domain through a chain with odd indices \(5,3,7,11\), check the relative two-primary quotients and unchanged kernel, and check actual matching inside that finite model. Exact quadratic-ring controls modulo \(5^n\) give Cayley and Eisenstein-cube counts \(1,5,25,125,625\). Seven adverse examples check the necessary hypotheses and the limits of the factorization claims. These controls do not establish actual Galois existence or an infinite-image assertion.

## Eight complete occurrences bound to their exact results

The following complete native statements and their full available indexed proofs were compared with the relevant full canonical proofs. Each is bound to the exact identical or stronger printed statement, without a duplicate theorem or an invented independent procedure.

| Native occurrence | Complete printed scope |
|---|---|
| 152.26 | General finite-coefficient annihilator/relative-character isomorphism under normal arithmetic saturation. |
| 152.72 | Actual parity-restricted affine arithmetic quotient, its radical field and compact quotient identifications. |
| 152.120 | Closed derived subgroup \(2\widehat{\mathbb Z}\), next commutator \(4\widehat{\mathbb Z}\), odd-primary abelianness and the full class-two conclusion. |
| 101.126 | Full quadratic arithmetic restriction surjectivity and short exact sequence, with the ordinary relative defect left undetermined. |
| 152.225 | Cubic pure-frame conjugator \(A_h\in F'\), including the coupled frame calculation in the actual \(\Gamma/F'\). |
| 152.66 | Cubic logarithmic character, scalar mod-eight reduction, homomorphism, invariance, generator and exact kernel. |
| 152.145 | Full continuous character-gluing lemma, with the actual compact quotient descent. |
| 152.37 | Simultaneous odd-prime Kummer image on \(G_{K_2}\), obtained by imposing zero in the full coordinate of two. |

For 152.66 the kernel distinction is explicit: the character on the norm-one group has kernel \(\mathcal U^2\), while its pullback to \(M\) has kernel \(T_2^{-1}(\mathcal U^2)\). The full integral similarity argument uses the actual conjugator matrix \(K_h=q(B_h)^{-1}D_h\), not a projective surrogate.

For 152.37 the prescribed tuple \((0,t_1,\ldots,t_m)\) is lifted in \(2\widehat{\mathbb Z}^{m+1}\) on \(G_{\mathbb Q^{\rm ab}}\). The first coordinate is zero in all of \(\widehat{\mathbb Z}\), so the lift fixes every chosen radical of two as well as every root of unity and lies in \(G_{K_2}\).

The first four were integrated at 22:26:46 UTC with one root reuse/check event. The latter four were integrated at 22:35:01 UTC with the actual source-worker and root check events. Their new proof passages preserve all previous proofs and catalogue links. No new computation or human-source reading is credited.

## Two complete scope remarks

The native internal-factorization remark is now printed in full in 01aw. Its formerly unprinted first clause has a complete independent deduction from the already established components: \(P_D/V_D\) is pro-odd; apply the coprime lemma with local parameters \((P_D,P_D,\{1\},V_D,2)\); uniqueness gives full \(G\)-invariance; the arithmetic intersection quotient is a closed pro-odd subgroup. Finite characters give
\[
                   B_H(V_D)^{(2)}\simeq B_H(P_D)^{(2)}
                         \simeq B_{\rm rel}^{(2)}.
\]
The original \(X_2\) kernel follows separately from the absence of a nonzero quadratic character on \(P_D/V_D\). Here “deduction” is source-aware reuse of accepted proofs, not a new independent whole-main procedure.

The full existing Heisenberg counterexample is retained inside that remark. For odd \(p\), \(G=\langle a,b,c\rangle\), \([a,b]=c\), \(H=\langle b\rangle\), \(T=\langle b,c\rangle\), \(V=\langle c\rangle\), one has \(T=V(T\cap H)\), but the two ordinary relative quotients are \(1\) and \(C_p\). An extending character fails full \(G\)-invariance. Both maximal pro-two quotients are trivial, consistently with the precise pro-two conclusion.

The primary-scope remark is printed after the complete theorem in 01l. It states all three native limits: no asserted \(G=E_rH\), odd-prime injectivity without a computation of \(X_r\), and strictness from one nonzero degree-three arithmetic class without a full leading-lattice theorem. The exact already constructed witness has
\[
             \nu_p(w_p)=(u^3-u)(u^3-1)\nu_p(t)\ne0,
             \qquad u=1+p.
\]
All other primary actions vanish and all rational Kummer coordinates cancel. This is enough for the asserted infinite index.

Both remarks were integrated at **22:36:55 UTC**, with two actual source/root events and precise tier-d deductions. No catalogue links were invented for these uncatalogued native remarks. All preceding chapter text was preserved.

## Useful ongoing work and remaining limits

Work has begun on the fifth-CM intersection theorem, including its finite \(J_5[8]\) and \(J_5[3]\) gates. The complete elementary quadratic--quartic common-field lemma has a root source-aware draft and comparison: if \(K/\mathbb Q\) is quadratic, \(F/\mathbb Q\) is cyclic quartic, and \(K\cap F=\mathbb Q\), then
\[
 [K^{\rm ab}\cap F^{\rm ab}:\mathbb Q^{\rm ab}]\le2.
\]
The proof gives a central commutator of order at most two and specializes to
\(K_4^{\rm ab}\cap K_5^{\rm ab}=k(5^{1/4})\).
This draft remains useful WIP at the present inventory cutoff; its native row and the much stronger whole fifth-CM main theorem are still blank.

A separate worker is reconstructing the whole fifth-CM theorem from its literal statement and explicitly accepted components before target-proof exposure. A source-aware worker is separately auditing the received proof and its actual finite-level assertions. Their work is retained at its actual completed scope. No partial reconstruction is labelled a complete independent proof.

The universal tame conditions, an actual GT realization of the formal examples, actual nonvanishing of the odd character and the whole ordinary relative quotient remain undecided. The new odd-CM relative results identify maximal pro-two quotients; they do not prove the ordinary relative defect zero. Neither tome is complete, and no human expert manuscript review is claimed.

## Compilation, visual review and transport

BUILD_SCOPE_PENDING

The checkpoint is streamed into transport parts of at most 95 MiB, with per-part and concatenated SHA-256 and a complete member-CRC pass. The parts, reassembly helper and this outgoing note are saved at both prescribed destinations. Exact capture and save results are recorded after success. No old build, input copy, primary-source PDF or render substitutes for the current useful mathematical work.
'''.replace('AT',now,1)
(B/'SERIES_BOOK_III_C6_checkpoint_09_out.md').write_text(note)
summary='Tome III.A remains incomplete and active in Chapter1. Current inventory10560:268proved,27known/cited,10265blank/unprocessed;524checks,249human-access,349provenance,155links,83literature and48sourcefindings. C6 has decided114whole native occurrences and added49supporting rows. Whole gentle eighth-root compatibility, eight exact arithmetic/frame occurrences, both native scope remarks, and the complete odd-CM relative/image conjunction are integrated through01ax. The original relative pro-two quotient and X2 kernel survive the full pro-odd restrictions; all four full/arithmetic indices are infinite. Whole ordinary relative quotients and universal remaining tame conditions stay undecided. Fifth-CM finite-level/intersection work is in progress with a complete elementary common-bound draft retained. Messages001–005 applied; fourth fresh review21:57:48UTC foundmovement/streak0; nextreview22:52UTC and checkpoint23:22UTC. CP09 due22:37UTC, latest planned integration22:37:32UTC. TomeIII.B retains its legitimate incomplete C5stop with unchanged1416/1417pageeditions.'
(B/'README.md').write_text('# SERIES_BOOK_III_C6 — continuation in progress\n\n'+summary+'\n\nUseful historical/current proof work is retained under message005. Restore attached inputs separately. Current TeX and inventory are the source of record; checkpoint notes give exact build and save scopes.\n')
p=B/'REPORT.md';s=p.read_text();m='## Historical reports retained below';assert m in s
p.write_text('# SERIES_BOOK_III_C6 — current report\n\nINCOMPLETE\n\n'+summary+'\n\n'+s[s.index(m):])
p=A/'REPORT.md';s=p.read_text();m='# Tome III.A — actual opening';assert m in s
p.write_text('INCOMPLETE\n\n## Current C6 state — '+now+'\n\n'+summary+'\n\n'+s[s.index(m):])
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print('CP09 note/report headers prepared from current268/524 source state. Replace BUILD_SCOPE_PENDING with actual validated results before packing.')
