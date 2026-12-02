from topology_edit import addlines,addpatches
addlines(r'''
148_scan019:7	\margin{passage from the square to the two tetrahedra}
148_scan019:45	To obtain the passage to the two pants structures, we must introduce the complete barycentric \unsure{sub}division of the square map.
148_scan019:47	in the two \inserted{``special''} non-digon cases (square, tetrahedron) the adjacent positions are all ``contained in the barycentric subdivision
148_scan019:92	this \inserted{\unsure{common|new}} map (barycentric subdivision of the tetrahedron) also contains the barycentric subdivisions of the three associated ``square'' corners, (one of which is marked with red dotted lines)
''')
addpatches({
'148_scan020:13':[[r'\inserted{orienté}',r'\inserted{oriented}'],[r'\text{diagonale}',r'\text{diagonal}']],
'148_scan020:22':[[r'\text{cart}',r'\text{Cartesian}']],
})
