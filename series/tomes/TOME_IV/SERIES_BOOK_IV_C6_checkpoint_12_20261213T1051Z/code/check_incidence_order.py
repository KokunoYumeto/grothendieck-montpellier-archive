#!/usr/bin/env python3
"""Fresh finite controls for the incidence/order derivation; standard library only."""
from collections import defaultdict, Counter
from itertools import combinations, permutations
from pathlib import Path
import hashlib
import json
import datetime


def components(points, moves):
    remaining = set(points)
    ans = []
    while remaining:
        seed = min(remaining)
        reached, todo = {seed}, [seed]
        while todo:
            x = todo.pop()
            for f in moves:
                y = f[x]
                if y in remaining and y not in reached:
                    reached.add(y)
                    todo.append(y)
        remaining -= reached
        ans.append(sorted(reached))
    return ans


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def generated_permutations(gens):
    ident = tuple(range(len(gens[0])))
    got, todo = {ident}, [ident]
    while todo:
        a = todo.pop()
        for g in gens:
            b = perm_comp(g, a)
            if b not in got:
                got.add(b)
                todo.append(b)
    return got


def graph_model(lengths):
    vertices, edges = [], {}
    for k, n in enumerate(lengths):
        vs = [f"v{k}_{i}" for i in range(n)]
        vertices += vs
        for i in range(n):
            edges[f"e{k}_{i}"] = frozenset((vs[i], vs[(i + 1) % n]))
    return vertices, edges


def graph_check(lengths):
    vertices, edges = graph_model(lengths)
    flags = sorted((v, e) for e, vs in edges.items() for v in vs)
    index = {x: i for i, x in enumerate(flags)}
    moves = []
    for rank in (0, 1):
        p = []
        for flag in flags:
            alts = [x for x in flags if x[1-rank] == flag[1-rank] and x != flag]
            assert len(alts) == 1
            p.append(index[alts[0]])
        moves.append(tuple(p))
    all_comp = components(range(len(flags)), moves)
    report = {
        "vertices": len(vertices), "edges": len(edges), "flags": len(flags),
        "flag_component_sizes": sorted(map(len, all_comp)),
        "edge_orbits": len(components(range(len(flags)), [moves[0]])),
        "vertex_orbits": len(components(range(len(flags)), [moves[1]])),
    }
    if len(lengths) == 1:
        n = lengths[0]
        rot = perm_comp(moves[1], moves[0])
        orientations = components(range(len(flags)), [rot])
        assert sorted(map(len, orientations)) == [n, n]
        successors = []
        for orient in orientations:
            at_v = {flags[i][0]: i for i in orient}
            assert set(at_v) == set(vertices)
            successors.append(tuple(flags[moves[0][at_v[v]]][0] for v in vertices))
        group = generated_permutations(moves)
        assert len(group) == 2*n
        assert len({g[0] for g in group}) == len(flags)
        report.update(
            orientation_classes=len(orientations),
            orientation_class_sizes=list(map(len, orientations)),
            distinct_vertex_successors=len(set(successors)),
            dihedral_group_order=len(group),
            regular_on_flags=True,
        )
    return report


