"""Definition-based exhaustive control of the four stated L6 countermodels.

No original source module or broad certificate runner is imported or executed.
The arbitrary-Sigma conclusion is symbolic; this control verifies its empty
intersection and point-orthogonality witness, not a finite list of classes.
"""
import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def subsets(items):
    values = tuple(items)
    return [frozenset(c) for size in range(len(values) + 1)
            for c in itertools.combinations(values, size)]


def order_closure(names, pairs):
    rel = set(pairs) | {(x, x) for x in names}
    while True:
        enlarged = rel | {(a, d) for a, b in rel for c, d in rel if b == c}
        if enlarged == rel:
            return rel
        rel = enlarged


def is_partial_order(values, rel):
    return (all((x, x) in rel for x in values)
            and all(a == b or (b, a) not in rel for a, b in rel)
            and all((a, d) in rel for a, b in rel for c, d in rel if b == c))


class Model:
    def __init__(self, names, incidence_pairs, refinement_pairs, edges):
        self.names = tuple(names)
        self.inc = order_closure(names, incidence_pairs)
        self.ref = order_closure(names, refinement_pairs)
        self.delta = set(edges) | {(b, a) for a, b in edges}
        self.pasts = {x: frozenset(a for a in names if (a, x) in self.inc) for x in names}
        self.internal = {(x, y) for x, y in self.ref
                         if not any(z != y and (z, y) in self.inc and (x, z) in self.ref
                                    for z in names)}
        self.compat = {(x, y) for x in names for y in names
                       if all((a, b) in self.delta
                              for a in self.pasts[x] - self.pasts[y]
                              for b in self.pasts[y] - self.pasts[x])}
        self.figures = [s for s in subsets(names)
                        if all(self.pasts[x] <= s for x in s)
                        and all((x, y) in self.compat for x in s for y in s)]
        self.figure_set = set(self.figures)
        self.figure_ref = {(f, g) for f in self.figures for g in self.figures
                           if all(any((x, y) in self.ref for y in g) for x in f)}
        self.lieux = frozenset(x for x in names if all(a == x or (a, x) not in self.ref for a in names))
        self.opens = {x: frozenset(p for p in self.lieux if (p, x) in self.internal) for x in names}
        self.carriers = {}
        self.carrier_domains = []
        for x in names:
            for f in self.figures:
                candidates = frozenset(y for y in f if (x, y) in self.ref)
                if candidates:
                    least = frozenset(y for y in candidates if all((y, z) in self.inc for z in candidates))
                    self.carrier_domains.append((x, f, candidates, least))
                    if len(least) == 1:
                        self.carriers[x, f] = next(iter(least))

    def compatible(self, f, g):
        return f | g in self.figure_set

    def disjoint(self, f, g):
        return self.compatible(f, g) and not f & g

    def shadow(self, f):
        return frozenset(p for p in self.lieux if any((p, y) in self.ref for y in f))

    def restrict(self, p, k):
        return frozenset(x for x in p if any((x, y) in self.ref for y in k))

    def disjoint_profile(self, f):
        return frozenset(h for h in self.figures if self.disjoint(h, f))

    def subdivision(self, p, f):
        return (p, f) in self.figure_ref and self.disjoint_profile(p) == self.disjoint_profile(f)

    def l2(self):
        return all(self.disjoint(self.pasts[x], self.pasts[y]) ==
                   all(self.disjoint(self.pasts[p], self.pasts[q])
                       for p in self.shadow(self.pasts[x]) for q in self.shadow(self.pasts[y]))
                   for x in self.names for y in self.names)

    def l3(self):
        return all(all(self.disjoint(self.pasts[p], self.pasts[q])
                       for p in self.opens[x] for q in self.opens[y])
                   for x, y in self.compat if x != y)

    def at_supp(self):
        for p, f in self.figure_ref:
            if any(self.disjoint(h, p) and not self.disjoint(h, f) for h in self.figures):
                if not any((y, f) in self.figure_ref and self.disjoint(y, p)
                           and not self.disjoint(y, f) for y in self.figures):
                    return False
        return True

    def exterior_test(self, x, y):
        k = self.pasts[x] & self.pasts[y]
        return all(self.disjoint(self.pasts[p], self.pasts[q])
                   for p in self.shadow(self.pasts[x]) - self.shadow(k)
                   for q in self.shadow(self.pasts[y]) - self.shadow(k))

    def cd2_inputs(self, x, y):
        k = self.pasts[x] & self.pasts[y]
        return [(p, q) for p in self.figures for q in self.figures
                if (p, self.pasts[x]) in self.figure_ref and (q, self.pasts[y]) in self.figure_ref
                and not self.restrict(p, k) and not self.restrict(q, k)]


