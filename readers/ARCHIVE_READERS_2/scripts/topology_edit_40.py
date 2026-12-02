from topology_edit import addlines,addpatches,addterms
addterms(r'''
coinscrits	co-inscribed
coinscrit	co-inscribed
''')
addlines(r'''
148_scan011:4	The group $\mathbb Z/6\mathbb Z$ acts transitively on
148_scan011:5	$({}_2X_S)\setminus\{0\}$ \unsure{(}for $\pm1$ acts trivially - thus
148_scan011:10	\deleted{\unsure{in this case}} \inserted{the torsor}
148_scan011:11	is identified : $S/\pm1$, by \unsure{\deleted{\illegible{1}}\inserted{a}}ssociating
148_scan011:16	has cardinality 3, it is obtained by taking
148_scan011:17	the barycenters of the six triangles
148_scan011:18	of the central (bibarycentric) subdivision
148_scan011:19	of the hexagon (circled points) (such as
148_scan011:20	$(1-\bar\zeta)/3$ etc. in the pinned \unsure{:} case), they
148_scan011:21	form two \unsure{batches|regiments} of 3
148_scan011:22	mutuall\unsure{y} congruent under $\Gamma$, thus \unsure{giving|give}
148_scan011:23	two (symmetric) \unsure{e|e}lements of $X_S$, of order 3,
148_scan013:4	which with the origin $e$ form the set
148_scan013:5	of fixed points of $X_S$. (The set
148_scan013:6	of fixed points under $\mathbb Z/6\mathbb Z$ \unsure{is|is} reduced
148_scan013:7	to $e$.) The two fixed points
148_scan013:8	under $\mathbb Z/3\mathbb Z$, distinct from $e$, corres-\newline
148_scan013:9	pond to the co-inscribed triangles
148_scan013:10	\unsure{of|in} the hexagon $S$. (\inserted{the two} triples \unsure{of the|of}
148_scan013:11	pairwise nonadjacent sides.)
148_scan013:13	C\uline{ellular decompositions}\newline
148_scan013:14	ca\uline{nonical}. Decomposition into
148_scan013:15	two triangular faces, by three
148_scan013:16	edges, a single vertex. The
148_scan013:17	triangular faces correspond to the
148_scan013:18	elements of $\unsure{(X_S)^\zeta|(X_S^\zeta)}\setminus\{e\}$ (each
148_scan013:19	face contains one and only one) i.e.
148_scan013:20	to the co-inscribed triangles of the hexagon-\newline
148_scan013:21	The edges correspond to the three
''')
addpatches({'148_scan011:8':[[r'\unsure{conj.}',r'\unsure{conjugation}']]})
