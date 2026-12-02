from topology_edit import addterms,addlines,addpatches
from pathlib import Path
p=Path(__file__).with_name('topology_merge.py');s=p.read_text().replace("if math and (cmd=='operatorname' or inner in", "if (cmd=='operatorname' or inner in");p.write_text(s)
addterms(r'''
dense de	dense in
de fermés	of closed sets
directement|direct	directly|directly
''')
addlines(r'''
156-4_scan004:14	(\deleted{ideals} \inserted{``\unsure{closed|closed|properties}''} \deleted{closed} of the ordered set \deleted{\unsure{set}}, for the topology \inserted{on $\Sigma_F=\Sigma$} \unsure{having} as a basis \deleted{of closed sets} \deleted{of open sets / the} \inserted{of open sets the} $\Sigma_{\deleted{\unsure{>}}\unsure{\geq|\leq}i}$).
156-4_scan007:24	\deleted{\unsure{Thus we|Thus likewise}} i.e. $X_i\subset X'_j$. Likewise $X'_j\subset X_i$ Thus \unsure{we have|we} $X_i=X'_j$. We cannot yet conclude \unsure{directly|directly} from this $\unsure{\deleted{X_i}U_i|\deleted{U_i}X_i}=U'_j$, \deleted{for it} \unsure{i.e.|'' n.} $\partial X_i=\partial X'_j$. But
156-4_scan008:11	\text{or again}\quad&\mathcal{S}\in\mathcal{P}_2(\mathcal{F}_{\text{él}})&&\deleted{\text{\unsure{or|neck}}}\quad\text{\uline{compatibl\unsure{e|} pairs}}
156-4_scan009:9	a) $\Phi$ is closed in the \unsure{ordered|ordered|order} set $\mathcal{F}_{\text{él}}$
156-4_scan010:22	b) If $\Phi$ is a configuration, $\Phi$ locally finite iff \unsure{there|the} \deleted{\unsure{reduced|reduced}} \unsure{closed|finite} subset (for the order relation $\leq$) is
''')
addpatches({
'156-4_scan005:23':[['The\\unsure','The \\unsure']],
'156-4_scan006:18':[[r'itself-$=$','itself']],
'156-4_scan007:9':[[r'str\textsuperscript{te}','stratum']],
'156-4_scan007:11':[[r'is a \deleted','is an open \\deleted']],
'156-4_scan007:25':[[r'We \deleted{\unsure{the|the}} prove',r'We prove \deleted{\unsure{it|it}}'],[r'i.e. to the case of \unsure{finite|easy|$+$ lower dimension}',r'i.e. to the case of \unsure{finite|easy|$+$ low} dimension']],
'156-4_scan010:16':[['subset of the set.','of the set'],[r'\unsure{property.}',r'\unsure{property}']],
'156-4_scan010:26':[['are locally.','are locally']],
})
