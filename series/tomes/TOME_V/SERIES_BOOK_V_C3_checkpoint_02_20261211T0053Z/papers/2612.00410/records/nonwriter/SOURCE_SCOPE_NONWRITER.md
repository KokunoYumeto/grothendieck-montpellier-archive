# Source scope: the six first-stage statements and the three original WORKLIST units

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; `/root/archive_inventory`. This is a post-exposure nonwriter comparison. It makes no canonical registry mutation and does not alter an earlier verdict, date or frozen record.

## Exact source bytes and reads

The complete first-stage paper was read: `/home/agent/work_SERIES_BOOK_V_C2/sources/TOME_V/volumes/VOL_IV_A_STRATIFIED/papers/singular_fibres/VOL_IV_A_STRATIFIED_singular_fibres.tex`,26128bytes,156lines,SHA-256 `c3f282bffc2a87f068bbf6ad8a08e67dfa3730d2dd9413e7c5296974967ee6ef`. The read covered lines1–87 and88–156, including every statement, proof paragraph and bibliography entry.

The posted source is `/home/agent/work_SERIES_BOOK_V_C2/sources/TOME_V/our_papers/public/2612.00410v1/smooth_hurewicz_fibration_with_one_singular_point.tex`,26521bytes,159lines,SHA-256 `9e26cbaa20c62d831b02b78d9656e4ec4ad16d2fd73ccbeae3d451bfeea0fd5c`. Its complete exact diff from the first-stage file was read. All six mathematical statement environments and all mathematical proof paragraphs are unchanged; the differing title note, abstract/method metadata, and expanded Montpellier locator were read in full. This gives complete source coverage by the identical body plus the full diff. It does not verify any inaccessible historical version beyond these actual bytes.

The original mapping source is `/home/agent/work_SERIES_BOOK_V_C2/sources/TOME_V/stratified/VOL_IV_A_STRATIFIED__supplement_2026-12-03_2023UTC/WORKLIST.tsv`,SHA-256 `5bd4680c06d33460877c3bbe202617354361dfa67889dcd1a2c3c72075bc8998`. The header and exact rows `U00946`, `U00959`, `U00960` were read. The six `WB-0146.*` values are workbench tags; the original WORKLIST assigns only these three antecedent unit IDs to this group.

Their underlying source is `/home/agent/work_SERIES_BOOK_V_C2/sources/TOME_V/stratified/returns/POLISH_TOPOLOGY_PERIODS/papers/01_tubes/main.tex`,SHA-256 `ed72a777ed1c4ee60d88883467fc922539e9dc27d3696fe9ee05b500f9a4d39f`. Actual targeted coverage is lines285–355,2725–2845, and the complete singular-fibre proof block2834–3076. This includes all three original statements and their complete relevant proofs. The whole208764-byte tubes source is not newly claimed as read in this source-comparison task.

## Six first-stage and posted statements

| Source ID | Source label | Exact clause checked against the revised paper |
|---|---|---|
| BV-E-004015 | thm-fibre-product | Every \(n\ge4\), standard smooth and PL \(S^n\times S^1\), one smooth critical point, standard regular fibres, exceptional integral homology manifold with one nonmanifold point and fixed nontrivial punctured local group. |
| BV-E-003980 | lem-fibre-pages | A contractible smooth page in every \(n\ge4\), connected boundary with nontrivial fundamental group, standard stabilized disk and standard double. |
| BV-E-003979 | lem-fibre-control | The one-value quotient map is Hurewicz for all parameter spaces, with the specified singular fibre. |
| BV-V-004775 | ex-fibre-cannon | A closed topological five-manifold has a globally trivial circle bundle with nonmanifold fibre. |
| BV-E-003993 | prop-fibre-regular | PL manifold-factor criterion and proper smooth open-base corner-submersion bundle criterion, including every corner stratum. |
| BV-E-003961 | cor-fibre-multiple | Every prescribed nonempty finite set of circle values, one smooth critical point over each, in every \(n\ge4\). |

All six clauses occur at full scope in the revised standalone. Its new finite-value PL point count, explicit smooth/PL source conjugacy, and empty-value-set case are separately proved. The \(n=4\) case is not replaced by the five-dimensional example: the handle cancellation argument supplies the standard five-disk for that first case. The low-dimensional proposition is a separately stated control for smooth compact contractible pages, with \(n=0\) handled explicitly.

The first-stage final control paragraph is also covered: disk page, equatorial-band failure, and the below-four quotient statement. The introductory two-stratum realization, Funar comparison and Cacciatori–Pigola comparison are supplied by typed maps in the revised paper. These additional clauses were read and compared, rather than being lost when only the numbered statements were extracted.

## Original unit U00946

The exact statement is at lines307–319; its complete proof is the source block2834–3076. It requires six-dimensional closed PL and smooth total spaces, proper surjective Hurewicz maps to the circle with a nonmanifold fibre, and a single smooth critical point. Its source construction uses the spun five-dimensional page and gives two separate realizations.

The revised all-dimensional theorem specializes at \(n=5\) and \(B=\{b_0\}\). The maps

