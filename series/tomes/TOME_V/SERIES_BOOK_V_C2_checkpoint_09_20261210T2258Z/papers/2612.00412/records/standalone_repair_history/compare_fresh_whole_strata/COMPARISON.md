# Full post-freeze comparison of the fresh whole-stratum derivation

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; `/root/archive_inventory`.

## Verdict and boundary

**PASS for the complete target stated in the assignment, with the explicitly permitted input statements.** I read the entire fresh derivation, all **631 lines / 49105 bytes**, and then the entire prepared positive chapter, all **1235 lines / 55703 bytes**. I checked the actual formulas, domains, joins, continuity corners and induction dependencies. I found no mathematical gap requiring a correction to the frozen fresh derivation.

This is a nonwriter mathematical review after the fresh author's freeze. The reviewer was already exposed to the earlier proof and authored its integration derivative; this review does not acquire a new independence claim. The fresh author's separate statement-only process is recorded by its assignment, exposure log and manifest. The hashes and exact read order have been verified. This report does not replace the root's process record with an inferred reconstruction of unseen tool history.

The fresh proof establishes the specified forward tameness, the ordinary compact-open holink Hurewicz property for arbitrary parameter spaces, the strong compatible neighborhood data, arbitrary closed unions of whole original strata, and the finite-poset extension. Its use of the permitted metric completion and Quinn approximate-lifting statements is explicit. Their underlying source proofs were not supplied to the fresh author or re-proved in the fresh derivation. The May–Sigurdsson input is unused. This assessment is mathematical review by another model instance, not human or formal verification.

No frozen file, canonical chapter or canonical registry was modified. No content was sent to the still-isolated singular-fibre reader.

## 1. Verified objects and read order

| File | Bytes | Lines | SHA256 |
|---|---:|---:|---|
| `ASSIGNMENT.md` | 5429 | 21 | `af21eb1d14a621143d9a81ddec22cd39fa9029ed20f0fb4012c55dee30eb846d` |
| `EXPOSURE_LOG.md` | 2050 | 19 | `5531a484e61d5f90ff5bc90a13bd47ab17cc53ae12e6ca46a591a7b34b253d7b` |
| `FROZEN_MANIFEST.md` | 856 | 15 | `2d72797235e43279387ca37c06cf13258e7e590d122ac986102a2ce5fb94c762` |
| `DERIVATION.md` | 49105 | 631 | `f813ed1567f2d8d14ed3a68f1d51152a62ddad17a673ddc2558e1afa8715445c` |
| Prepared `02l_whole_strata.tex` | 55703 | 1235 | `0f39cd35f93554b67ab97ed72d3c88ffffdd7c421ec624e76d60b4c9e9f98cc5` |

The manifest records the fresh freeze at **2026-12-10T17:58:26.349426Z**. The first read verified the files and read the complete assignment and exposure log. The manifest and fresh derivation were then read in consecutive ranges 1–160, 161–320, 321–480 and 481–631. Only after completing that reading did I re-read the prepared chapter in ranges 1–310, 311–620, 621–930 and 931–1235. No external source proof was opened during this comparison.

The exposure log states that the author read only its assignment and its own developing work, used no browsing or search snippet, and consulted no subagent before freezing. This is the second fresh attempt; the earlier partial exposed attempt is not substituted for it.

The machine-readable hash receipt accompanying this report is authoritative for the digest transcription. All four fresh files were checked again after the full readings and remained byte-identical.

## 2. Scope correspondence

The two proof statements have the same specified ambient object: a metric space with a finite closed filtration and the given original, nonempty strata. The pair spaces are the actual subspaces \(S_i\cup S_j\), their forward-taming maps are supplied on open neighborhoods, and their holink evaluations have the arbitrary-parameter Hurewicz property. The conclusion preserves each original stratum at every deformation time less than one.

For a closed whole union \(Y\), both proofs use the actual map

\[
q:\operatorname{holink}(X,Y)\longrightarrow Y,
\qquad q(\omega)=\omega(0).
\]

The identification between their total spaces is the identity on the same continuous functions \(I\to X\), equipped with the same restricted uniform metric from a bounded compatible metric on \(X\). Thus the comparison does not replace the ordinary path-space topology or discard paths whose positive portions visit several strata.

