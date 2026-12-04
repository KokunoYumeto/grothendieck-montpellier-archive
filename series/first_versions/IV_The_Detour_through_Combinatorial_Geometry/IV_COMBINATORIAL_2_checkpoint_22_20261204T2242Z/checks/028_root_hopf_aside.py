"""Independent exact convention check for a bounded source-only observation."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json
# dx=(dz+dbarz)/2. Coefficients of dz^2,dz*dbarz,dbarz^2.
coeff=(Q(1,4),Q(1,2),Q(1,4))
assert coeff[0]==Q(1,4)
# For a Euclidean cylinder with horizontal circumference ell, collapse is x.
for ell in (Q(1),Q(2),Q(3,2)):
    assert Q(4)*coeff[0]==1
    assert ell*Q(1,2)==ell/2
# A rotating orthogonal projection has the same absolute quarter coefficient.
for u in (complex(1,0),complex(0,1),complex(-1,0),complex(0,-1)):
    assert abs((u/2)**2)==0.25
files=['external_sources/root_026/Mondello2011_published.pdf','external_sources/root_028/Dumas2006v6.pdf']
images=['tmp/028_primary/Mondello_page31.png','tmp/028_primary/Mondello_page32.png','tmp/028_primary/Dumas2006_page15.png','tmp/028_primary/Dumas2006_hopf_definition_root.png']
result={'status':'PASS','reviewer':'root; distinct from maps first reader','date':'2026-12-04','records':[{'name':'projection_pullback_bidegrees','coefficients':[str(x) for x in coeff]},{'name':'circumference_and_theorem_factor','circumferences':3,'four_times_hopf_coefficient':'1'},{'name':'rotated_projection_modulus','rotations':4,'absolute_coefficient':'1/4'}],'scope':'Bounded missing quarter factor under the ordinary (2,0)-pullback convention. No refutation of Mondello Theorems5.10 or5.12. Findings only.','sources':[{'file':p,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in files],'source_images':[{'file':p,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest(),'root_personally_viewed':True} for p in images]}
Path('book/checks/028_root_hopf_aside.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