\[
T_{\rm sm}:E_{\rm sm}\longrightarrow S^5\times S^1,
\qquad
T_{\rm PL}:E_{\rm PL}\longrightarrow S^5\times S^1
\]

are, respectively, the stated diffeomorphism and PL isomorphism. The quotient identifications \(\Phi_*\) transport the Hurewicz lifts by

\[
U_*=\Phi_*T_*^{-1}.
\]

The source conjugacy is

\[
C=T_{\rm sm}\Phi_{\rm sm}^{-1}\Phi_{\rm PL}T_{\rm PL}^{-1},
\qquad f_{\rm sm}C=f_{\rm PL}.
\]

The inverse is obtained by reversing the four displayed factors. It is claimed as a homeomorphism with this exact intertwining equation. The separate smooth and PL structure assertions are supplied by their own disk maps. Thus the original six-dimensional statement and the distinction of the two asserted structures are preserved by explicit maps.

The author's current canonical mapping to `bv:sf:singular-maps`, `bv:sf:alln:pages`, and `bv:sf:alln:control` is correct at the level of these clauses. This report does not itself execute that mapping in the registry.

## Original unit U00959 has two clauses

The statement is at2749–2754 and the proof at2755–2784. Its first clause is the proper topological source-bundle example with nonmanifold fibres. The standalone's Cannon product example and its two-stratum realization give that clause. With \(F=\Sigma H\), the supplied homeomorphism from \(\Sigma F\) to \(S^5\), composed with the written suspension-coordinate map, gives the actual local manifold chart on \(F\times\mathbb R\). On a circle arc, the ordinary product coordinates give the source chart and its inverse.

The second clause concerns specified individual face spaces in a topological manifold with transverse collective faces. This clause is not identical to the standalone's product-bundle assertion. Its canonical coverage is in the already fully reviewed C5 construction, with labels `bv:cm:nonmanifold-faces` and `bv:cm:proof:5-1`–`5-3`. The relevant normal-coordinate map is

\[
(r,s)\longmapsto(r-s,\min(r,s)),
\]

with inverse

\[
(a,b)\longmapsto
\begin{cases}(a+b,b),&a\ge0,\\(b,b-a),&a\le0.\end{cases}
\]

Together with the suspension product chart, this proves the ambient manifold assertion. The original coordinate collars and their intersections remain the specified faces. The endpoint local-homology calculation would make a manifold boundary of \(F\times[0,1]\) exactly \(F\times\{0,1\}\); the computed suspension-vertex obstruction prevents that boundary from being a manifold. These are the full maps and the obstruction used for the second clause.

Accordingly, the whole original unit uses both the standalone consequence and the C5 face proof. Counting the standalone example alone as a whole-unit proof would omit the second clause. The author's `THREE_ORIGINAL_WORKLIST_FULL_SCOPE.json` now makes this separation of clause coverage explicitly, without changing the mathematics or claiming that the missing clause was in the shorter posted statement.

## Original unit U00960 has full source-system scope

The statement is at2786–2792 and the full proof at2793–2832. It addresses PL source bundles between manifold pieces and proper smooth source systems with product-transverse base faces, projection control, and submersions on every full source face. Its smooth conclusion concerns all fibre faces and compatible local bundle maps, not just a single map to an open base.

The standalone Proposition12.1 proves the exact first-stage and posted proposition: its smooth half is the one-space, open-base specialization. Its corner chart is

\[
(u,v)\longmapsto(u,v_{m+1},\ldots,v_\ell,p(u,v)),
\]

and the inverse function theorem applies to the selected \(v\)-minor while retaining all boundary coordinates. Its tangent fields satisfy \(dp(X_i)=\partial_i\); the ordered flow and its reversed negative-time inverse give the stated bundle chart. The new canonical `bv:sf:regular-open-base` corollary prints this specialization completely.

The full original source-system clause is covered by the previously fully reviewed `bv:cm:regular-sources` proof, particularly `bv:cm:proof:6-2`, `6-4`, `6-6` for PL fibres and `6-7`–`6-10` for smooth systems. Its corner chart is

\[
\Psi=(u\circ p,t\circ p,\eta,\rho).
\]

The compatible fields and flow maps satisfy the actual identities

\[
dq_{kj}X_j=X_kq_{kj},
\qquad
q_{kj}\Theta_j(z,x)=\Theta_k(q_{kj}(z),x).
\]

The inverse flows appear in reverse order. The incoming-face clause additionally uses the supplied transverse target collars, with their coordinate-zero faces. The author's latest whole-scope table maps all these clauses to their corresponding labels. It no longer presents the standalone's generic open-base proposition as the entire original unit.

## Disposition and limits

The six first-stage and posted results are fully covered by the revised standalone proof. The three original units have the precise combined scope just described. Historical source IDs, tags, dates and earlier readings remain distinct. The two wider original units require the already reviewed C5 proofs in addition to the singular-fibre standalone; this is documented by the actual charts, projection identities and inverse maps above. Any canonical status update or assembly receipt remains the root agent's responsibility.