def run(executor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    specifications = [
        ("ordinary_divisible", "pqxy", set(), {("p", "x"), ("q", "y")},
         {("p", "q")}, ["", "p", "q", "x", "y", "pq"]),
        ("two_chains", "axby", {("a", "x"), ("b", "y")}, {("a", "x"), ("b", "y")},
         {("a", "x"), ("b", "y"), ("a", "b")}, ["", "a", "b", "ab", "ax", "by"]),
        ("common_boundary", "axy", {("a", "x"), ("a", "y")}, {("a", "x"), ("a", "y")},
         {("a", "x"), ("a", "y")}, ["", "a", "ax", "ay"]),
        ("extension_failure", "abcd", {("a", "b"), ("b", "c")}, {("a", "b"), ("b", "c")},
         {("a", "b"), ("a", "c"), ("b", "c"), ("a", "d"), ("b", "d")},
         ["", "a", "d", "ad", "ab", "abd", "abc"]),
    ]
    checks, model_results = [], []
    for name, names, incidence, refinement, edges, expected in specifications:
        m = Model(names, incidence, refinement, edges)
        def check(predicate, actual, expected=True):
            passed = actual == expected
            checks.append(dict(model=name, predicate=predicate, actual=actual, expected=expected, passed=passed))
            assert passed, (name, predicate, actual, expected)
        check("incidence_partial_order", is_partial_order(names, m.inc))
        check("refinement_partial_order", is_partial_order(names, m.ref))
        check("incidence_contained_in_refinement", m.inc <= m.ref)
        check("delta_symmetric_irreflexive", all(a != b and (b, a) in m.delta for a, b in m.delta))
        check("all_elementary_carriers_unique_least", all(len(least) == 1
              for x, f, candidates, least in m.carrier_domains if f in m.pasts.values()))
        check("internal_relation_reflexive_transitive", all((x, x) in m.internal for x in names)
              and all((a, d) in m.internal for a, b in m.internal for c, d in m.internal if b == c))
        check("refinement_factorization", m.ref == {(a, d) for a, b in m.internal for c, d in m.inc if b == c})
        check("delta_internal_heredity", all((u, v) in m.delta for x, y in m.delta
              for u, a in m.internal for v, b in m.internal if a == x and b == y))
        check("strong_Mag4_all_principal_pairs", all(a == b or (a, b) in m.delta
              for f in m.pasts.values() for a in f for b in f))
        check("exact_full_figure_family", m.figure_set == {frozenset(s) for s in expected})
        check("all_principal_figures_admitted", all(p in m.figure_set for p in m.pasts.values()))
        check("all_downset_subfigures_admitted", all(s in m.figure_set for f in m.figures for s in subsets(f)
              if all(m.pasts[x] <= s for x in s)))
        bounded = []
        for family in subsets(m.figures):
            if any(all(f <= h for f in family) for h in m.figures):
                union = frozenset().union(*family)
                bounded.append((family, union))
        check("every_bounded_union_admitted", all(u in m.figure_set for family, u in bounded))
        check("every_principal_completely_join_prime", all(not p <= u or any(p <= f for f in family)
              for p in m.pasts.values() for family, u in bounded))
        check("all_figures_generated_by_principals", all(f == frozenset().union(*(m.pasts[x] for x in f))
              for f in m.figures))
        check("compatibility_by_all_stratum_pairs", all(m.compatible(f, g) ==
              all((x, y) in m.compat for x in f for y in g) for f in m.figures for g in m.figures))
        check("figure_refinement_partial_order", is_partial_order(m.figures, m.figure_ref))
        check("figure_incidence_implies_refinement", all((f, g) in m.figure_ref for f in m.figures for g in m.figures if f <= g))
        check("all_figure_carriers_unique_least", all(len(least) == 1 for x, f, candidates, least in m.carrier_domains))
        check("carrier_maps_incidence_monotone", all((m.carriers[x, f], m.carriers[y, f]) in m.inc
              for x, y in m.inc for f in m.figures if (x, f) in m.carriers and (y, f) in m.carriers))
        check("carrier_composition_all_figure_refinements", all(m.carriers[x, g] == m.carriers[m.carriers[x, f], g]
              for x in names for f, g in m.figure_ref if (x, f) in m.carriers))
        check("all_typed_restrictions_admitted", all(m.restrict(p, k) in m.figure_set
              for p, f in m.figure_ref for k in m.figures if k <= f))
        check("zero_disjoint_from_every_figure", all(m.disjoint(frozenset(), f) for f in m.figures))
        if name == "ordinary_divisible":
            check("exact_lieux", m.lieux == frozenset("pq"))
            check("ordinary_divisibility_L1", all(m.opens[x] for x in names))
            check("exact_open_and_closed_shadows", all(m.opens[x] == m.shadow(m.pasts[x]) == frozenset(p)
                  for x, p in [("p", "p"), ("x", "p"), ("q", "q"), ("y", "q")]))
            check("strict_MagL2_failure_on_xy", all(m.disjoint(m.pasts[p], m.pasts[q])
                  for p in m.opens["x"] for q in m.opens["y"]) and ("x", "y") not in m.delta)
            check("whole_shadow_L2_fails", m.l2(), False)
            check("CLspac_exterior_antecedent_xy", m.exterior_test("x", "y"))
            check("xy_incompatible", ("x", "y") in m.compat, False)
            check("Sigma_witness_intersection_empty", not m.pasts["x"] & m.pasts["y"])
            check("every_principal_poset_singleton", all(len(p) == 1 for p in m.pasts.values()))
            check("all_eight_carrier_domains", len(m.carrier_domains), 8)
        elif name == "two_chains":
            check("internal_refinement_identity", m.internal == {(x, x) for x in names})
            check("exact_lieux", m.lieux == frozenset("ab"))
            check("exact_closed_shadows_xy", m.shadow(m.pasts["x"]) == frozenset("a")
                  and m.shadow(m.pasts["y"]) == frozenset("b"))
            check("lieux_a_b_whole_disjoint", m.disjoint(m.pasts["a"], m.pasts["b"]))
            check("xy_not_whole_disjoint", m.disjoint(m.pasts["x"], m.pasts["y"]), False)
            check("whole_shadow_L2_fails", m.l2(), False)
            check("higher_open_shadows_empty", not m.opens["x"] and not m.opens["y"])
        elif name == "common_boundary":
            zero, a = frozenset(), frozenset("a")
            check("internal_refinement_identity", m.internal == {(x, x) for x in names})
            check("L2_all_pairs", m.l2())
            check("L3_all_compatible_distinct_pairs", m.l3())
            check("At_supp_all_refinements_and_tests", m.at_supp())
            check("all_nonzero_profiles_are_zero_only", all(m.disjoint_profile(f) == frozenset({zero}) for f in m.figures if f))
            check("At_supp_nonvacuous_zero_cases_use_F", all((f, f) in m.figure_ref and m.disjoint(f, zero)
                  and not m.disjoint(f, f) for f in m.figures if f))
            check("xy_common_incidence_elementary_a", m.pasts["x"] & m.pasts["y"] == a)
            check("all_three_closed_shadows_a", all(m.shadow(f) == a for f in [m.pasts["x"], m.pasts["y"], a]))
            check("CLspac_and_CLpol_antecedent", m.exterior_test("x", "y"))
            check("xy_incompatible", ("x", "y") in m.compat, False)
            check("CD2_restricted_inputs_exactly_zero_pair", m.cd2_inputs("x", "y") == [(zero, zero)])
            check("CD2_and_CD2prime_antecedent", all(m.disjoint(p, q) for p, q in m.cd2_inputs("x", "y")))
        else:
            zero, a, d, b, c = map(frozenset, ["", "a", "d", "ab", "abc"])
            profiles = {zero: set(m.figures), a: {zero, d}, b: {zero, d}, d: {zero, a, b},
                        frozenset("ad"): {zero}, frozenset("abd"): {zero}, c: {zero}}
            check("internal_refinement_identity", m.internal == {(x, x) for x in names})
            check("complete_disjointness_profile_table", all(m.disjoint_profile(f) == expected_profile
                  for f, expected_profile in profiles.items()))
            check("a_subdivides_b", m.subdivision(a, b))
            check("refiners_of_c_exact", {f for f in m.figures if (f, c) in m.figure_ref} == {zero, a, b, c})
            check("only_subdivision_of_c_is_c", {f for f in m.figures if m.subdivision(f, c)} == {c})
            check("only_candidate_restricts_to_b", m.restrict(c, b) == b and b != a)
            check("At14_prescribed_extension_has_no_solution", not any(m.subdivision(f, c) and m.restrict(f, b) == a for f in m.figures))
        model_results.append(dict(name=name, objects=list(names), figure_count=len(m.figures),
            figures=["".join(sorted(f)) or "0" for f in m.figures],
            incidence_pairs=len(m.inc), refinement_pairs=len(m.ref), internal_pairs=len(m.internal),
            primitive_directed_edges=len(m.delta), figure_refinement_pairs=len(m.figure_ref),
            bounded_families=len(bounded), carrier_domains=len(m.carrier_domains),
            lieux=sorted(m.lieux), open_shadows={x: sorted(m.opens[x]) for x in names},
            closed_shadows={x: sorted(m.shadow(m.pasts[x])) for x in names},
            disjointness_profiles={"".join(sorted(f)) or "0": sorted("".join(sorted(h)) or "0" for h in m.disjoint_profile(f)) for f in m.figures}))
    ended = datetime.now(timezone.utc).isoformat()
    return dict(attribution="GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6",
                executor=executor, exposure=exposure, started_utc=started, ended_utc=ended,
                source="Four explicit specifications from the stated witnesses; no original program imported or run",
                program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                total_checks=len(checks), all_passed=all(c["passed"] for c in checks),
                models=model_results, checks=checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    result = run(args.executor, args.exposure)
    output = Path(__file__).with_name("l6_countermodels_control_results.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["executor", "started_utc", "ended_utc", "program_sha256", "total_checks", "all_passed"]}, indent=2))
    print(json.dumps(result["models"], indent=2))