The fresh proof's strong-data statement matches the assignment: downstairs and upstairs neighborhood deformations, the exact identity \(q\widetilde h=h(q\times\mathrm{id})\), fixation of every point above the closed skeleton, and terminal image above that skeleton. The optional NDR function is also supplied. Its finite-poset conclusion includes every lower union in the induced poset on \(Y\), with the closedness calculation explicitly given at the end of §10.

## 3. Reindexing and retained spaces — §§1–2 and 10

For a closed whole union \(Y\), the fresh proof puts its labels first, preserving their previous relative order. Prefixes are precisely \(Y\cap X^r\) in the first block and \(Y\cup X^r\) afterwards, so they remain closed. The actual map of underlying spaces is \(\mathrm{id}_X\).

An inverted pair has original indices \(i<j\), with \(S_j\subset Y\) and \(S_i\cap Y=\varnothing\). In its pair space \(D=S_i\cup S_j\), the identities

\[
S_i=D\cap X^i,\qquad S_j=D\cap Y
\]

prove that both pieces are closed and open. The new lower piece has its identity deformation on itself; the corresponding holink is empty, with the exact vacuous lifting argument written in the proof. Other pairs retain the same maps and spaces. No component is split.

For incomparable poset labels, the two closed lower unions give the same clopen-pair argument through their intersections with \(S_p\cup S_q\). For a lower subset \(K\) of the labels retained in \(Y\), the exact subset is

\[
X_K=Y\cap X_{\downarrow_P K},
\]

which is closed in \(X\). These formulas justify both indexing transports and the final induced-poset strong data. They do not use an all-or-nothing incidence assertion.

## 4. Strong compatible data — §3

This construction uses ambient forward tameness of \(J\), only after that tameness has been proved in the induction. The positive-prefix function \(b(\omega)\) exists on the metric path-space neighborhood by a locally finite partition of unity. Every active prefix is admissible, so their finite maximum is admissible and bounds the weighted average. Consequently \(\omega([0,2b(\omega)])\subset W\).

The support radius

\[
\varepsilon(\omega)=\min\{b(\omega),d(q\omega,J)\}
\]

is zero precisely above \(J\). Off that subset the modified portion is

\[
G\!\left(\omega(t),s\left(1-\frac{t}{\varepsilon(\omega)}\right)\right),
\qquad 0\le t\le\varepsilon(\omega).
\]

For every positive path time in this portion, the deformation time is strictly less than one. The original stratum of \(\omega(t)\) therefore stays outside \(Y\), even when different positive path times belong to different strata. At the joining time the formula is \(G(\omega(t),0)=\omega(t)\). At zero it is exactly \(h(q\omega,s)\).

Above \(J\) the entire path is left unchanged. As a path approaches one based at \(j\in J\), the support radius tends to zero; uniform convergence of the initial prefixes and the fixed compact track \(G(j,I)=\{j\}\) prove uniform path-space continuity. This verifies fixation, projection, terminal image and continuity of the strong data, including the boundary that full-path composition would not fix. Empty and full skeleta are explicitly handled.

## 5. Exactification of the smaller-system approximate lift — §5

The fresh proof does not treat an approximate lift as an exact lift. It starts with the supplied jointly continuous projection extension \(g(d,s,a)\), including the exact initial identity \(g(d,0,a)=F(d,0)\). For positive path time it uses

\[
v(s,t)=s(1-t),\qquad
a(s,t)=\frac{s(1-t)}{s(1-t)+t},\qquad
R(d,s,t)=P(d,v(s,t),a(s,t)).
\]

The denominator is positive and \(a<1\) on the stated domain. The admissibility function \(m(w,c)\) is continuous and nondecreasing in \(c\). Its relative closed subset is the union of \(s=0\) and \(t=1\); on both pieces \(R=f\), so the full prefix is strictly admissible. The cutoff interpolation between \(c_0\) and one stays admissible because the admissible parameters form a downward interval. Hence \(b=tc>0\), \(b(d,0,t)=t\), and \(b(d,s,1)=1\).

For the resulting \(Q\), these identities give

\[
qQ=F,\qquad Q(d,0)=f(d),\qquad Q(d,s)(1)=f(d)(1).
\]

At \(t=0,s>0\), the parameters tend to \((s,1)\). At \(t=0,s=0\), the approximation coordinate can vary, but continuity on the compact last-coordinate interval and the exact initial identity of \(g\) give the required uniform limit. The prefix error tends locally uniformly to zero. This proves the claimed joint continuity in both regimes. Every positive evaluation remains in the specified complement \(T\).

