# Cote 154 — recovered volume-B anchor and its present successor

## Source recovery and correspondence

After the primary reading and all supplied secondary notes were complete, the parent recovered the 3 December 2026 archive `VOL_IV_B_COMBINATORIAL_papers_final.zip`, SHA-256 `be11951f38b620e8b0860260a26fcde3b6ecae96e7749dfe1e9a6f06b76d197e`. Its relative-position manuscript is *Contact enumeration in alternating arrangements: Boolean intervals and Grothendieck's relative-position surfaces*. The older source named in ENTRIES_BOOK_V.tsv:345 was the 30 November manuscript *The genus of Grothendieck's relative-position surface*. The current referee report explicitly maps old claim 13, `prop-surface-surface-counts`, to the retained surface theorem with its exceptional strips, regularity, links, connectivity and counts. Therefore the exact supplied anchor ID remains `E:VOL_IV_B_COMBINATORIAL:prop-surface-surface-counts`, library number 789.13; its current successor is Theorem E, label `thm-relpos-surface`, not a theorem still numbered 789.13 in the new paper.

I read the complete current main TeX file, the complete `relpos_boundary.tex`, `relpos_surface.tex` and `relpos_comparison.tex` inputs, the complete 310-line referee report, and the deposit/version record. The local filenames have the prefix `VOL_IV_B_COMBINATORIAL_papers_` in the recovered tree. I did not read the entire 704-line polygon auxiliary, nor all the contact-enumeration and saturation proofs for A–C. Thus the present check covers D–F and the old surface-count anchor, not every theorem of the enlarged paper. Its claims of additional enumeration priority and its finite computation totals remain attributed to the report; no checker replay or full-paper independent referee examination is claimed here.

The report records a same-model mathematical examination. Its initial statement-only attempt recovered D and several consequences of E–F but explicitly did not finish the geometric corner classification or simultaneous marked-puncture argument before proof access. Those were subsequently examined with access to the candidate proof. A separate marked-puncture derivation was later frozen and checked. The 3 December continuation restores auxiliary results omitted from the earlier 28-page version; it is candidate-exposed and preserves the earlier report's exposure history. This is stronger evidence than an unchecked index entry, while remaining distinct from journal refereeing, human checking or a formal proof certificate.

## Exact input and what is proved

Let M be the simple rank-three oriented matroid of a labelled non-pencil projective pseudoline arrangement with n old lines. An ordinary position is a rank-preserving one-element extension by d, excluding a loop and all old-element parallel or antiparallel extensions. Reorientation of d alone is quotiented out; old labels and orientations are retained. Write ν(D) for the number of old projective vertices met by d, c_j for the number of ordinary unoriented positions with j contacts, and

\[
F_M(t)=\sum_j c_jt^j,\qquad
b=\sum_i n_i=\sum_v\mu(v).
\]

Here n_i counts distinct old vertices on line i and μ(v) counts old lines through v. Contacts have disjoint line supports, so 2ν(D)≤n. Multiple concurrence is allowed; uniformity is not assumed.

The gluing convention is part of the hypothesis. Each ordinary position contributes its complementary disk with cyclically ordered transition intervals. Ordinary resolution and specialization fan intervals are paired by reflection exchanging their extreme old-line names while following the same spatial bank. Exceptional corridors obey an explicit emptiness condition, have no contact or one contact on the wall line, and are paired by preserving the named old vertex/edge endpoint. These are substantive rules. One cannot apply the theorem to any of the manuscript's other endpoint conventions merely because it also glues polygons.

Theorem E proves that this quotient is a connected compact closed nonorientable surface with embedded closed cells and four-cycle vertex links. Its cell numbers are

\[
f_2=F_M(1),\qquad
f_1=2F_M'(1)+2b,\qquad
f_0=F_M'(1)+b.
\]

Consequently

\[
\chi=F_M(1)-F_M'(1)-b
=1-n-4\sum_{k\ge1}k c_{2k+1},
\]

and the crosscap number is

