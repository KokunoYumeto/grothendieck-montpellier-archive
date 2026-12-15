#!/usr/bin/env python3
"""Finite category certificates for the excision and cofibration examples.

Constructs the categories from presentations, checks every associativity triple,
and computes normalized-nerve integral boundary invariants by Smith reduction.
The nontrivial fundamental group is separately certified by a permutation
representation of the two attaching words. Homology alone is not used to infer
contractibility of the 35-object category.
"""
import argparse
import itertools
import json
from collections import defaultdict
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


class Category:
    def __init__(self):
        self.objects = []
        self.arrows = {}
        self.ids = {}
        self.rule = None

    def obj(self, name):
        self.objects.append(name)
        self.ids[name] = self.arrow("id:" + name, name, name, "id")
        return name

    def arrow(self, name, source, target, kind, **metadata):
        if name in self.arrows:
            raise ValueError("duplicate arrow " + name)
        self.arrows[name] = dict(source=source, target=target, kind=kind, **metadata)
        return name

    def compose(self, f, g):
        """Return g after f."""
        first, second = self.arrows[f], self.arrows[g]
        if first["target"] != second["source"]:
            raise ValueError("noncomposable arrows")
        if first["kind"] == "id":
            return g
        if second["kind"] == "id":
            return f
        result = self.rule(f, g)
        assert self.arrows[result]["source"] == first["source"]
        assert self.arrows[result]["target"] == second["target"]
        return result

    def full(self, selected):
        result = Category()
        result.objects = [x for x in self.objects if x in selected]
        result.arrows = {f: a for f, a in self.arrows.items()
                         if a["source"] in selected and a["target"] in selected}
        result.ids = {x: self.ids[x] for x in result.objects}
        result.rule = self.compose
        return result


def presentation_category(words):
    """Collages of polygon face functors to the two-loop graph, plus initial cones."""
    cat = Category()
    vertex = cat.obj("B:v")
    for generator in "ab":
        edge = cat.obj("B:" + generator)
        for side in range(2):
            cat.arrow(f"B:{generator}:{side}", vertex, edge, "base")
    images, base_image, cross, cones = {}, {}, {}, {}
    for i, word in enumerate(words):
        cone = cat.obj(f"C:{i}")
        circle = []
        for j in range(len(word)):
            rv = cat.obj(f"R:{i}:v:{j}")
            re = cat.obj(f"R:{i}:e:{j}")
            circle.extend((rv, re))
            images[rv], images[re] = "B:v", "B:" + word[j].lower()
        for j, letter in enumerate(word):
            for side in range(2):
                f = cat.arrow(f"R:{i}:inc:{j}:{side}", f"R:{i}:v:{(j+side)%len(word)}",
                              f"R:{i}:e:{j}", "circle")
                endpoint = side if letter.islower() else 1-side
                base_image[f] = f"B:{letter.lower()}:{endpoint}"
        for r in circle:
            for base_arrow, data in list(cat.arrows.items()):
                if data["source"].startswith("B:") and data["target"] == images[r]:
                    name = f"cross:{r}:{base_arrow}"
                    cross[r, base_arrow] = cat.arrow(name, data["source"], r, "cross", base=base_arrow)
            cones[r] = cat.arrow("cone:" + r, cone, r, "cone")

    def rule(f, g):
        af, ag = cat.arrows[f], cat.arrows[g]
        if af["kind"] == "base" and ag["kind"] == "cross":
            base = cat.compose(f, ag["base"])
            return cross[ag["target"], base]
        if af["kind"] == "cross" and ag["kind"] == "circle":
            base = cat.compose(af["base"], base_image[g])
            return cross[ag["target"], base]
        if af["kind"] == "cone" and ag["kind"] == "circle":
            return cones[ag["target"]]
        raise ValueError("missing composition " + repr((f, g)))
    cat.rule = rule
    return cat


def parallel_pair():
    cat = Category()
    cat.obj("o_prime")
    cat.obj("o")
    cat.arrow("lambda", "o_prime", "o", "parallel")
    cat.arrow("mu", "o_prime", "o", "parallel")
    cat.rule = lambda f, g: (_ for _ in ()).throw(ValueError("unexpected composition"))
    return cat