This exactification is used only for the already completed smaller system \(q_B\), with genuinely stratum-preserving base homotopies on each finite subinterval before terminal time.

## 6. Extension and blending — §§6 and 8.2–8.3

The displacement restriction

\[
\sup_s d(D(x,s),x)<d(x,A)
\]

contains every point of \(B\) and makes both the reverse-deformation path family and the endpoint map extend continuously by the identity across \(A\). The restricted domain away from \(A\) remains open in \(X\setminus A\); the part in \(A\cup B\) is a neighborhood of \(A\) there.

The completion input is applied with the closed parameter subset where the initial paths are constant. The diagonal used in §6 has the exact boundary identity

\[
K(x,s)=\widehat H(x,\sqrt s)(1-\sqrt s)
      =G(x,\sqrt s[1-(1-\sqrt s)])=G(x,s)
\]

on that subset. Off it, \(1-\sqrt s>0\) for \(s<1\), so the value stays in the original top stratum \(T\). Both endpoints are correct.

For the blending formula, the support of \(\beta\) is contained in the relative-open domain of \(K\), and \(\beta=1\) on a neighborhood of \(B\). Thus the branch with \(\beta<1\) occurs only in \(T\). Its second time coordinate is

\[
\frac{s(1-\beta)}{1-s\beta}.
\]

The denominator is positive on that branch, the value lies in \(I\), and it is strictly less than one for \(s<1\). The controlled-track restriction places the inner point in the pairwise taming domain. At \((s,\beta)\to(1,1)\), the inner point tends to \(A\), where the pairwise deformation fixes the point uniformly over its compact time interval. This verifies the potentially nontrivial joining corner. Support containment handles the domain edge; the same compact-track argument handles approach to \(A\) without requiring \(\beta\) to extend there.

In §8.2, the larger parameter space \(\mathcal M_E\) and its closed subset \(C_E\) satisfy precisely the completion hypotheses. On \(C_E\), \(r_B(x)=x\) gives

\[
\mathcal T_E(x,\gamma)(t)
=h((x,\gamma),1-t)
=\mathcal T_L(x,\gamma)(t).
\]

This is the equality needed later on the overlap, including the reversed-path branch on \(A\). Every application of the approximate-lifting statement is to \(X\setminus A\), with \(n-1\) strata; the paths \(\mathcal T_L(r_B(x),\gamma)(1-s)\) remain in the original stratum of \(r_B(x)\) for \(s<1\). Locally finite pasting of the finite parameter intervals is valid on the half-open interval.

## 7. Relative interpolation and endpoint correction — §§8.4–8.5

The parameter pair is exactly

\[
(D\times I_u,D\times\{0,1\}),
\]

with the explicit product NDR data. Both prescribed side lifts begin at the same \(\lambda_d\) and project to the same \(a_d(s)\). Thus the permitted relative HLP applies to the original pair fibration \(q_{AT}\); no ambient \(n\)-stratum fibration is assumed.

The initially supplied interpolation \(K\) may move its path endpoint. With

\[
b(d,u,s)=K(d,u,s)(1),\qquad \epsilon=u(1-u)s,
\]

the corrected path first follows the rescaled \(K\)-path, then the trace of \(b\) from time \(s\) back to zero. Since \(0\le\epsilon\le1/4\), the first denominator is bounded away from zero. The two pieces agree at the join; all positive values are in \(T\); the final endpoint is exactly \(b(d,u,0)=x_d\).

At \(u=0,1\), the side endpoints were already constant at \(x_d\), so the shrinking added trace tends uniformly to that point. At \(s=0\), the trace times all tend to zero. These observations, together with uniform continuity of the limiting first path, prove continuity at every zero of \(\epsilon\). Both original side lifts and the initial path remain unchanged.

The direct pair lift is separately made endpoint-fixed by the exact formula

\[
P_T(x,\gamma,s)(t)=J(x,\gamma,s(1-t))(t).
\]

Its start is \(\gamma(s)\), its endpoint is \(x\), and its initial path is \(\lambda(x)\). The cutoff \(\rho\) is one near \(B\) and supported inside the overlap neighborhood. The middle branch therefore lies in \(O\cap T\), and its interpolation parameter \(1-\rho\) has the prescribed side values. Outside the overlap the formula is locally the pair lift; near \(B\) it is locally \(P_E\). The final completion across the closed subset \(x\in A\) consequently has the exact branch

