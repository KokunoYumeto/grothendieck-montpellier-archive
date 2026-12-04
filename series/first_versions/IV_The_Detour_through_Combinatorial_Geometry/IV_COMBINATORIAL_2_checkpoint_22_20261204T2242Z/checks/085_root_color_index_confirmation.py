"""Fresh bounded counterexample and connected nonbipartite control; no imported certificate."""
from pathlib import Path
from itertools import permutations,product
import hashlib,json
def inspect(n,edges):
    edges={frozenset(e) for e in edges}
    def adjacent(u,v):return frozenset((u,v)) in edges and u!=v
    perms=list(permutations(range(n)))
    tf=[(a,b) for a in perms for b in perms if all(adjacent(i,j)==adjacent(a[i],b[j]) for i in range(n) for j in range(n))]
    verts=list(product(range(n),range(2)))
    def liftadj(i,j):return verts[i][1]!=verts[j][1] and adjacent(verts[i][0],verts[j][0])
    aut=[p for p in permutations(range(2*n)) if all(liftadj(i,j)==liftadj(p[i],p[j]) for i in range(2*n) for j in range(2*n))]
    color0={i for i,v in enumerate(verts) if v[1]==0}
    pres=[p for p in aut if {p[i] for i in color0}==color0]
    both=[p for p in aut if {p[i] for i in color0} in [color0,set(range(2*n))-color0]]
    return {'vertices':verts,'tf':tf,'aut':aut,'pres':pres,'both':both}
k2=inspect(2,[(0,1)]);k3=inspect(3,[(0,1),(1,2),(2,0)])
assert (len(k2['tf']),len(k2['aut']),len(k2['pres']),len(k2['both']))==(2,8,2,4)
witness=(3,1,2,0);assert witness in k2['aut'] and witness not in k2['both']
assert (len(k3['tf']),len(k3['aut']),len(k3['pres']),len(k3['both']))==(6,12,6,12)
source=Path('external_sources/rings_085/LauriMizziScapellato2015.pdf')
out={'reviewer':'root, GPT-6 Astra Pro, inherited effort','date':'2026-12-04','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'actual_pdf_pages_fully_read':[1,2,3,4,5,6],'actual_page_image_viewed':6,'records':[
{'id':'085-SF2-order','outcome':'SECOND CONFIRMED','K2_TF_order':2,'K2_cover_order':8,'asserted_product_order':4},
{'id':'085-SF2-color-index','outcome':'PASS','actual_color_stabilizer_index':4,'single_edge_flip':witness,'mixed_image_of_color0':[3,2]},
{'id':'085-SF2-connected-control','outcome':'PASS','K3_TF_order':6,'K3_cover_order':12,'color_stabilizer_index':2}],
'scope':'Actual arXiv1401.6552v1 only; complete preliminary scope throughTheorem3.2read. No journal wording assertion. Connected nonbipartite qualification restores the index-two argument.','all_pass':True,'other_certificate_imported':False}
Path('book/checks/085_root_color_index_confirmation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