def terminal_cones(old, names):
    cat = Category()
    cat.objects = list(old.objects)
    cat.arrows = {name: dict(a) for name, a in old.arrows.items()}
    cat.ids = dict(old.ids)
    links = {}
    for terminal in names:
        cat.obj(terminal)
        for obj in old.objects:
            links[obj, terminal] = cat.arrow(f"to:{terminal}:{obj}", obj, terminal, "new_terminal")

    def rule(f, g):
        if g not in old.arrows:
            return links[cat.arrows[f]["source"], cat.arrows[g]["target"]]
        return old.compose(f, g)
    cat.rule = rule
    return cat


def verify_category(cat):
    outgoing = defaultdict(list)
    for f, arrow in cat.arrows.items():
        outgoing[arrow["source"]].append(f)
    triples, pairs = 0, []
    for f, af in cat.arrows.items():
        assert cat.compose(cat.ids[af["source"]], f) == f
        assert cat.compose(f, cat.ids[af["target"]]) == f
        for g in outgoing[af["target"]]:
            gf = cat.compose(f, g)
            pairs.append((f, g, gf))
            for h in outgoing[cat.arrows[g]["target"]]:
                assert cat.compose(gf, h) == cat.compose(f, cat.compose(g, h))
                triples += 1
    return triples, pairs


def normalized_nerve(cat):
    chains = [list(cat.objects), [(f,) for f, a in cat.arrows.items() if a["kind"] != "id"]]
    outgoing = defaultdict(list)
    for f, a in cat.arrows.items():
        if a["kind"] != "id":
            outgoing[a["source"]].append(f)
    while chains[-1]:
        following = [chain+(f,) for chain in chains[-1]
                     for f in outgoing[cat.arrows[chain[-1]]["target"]]]
        if not following:
            break
        chains.append(following)
        if len(chains) > 10:
            raise ValueError("nerve is not bounded at the expected dimension")
    matrices = []
    for n in range(1, len(chains)):
        positions = {x: j for j, x in enumerate(chains[n-1])}
        boundary = Matrix.zeros(len(chains[n-1]), len(chains[n]))
        for j, chain in enumerate(chains[n]):
            if n == 1:
                arrow = cat.arrows[chain[0]]
                faces = (arrow["target"], arrow["source"])
            else:
                faces = [chain[1:]]
                faces.extend(chain[:k-1]+(cat.compose(chain[k-1], chain[k]),)+chain[k+1:]
                             for k in range(1, n))
                faces.append(chain[:-1])
            for k, face in enumerate(faces):
                boundary[positions[face], j] += (-1)**k
        if matrices:
            assert matrices[-1]*boundary == Matrix.zeros(matrices[-1].rows, boundary.cols)
        matrices.append(boundary)
    return chains, matrices


def integral_homology(cat):
    chains, matrices = normalized_nerve(cat)
    ranks, smith_values = [], []
    for boundary in matrices:
        smith = smith_normal_form(boundary, domain=ZZ)
        diagonal = [abs(int(smith[j, j])) for j in range(min(smith.shape)) if smith[j, j]]
        ranks.append(len(diagonal))
        smith_values.append(dict(collections_count(diagonal)))
        # Saturated images imply every homology group here is torsion-free.
        assert all(value == 1 for value in diagonal), "torsion certificate requires cycle-basis analysis"
    extended = [0]+ranks+[0]
    betti = [len(c)-extended[n]-extended[n+1] for n, c in enumerate(chains)]
    return dict(nondegenerate_simplices=[len(c) for c in chains], boundary_ranks=ranks,
                smith_nonzero_invariants=smith_values, integral_homology_free_ranks=betti,
                integral_homology_torsion="none; all boundary images are saturated"), matrices


def collections_count(values):
    counts = defaultdict(int)
    for value in values:
        counts[str(value)] += 1
    return counts


def cycle(*values):
    p = list(range(5))
    for x, y in zip(values, values[1:]+values[:1]):
        p[x-1] = y-1
    return tuple(p)


def product(p, q):
    return tuple(p[q[i]] for i in range(5))


def inverse(p):
    return tuple(p.index(i) for i in range(5))


def evaluate(word, a, b):
    identity = tuple(range(5))
    letters = dict(a=a, b=b, A=inverse(a), B=inverse(b))
    result = identity
    for letter in word:
        result = product(result, letters[letter])
    return result


