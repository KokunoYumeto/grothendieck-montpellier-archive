import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from middle_records import add,check,done
add('LITERATURE',['Grothendieck, reused counting and diagram leaves','Literal six-bit enumeration, fourteen listed entries, and15-vertex14-arrow incidence pattern','sec:elementary-counting','HEXAGON_SERIES_W_CAMP/his_french/84/84_scan173.tex,175,177,183,189,191 and157-5/157-5_scan015.tex all reread beside English.191 is a recalled personal error rather than a live theorem and is excluded from publication. No conceptual labels or private content are quoted.'])
check('W-M088-binary','independent enumeration','Six ordered binary positions give64; weight bijection with k-subsets gives1,6,15,20,15,6,1. No quotient by reversal, rotation or complement is imposed.')
check('W-M088-diagrams','incidence and source boundary','Visible157-5/015 pattern has U7,V8, edgesu_i→v_i,v_i+1. Underlying graph is14-edge path, Euler characteristic1, boundary map injective. This is separate from the unavailable18-class/eight-generation diagram reported in84.')
check('W-M088-privacy-status','documentary qualification','Fourteen entries counted6+6+2 and corroborated183, without republishing their personal conceptual labels.84/191 retrospective discarded error not treated as new mathematical claim. No source passage selected.')
done('sec:elementary-counting','sections/m40_elementary_counting.tex','W-M088','84/173,175,177,183,189,191;157-5/015','Supplied leaves; independent elementary counting proofs')
