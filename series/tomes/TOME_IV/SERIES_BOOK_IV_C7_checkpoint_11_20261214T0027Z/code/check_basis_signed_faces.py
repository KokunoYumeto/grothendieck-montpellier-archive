"""Post-exposure checks of the signed-face and global-sign assertions.

This program is newly written by the independent reviewer after reading the
proposition and its proof.  It does not claim statement-only independence.
It does not reuse the contributing worker's finite-presentation program.
"""
from itertools import product, combinations, permutations
from pathlib import Path
import datetime, hashlib, json

class Ring:
    def __init__(self, moduli):
        self.moduli = tuple(moduli)
        self.elements = list(product(*(range(n) for n in self.moduli)))
        self.zero = (0,) * len(self.moduli)
        self.one = (1,) * len(self.moduli)
        self.units = {a for a in self.elements if any(self.mul(a,b)==self.one for b in self.elements)}
    def add(self,a,b): return tuple((x+y)%n for x,y,n in zip(a,b,self.moduli))
    def neg(self,a): return tuple((-x)%n for x,n in zip(a,self.moduli))
    def mul(self,a,b): return tuple((x*y)%n for x,y,n in zip(a,b,self.moduli))
    def vadd(self,a,b): return tuple(self.add(x,y) for x,y in zip(a,b))
    def vneg(self,a): return tuple(self.neg(x) for x in a)
    def det(self,a,b): return self.add(self.mul(a[0],b[1]),self.neg(self.mul(a[1],b[0])))
    def primitive(self,a): return any(self.add(self.mul(a[0],r),self.mul(a[1],s))==self.one for r,s in product(self.elements,repeat=2))
    def sign_class(self,a): return min(a,self.vneg(a))
    def det_type(self,a,b):
        d=self.det(a,b)
        return min(d,self.neg(d))

def check(moduli):
    R=Ring(moduli)
    actual=[a for a in product(R.elements,repeat=2) if R.primitive(a)]
    vertices=sorted({R.sign_class(a) for a in actual})
    edges={frozenset((a,b)) for a,b in combinations(vertices,2) if R.det(a,b) in R.units}
    faces=set()
    matrix_classes={}
    for x,y in product(actual,repeat=2):
        if R.det(x,y) not in R.units: continue
        z=R.vneg(R.vadd(x,y))
        frame=(R.sign_class(x),R.sign_class(y),R.sign_class(z))
        assert len(set(frame))==3
        faces.add(frozenset(frame))
        matrix_key=min((x,y),(R.vneg(x),R.vneg(y)))
        if matrix_key in matrix_classes: assert matrix_classes[matrix_key]==frame
        matrix_classes[matrix_key]=frame
    all_frames={p for f in faces for p in permutations(f)}
    assert len(set(matrix_classes.values()))==len(matrix_classes)
    assert set(matrix_classes.values())==all_frames
    clique_count=0
    for x,y,z in combinations(vertices,3):
        pairs=((x,y),(y,z),(z,x))
        if not all(R.det(a,b) in R.units for a,b in pairs):continue
        clique_count+=1
        typed=len({R.det_type(a,b) for a,b in pairs})==1
        assert typed==(frozenset((x,y,z)) in faces)
    count=1 if R.add(R.one,R.one)==R.zero else 2
    for edge in edges:
        x,y=tuple(edge)
        third={R.sign_class(R.vadd(x,y)),R.sign_class(R.vadd(x,R.vneg(y)))}
        assert len(third)==count
        incident={next(iter(f-edge)) for f in faces if edge<=f}
        assert incident==third
    e1=(R.one,R.zero);e2=(R.zero,R.one)
    stabilized=[m for m,fr in matrix_classes.items() if fr[:2]==(R.sign_class(e1),R.sign_class(e2))]
    assert len(stabilized)==count
    if count==2:
        actual_control=(e1,e2,R.vadd(e1,e2))
        assert len({R.det_type(a,b) for a,b in ((actual_control[0],actual_control[1]),(actual_control[1],actual_control[2]),(actual_control[2],actual_control[0]))})==1
        total=R.vadd(R.vadd(e1,e2),R.vadd(e1,e2))
        assert total!=(R.zero,R.zero)
    return {'moduli':list(moduli),'actual_primitive_vertices':len(actual),'signed_vertices':len(vertices),'signed_edges':len(edges),'basis_cliques':clique_count,'signed_faces':len(faces),'ordered_signed_frames':len(all_frames),'global_sign_matrix_classes':len(matrix_classes),'cofaces_per_edge':count,'ordered_edge_stabilizer_size':len(stabilized)},R

cases=[]
for moduli in ((2,2),(4,),(6,),(5,),(3,3)):
    data,R=check(moduli);cases.append(data)

# Forgetting determinant types fails over the displayed prime field.
R=Ring((5,)); e1=(R.one,R.zero);e2=(R.zero,R.one);z=(R.one,(2,))
assert all(R.det(a,b) in R.units for a,b in ((e1,e2),(e2,z),(z,e1)))
assert len({R.det_type(a,b) for a,b in ((e1,e2),(e2,z),(z,e1))})==2

# A factorwise choice of sign must not replace the global sign subgroup.
R=Ring((3,3)); e1=(R.one,R.zero);e2=(R.zero,R.one);u=(1,2);z=(u,R.one)
assert u in R.units and u not in (R.one,R.neg(R.one))
assert all(R.det(a,b) in R.units for a,b in ((e1,e2),(e2,z),(z,e1)))
assert len({R.det_type(a,b) for a,b in ((e1,e2),(e2,z),(z,e1))})==2

out={
 'checked_by':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/prompt_scope_audit',
 'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'exposure':'Fresh finite program after reading the statement, wedge-proof hint and full proof; targeted check, not statement-only reconstruction.',
 'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'status':'PASS', 'cases':cases,
 'controls':{'untyped_F5_clique_rejected':True,'factorwise_sign_substitution_rejected_over_F3_product':True,'actual_vector_typed_clique_without_zero_sum_when_two_nonzero':True},
 'scope':r'Exact enumeration of the signed faces, ordered frames, coface counts and ordered-edge stabilizers in the five displayed finite rings. The complete arbitrary-ring proof remains the printed coefficient argument; the control over \(\mathbb F_3\times\mathbb F_3\) checks the global subgroup \(\{1,-1\}\).'
}
out_path=Path(__file__).resolve().parents[1]/'records/basis_signed_face_certificate.json'
out_path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'cases':cases},indent=2))
