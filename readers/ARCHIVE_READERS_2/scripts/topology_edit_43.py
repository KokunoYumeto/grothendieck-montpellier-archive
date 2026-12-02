from topology_edit import addlines,addpatches
addlines(r'''
148_scan024:459	\margin{\unsure{with} a set\\
148_scan024:460	with three elements,\\
148_scan024:461	we make \(3\times2=6\)\\
148_scan024:462	\unsure{elliptic} \unsure{maps|curves}\\
148_scan024:465	\unsure{we} \unsure{can} \unsure{find|find} \inserted{of type \((0,4)\)}
148_scan024:466	\(\unsure{14|17}\) \unsure{gates|bridges|maps|points} we\\
148_scan024:467	canonical \((14=3\times4+\deleted{3\times}2)\)\\
148_scan024:468	including two \unsure{tetrahedral|tetrahedra},\\
148_scan024:470	\unsure{assemblies} of \deleted{\unsure{F}} \unsure{right} ``\(\unsure{J|T}\)'',\\
148_scan024:472	\unsure{assemblies} of \inserted{\(\unsure{I|1}\)} \(\unsure{J|T}\)\\
148_scan024:473	left.
148_scan025:7	$\vec I$ & oriented tetrahedron & $\Sigma_{\overset{\kern-.5em\unsure{-}}{T}}$ &
148_scan025:17	$\overset{\deleted{\rightarrow}}{Q}$ & \deleted{\unsure{oriented}} square & $\Sigma_Q$ & &
148_scan025:21	$\unsure{\bar Q|\bar E|\vec{\mathbb Q}}$ & \deleted{hexago\unsure{n}} oriented square & $E_{\vec Q}$ & & & $(1,1)$ & & & \\[.35cm]
148_scan025:22	$\unsure{\bar H|\vec H}$ & oriented hexagon & $E_{\vec H}$ & & & & & & \\[.75cm]
148_scan026:3	Connected cellular map (not oriented) & & \\
148_scan026:4	all of whose vertices are & & \\
148_scan026:10	\end{tikzpicture} & \uline{Cellular} maps
148_scan026:13	\margin{oriented\unsure{.}\,\unsure{/|)}}
148_scan026:354	\deleted{algebraic \unsure{varieties} d}
148_scan026:358	Algebraic \(\mathbb R\)-\unsure{curves|maps}\unsure{.}
148_scan026:359	\margin{\(\sigma_0,\sigma_1,\sigma_2\)\quad \unsure{its|without} fixed points}
148_scan027:214	\put(495,300){\makebox(0,0)[l]{$8\ \text{hex\unsure{a|-}gons}$}}
148_scan027:225	\put(0,145){\makebox(0,0)[l]{$\unsure{2}\ \text{hexagons}$}}
148_scan027:234	\put(375,319){\makebox(0,0)[l]{$8\ \text{verti\unsure{c}es}$}}
148_scan027:235	\put(397,282){\makebox(0,0)[l]{$\text{of or\unsure{d}er }4$}}
148_scan027:236	\put(386,238){\makebox(0,0)[l]{$16\ \text{edg\unsure{e}s}$}}
''')
addpatches({
'148_scan027:212':[[r'\text{whose }',r'\text{of which }']],
'148_scan027:231':[[r'\text{whose }',r'\text{of which }']],
'148_scan027:238':[[r'\text{whose }',r'\text{of which }']],
})