\[
\mathcal T(x,\gamma)(t)=\gamma(1-t)
\]

there and retains the original positive-time stratum elsewhere. This closes the auxiliary construction without presupposing the ambient holink fibration.

## 8. Full ordinary holink lifting — §9

This is the decisive additional construction. Its domain is the whole ordinary universal lifting space

\[
\mathcal U=\{(\omega,\gamma)\in\operatorname{holink}(X,A)\times A^I:
\omega(0)=\gamma(0)\}.
\]

No restriction is imposed on the positive-time strata of \(\omega\). For each small positive \(t\), the auxiliary transport is used with the single parameter point \(x=\omega(t)\), which belongs to some original stratum outside \(A\). Continuity of the auxiliary transport on its entire domain permits that stratum to vary with \(t\).

The path \(\eta_{\omega,\gamma,s,t}\) starts at \(r(\omega(t))\), reverses the retracted initial prefix, then follows the prescribed base path up to \(\gamma(s)\). Its two halves agree at \(\omega(0)=\gamma(0)\), and its dependence on all parameters is continuous, including \(t=0\).

For

\[
\alpha=\frac{t}{t+s(\delta(\omega)-t)},
\]

the value is positive, at most one, and equals one at \(s=0\) and at \(t=\delta(\omega)\). Therefore the middle branch of \(\mathcal L\) agrees exactly with the unchanged path at the cutoff and gives the exact initial lift. Every positive path value stays outside \(A\) by the original-stratum property of \(\mathcal T\).

At \(t=0,s_0>0\), \(\alpha\to0\) and the limiting transport parameter lies on \(x\in A\); the reversed-path branch gives \(\gamma(s_0)\). At the corner \((s,t)=(0,0)\), the entire \(\eta\)-path converges uniformly to \(c_a\) and \(\omega(t)\to a\). Thus

\[
\mathcal T(\omega(t),\eta)\longrightarrow
\mathcal T(a,c_a)=c_a
\]

in the uniform path metric. Evaluation then converges to \(a\) for every possible \(\alpha\), whether or not \(\alpha\) itself converges. This checks the joint corner needed for the full initial condition.

The output satisfies \(q\mathcal L=\gamma\), \(\mathcal L(\omega,\gamma,0)=\omega\), and has the original terminal endpoint. Compact-open adjunction gives the continuous universal lift. For an arbitrary parameter space \(D\), the map \(d\mapsto(f(d),F(d,-))\) into \(\mathcal U\) is continuous by adjunction with the locally compact interval; pulling back \(\mathcal L\) proves the stated arbitrary-parameter Hurewicz property.

## 9. Composition and the induction count — §§7 and 10

The composition for a larger initial union uses the first-stratum taming just established and the lower-stage taming of \(Y\setminus A\) in \(X\setminus A\). Its two global cutoffs have literal support containment. The displacement bound extends the second homotopy continuously across \(J\), and the controlled-track restriction places every relevant endpoint inside \(N_1\).

In the final endpoint analysis, \(\theta=1\) gives an endpoint in \(B\), retained there by \(G\) when its second time is less than one; at time one the track-control condition puts it in \(J\). If \(\theta<1\), membership in the chosen neighborhood forces \(x\in N_{00}\) and \(\rho_B=0\), hence the second time equals one and again the endpoint lies in \(J\). All original strata are preserved before final time, and \(B\) is fixed because \(\rho_B=1\) there.

The induction order is noncircular:

1. The auxiliary transport at \(n\) uses the complete theorem and auxiliary object only in \(A\cup B\) and \(X\setminus A\), both with \(n-1\) strata, together with the original \(A,T\) pair fibration.
2. Its constant-path specialization gives first-stratum tameness, and §9 gives the first-stratum ordinary fibration.
3. §7 supplies tameness of every other initial union using the already proved first-stratum taming and a smaller ambient space.
4. For a target with at least two strata, each restricted holink is identified by the actual identity homeomorphism with \(\operatorname{holink}((X\setminus Y)\cup S_i,S_i)\), in a space with at most \(n-1\) strata. The case \(Y=A\) was handled in step 2.
5. Ambient tameness of each skeleton is now available at the same stage, so §3 constructs the strong system data without an additional fibration premise.