\[
h=2-\chi=n+1+4\sum_{k\ge1}k c_{2k+1}.
\]

The correction vanishes precisely when no ordinary position has three contacts: any position with more contacts can independently resolve all but three. For n≤5 this is forced by disjoint contact supports. This h is one larger than the manuscript's g=1−χ on scan 120. The distinction is explicit in the current paper and should be preserved in the article.

## Proof reconstruction of the decisive steps

The proof first verifies local events rather than assuming that a finite quotient of disks is a surface. An empty complete incoming fan cannot overlap another fan's base in its interior: an interior endpoint must belong to a strand reaching the same first apex, and different first apices would force an earlier intersection. Fan events also cannot use a line already participating in an existing contact, because that would make d meet that old line twice. An empty corridor occupies one boundary gap; its two bounding events are the endpoint fans in a stable position or the two resolution packets of the sole contact in a one-contact position. Completeness of the incoming packet and uniqueness of a wall through two distinct old vertices exclude extra events and duplicate corridor walls in the same gap.

The repeated-contact lemma addresses the key obstruction to the manuscript's naive four-corner argument. If the two packets of one contact are consecutive among all resolution packets, it must be the only contact: any other contact's strands cross all its strands and place a packet on both complementary boundary arcs. On one side of the sole contact, the outermost contact strand and the intervening boundary arc enclose a lens. Either its directed old-intersection graph has a source vertex, yielding a complete empty specialization fan, or the lens has no old vertex and yields an exceptional corridor. The rank-three Euclidean-program theorem is what ensures acyclicity; planar appearance alone would not suffice.

At a corner between two resolutions at distinct contacts v,w, disjoint supports allow independent local surgeries. The four localizations are (0,0), (ε,0), (ε,η), (0,η), with all other signs fixed. They are distinct even after reorientation because a nonzero localization coordinate anchors the global sign. The reflection pairing follows the same bank around this square. The proof checks that neither a new ordinary fan nor an exceptional corridor enters the followed gap at an intermediate state. This is the step that turns a commuting localization square into the actual endpoint circuit. Finally, a maximum of contact number on any finite all-ordinary corner orbit has two adjacent resolutions. The repeated-contact lemma makes their vertices distinct, so the preceding square calculation classifies that whole orbit. All ordinary corner circuits therefore have four distinct faces.

For line i, near-parallel positions are U_e^± at an old edge e and S_v^± at an old vertex v. The prescribed exceptional pairings give 2n_i exceptional edges. At each old flag v∈∂e the corner circuit is U_e^+,S_v^+,S_v^−,U_e^−. The two normal choices reverse after going once around the one-sided old line. The proof tracks the remaining ordinary boundary orbit around this line, producing a circle C_i with 4n_i alternating sectors and a free half-turn a_i. The explicit band

\[
H_i=(C_i\times[-1,1])/((z,t)\sim(a_i z,-t))
\]

has boundary C_i and realizes exactly the exceptional endpoint maps. Thus every exceptional orbit is completed by an actual embedded Möbius band, not merely by a proposed Euler contribution.

Four distinct face labels around a corner prohibit two corners of one polygon from being identified. Unique side partners prohibit further identifications in side interiors. The gluing relation on finitely many compact polygonal disks is closed, so the quotient is Hausdorff and these injective characteristic maps embed. Interior, edge and corner neighborhoods are respectively a disk, two half-disks, and the cone on a four-cycle. This proves regularity and the closed-surface condition. A band supplies nonorientability directly. Connectivity follows from the connected extension complex: attaching each parallel disk along a nonempty connected circle cannot join different components of the ordinary subcomplex, so that subcomplex was already connected.

Only after these geometric steps does the count follow. Each ordinary position with j contacts has two resolutions at each contact, giving 2F_M'(1) ordinary edges counted at their unique more-special endpoint. Add 2b exceptional edges. Four-valence gives f_1=2f_0. There is one face per ordinary position. This derives the three formulas above without treating the desired surface as an assumption.

