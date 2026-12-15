#!/usr/bin/env python3
"""Literal C2 categorical-Rees control; no B698/B699 producer is imported."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


@dataclass(frozen=True, order=True)
class Arrow:
    s: int
    t: int
    kind: int  # 0: external category identity; 1: minimal-ideal arrow
    i: int = -1
    g: int = -1
    j: int = -1

    def name(self):
        return f"id_{self.s}" if self.kind == 0 else f"K{self.s}{self.t}[{self.i},{self.g},{self.j}]"


I = {0: range(1), 1: range(2)}
J = {0: range(2), 1: range(1)}
objects = (0, 1)
ids = {x: Arrow(x, x, 0) for x in objects}
K = tuple(Arrow(x, y, 1, i, g, j) for x, y in product(objects, repeat=2)
          for i, g, j in product(I[y], range(2), J[x]))
arrows = tuple(sorted((*ids.values(), *K)))
hom = {(x, y): tuple(a for a in arrows if (a.s, a.t) == (x, y))
       for x, y in product(objects, repeat=2)}


def comp(b, a):
    """b after a; G=C2 is written additively."""
    assert a.t == b.s
    if b.kind == 0:
        return a
    if a.kind == 0:
        return b
    return Arrow(a.s, b.t, 1, b.i, (b.g + a.g) % 2, a.j)


def basis(a):
    return {a: Q(1)}


def linear(terms):
    out = {}
    for a, c in terms:
        out[a] = out.get(a, Q(0)) + c
    return {a: c for a, c in out.items() if c}


def add(v, w, sign=1):
    return linear([*v.items(), *((a, sign*c) for a, c in w.items())])


def act(a, v):
    return linear((comp(a, u), c) for u, c in v.items())


def algebra(v, w):
    return linear((comp(b, a), cb*ca) for b, cb in v.items()
                  for a, ca in w.items() if a.t == b.s)


def serial_vec(v):
    return {a.name() if isinstance(a, Arrow) else str(a): str(c)
            for a, c in sorted(v.items())}


def matrix(source, target, fn):
    return [[str(fn(u).get(v, Q(0))) for u in source] for v in target]


def save(path, data):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')
    temp.replace(path)


def main():
    started = datetime.now(timezone.utc).isoformat()
    counts = {}
    assert len(arrows) == 20 and len(K) == 18
    for a in arrows:
        assert comp(ids[a.t], a) == a == comp(a, ids[a.s])
    pairs = [(b, a) for a, b in product(arrows, repeat=2) if a.t == b.s]
    for b, a in pairs:
        assert comp(b, a) in hom[(a.s, b.t)]
        if a.kind or b.kind:
            assert comp(b, a) in K
    triples = [(c, b, a) for a, b, c in product(arrows, repeat=3)
               if a.t == b.s and b.t == c.s]
    for c, b, a in triples:
        assert comp(c, comp(b, a)) == comp(comp(c, b), a)
    counts.update(arrows=len(arrows), minimal_arrows=len(K), identity_equations=2*len(arrows),
                  composable_pairs=len(pairs), associativity_equations=len(triples))

    # Each nonempty ideal contained in K is all K: retain the literal generated ideal.
    for u in K:
        generated = {u}
        while True:
            nxt = set(generated)
            for v, a in product(generated, arrows):
                if a.t == v.s:
                    nxt.add(comp(v, a))
                if v.t == a.s:
                    nxt.add(comp(a, v))
            if nxt == generated:
                break
            generated = nxt
        assert generated == set(K)
    counts['minimal_ideal_generator_checks'] = len(K)

    p = Arrow(0, 0, 1, 0, 0, 0)
    gamma = Arrow(0, 0, 1, 0, 1, 0)
    G = (p, gamma)
    assert comp(p, p) == p and comp(gamma, gamma) == p
    Cp = {y: tuple(u for u in hom[(0, y)] if comp(u, p) == u) for y in objects}
    orbits = {}
    for y in objects:
        orbits[y] = {i: frozenset(u for u in Cp[y] if u.i == i) for i in I[y]}
        assert set().union(*orbits[y].values()) == set(Cp[y])
        for u in Cp[y]:
            assert frozenset(comp(u, g) for g in G) == orbits[y][u.i]
            assert comp(u, gamma) != u
    counts['free_nonidentity_group_action_checks'] = sum(map(len, Cp.values()))

    local_data = []
    local_inverse = local_equivariant = local_natural = local_group_laws = 0
    for x in objects:
        z = Arrow(0, x, 1, 0, 0, 0)
        b = Arrow(x, 0, 1, 0, 0, 0)
        ex = comp(z, b)
        assert comp(b, z) == p
        Gx = tuple(a for a in hom[(x, x)] if comp(ex, comp(a, ex)) == a)
        theta = {g: comp(z, comp(g, b)) for g in G}
        assert set(theta.values()) == set(Gx) and len(Gx) == 2
        for g, h in product(G, repeat=2):
            assert theta[comp(g, h)] == comp(theta[g], theta[h])
            local_group_laws += 1
        for y in objects:
            Cex = tuple(v for v in hom[(x, y)] if comp(v, ex) == v)
            phi = {u: comp(u, b) for u in Cp[y]}
            psi = {v: comp(v, z) for v in Cex}
            assert set(phi.values()) == set(Cex)
            for u in Cp[y]:
                assert psi[phi[u]] == u
                local_inverse += 1
                for g in G:
                    assert phi[comp(u, g)] == comp(phi[u], theta[g])
                    local_equivariant += 1
            for v in Cex:
                assert phi[psi[v]] == v
                local_inverse += 1
            for i, orb in orbits[y].items():
                image = frozenset(phi[u] for u in orb)
                v = next(iter(image))
                assert image == frozenset(comp(v, h) for h in Gx)
                assert {w.i for w in image} == {i}
            local_data.append(dict(x=x, y=y, b=b.name(), z=z.name(), ex=ex.name(),
                                   phi={u.name(): v.name() for u, v in phi.items()},
                                   psi={v.name(): u.name() for v, u in psi.items()}))
        for a in arrows:
            for u in Cp[a.s]:
                assert comp(comp(a, u), b) == comp(a, comp(u, b))
                local_natural += 1
    counts.update(local_inverse_equations=local_inverse,
                  local_group_multiplication_equations=local_group_laws,
                  local_equivariance_equations=local_equivariant,
                  local_naturality_equations=local_natural)

    def row(a, i):
        return i if a.kind == 0 else a.i

    def average(y, i):
        return {u: Q(1, 2) for u in orbits[y][i]}

    def quotient(v):
        return linear((u.i, c) for u, c in v.items())

    def avg_vec(y, v):
        return linear((u, c*d) for i, c in v.items() for u, d in average(y, i).items())

    def row_act(a, v):
        return linear((row(a, i), c) for i, c in v.items())

    def retract(a):
        return basis(comp(a, p).i)

    f = {p: Q(1, 2), gamma: Q(1, 2)}
    assert algebra(f, f) == f
    assert algebra(basis(p), f) == f == algebra(f, basis(p))
    averages = quotient_nat = retract_nat = projector_nat = cp_functor = row_functor = 0
    canonical_failures = []
    for b, a in pairs:
        for u in Cp[a.s]:
            assert comp(comp(b, a), u) == comp(b, comp(a, u))
            cp_functor += 1
        for i in I[a.s]:
            assert row(comp(b, a), i) == row(b, row(a, i))
            row_functor += 1
    for a in arrows:
        for i in I[a.s]:
            assert act(a, average(a.s, i)) == average(a.t, row(a, i))
            averages += 1
            chosen = Arrow(0, a.s, 1, i, 0, 0)
            target_chosen = Arrow(0, a.t, 1, row(a, i), 0, 0)
            residual = add(act(a, basis(chosen)), basis(target_chosen), -1)
            if residual:
                canonical_failures.append(dict(arrow=a.name(), row=i, residual=serial_vec(residual)))
        for u in Cp[a.s]:
            assert quotient(act(a, basis(u))) == row_act(a, quotient(basis(u)))
            quotient_nat += 1
        for u in hom[(0, a.s)]:
            assert retract(comp(a, u)) == row_act(a, retract(u))
            retract_nat += 1
            assert act(a, algebra(basis(u), f)) == algebra(basis(comp(a, u)), f)
            projector_nat += 1
    for y in objects:
        for i in I[y]:
            assert quotient(average(y, i)) == basis(i)
            assert linear((k, c*d) for u, c in average(y, i).items()
                          for k, d in retract(u).items()) == basis(i)
        for u in Cp[y]:
            assert avg_vec(y, quotient(basis(u))) == algebra(basis(u), f)
        for u in hom[(0, y)]:
            assert avg_vec(y, retract(u)) == algebra(basis(u), f)
            assert algebra(algebra(basis(u), f), f) == algebra(basis(u), f)
    counts.update(cp_functor_equations=cp_functor, row_functor_equations=row_functor,
                  averaging_naturality_equations=averages, orbit_projection_naturality_equations=quotient_nat,
                  representable_retraction_naturality_equations=retract_nat,
                  representable_projector_naturality_equations=projector_nat,
                  normalized_section_equations=sum(len(I[y]) for y in objects),
                  representable_factorization_and_idempotence_equations=2*sum(len(hom[(0,y)]) for y in objects))

    # Negative controls are required to fail for an explicit, retained reason.
    assert frozenset(comp(p, g) for g in G) == frozenset(comp(gamma, g) for g in G)
    ill_defined_residual = add(basis(p), basis(gamma), -1)
    assert ill_defined_residual
    canonical_witness = next(w for w in canonical_failures if w['arrow'] == gamma.name())
    assert canonical_witness['residual'] == serial_vec(add(basis(gamma), basis(p), -1))
    unnormalized = {p: Q(1), gamma: Q(1)}
    assert quotient(unnormalized) == {0: Q(2)} != basis(0)

    # Separate positive/negative control: the one-object group category C2 itself.
    one_average = {0: Q(1,2), 1: Q(1,2)}
    one_natural = 0
    for h in (0,1):
        translated = linear(((h+g)%2, c) for g,c in one_average.items())
        assert translated == one_average
        one_natural += 1
    assert sum(one_average.values()) == 1
    one_negative = add(basis(1), basis(0), -1)
    assert one_negative

    matrices = dict(
        scope='Literal finite data for this 20-arrow category only.',
        arrows=[dict(name=a.name(), source=a.s, target=a.t, minimal=bool(a.kind),
                     row=a.i if a.kind else None, group=a.g if a.kind else None,
                     column=a.j if a.kind else None) for a in arrows],
        composition=[dict(first=a.name(), then=b.name(), result=comp(b,a).name()) for b,a in pairs],
        Cp_bases={str(y):[u.name() for u in Cp[y]] for y in objects},
        representable_bases={str(y):[u.name() for u in hom[(0,y)]] for y in objects},
        row_bases={str(y):list(I[y]) for y in objects},
        averaging={str(y):matrix(I[y],Cp[y],lambda i,y=y:average(y,i)) for y in objects},
        orbit_projection={str(y):matrix(Cp[y],I[y],lambda u:quotient(basis(u))) for y in objects},
        representable_retraction={str(y):matrix(hom[(0,y)],I[y],retract) for y in objects},
        representable_projector={str(y):matrix(hom[(0,y)],hom[(0,y)],lambda u:algebra(basis(u),f)) for y in objects},
        actions=[dict(arrow=a.name(), Cp=matrix(Cp[a.s],Cp[a.t],lambda u,a=a:basis(comp(a,u))),
                      rows=matrix(I[a.s],I[a.t],lambda i,a=a:basis(row(a,i))),
                      representable=matrix(hom[(0,a.s)],hom[(0,a.t)],lambda u,a=a:basis(comp(a,u)))) for a in arrows],
        local_column_bijections=local_data)
    out=Path(__file__).resolve().parent
    save(out/'literal_data.json',matrices)
    data_bytes=(out/'literal_data.json').read_bytes()
    report=dict(
        started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),success=True,
        scope='Definition-based control of the actual projective row-orbit averaging step. This is not a computation of the full B698 or B699 theorem.',
        original_B698_B699_proof_read=False, external_target_producer_imported=False,
        composition_convention='comp(b,a) means b after a; (k,h,l) after (i,g,j) is (k,h+g mod 2,j).',
        object_row_sizes=[1,2],object_column_sizes=[2,1],group='C2',
        hom_sizes={f'{x}->{y}':len(hom[(x,y)]) for x,y in product(objects,repeat=2)},
        counts=counts,
        Cp_dimensions={str(y):len(Cp[y]) for y in objects},
        row_orbit_dimensions={str(y):len(I[y]) for y in objects},
        representable_dimensions={str(y):len(hom[(0,y)]) for y in objects},
        normalized_group_idempotent=serial_vec(f),
        negative_controls=dict(
            representative_free_formula_rejected=True,
            same_orbit_representatives=[p.name(),gamma.name()],
            representative_difference=serial_vec(ill_defined_residual),
            canonical_section_naturality_rejected=True,
            canonical_section_failure_count=len(canonical_failures),
            canonical_section_witness=canonical_witness,
            canonical_section_all_failures=canonical_failures,
            unnormalized_sum_fails_section=True,
            unnormalized_sum_orbit_projection=serial_vec(quotient(unnormalized))),
        one_object_C2_control=dict(naturality_equations=one_natural,normalized_average={str(k):str(v) for k,v in one_average.items()},
                                   section=True,canonical_representative_residual=serial_vec(one_negative)),
        literal_data=dict(file='literal_data.json',bytes=len(data_bytes),sha256=sha256(data_bytes).hexdigest()),
        producer=dict(file='verify.py',bytes=Path(__file__).stat().st_size,sha256=sha256(Path(__file__).read_bytes()).hexdigest()))
    save(out/'report.json',report)
    print(json.dumps({k:report[k] for k in ['success','started_utc','completed_utc','counts','negative_controls','literal_data','producer']},indent=2))


if __name__ == '__main__':
    main()
