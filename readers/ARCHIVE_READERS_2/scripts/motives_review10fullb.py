from motives_reviewlib import *
fix('10_scan052:5',(r'n\oe{}therian','noetherian'))
fix('10_scan053:11',('is a affine','is an affine'),('et,','and,'))
fix('10_scan055:16',('quptient','quotient'))
save()
from motives_suspectlib import *
add('10_scan051',5,r"$G'$ admet un point $x'$",'mathematics: x lies in H minus G in the preceding sentence, and its lift cannot lie in G-prime. The translate by x-prime is then asserted disjoint from G-prime.',r"$H'$ admet un point $x'$",cert='high')
add('10_scan052',15,r'\lim}V_{i','mathematics: the algebras indexed here are B_i; V_i has not been introduced in the proposition.',r'\lim}B_{i',cert='high')
add('10_scan055',7,r"$H'=H$",'mathematics: H-prime is any subgroup on which the listed vectors are semi-invariant, so the conclusion proved at the end of the paragraph is H-prime contained in H, not equality.',r"$H'\subset H$",cert='high')
add('10_scan055',7,r"\handwritten{\sigma}'=(p'\handwritten{\otimes}\operatorname{id}_E)\mathbin{o}\handwritten{\Delta}",'mathematics: this composite is subsequently applied to e_0 in E. The representation map rho has source E, while Delta has source A.',r"\handwritten{\sigma}'=(p'\handwritten{\otimes}\operatorname{id}_E)\mathbin{o}\handwritten{\rho}",cert='high')
add('10_scan057',15,'préschéma affine sur $k$ d\'algèbre $K$','mathematics: K is the affine scheme just defined; its algebra was denoted C.',"préschéma affine sur $k$ d'algèbre $C$",cert='high')
add('10_scan058',5,'$C_i$ est fidèlement plat sur $A_i$','mathematics: G_i→K_i corresponds to C_i→A_i, so faithful flatness concerns A_i over C_i. The reversal is repeated for A and C later in this line.','$A_i$ est fidèlement plat sur $C_i$; likewise A over C',cert='high')
save_suspects()