The conversion to the odd-contact correction uses Theorem D's identities F_M(−1)=1−n and F_M'(−1)=b. The coefficient difference is

\[
1-j-j(-1)^{j-1}-(-1)^j
=(j-1)((-1)^j-1),
\]

which vanishes for even j and equals −4k at j=2k+1. As a numerical example, the supplied alternating six-line polynomial 74+132t+57t²+4t³ gives F(1)=267, F′(1)=258 and b=30, hence (f_0,f_1,f_2)=(288,576,267), χ=−21 and h=23. This substitution checks the arithmetic of the theorem; it does not independently establish the contact polynomial's enumeration.

## The boundary identities and the marked comparison

Theorem D realizes the opposite extension poset as a regular complex: an ordinary j-contact extension has the 3^j local resolution interval of a j-cube, and a parallel extension has a rank-two circle as upper interval, giving a polygonal disk. The actual Sturmfels–Ziegler contraction map is equivariant under reorientation and has the verified contractible fibers and upper slices. This remains true on the full inverse image of a subposet. The quotient complex is therefore homotopy equivalent to RP², yielding F(−1)+n=1. Restricting to extensions through one old vertex v produces a circle-type subposet; its quotient Euler equation is Σ_{D∋v}(−1)^{ν(D)−1}=μ(v). Summing over vertices gives the derivative identity.

Theorem F makes the distinction from the full extension complex precise. Replace its n parallel disks by Möbius bands to obtain B(M). A marked puncture argument, not just an unmarked sphere equivalence, proves B(M)≃#^{n+1}RP². In each ordinary cube subdivided at its midplanes, the surface's dual quadrangulation uses exactly those two-contact resolution squares whose two ports were adjacent in the complete event cycle. It includes every band rectangle and the whole one-skeleton, but may omit other independent-resolution squares and all higher cells. There are 2F_M″(1)−F_M′(1)+b omitted squares. The induced map on fundamental groups is onto, with kernel normally generated by their boundary loops. Equality of these cell structures holds exactly when no three-contact position exists.

This explicitly answers the apparent conflict between a sphere-type extension space and a surface with large genus. The reflection surface is a selected subcomplex of a band-replaced extension model, not the whole order complex. The six-line example already has 48 omitted squares. The comparison also shows why the local cube observation on archival scan 154 cannot alone establish the topology of the proposed surface.

## Classical input actually consulted and assessment

The author-hosted 21-page preprint of Sturmfels and Ziegler (1993), *Extension spaces of oriented matroids*, was opened directly at `https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/020PREPRINT.pdf`. I read the extension definitions and Theorems 1.1–1.2; the fixed/varying realization distinction in §2; Babson's fiber criterion, Lemma 3.2; the program graph, Proposition 3.9 and Corollary 3.12; Lemma 4.1 and the full Proposition 4.2 proof; and Corollary 4.5 with its rank-three applicability. The critical locators are preprint pp. 6–7, 10–11, 13–14 and 16. The exact point-fiber and upper-slice conditions validate the new paper's restriction argument. Its separate bank, corner and marked-puncture proofs remain additional work supplied by the new manuscript.

The surface-count proof is mathematically coherent under its stated finite rank-three arrangement and endpoint conventions; I found no remaining gap in the D–F proof chain examined here. This is a direct proof reading with classical-dependency verification, not a new independent statement-only proof or a replay of the report's 3,514-position gluing computation. The local counting and parity identities were independently recomputed above. For exposition, the appropriate status is proved for the explicitly defined reflection quotient, with the supplied same-model review history disclosed separately from publication standing.

This result supplies a modern completion of one specific construction motivated by scans 007 and 120. It does not retroactively make every archival variant correct, and it does not settle full dihedral monodromy, principal-position classification, or sufficiency of arbitrary weighted K,L data. The current paper itself states those limits. The manuscript's original open steps and the later theorem should therefore be presented in sequence: exact source question, specified modern model, decisive corner-and-band argument, then the numerical consequence.