def surface_check(vertices, edges, faces):
    face_vertices = {f: frozenset().union(*(edges[e] for e in es))
                     for f, es in faces.items()}
    flags = sorted((v, e, f) for f, es in faces.items() for e in es for v in edges[e])
    index = {x: i for i, x in enumerate(flags)}
    assert len(flags) == len(index)
    moves = []
    for rank in range(3):
        blocks = defaultdict(list)
        for i, flag in enumerate(flags):
            blocks[flag[:rank] + flag[rank+1:]].append(i)
        assert set(map(len, blocks.values())) == {2}
        p = [None] * len(flags)
        for i, j in blocks.values():
            p[i], p[j] = j, i
        moves.append(tuple(p))
    ident = tuple(range(len(flags)))
    assert all(perm_comp(p, p) == ident and all(p[i] != i for i in range(len(flags)))
               for p in moves)
    assert perm_comp(moves[0], moves[2]) == perm_comp(moves[2], moves[0])
    assert all(perm_comp(moves[0], moves[2])[i] != i for i in range(len(flags)))
    residue_data = {}
    for rank, objs in enumerate((vertices, edges, faces)):
        for obj in objs:
            ids = [i for i, flag in enumerate(flags) if flag[rank] == obj]
            cs = components(ids, [moves[j] for j in range(3) if j != rank])
            residue_data[f"{rank}:{obj}"] = sorted(map(len, cs))
    incident_faces = {e: frozenset(f for f, es in faces.items() if e in es) for e in edges}
    assert set(map(len, incident_faces.values())) == {2}
    four = {
        "edge_determined_by_endpoints": len(set(edges.values())) == len(edges),
        "face_contains_every_edge_between_its_vertices":
            all(not (vs <= face_vertices[f]) or e in faces[f]
                for e, vs in edges.items() for f in faces),
        "edge_determined_by_incident_faces":
            len(set(incident_faces.values())) == len(edges),
        "faces_on_edge_share_only_endpoints":
            all(face_vertices[f] & face_vertices[g] == edges[e]
                for e, fg in incident_faces.items() for f, g in [tuple(fg)]),
    }
    missing_edge_pairs = []
    for f, g in combinations(sorted(faces), 2):
        common = face_vertices[f] & face_vertices[g]
        common_edges = set(faces[f]) & set(faces[g])
        if len(common) >= 2 and not (
            len(common) == 2 and len(common_edges) == 1
            and edges[next(iter(common_edges))] == common
        ):
            missing_edge_pairs.append({
                "faces": [f, g], "vertices": sorted(common),
                "edges": sorted(common_edges)
            })
    objs = [(0, x) for x in vertices] + [(1, x) for x in edges] + [(2, x) for x in faces]
    def leq(x, y):
        if x == y:
            return True
        i, a = x
        j, b = y
        if (i, j) == (0, 1):
            return a in edges[b]
        if (i, j) == (1, 2):
            return a in faces[b]
        if (i, j) == (0, 2):
            return a in face_vertices[b]
        return False
    no_meet = []
    for x, y in combinations(objs, 2):
        lows = [z for z in objs if leq(z, x) and leq(z, y)]
        if lows and not any(all(leq(z, m) for z in lows) for m in lows):
            no_meet.append((x, y))
    return {
        "vertices": len(vertices), "edges": len(edges), "faces": len(faces),
        "flags": len(flags),
        "flag_component_sizes": sorted(map(len, components(range(len(flags)), moves))),
        "residue_component_sizes": residue_data,
        "four_compressed_clauses": four,
        "full_face_intersection_failures": missing_edge_pairs,
        "bounded_pair_meet_failures": len(no_meet),
        "bounded_pair_meet_failure_rank_types":
            dict(Counter(f"{x[0]},{y[0]}" for x, y in no_meet)),
    }, flags, moves


def octahedron(identify_apices=False):
    apices = ["p", "p"] if identify_apices else ["u", "d"]
    vertices = sorted(set(apices + [f"v{i}" for i in range(4)]))
    edges = {f"q{i}": frozenset((f"v{i}", f"v{(i+1)%4}")) for i in range(4)}
    for k, apex in enumerate(apices):
        for i in range(4):
            edges[f"r{k}_{i}"] = frozenset((apex, f"v{i}"))
    faces = {f"f{k}_{i}": (f"q{i}", f"r{k}_{i}", f"r{k}_{(i+1)%4}")
             for k in range(2) for i in range(4)}
    return vertices, edges, faces


