# Independent audit of unit002

Auditor: root, GPT-6 Astra Pro, independent of writer read_rings. Activity date4December2026UTC; editorial date3December2026.

## Scope and substantive verdict

Mathematical and row audit: PASS. The final release of this section awaits the writer's harmless local-notation revision demanded by two symbolic-only ten-word matches and its fresh compile. This is not yet a claim about final-book page inspection.

The entire authored section was read twice in this audit: first as a specialist testing each construction, then as a newcomer following the transition from the concrete solid to its incidence geometry. All31assigned rows have separate auditor-authored findings in002_independent_rows.tsv. There are no assigned own-paper results or current-field rows in this unit. The source was reread in French beside English:161-6:009–011,019–020and86:006–009,018–033. All86graphical source pages were personally viewed, including the spillover of009and the square/flag drawings029–032. The161-6figures had been personally viewed in the original full primary reading; their literal mathematical content was reread in this audit. DavisAppendixBpp421–428and the fullHMSVpaper were previously read directly by this auditor, and the precise reliance is checked here.

## Independent mathematical work

checks/audit_002_icosahedral_symmetry.py constructs the graph from the neighbor rule, with no imported writer data. It derives30edges,20triangular faces,120flags and120automorphisms; constructs the opposite-neighbor map on15antipodal edge pairs; obtains five3cycles; checks that each color class uses all12vertices once; derives the even image of order60and kernel consisting ofidentity andantipode; and checks faithful local images of orders10,4,6. It then enumerates all12simple five-cycles of the dual graph and identifies each with an original vertex star. Finally it independently constructs the signed five-enumeration flag system, checks its connectivity and cell orbit sizes, and finds a graph isomorphism from its12vertex graph to the startingicosahedron. All assertions pass. The certificate uses only the Pythonstandard library after a missing optionalgraphpackage was replaced by a small explicit adjacency/backtracking implementation.

The geometric orthogonality assertions were separately checked with the inner-product table from001. For instance,(u+p0)dot(p2+p3)=2c−2c=0and the other two midpoint-axis products vanish similarly. The edge-difference axes have the same pairwise-zero property. Thus the geometricV4description agrees with the combinatorial five-set. The square-mark convention and all three switch formulas were checked directly against the displayed worked flag and against the source's later formulas.

## Expert and newcomer readings

The group-order proof uses the faithful stabilizers before the least-common-multiple argument and identifies the kernel before restricting to rotations. No circular use ofA5occurs. The dual graph argument accounts for every possible five-cycle. The quotient construction defines its cell sets and incidence before naming the flag permutations. The double cover is identified with the original solid by the determinant sign of the unique symmetry carrying a fixed flag; connectedness alone is not used as a classification theorem.

For the newcomer, definitions of flag, finite-set orientation, triad and quotient cells precede use. Each abstract step has a finite worked case. Full symmetries, rotations and stabilizers of unoriented axes are explicitly separated. The named local square mark prevents an otherwise confusing convention change in the source. The finalK6observation explains why adjacency alone cannot recover arbitrary face selections. The only remaining editorial step is the notation-only parser accommodation, after which the unchanged word test and build are rerun.

## Final section verdict

PASS after the writer's local enumeration notation was consistently changed tolambda_i, including the signed pairs. The mathematics is unchanged; the fixed ten-word normalizer now has zero matches. The writer's fresh build has no overfull boxes or missing characters, and the changed pages6–7were visually rechecked. Frozen source SHA256:63c81618bf5f599c248dcb1ad4f07ae9d766d97322997cd7a5bd00e31dee66aa. This passes the independent unit audit; final-book page inspection remains a separate later gate.
