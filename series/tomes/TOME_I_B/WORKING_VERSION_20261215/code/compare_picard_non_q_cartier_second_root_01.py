#!/usr/bin/env python3
"""Compare the actual common invariants of the two Picard reconstructions."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sympy as sp

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/PICARD_NON_Q_CARTIER_RESEARCH_05'
Q=R/'independent/PICARD_NON_Q_CARTIER_SECOND_REVIEW_06'
O=R/'PICARD_NON_Q_CARTIER_SECOND_ROOT_CROSSCHECK_01.json'
assert not O.exists()
started=datetime.now(timezone.utc).isoformat()
bindings=[]
def load(p):
    data=p.read_bytes()
    bindings.append({'path':str(p),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
    return json.loads(data)

first=load(P/'INITIAL_CONTROLS.json')['details']
first_final=load(P/'FINAL_CONTROLS.json')['details']
second=load(Q/'FINAL_CALCULATIONS.json')
root=load(R/'PICARD_NON_Q_CARTIER_ROOT_CONTROLS_01.json')['details']
t=sp.Symbol('t')
assert sp.simplify(sp.sympify(first['Legendre']['j_minus_special'])-
                   sp.sympify(second['elliptic']['j_minus_1728_factorization']))==0
assert sp.simplify(sp.sympify(root['nonconstant_j_exact_identity'])-
                   sp.sympify(second['elliptic']['j_minus_1728_factorization']))==0
def integers(matrix): return [[int(x) for x in row] for row in matrix]
assert integers(first['special_surface_visible_intersections']['matrix']) == second['elliptic']['intersection_matrix']
assert integers(first['special_surface_visible_intersections']['orthogonalized_matrix']) == second['elliptic']['transformed_Gram_matrix']
assert integers(first_final['integral_lattice']['normalized_basis_change']) == second['elliptic']['orthogonal_change_of_basis']
assert first['special_surface_visible_intersections']['determinant']==second['elliptic']['determinant']==-4
assert second['elliptic']['axes_rank']==2 and second['elliptic']['numerical_rank_from_intersections']==4

# Reconstruct the complete edge sets directly from pairs of component labels,
# rather than from either author's bit-flip loop or spanning-tree program.
families=[]
total_entries=0
for z in second['vertical_lattice_controls']:
    negative=z['family']=='negative'
    vertices=z['components'];count=len(vertices)
    edges=[]
    for a in range(count):
        for b in range(a+1,count):
            differences=[j for j,(x,y) in enumerate(zip(vertices[a],vertices[b])) if x!=y]
            if len(differences)==1 and (not negative or differences[0]!=0):
                edges.append((a,b))
    actual=[]
    rows={}
    for row,col,c in z['all_nonzero_entries']:
        rows.setdefault(row,{})[col]=c
    assert len(rows)==len(edges)
    for row in range(len(rows)):
        items=rows[row]
        assert len(items)==2 and sorted(items.values())==[-1,1]
        plus=next(j for j,c in items.items() if c==1)
        minus=next(j for j,c in items.items() if c==-1)
        actual.append((plus,minus))
    assert sorted(actual)==edges
    components=[]
    unseen=set(range(count))
    while unseen:
        start=min(unseen);block={start};queue=[start];unseen.remove(start)
        while queue:
            v=queue.pop()
            for a,b in edges:
                w=b if a==v else a if b==v else None
                if w in unseen:
                    unseen.remove(w);block.add(w);queue.append(w)
        components.append(sorted(block))
    basis=[[int(i in block) for i in range(count)] for block in components]
    assert basis==z['integer_kernel_basis']
    assert len(components)==1+int(negative)
    for v in basis:
        assert all(v[a]==v[b] for a,b in edges)
    previous=next(a for a in first['families'] if a['k']==z['k'] and a['negative']==negative)
    pairs=[('special_components','component_count'),('vertical_mod_total_fibre_rank','quotient_by_whole_fibre_rank'),
           ('image_rank','dim_E'),('special_numeric_rank','dim_V'),('missing_rank','numerical_defect')]
    for a,b in pairs:assert previous[a]==z[b]
    assert previous['vertical_Cartier_rank']==len(components)
    assert all(abs(v)==1 for v in z['nonzero_Smith_invariants'])
    assert len(z['nonzero_Smith_invariants'])==count-len(components)
    assert z['quotient_has_no_torsion']
    total_entries+=len(z['all_nonzero_entries'])
    families.append({'k':z['k'],'family':z['family'],'all_component_labels':vertices,
                     'all_pair_reconstructed_edges':edges,'all_author_oriented_edges':actual,
                     'all_integer_kernel_vectors':basis,'all_Smith_nonzero_entries':z['nonzero_Smith_invariants'],
                     'dim_E':z['dim_E'],'dim_V':z['dim_V'],
                     'first_and_second_common_invariants_identical':True})

assert len(families)==12
assert second['cohomology']['H2_dimension_for_every_k_and_both_signs']==first['cohomology']['positive_and_negative_product'][2]==1
assert second['relative_degree_maps']['real_vertical_bundle_degrees_on_components']==[-1,1]
divs=second['supplementary_controls']['D_coordinate_section_divisors']
assert divs['div_u_over_w']==[1,-1,1,0]
assert divs['D0_multidegree']==[-1,1]
for p in [Path(__file__),Q/'INITIAL_CHECKS.py',Q/'FINAL_CHECKS.py']:
    b=p.read_bytes();bindings.append({'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
record={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B','effort':'not exposed',
        'status':'PASS','bindings':bindings,'all_12_families':families,
        'all_incidence_entries_reconstructed_and_compared':total_entries,
        'Legendre_identity_matches_both_authors_and_prior_root':True,
        'all_4_by_4_intersection_and_basis_change_entries_identical':True,
        'vertical_multidegree_and_coordinate_divisor_identity_verified':True,
        'exposure':'Targeted comparison after full proofs and codes were read; no blind discovery claim.',
        'scope_limit':'The finite graph comparisons do not prove normality or the all-k Cartier criterion. No independent verification of the stronger integral actual-Picard quotient is inferred from the rational ranks.',
        'central_admission':False,'strict_movement_added':0}
O.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','entries':total_entries,'sha256':hashlib.sha256(O.read_bytes()).hexdigest()}))