def torus():
    def q(x, y):
        return min((x % 4, y % 4), ((x+2) % 4, (y+2) % 4))
    def vn(x, y):
        a, b = q(x, y)
        return f"v{a}_{b}"
    reps = sorted({q(x, y) for x in range(4) for y in range(4)})
    vertices = [vn(x, y) for x, y in reps]
    edge_sets = set()
    face_edge_sets = {}
    for x, y in reps:
        a, b, c, d = vn(x,y), vn(x+1,y), vn(x+1,y+1), vn(x,y+1)
        es = tuple(frozenset(p) for p in ((a,b),(b,c),(c,d),(d,a)))
        edge_sets.update(es)
        face_edge_sets[f"f{x}_{y}"] = es
    edge_order = sorted(edge_sets, key=lambda e: tuple(sorted(e)))
    edges = {f"e{i}": e for i, e in enumerate(edge_order)}
    ei = {e: k for k, e in edges.items()}
    faces = {f: tuple(ei[e] for e in es) for f, es in face_edge_sets.items()}
    return vertices, edges, faces


def tetrahedron():
    vertices = [f"v{i}" for i in range(4)]
    edges = {f"e{i}{j}": frozenset((f"v{i}", f"v{j}")) for i,j in combinations(range(4),2)}
    faces = {f"f{i}{j}{k}": tuple(e for e, vs in edges.items()
                                  if vs <= {f"v{i}",f"v{j}",f"v{k}"})
             for i,j,k in combinations(range(4),3)}
    return vertices, edges, faces


def s4_intersections():
    ident = tuple(range(4))
    gens = []
    for i in range(3):
        p = list(ident); p[i], p[i+1] = p[i+1], p[i]
        gens.append(tuple(p))
    groups = {}
    for mask in range(8):
        selected = [gens[i] for i in range(3) if mask >> i & 1]
        groups[mask] = generated_permutations(selected) if selected else {ident}
    assert all(groups[a] & groups[b] == groups[a & b] for a in range(8) for b in range(8))
    return {"group_order": len(groups[7]), "parabolic_orders": {
        str(k):len(v) for k,v in groups.items()}, "intersection_identities_checked":64}


def boolean_controls():
    verts = (0, 1)
    faces = {"v0": frozenset({0}), "v1": frozenset({1}),
             "e0": frozenset({0, 1}), "e1": frozenset({0, 1})}
    def leq(a, b):
        return a == b or (a.startswith("v") and faces[a] <= faces[b])
    ideals = {b: [a for a in faces if leq(a, b)] for b in faces}
    for b, objs in ideals.items():
        target = {frozenset(xs) for n in range(1, len(faces[b])+1)
                  for xs in combinations(faces[b], n)}
        assert {faces[a] for a in objs} == target
        assert len(objs) == len(target)
        assert all(leq(a, c) == (faces[a] <= faces[c]) for a in objs for c in objs)
    assert len(set(faces.values())) == 3 < len(faces)
    allowed = [order for order in permutations(verts)
               if all(order.index(a) < order.index(b) for a,b in [(0,1),(1,0)])]
    assert not allowed
    boundary = {xs for n in (1,2) for xs in combinations(range(3), n)}
    chains = {xs for n in (1,2,3) for xs in combinations(range(3), n)}
    assert chains-boundary == {(0,1,2)}
    return {"parallel_edge_objects":len(faces), "boolean_ideals_checked":len(ideals),
            "distinct_vertex_sets":len(set(faces.values())),
            "opposed_edge_global_orders":len(allowed), "boundary_faces":len(boundary),
            "vertex_order_chains":len(chains), "missing_chain":list(next(iter(chains-boundary)))}


def overlap_control():
    ops = [(1,0)]*3
    def q(types):
        cs = components(range(2),[ops[i] for i in range(3) if i not in types])
        return cs,{v:k for k,c in enumerate(cs) for v in c}
    qa,ma=q({0,1}); qb,mb=q({1,2}); qc,mc=q({1}); qu,mu=q({0,1,2})
    fibreproduct=[(i,j) for i,a in enumerate(qa) for j,b in enumerate(qb) if mc[a[0]]==mc[b[0]]]
    image=[(ma[c[0]],mb[c[0]]) for c in qu]
    assert len(fibreproduct)==1 and set(image)==set(fibreproduct) and len(image)==2
    return {"source":len(qu),"partial_A":len(qa),"partial_B":len(qb),"overlap":len(qc),
            "target":len(fibreproduct),"fibre_sizes":list(Counter(image).values()),"operators":ops}