The empty, one-stratum, two-stratum, full-target and empty-target cases are explicitly supplied. Arbitrary closed whole unions follow by the already verified reordering, and the induced order within the target is retained.

## 10. Exact relationship to the prepared chapter

The fresh construction provides a second proof of the same tame-neighborhood and ordinary-holink conclusions. The shared output objects and maps are related by the following explicit maps.

First identify the chapter's closed singleton target \(B\) with the fresh proof's \(A\) by renaming that same original subset. The chapter's universal parameter space \(\mathcal W\) and the fresh space \(\mathcal U\) are then the same subspace of \(\operatorname{holink}(X,A)\times A^I\); the identification is the identity, with only the variable names interchanged. Both lift maps have the same projection \((\omega,\gamma,s)\mapsto\gamma(s)\) and the same initial value \(\omega\).

There is a precise fibrewise homotopy between any such two chosen lifts. On the NDR parameter pair

\[
(\mathcal U\times I_u,\mathcal U\times\{0,1\}),
\]

prescribe the chapter's lift at \(u=0\), the fresh lift at \(u=1\), and \(\omega\) at initial homotopy time \(s=0\). The base homotopy is exactly

\[
F((\omega,\gamma,u),s)=\gamma(s).
\]

The established ordinary Hurewicz property and relative HLP supply a continuous map

\[
\mathcal K:\mathcal U\times I_u\times I_s
\longrightarrow\operatorname{holink}(X,A)
\]

with the two specified side restrictions, \(q\mathcal K=\gamma(s)\), and \(\mathcal K(\omega,\gamma,u,0)=\omega\). This proves the comparison over the actual base, relative to the common initial lift. No terminal-endpoint property is ascribed to the earlier lift beyond what its proof supplies.

For the two tame-neighborhood choices, let \(h_i:N_i\times I\to X\) and \(r_i=h_i(-,1)\) be their maps for the same closed target \(Y\). The open common refinement

\[
V=\{x\in N_0\cap N_1:h_1(x,I)\subset N_0\}
\]

contains \(Y\). On it the explicit homotopy

\[
(x,s)\longmapsto r_0(h_1(x,s))
\]

is a homotopy in \(Y\) from \(r_0|V\) to \(r_1|V\), fixing \(Y\). This identifies the endpoint maps after actual neighborhood refinement. The two proofs need not make identical auxiliary choices.

The fresh proof does not use a cylinder pushout. The prepared chapter retains its complete triple-holink comparison, ordinary-cylinder maps, five homotopies, base correction and May–Sigurdsson application. The comparison above is between their resulting ordinary lifting maps; it makes no additional assertion about a universal inverse in Quinn Proposition2.9(3). The chapter's source-scope qualification about that proposition remains in force.

## 11. Imports, admission scope and required changes

| Input | Actual fresh use | Scope check |
|---|---|---|
| Metric topology, partitions of unity and compact-open adjunction | Prefix choices, support cutoffs, path-valued continuity and universal lift | Applied on the stated metric parameter subspaces; arbitrary final domains are handled by pullback. |
| Metric path completion | §§8.1, 8.2 and 8.5 in the main induction; §§4 and 6 also record auxiliary uses | Each distinguished subset is closed, each initial family is constant there, and every required starting-point identity is written and verified. |
| Quinn approximate lifting | §8.2 via §5, on successive finite intervals | The system is already proved in \(X\setminus A\), with fewer strata, and the base homotopy stays in the original stratum before terminal time. |
| Relative HLP for an NDR pair | §8.4 | Original pair fibration \(q_{AT}\), explicit NDR pair, compatible side and initial lifts. |
| May–Sigurdsson pushout | None | No such application is needed for the fresh conclusion. The prepared chapter's separate application remains separately reviewed. |

**No repair to the frozen fresh proof is requested.** The detailed corner, endpoint and count calculations above check the formulas already written, using prerequisites present in the frozen assignment and derivation. The proof reaches the full target, including all ordinary holinks and every required closed whole union.

The comparison supports the mathematical-completeness part of the fresh-reproof gate for the actual frozen SHA256 identified above. Root retains ownership of final admission, process accounting, authorization and canonical integration. The six reopened registry lines remain untouched by this review. Their proposed dispositions and the existing component-union counterexample remain as stated in the prepared integration handoff.
