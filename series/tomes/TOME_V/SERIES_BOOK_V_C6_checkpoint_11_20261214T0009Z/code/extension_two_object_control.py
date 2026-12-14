#!/usr/bin/env python3
"""Definition-based exhaustive control for the two-object extension example.

The source statement and its announced counts are exposed.  This program
is written before reading the supplied certificate.  It enumerates the
full figure system, all distinct-cover gluing assignments, and all
extension inputs/candidates directly from the relational definitions.
Arbitrary indexed covers/families are handled by the finite-image proof
in records/work_in_progress/extension_two_object_check.tex, not by claiming
to execute an infinite enumeration.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def powerset(items):
    seq = tuple(items)
    for k in range(len(seq) + 1):
        yield from (frozenset(c) for c in combinations(seq, k))


def run(executor, exposure):
    started = utc_now()
    objects = ("a", "x")
    incidence = {(u, u) for u in objects}
    refinement = incidence | {("a", "x")}
    delta = set()
    zero = frozenset()

    def past(u):
        return frozenset(v for v in objects if (v, u) in incidence)

    def elem_compatible(u, v):
        return all((s, t) in delta
                   for s in past(u) - past(v)
                   for t in past(v) - past(u))

    def figure_ok(f):
        return (all(past(u) <= f for u in f)
                and all(elem_compatible(u, v) for u, v in product(f, repeat=2)))

    figures = tuple(sorted((f for f in powerset(objects) if figure_ok(f)),
                           key=lambda f: (len(f), tuple(sorted(f)))))

    def name(f):
        return "0" if not f else "+".join(sorted(f))

    def lift(p, f):
        return all(any((u, v) in refinement for v in f) for u in p)

    def upper_bounds(family):
        return tuple(h for h in figures if all(f <= h for f in family))

    def join(family):
        uppers = upper_bounds(family)
        least = [h for h in uppers if all(h <= k for k in uppers)]
        assert len(least) <= 1
        return least[0] if least else None

    def compatible(f, g):
        return bool(upper_bounds((f, g)))

    def whole(f, g):
        return compatible(f, g) and f & g == zero

    def carrier(u, f):
        candidates = tuple(v for v in f if (u, v) in refinement)
        least = [v for v in candidates
                 if all((v, w) in incidence for w in candidates)]
        assert len(least) <= 1
        return least[0] if least else None

    def internal(u, v):
        return (u, v) in refinement and carrier(u, past(v)) == v

    lieux = tuple(u for u in objects
                  if all(v == u for v in objects if (v, u) in refinement))

    def shadow(f):
        return frozenset(u for u in lieux if lift(frozenset((u,)), f))

    def open_shadow(u):
        return frozenset(p for p in lieux if internal(p, u))

    def restriction(p, g):
        return frozenset(u for u in p if lift(frozenset((u,)), g))

    def subdivision(p, f):
        return lift(p, f) and all(whole(h, p) == whole(h, f) for h in figures)

    checks = {}

    def check(key, condition):
        checks[key] = bool(condition)
        assert checks[key], key

    def partial_order(rel, domain):
        return (all(rel(u, u) for u in domain)
                and all(not (rel(u, v) and rel(v, u)) or u == v
                        for u, v in product(domain, repeat=2))
                and all(not (rel(u, v) and rel(v, w)) or rel(u, w)
                        for u, v, w in product(domain, repeat=3)))

    check("full_figures_derived", figures == (zero, frozenset(("a",)), frozenset(("x",))))
    check("incidence_partial_order", partial_order(lambda u, v: (u, v) in incidence, objects))
    check("elementary_refinement_partial_order", partial_order(lambda u, v: (u, v) in refinement, objects))
    check("figure_refinement_partial_order", partial_order(lift, figures))
    check("incidence_implies_refinement", all(not p <= f or lift(p, f) for p, f in product(figures, repeat=2)))
    check("least_carriers", all(not lift(frozenset((u,)), f) or carrier(u, f) is not None
                                for u in objects for f in figures))
    check("internal_transitivity", partial_order(internal, objects))
    check("primitive_symmetric_irreflexive", all((u, u) not in delta for u in objects)
          and all(((u, v) in delta) == ((v, u) in delta) for u, v in product(objects, repeat=2)))
    check("primitive_internal_heredity", all(
        not ((u, v) in delta and internal(s, u) and internal(t, v)) or (s, t) in delta
        for u, v, s, t in product(objects, repeat=4)))
    check("strong_two_strata_clause", all(
        u == v or (u, v) in delta
        for z in objects for u, v in product(past(z), repeat=2)))
    check("subfigure_closure", all(s in figures for f in figures for s in powerset(f)))
    check("compatible_refinement_incidence", all(
        (p <= f) == (lift(p, f) and compatible(p, f))
        for p, f in product(figures, repeat=2)))
    check("compatibility_by_strata", all(
        compatible(f, g) == all(elem_compatible(u, v) for u in f for v in g)
        for f, g in product(figures, repeat=2)))
    check("whole_disjointness_table", all(
        whole(f, g) == (f == zero or g == zero)
        for f, g in product(figures, repeat=2)))

    bounded_families = []
    for family in powerset(figures):
        if upper_bounds(family):
            value = join(family)
            check("bounded_join_" + str(len(bounded_families)), value is not None)
            bounded_families.append({"family": sorted(name(f) for f in family), "join": name(value)})
    irreducibles = []
    for m in figures:
        if m and all(join(family) != m or m in family for family in powerset(figures)):
            irreducibles.append(m)
    check("irreducibles_exact", set(irreducibles) == set(figures) - {zero})
    check("bounded_join_primality", all(
        not (j is not None and m <= j) or any(m <= f for f in family)
        for family in powerset(figures) for j in (join(family),) for m in irreducibles))
    check("elementary_generation", all(join(tuple(frozenset((u,)) for u in f)) == f for f in figures))
    check("lieux_exact", lieux == ("a",))
    check("nonempty_open_shadows", all(open_shadow(u) for u in objects))
    check("primitive_point_law", all(
        ((u, v) in delta) == all(whole(frozenset((p,)), frozenset((q,)))
                                for p in open_shadow(u) for q in open_shadow(v))
        for u, v in product(objects, repeat=2)))
    check("whole_point_law", all(
        whole(f, g) == all(whole(frozenset((p,)), frozenset((q,)))
                           for p in shadow(f) for q in shadow(g))
        for f, g in product(figures, repeat=2)))
    check("L3", all(not (u != v and elem_compatible(u, v)) or
                    all(whole(frozenset((p,)), frozenset((q,)))
                        for p in open_shadow(u) for q in open_shadow(v))
                    for u, v in product(objects, repeat=2)))

    restriction_cases = []
    for f, p, g in product(figures, repeat=3):
        if lift(p, f) and g <= f:
            r = restriction(p, g)
            check("restriction_case_" + str(len(restriction_cases)),
                  r in figures and r <= p and lift(r, g)
                  and all(not (lift(q, p) and lift(q, g)) or lift(q, r) for q in figures))
            restriction_cases.append({"parent": name(f), "refinement": name(p),
                                      "subfigure": name(g), "restriction": name(r)})
    relative_cases = []
    for f, g, p, q in product(figures, repeat=4):
        if compatible(f, g) and lift(p, f) and lift(q, g):
            k = f & g
            pr, qr = restriction(p, k), restriction(q, k)
            relative_cases.append({"parents": [name(f), name(g)],
                                   "refinements": [name(p), name(q)]})
            check("relative_C_D_" + str(len(relative_cases)),
                  compatible(p, q) == compatible(pr, qr) and whole(p, q) == whole(pr, qr))
    check("D0", all(not (whole(f, g) and lift(p, f) and lift(q, g)) or whole(p, q)
                    for f, g, p, q in product(figures, repeat=4)))
    support_cases = []
    for p, f, y in product(figures, repeat=3):
        if lift(p, f) and whole(y, p) and not whole(y, f):
            witnesses = [frozenset((u,)) for u in lieux
                         if lift(frozenset((u,)), f) and lift(frozenset((u,)), y)
                         and whole(frozenset((u,)), p) and not whole(frozenset((u,)), f)]
            check("At_supp_" + str(len(support_cases)), bool(witnesses))
            support_cases.append({"refinement": name(p), "parent": name(f),
                                  "original_witness": name(y), "point_witnesses": list(map(name, witnesses))})

    def order_iso(domain, codomain, mapping):
        return (set(mapping) == set(domain) and set(mapping.values()) == set(codomain)
                and len(set(mapping.values())) == len(domain)
                and all(((u, v) in incidence) == ((mapping[u], mapping[v]) in incidence)
                        for u, v in product(domain, repeat=2)))

    def extension_properties(f, g, gp, fp):
        if not (subdivision(fp, f) and gp <= fp and restriction(fp, g) == gp):
            return None
        c = {u: carrier(u, f) for u in fp}
        r = {u: carrier(u, g) for u in gp}
        assert all(v is not None for v in c.values())
        assert all(v is not None for v in r.values())
        flags = {
            "square_commutes": all(c[u] == r[u] for u in gp),
            "cartesian": frozenset(u for u in fp if c[u] in g) == gp,
            "complement_order_iso": order_iso(fp - gp, f - g, {u: c[u] for u in fp - gp}),
            "geometric_mixed_rule": all(((u, v) in incidence) == ((c[u], c[v]) in incidence)
                                        for u in gp for v in fp - gp),
            "all_target_rule": all(((u, v) in incidence) == ((c[u], c[v]) in incidence)
                                   for u in gp for v in fp),
        }
        return {"extension": name(fp), "carrier": c, **flags}

    extension_diagrams = []
    for f, g, gp in product(figures, repeat=3):
        if g <= f and subdivision(gp, g):
            witnesses = [record for fp in figures
                         for record in (extension_properties(f, g, gp, fp),) if record is not None]
            check("At14bis_diagram_" + str(len(extension_diagrams)),
                  bool(witnesses) and all(all(r[k] for k in (
                      "square_commutes", "cartesian", "complement_order_iso",
                      "geometric_mixed_rule", "all_target_rule")) for r in witnesses))
            extension_diagrams.append({"F": name(f), "G": name(g), "G_prime": name(gp),
                                       "witnesses": witnesses})
    ter_diagrams = []
    for u in objects:
        f, boundary = past(u), past(u) - {u}
        for bp in figures:
            if subdivision(bp, boundary):
                witnesses = [v for v in objects if subdivision(past(v), f) and past(v) - {v} == bp]
                check("At14ter_existence_" + str(len(ter_diagrams)), bool(witnesses))
                ter_diagrams.append({"parent": u, "boundary_subdivision": name(bp),
                                     "elementary_witnesses": witnesses,
                                     "unique": len(witnesses) == 1})

    gluing_assignments = []
    for f in figures:
        subs = tuple(g for g in figures if g <= f)
        for cover_set in powerset(subs):
            cover = tuple(sorted(cover_set, key=lambda g: (len(g), name(g))))
            if join(cover) != f:
                continue
            choices = tuple(tuple(p for p in figures if lift(p, g)) for g in cover)
            for assignment in product(*choices):
                matching = all(restriction(assignment[i], cover[i] & cover[j])
                               == restriction(assignment[j], cover[i] & cover[j])
                               for i in range(len(cover)) for j in range(len(cover)))
                if not matching:
                    continue
                solutions = [p for p in figures if lift(p, f)
                             and all(restriction(p, g) == q for g, q in zip(cover, assignment))]
                check("gluing_assignment_" + str(len(gluing_assignments)), len(solutions) == 1)
                gluing_assignments.append({"parent": name(f), "cover": list(map(name, cover)),
                                           "assignment": list(map(name, assignment)),
                                           "gluing": name(solutions[0]),
                                           "subdivision_data": all(subdivision(q, g)
                                                                    for g, q in zip(cover, assignment))})
    directed_cases = []
    for f in figures:
        refinements = tuple(p for p in figures if lift(p, f))
        for family in powerset(refinements):
            if family and all(any(p <= r and q <= r for r in family)
                              for p, q in product(family, repeat=2)):
                j = join(family)
                check("filtered_image_" + str(len(directed_cases)), j in family and lift(j, f))
                directed_cases.append({"parent": name(f), "directed_image": sorted(map(name, family)),
                                       "maximum": name(j)})

    check("six_extension_inputs", len(extension_diagrams) == 6)
    check("seven_extension_witnesses", sum(len(d["witnesses"]) for d in extension_diagrams) == 7)
    check("two_ter_inputs_three_witnesses", len(ter_diagrams) == 2
          and sum(len(d["elementary_witnesses"]) for d in ter_diagrams) == 3)
    check("twelve_matching_gluing_assignments", len(gluing_assignments) == 12)
    check("extension_nonuniqueness", any(len(d["witnesses"]) == 2 for d in extension_diagrams))
    check("ter_nonuniqueness", any(not d["unique"] for d in ter_diagrams))

    completed = utc_now()
    return {
        "target": "BV-INVENTORY-003913 / SA21-B-extension-unique",
        "author_model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "project": "TOME_V", "session": "SERIES_BOOK_V_C6",
        "executor": executor, "exposure": exposure,
        "execution_started_utc": started, "execution_completed_utc": completed,
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "All figures and distinct-cover assignments of the defined two-object model. Arbitrary indexed covers are justified by the manual finite-image argument.",
        "figures": list(map(name, figures)),
        "bounded_families": bounded_families,
        "subdivision_pairs": [[name(p), name(f)] for p, f in product(figures, repeat=2) if subdivision(p, f)],
        "restriction_cases": restriction_cases,
        "relative_case_count": len(relative_cases),
        "support_witness_cases": support_cases,
        "extension_diagrams": extension_diagrams,
        "ter_diagrams": ter_diagrams,
        "gluing_assignments": gluing_assignments,
        "directed_image_cases": directed_cases,
        "checks": checks, "all_checks_passed": all(checks.values()),
        "check_count": len(checks),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("extension_two_object_results.json"))
    args = parser.parse_args()
    result = run(args.executor, args.exposure)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in (
        "target", "executor", "execution_started_utc", "execution_completed_utc",
        "check_count", "all_checks_passed")}, indent=2))
    print("extension inputs/witnesses:", len(result["extension_diagrams"]),
          sum(len(d["witnesses"]) for d in result["extension_diagrams"]))
    print("gluing assignments:", len(result["gluing_assignments"]))
    print("At14ter inputs/witnesses:", len(result["ter_diagrams"]),
          sum(len(d["elementary_witnesses"]) for d in result["ter_diagrams"]))


if __name__ == "__main__":
    main()