def coxeter_a2():
    ws = sorted(permutations(range(3))); wi={w:i for i,w in enumerate(ws)}
    ss=[(1,0,2),(0,2,1)]; objects=[(w,order) for w in ws for order in permutations(range(2))]
    oi={x:i for i,x in enumerate(objects)}
    swap=tuple(oi[(w,order[::-1])] for w,order in objects)
    last=tuple(oi[(perm_comp(w,ss[order[-1]]),order)] for w,order in objects)
    product=perm_comp(swap,last)
    generated=generated_permutations([swap,last])
    orbits=components(range(len(objects)),[product])
    assert len(generated)==12 and sorted(map(len,orbits))==[6,6]
    assert len(components(range(len(objects)),[swap,last]))==1
    p=tuple(range(len(objects))); order=0
    while True:
        p=perm_comp(product,p); order+=1
        if p==tuple(range(len(objects))):break
    assert order==6
    return {"chambers":len(ws),"full_flags":len(objects),"generated_group":len(generated),
            "adjacent_product_order":order,"product_orbits":list(map(len,orbits)),"full_graph_connected":True}


def main():
    report = {"author": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
              "scope": "Finite exact controls; not a formal-assistant proof of general theorems."}
    report["polygons"] = {str(n): graph_check([n]) for n in range(2,7)}
    report["disconnected_contours"] = {
        "two_triangles": graph_check([3,3]),
        "triangle_and_square": graph_check([3,4]),
    }
    report["tetrahedron"], _, _ = surface_check(*tetrahedron())
    report["octahedron"], original_flags, original_moves = surface_check(*octahedron())
    report["identified_apices"], quotient_flags, quotient_moves = surface_check(*octahedron(True))
    qi = {f:i for i,f in enumerate(quotient_flags)}
    flag_map = [qi[("p" if v in ("u","d") else v,e,f)] for v,e,f in original_flags]
    assert sorted(flag_map) == list(range(48))
    assert all(flag_map[original_moves[k][i]] == quotient_moves[k][flag_map[i]]
               for k in range(3) for i in range(48))
    assert report["identified_apices"]["residue_component_sizes"]["0:p"] == [8,8]
    report["identified_apices"]["flag_quotient_bijective_and_intertwining"] = True
    report["toroidal_square_map"], _, _ = surface_check(*torus())
    tr = report["toroidal_square_map"]
    assert (tr["vertices"],tr["edges"],tr["faces"],tr["flags"]) == (8,16,8,64)
    assert all(tr["four_compressed_clauses"].values())
    assert tr["bounded_pair_meet_failures"] == 8
    assert tr["bounded_pair_meet_failure_rank_types"] == {"2,2":8}
    assert all(len(v) == 1 for v in tr["residue_component_sizes"].values())
    assert {"faces":["f0_0","f1_1"],"vertices":["v0_0","v1_1"],"edges":[]} in tr["full_face_intersection_failures"]
    report["s4_string_c_group"] = s4_intersections()
    report["boolean_controls"] = boolean_controls()
    report["ordered_overlap_negative_control"] = overlap_control()
    report["coxeter_a2"] = coxeter_a2()
    report["executed_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    chapter = Path(__file__).resolve().parents[1]/"chapters/05_incidence_order.tex"
    report["chapter_sha256"] = hashlib.sha256(chapter.read_bytes()).hexdigest()
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out = Path(__file__).resolve().parents[1]/"records/incidence_computation.json"
    out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps({
        "output":str(out),"polygons":len(report["polygons"]),
        "tetrahedron_flags":report["tetrahedron"]["flags"],
        "octahedron_quotient_flags":len(flag_map),
        "identified_apex_residue":[8,8],
        "torus":{k:tr[k] for k in ("vertices","edges","faces","flags","four_compressed_clauses","bounded_pair_meet_failures")},
        "s4_parabolic_intersections":64,
    },indent=2))


if __name__ == "__main__":
    main()
