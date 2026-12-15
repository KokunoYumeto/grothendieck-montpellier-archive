"""Definition-based finite verification of the exact five-object Cont witness."""
import argparse
from datetime import datetime, timezone
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


def subsets(items):
    seq = tuple(items)
    return [frozenset(c) for size in range(len(seq) + 1)
            for c in combinations(seq, size)]


def closure(names, strict):
    relation = {(x, x) for x in names} | set(strict)
    while True:
        expanded = relation | {(x, z) for x, y in relation
                               for middle, z in relation if middle == y}
        if expanded == relation:
            return relation
        relation = expanded


def partial_order(names, relation):
    return (all((x, x) in relation for x in names)
            and all(x == y or (y, x) not in relation for x, y in relation)
            and all((x, z) in relation for x, y in relation
                    for middle, z in relation if middle == y))


def run(executor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    names = ("p", "q", "z", "u", "t")
    incidence = closure(names, {("z", "t")})
    refinement = closure(names, {("p", "z"), ("p", "u"), ("q", "u"),
                                 ("u", "t"), ("z", "t")})
    raw_compatibility = {(x, x) for x in names}
    for x, y in [("p", "q"), ("q", "z"), ("z", "t")]:
        raw_compatibility |= {(x, y), (y, x)}
    past = {x: frozenset(y for y in names if (y, x) in incidence) for x in names}
    figures = [f for f in subsets(names)
               if all(past[x] <= f for x in f)
               and all((x, y) in raw_compatibility for x, y in product(f, repeat=2))]
    admitted = set(figures)
    fr = lambda f, g: all(any((x, y) in refinement for y in g) for x in f)
    fc = lambda f, g: f | g in admitted
    fd = lambda f, g: fc(f, g) and not f & g
    internal = {(x, y) for x, y in refinement
                if not any(z != y and (z, y) in incidence and (x, z) in refinement
                           for z in names)}
    lieux = {x for x in names if all(y == x or (y, x) not in refinement for y in names)}
    closed = {x: {p for p in lieux if (p, x) in refinement} for x in names}
    opened = {x: closed[x] - set().union(*(closed[y] for y in past[x] - {x}))
              for x in names}
    elementary_disjoint = {(x, y) for x, y in product(names, repeat=2) if fd(past[x], past[y])}
    pair_disjoint = lambda p, q: (p, q) in elementary_disjoint
    checks = []

    def check(predicate, actual, expected=True):
        passed = actual == expected
        checks.append(dict(predicate=predicate, actual=actual, expected=expected, passed=passed))
        assert passed, (predicate, actual, expected)

    check("elementary_refinement_partial_order", partial_order(names, refinement))
    check("Cont1_incidence_is_compatible_refinement", incidence == refinement & raw_compatibility)
    check("Cont1_incidence_partial_order", partial_order(names, incidence))
    check("compatibility_symmetric_reflexive", all((x, x) in raw_compatibility for x in names)
          and all((y, x) in raw_compatibility for x, y in raw_compatibility))
    check("Cont2_incidence_heredity", all((u, v) in raw_compatibility
          for x, y in raw_compatibility for u in past[x] for v in past[y]))
    expected_figures = {frozenset(), frozenset("p"), frozenset("q"), frozenset("z"),
                        frozenset("u"), frozenset("pq"), frozenset("qz"), frozenset("zt")}
    check("all_eight_clique_downsets", admitted == expected_figures)
    check("Fig1_principal_figures", all(past[x] in admitted for x in names))
    check("Fig3_all_closed_subfigures", all(a in admitted for f in figures for a in subsets(f)
          if all(past[x] <= a for x in a)))
    check("Fig4_compatible_unions", all(f | g in admitted for f, g in product(figures, repeat=2)
          if all((x, y) in raw_compatibility for x in f for y in g)))
    heights = {}
    for x in names:
        lengths = [len(c) - 1 for c in subsets(past[x]) if c
                   and all((u, v) in incidence or (v, u) in incidence for u, v in product(c, repeat=2))]
        heights[x] = max(lengths)
    geometric = {x: max(heights[y] for y in names if (y, x) in refinement) for x in names}
    check("Cont3_literal_and_uniform_values", heights == geometric == dict(p=0, q=0, z=0, u=0, t=1))
    check("Cont3prime_principal_sizes", [len(past[x]) for x in names], [1, 1, 1, 1, 2])
    check("exact_lieux", lieux == {"p", "q"})
    check("exact_open_lieu_sets", opened == dict(p={"p"}, q={"q"}, z={"p"}, u={"p", "q"}, t={"q"}))
    check("internal_formula_for_open_lieux", all(opened[x] == {p for p in lieux if (p, x) in internal} for x in names))
    check("Cont4a_L1", all(opened[x] for x in names))
    check("Cont4b_disjoint_open_shadows", all(not opened[x] & opened[y]
          for x, y in raw_compatibility if x != y))
    expected_disjoint = {("p", "q"), ("q", "p"), ("q", "z"), ("z", "q")}
    check("exact_elementary_disjoint_pairs", elementary_disjoint == expected_disjoint)
    check("Cont5_hereditary_disjointness", all((u, v) in elementary_disjoint
          for x, y in elementary_disjoint for u in names for v in names
          if (u, x) in refinement and (v, y) in refinement))
    check("Cont6_whole_shadow_detection", all((x, y) in elementary_disjoint
          for x, y in product(names, repeat=2)
          if not closed[x] & closed[y]
          and all((p, q) in raw_compatibility for p in closed[x] for q in closed[y])))
    check("Cond7_main_cross_open_lieu_law", all(pair_disjoint(p, q)
          for x, y in raw_compatibility if x != y for p in opened[x] for q in opened[y]))
    bounded_families = [family for family in subsets(figures)
                        if any(all(f <= h for f in family) for h in figures)]
    check("At1_all_bounded_joins", all(frozenset().union(*family) in admitted
          and all(not all(f <= h for f in family) or frozenset().union(*family) <= h
                  for h in figures) for family in bounded_families))
    check("At2_principal_generation", all(f == frozenset().union(*(past[x] for x in f)) for f in figures))
    check("prime_all_bounded_families", all(not past[x] <= frozenset().union(*family)
          or any(past[x] <= f for f in family) for x in names for family in bounded_families))
    irreducibles = {f for f in figures if f and all(frozenset().union(*family) != f or f in family
                    for family in bounded_families)}
    check("exact_nonzero_irreducible_strata", irreducibles == set(past.values()))
    check("At3_compatibility_by_strata", all(fc(f, g) == all((x, y) in raw_compatibility
          for x in f for y in g) for f, g in product(figures, repeat=2)))
    figure_refinement = {(f, g) for f, g in product(figures, repeat=2) if fr(f, g)}
    check("At4_figure_refinement_partial_order", partial_order(figures, figure_refinement))
    check("At4_incidence_implies_refinement", all(fr(f, g) for f, g in product(figures, repeat=2) if f <= g))
    check("At4_elementary_refinement_recovered", all(fr(past[x], past[y]) == ((x, y) in refinement)
          for x, y in product(names, repeat=2)))
    carriers = []
    for f in figures:
        for x in names:
            candidates = [y for y in f if (x, y) in refinement]
            if not candidates:
                continue
            least = [y for y in candidates if all((y, z) in incidence for z in candidates)]
            carriers.append(dict(source=x, target_figure=sorted(f), candidates=sorted(candidates), least=least))
    check("At5_all_carriers", all(len(c["least"]) == 1 for c in carriers))
    check("At5_exact_nonempty_domains", len(carriers), 17)
    check("At6_compatible_refinement_is_incidence", all(not(fc(f, g) and fr(f, g)) or f <= g
          for f, g in product(figures, repeat=2)))
    check("D0_all_figure_refinements", all(not(fd(f, g) and fr(p, f) and fr(q, g)) or fd(p, q)
          for f, g, p, q in product(figures, repeat=4)))
    failures = [(x, y, z) for x, y, z in product(names, repeat=3)
                if (x, y) in internal and (y, z) in internal and (x, z) not in internal]
    check("At7_exact_failure", failures, [("p", "u", "t")])
    check("dimension_bound_all_refiners", all(heights[y] <= 1 for x, y in refinement))
    return dict(author_model="GPT-6 Astra (OpenAI), ChatGPT Pro mode", project="TOME_V",
                session="SERIES_BOOK_V_C6", executor=executor, exposure=exposure,
                started_utc=started, completed_utc=datetime.now(timezone.utc).isoformat(),
                program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                assertion_count=len(checks), all_expected_checks_passed=all(c["passed"] for c in checks),
                checks=checks, figures=[sorted(f) for f in figures],
                refinement_pairs=sorted(refinement), internal_pairs=sorted(internal),
                carrier_domains=carriers, bounded_family_count=len(bounded_families),
                closed_shadows={x: sorted(v) for x, v in closed.items()},
                open_shadows={x: sorted(v) for x, v in opened.items()},
                combinatorial_dimensions=heights, geometric_dimensions=geometric,
                scope="Only the exact five-object/eight-figure Cont counterexample; all bounded families, carrier domains and finite axiom inputs. The general bridge and infinite/empty cases are proved in writing; the main Cond7 formula is distinguished from its primary parenthetical.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    result = run(args.executor, args.exposure)
    Path(__file__).with_name("cont_bridge_control_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["started_utc", "completed_utc", "executor",
          "assertion_count", "all_expected_checks_passed", "program_sha256", "bounded_family_count"]}, indent=2))
