"""Definition-based checks of the three weak-primed statement witnesses only."""
import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def powerset(items):
    return [frozenset(c) for n in range(len(items) + 1)
            for c in itertools.combinations(items, n)]


def partial_order(items, relation):
    return (all((x, x) in relation for x in items)
            and all(x == y or (y, x) not in relation for x, y in relation)
            and all((x, z) in relation for x, y in relation for a, z in relation if y == a))


def minima(items, relation):
    return {x for x in items if not any(y != x and (y, x) in relation for y in items)}


def symmetric_edges(edges):
    return {(x, y) for a, b in edges for x, y in [(a, b), (b, a)]}


def run(executor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    specs = [
        dict(name="positive_weak_primed", items=("y", "z", "t"),
             incidence={("y", "t"), ("z", "t")}, internal=set(),
             delta=symmetric_edges([("y", "t"), ("z", "t")]),
             positive=True, negative=False, failed_principals={"t"},
             figures={frozenset(), frozenset("y"), frozenset("z")}),
        dict(name="negative_mark_primed", items=("a", "t"),
             incidence={("a", "t")}, internal=set(), delta=set(),
             positive=False, negative=True, failed_principals=set(),
             figures={frozenset(), frozenset("a"), frozenset("at")}),
        dict(name="later_divisible", items=("a", "b", "c", "t"),
             incidence={("a", "t"), ("b", "t")}, internal={("c", "t")},
             point_graph=symmetric_edges([("a", "c"), ("b", "c")]),
             positive=True, negative=False, failed_principals={"t"},
             figures={frozenset(), frozenset("a"), frozenset("b"),
                      frozenset("c"), frozenset("ac"), frozenset("bc")}),
    ]
    checks = []
    output = []
    for spec in specs:
        name, items = spec["name"], spec["items"]
        identities = {(x, x) for x in items}
        incidence = identities | spec["incidence"]
        internal = identities | spec["internal"]
        past = {x: {u for u in items if (u, x) in incidence} for x in items}
        lieux = minima(items, incidence) & minima(items, internal)
        opens = {x: {q for q in lieux if (q, x) in internal} for x in items}
        if "point_graph" in spec:
            graph = spec["point_graph"]
            delta = {(x, y) for x in items for y in items
                     if all((q, r) in graph for q in opens[x] for r in opens[y])}
        else:
            delta = spec["delta"]
        factors = {(x, y): {u for u in items if (x, u) in internal and (u, y) in incidence}
                   for x in items for y in items}
        refinement = {pair for pair, values in factors.items() if values}
        carriers = {(x, y): {u for u in past[y] if (x, u) in refinement}
                    for x, y in refinement}
        least = {pair: {u for u in candidates if all((u, v) in incidence for v in candidates)}
                 for pair, candidates in carriers.items()}
        recovered_internal = {(x, y) for (x, y), values in least.items() if values == {y}}
        compatible = {(x, y) for x in items for y in items
                      if all((u, v) in delta for u in past[x] - past[y]
                             for v in past[y] - past[x])}
        downsets = [s for s in powerset(items) if all(past[x] <= s for x in s)]
        figures = {s for s in downsets if all((x, y) in compatible for x in s for y in s)}
        failed_principals = {x for x in items if frozenset(past[x]) not in figures}
        strong_failures = [(u, v, w) for w in items for u in past[w] for v in past[w]
                           if u != v and (u, v) not in delta]

        def check(predicate, actual, expected=True):
            passed = actual == expected
            checks.append(dict(model=name, predicate=predicate, actual=actual,
                               expected=expected, passed=passed))
            assert passed, (name, predicate, actual, expected)

        check("incidence_partial_order", partial_order(items, incidence))
        check("internal_partial_order", partial_order(items, internal))
        check("unique_factorization", all(len(c) <= 1 for c in factors.values()))
        check("exchange", all(any((xp, yp) in internal for yp in past[y])
                              for x, y in internal for xp in past[x]))
        check("delta_symmetric", all((y, x) in delta for x, y in delta))
        check("delta_irreflexive", all((x, x) not in delta for x in items))
        check("internal_heredity", all((xp, yp) in delta for x, y in delta
                                      for xp in items for yp in items
                                      if (xp, x) in internal and (yp, y) in internal))
        check("positive_comparable_clause", all((x, y) in delta for x, y in incidence if x != y), spec["positive"])
        check("negative_comparable_clause", all((x, y) not in delta for x, y in incidence if x != y), spec["negative"])
        check("reconstructed_refinement_partial_order", partial_order(items, refinement))
        check("incidence_implies_reconstructed_refinement", incidence <= refinement)
        check("least_carriers_exist_uniquely", all(len(c) == 1 for c in least.values()))
        check("internal_relation_recovered", recovered_internal == internal)
        check("strong_two_strata_clause", not strong_failures, False)
        check("exact_principal_figure_failures", failed_principals == spec["failed_principals"])
        check("complete_figure_enumeration", figures == spec["figures"])
        if "point_graph" in spec:
            check("exact_simultaneous_minima", lieux == set("abc"))
            check("ordinary_refinement_minima_agree", minima(items, refinement) == lieux)
            check("every_open_shadow_nonempty", all(opens[x] for x in items))
            check("exact_singleton_open_shadows", opens == dict(a={"a"}, b={"b"}, c={"c"}, t={"c"}))
            check("point_graph_symmetric_irreflexive", all(x != y and (y, x) in graph for x, y in graph))
            check("full_comparable_div3", all((q, r) in graph for x, y in incidence if x != y
                                              for q in opens[x] for r in opens[y]))
            check("derived_delta_exact_edges", delta == symmetric_edges([("a", "c"), ("b", "c"), ("a", "t"), ("b", "t")]))
            check("explicit_Mag_L2", all((x, y) in delta for x in items for y in items
                                         if all((q, r) in graph for q in opens[x] for r in opens[y])))
            induced_point_graph = {(x, y) for x in lieux for y in lieux
                                   if x != y and any({x, y} <= f for f in figures)}
            check("point_graph_agrees_with_whole_point_disjointness", induced_point_graph == graph)
        output.append(dict(name=name, incidence=sorted(incidence), internal=sorted(internal),
                           refinement=sorted(refinement), delta=sorted(delta),
                           compatibility=sorted(compatible), lieux=sorted(lieux),
                           open_shadows={x: sorted(v) for x, v in opens.items()},
                           nonempty_factor_sets=[dict(source=x, target=y, factors=sorted(v))
                                                for (x, y), v in factors.items() if v],
                           strong_two_strata_violations=sorted(strong_failures),
                           failed_principal_figures=sorted(failed_principals),
                           figures=sorted([sorted(f) for f in figures], key=lambda f: (len(f), f))))
    completed = datetime.now(timezone.utc).isoformat()
    return dict(author_model="GPT-6 Astra (OpenAI), ChatGPT Pro mode", project="TOME_V",
                session="SERIES_BOOK_V_C6", executor=executor, exposure=exposure,
                started_utc=started, completed_utc=completed,
                program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                scope="Only the three exact finite statement witnesses; all finite quantified domains and all incidence downsets. Neither the supplied certificate nor a general finite-model search is run.",
                all_expected_checks_passed=all(x["passed"] for x in checks),
                assertion_count=len(checks), checks=checks, models=output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    result = run(args.executor, args.exposure)
    Path(__file__).with_name("weak_primed_control_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["started_utc", "completed_utc", "executor", "assertion_count", "all_expected_checks_passed", "program_sha256"]}, indent=2))
