# Primary comparisons for the two regularity criteria

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; `/root/archive_inventory`. This is an additional post-exposure literature comparison after the full manuscript and the frozen derivations were read. It is not a new proof freeze.

## PL manifold factors

Steve Ferry, *Geometric Topology* notes, Chapter4, Theorem4.2, Proposition4.3, Lemma4.4 and its complete proof, printed p.14. Primary PDF: <https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ferrygt.pdf>. Analysis-only local copy: `primary_review_images/ferry_geometric_topology_notes.pdf`, SHA-256 `be1706423dcaa23d495f7477e09308b9d50cf803927bf6b287dff9dfa7f2f9e4`,3813201bytes,193pages. The exact relevant statement and proof on p.14 were read. No full-book read is claimed.

Theorem4.2 gives the PL factor result. Proposition4.3 identifies the point link in a product with the join of the two factor links. Lemma4.4 removes a factor from a PL sphere join by induction, taking the link of a vertex in one factor. Its local calculation is the same link calculation used in the manuscript's A6–A8. The manuscript writes the cone-product/join maps and the face-link cancellation explicitly, including the boundary case. These paragraphs are a detailed implementation of the classical criterion and are not a claim of a new PL factor theorem.

The maps being compared can be written without suppressing the radial variables. For cone coordinates with radial parameters \(r,s\ge0\), the map to the cone on the join has radial coordinate \(r+s\) and join parameter \(s/(r+s)\) away from the common vertex. Its inverse multiplies the common radius by the two complementary join weights. Both collapse identifications at \(r=0\), \(s=0\), and \(r+s=0\) are respected. With the compatible conical triangulations these are the piecewise linear weighted coordinates. Passing to a simplex link after a subdivision gives the factor link appearing in Ferry's induction and in the manuscript's explicit PL cancellation.

## Proper corner submersions

Thomas Goodwillie, Kiyoshi Igusa, Cary Malkiewich, and Mona Merling, *On the functoriality of the space of equivariant smooth h-cobordisms*, arXiv:2303.14892v4,6 November2026, Definition2.33 printed p.21 and Lemma2.34 with its complete proof printed p.22. Exact primary version: <https://arxiv.org/pdf/2303.14892v4>. Analysis-only local copy: `primary_review_images/goodwillie_igusa_malkiewich_merling_2303_14892v4.pdf`, SHA-256 `c05a037a87e621456b919cd935d82b4820e186033e0240f7931cc08dc78149ed`,880860bytes,95pages. The complete definition, lemma and proof at these locators were read; the remaining95-page article is not claimed as read.

For the criterion actually used in the singular-fibre manuscript, take the trivial group and an open base. In their Definition2.33 this means \(G=\{1\}\) and zero base-corner coordinates. To relate the manuscript's stratum-surjectivity hypothesis to their local product definition, use coordinates \((u,z',z'')\), where \(u\in[0,\infty)^r\) are the source boundary coordinates and the selected square derivative block \(\partial f/\partial z'\) is invertible. The actual coordinate change is

\[
\chi(u,z',z'')=(u,f(u,z',z''),z'').
\]

The ordinary inverse function theorem on a smooth extension gives its local smooth inverse. Because \(\chi\) retains \(u\) unchanged, restriction to \(u\ge0\) is a corner-preserving diffeomorphism, and in these coordinates \(f\) is the projection onto the middle coordinate. This is precisely the local product in Definition2.33.

Their proof of Lemma2.34 chooses lifts of base-coordinate vector fields tangent to every vertical boundary stratum, patches those lifts using a partition of unity, and integrates them. In the trivial-group/open-base specialization there is no averaging step and no base-boundary obstruction. These are the same fields as the manuscript's A9. The ordered compositions in A10 and their reversed negative-time compositions write explicitly the inverse of the local trivialization. Properness supplies one common time interval over the compact inverse image of a sufficiently small closed base box. The cited argument and this specialization agree at their actual domains and maps; the manuscript's formula-level proof gives an explicit implementation of that known criterion.

The extra relative-trivialization assertion for a simplex in Lemma2.34 is outside the statement being used here. No extension of that assertion or reliance on its separate relative details is claimed.

## Search scope and preservation

These sources came from searches outside the initial bibliography, directed separately at PL manifold factors and proper submersions of manifolds with corners. The page arguments were read after discovery. Their precise comparisons were sent to the writer for short credits at the criterion, with the original Ehresmann and Rourke–Sanderson citations retained. No mathematical expansion or additional assumed theorem is required by this credit correction.

The local primary PDFs are excluded from deliverable archives; this authored note and its exact URLs, hashes and read locators are preserved instead.