def permutation_certificate(words):
    a, b = cycle(1, 2, 3, 4, 5), cycle(1, 5, 3)
    identity = tuple(range(5))
    values = [evaluate(word, a, b) for word in words]
    assert values == [identity]*len(words)
    subgroup, frontier = {identity}, [identity]
    while frontier:
        p = frontier.pop()
        for generator in (a, b):
            q = product(p, generator)
            if q not in subgroup:
                subgroup.add(q)
                frontier.append(q)
    assert len(subgroup) == 60 and a != identity
    wrong = [evaluate(word, a, identity) for word in words]
    assert any(value != identity for value in wrong)
    return dict(a=[x+1 for x in a], b=[x+1 for x in b],
                relation_images=[[x+1 for x in p] for p in values], generated_group_order=len(subgroup),
                wrong_b_identity_fails_relations=any(p != identity for p in wrong))


def is_sieve(cat, selected):
    return all(a["source"] in selected for a in cat.arrows.values() if a["target"] in selected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    words = ["aaaaaBBB", "bbbBABA"]
    acyclic = presentation_category(words)
    double = terminal_cones(acyclic, ["u", "t"])
    sphere2 = terminal_cones(parallel_pair(), ["a", "b"])
    sphere3 = terminal_cones(sphere2, ["e", "t"])
    single_cone = terminal_cones(sphere2, ["e"])
    fork = sphere2.full({"o", "a", "b"})
    square = sphere3.full({"o", "a", "b", "t"})
    categories = dict(acyclic35=acyclic, double_cone37=double, sphere2_4=sphere2,
                      sphere3_6=sphere3, terminal5=single_cone, fork3=fork, square4=square)
    outputs = {}
    for name, cat in categories.items():
        triples, pairs = verify_category(cat)
        homology, matrices = integral_homology(cat)
        outputs[name] = dict(objects=len(cat.objects), arrows=len(cat.arrows),
                             composable_pairs=len(pairs), associativity_triples=triples, **homology)
        certificate = dict(objects=cat.objects, arrows=cat.arrows, identities=cat.ids,
                           composition_order="(f,g) means g after f", compositions=pairs)
        (args.output/(name+"_category.json")).write_text(json.dumps(certificate, indent=2)+"\n")
        for n, boundary in enumerate(matrices, 1):
            sparse = [[i,j,int(boundary[i,j])] for i in range(boundary.rows)
                      for j in range(boundary.cols) if boundary[i,j]]
            (args.output/f"{name}_d{n}.json").write_text(json.dumps(dict(shape=list(boundary.shape),nonzero=sparse))+"\n")
    assert outputs["acyclic35"]["objects"] == 35
    assert outputs["acyclic35"]["arrows"] == 159
    assert outputs["acyclic35"]["associativity_triples"] == 677
    assert outputs["acyclic35"]["integral_homology_free_ranks"] == [1,0,0]
    assert outputs["double_cone37"]["integral_homology_free_ranks"] == [1,0,0,0]
    assert outputs["sphere2_4"]["integral_homology_free_ranks"] == [1,0,1]
    assert outputs["sphere3_6"]["integral_homology_free_ranks"] == [1,0,0,1]
    U, V = set(acyclic.objects)|{"u"}, set(acyclic.objects)|{"t"}
    assert is_sieve(double, U) and is_sieve(double, V)
    assert U|V == set(double.objects) and U&V == set(acyclic.objects)
    exponent = Matrix([[5,-2],[-3,1]])
    assert exponent.det() == -1
    wrong_exponent = Matrix([[6,-2],[-3,1]])
    assert wrong_exponent.det() == 0
    assert abs(smith_normal_form(Matrix([[2]]),domain=ZZ)[0,0]) == 2
    result = dict(words=words, exponent_matrix=exponent.tolist(), exponent_determinant=int(exponent.det()),
                  permutation_certificate=permutation_certificate(words), categories=outputs,
                  sieve_cover_verified=True, wrong_attaching_word_determinant=int(wrong_exponent.det()),
                  torsion_negative_control=2,
                  scope="exact finite arithmetic; fundamental-group and contractibility conclusions also require the accompanying topological proof")
    # Convert SymPy scalar integers in the small exponent matrix.
    (args.output/"finite_category_checks.json").write_text(json.dumps(result, indent=2, default=int)+"\n")
    print(json.dumps(result, indent=2, default=int))


if __name__ == "__main__":
    main()
