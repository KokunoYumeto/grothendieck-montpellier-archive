"""Focused orthoclosure and typed-carrier checks of two stated spatial witnesses."""
import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def subsets(items):
    return [frozenset(c) for n in range(len(items) + 1)
            for c in itertools.combinations(items, n)]


def run(executor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    specs = [dict(name="strong_local_nonspatial", names=("a", "x"),
                  strict_incidence=set(), strict_internal={("a", "x")}, delta=set(),
                  expected_closed={frozenset(), frozenset("ax")}, expected_injective=False),
             dict(name="typed_spatial_nondivisible", names=("a", "t"),
                  strict_incidence={("a", "t")}, strict_internal=set(),
                  delta={("a", "t"), ("t", "a")},
                  expected_closed={frozenset(), frozenset("a"), frozenset("t"), frozenset("at")},
                  expected_injective=True)]
    checks, results = [], []
    for spec in specs:
        names = spec["names"]
        universe = set(names)
        identities = {(x, x) for x in names}
        incidence = identities | spec["strict_incidence"]
        internal = identities | spec["strict_internal"]
        delta = spec["delta"]
        pasts = {x: {u for u in names if (u, x) in incidence} for x in names}
        perp = lambda s: frozenset(x for x in names if all((x, y) in delta for y in s))
        close = lambda s: perp(perp(s))
        powerset = subsets(names)
        closed = {s for s in powerset if close(s) == s}
        labels = {x: close({x}) for x in names}
        deployment_labels = {x: frozenset(labels[u] for u in pasts[x]) for x in names}
        deployment_orders = {x: frozenset((labels[u], labels[v]) for u in pasts[x]
                                         for v in pasts[x] if (u, v) in incidence) for x in names}
        refinement = {(x, y) for x in names for y in names
                      if any((x, u) in internal and (u, y) in incidence for u in names)}
        lieux = {x for x in names if all(y == x or (y, x) not in refinement for y in names)}
        opens = {x: {q for q in lieux if (q, x) in internal} for x in names}
        point_graph = {(x, y) for x in lieux for y in lieux if (x, y) in delta}
        l2_failures = [(x, y) for x in names for y in names
                       if all((q, r) in point_graph for q in opens[x] for r in opens[y])
                       and (x, y) not in delta]
        all_carriers, top_carriers, carrier_domains = set(), set(), []
        for x in names:
            domain = sorted(deployment_labels[x], key=lambda s: tuple(sorted(s)))
            for y in names:
                target = sorted(deployment_labels[y], key=lambda s: tuple(sorted(s)))
                maps, top_maps = [], []
                for values in itertools.product(target, repeat=len(domain)):
                    mapping = dict(zip(domain, values))
                    if not all(s <= mapping[s] for s in domain):
                        continue
                    if not all((mapping[a], mapping[b]) in deployment_orders[y]
                               for a, b in deployment_orders[x]):
                        continue
                    serial = [[sorted(s), sorted(mapping[s])] for s in domain]
                    maps.append(serial)
                    if mapping[labels[x]] == labels[y]:
                        top_maps.append(serial)
                if maps:
                    all_carriers.add((x, y))
                if top_maps:
                    top_carriers.add((x, y))
                carrier_domains.append(dict(source=x, target=y, carriers=maps, top_preserving=top_maps))
        injective = all(x == y or (deployment_labels[x], deployment_orders[x]) !=
                        (deployment_labels[y], deployment_orders[y]) for x in names for y in names)
        def check(predicate, actual, expected=True):
            passed = actual == expected
            checks.append(dict(model=spec["name"], predicate=predicate, actual=actual,
                               expected=expected, passed=passed))
            assert passed, (spec["name"], predicate, actual, expected)
        check("incidence_partial_order", all((x, x) in incidence for x in names)
              and all(x == y or (y, x) not in incidence for x, y in incidence)
              and all((x, z) in incidence for x, y in incidence for a, z in incidence if y == a))
        check("orthoset", all(x != y and (y, x) in delta for x, y in delta))
        check("strict_incidence_orthogonal", all((x, y) in delta for x, y in incidence if x != y))
        check("all_closed_supports", closed == spec["expected_closed"])
        check("zero_is_empty", close(set()) == frozenset())
        check("all_labels_nonzero", all(labels[x] for x in names))
        check("labels_distinct_within_each_deployment", all(len(deployment_labels[x]) == len(pasts[x]) for x in names))
        check("labels_pairwise_orthogonal_within_each_deployment", all(a <= perp(b)
              for x in names for a in deployment_labels[x] for b in deployment_labels[x] if a != b))
        check("deployment_has_labelled_top", all((a, labels[x]) in deployment_orders[x]
              for x in names for a in deployment_labels[x]))
        check("deployment_injectivity", injective, spec["expected_injective"])
        if spec["name"] == "strong_local_nonspatial":
            check("equal_nonzero_singleton_deployments", deployment_labels["a"] == deployment_labels["x"] == frozenset({frozenset("ax")}))
            check("all_four_spatial_internal_domains_exist", top_carriers == set(itertools.product(names, repeat=2)))
            check("full_point_recovery_holds", not l2_failures)
            check("open_lieu_sets_nonempty", all(opens[x] for x in names))
        else:
            check("exact_identity_internal_carriers", top_carriers == identities)
            check("unique_identity_internal_carriers", all(len(d["top_preserving"]) == (d["source"] == d["target"]) for d in carrier_domains))
            check("ordinary_carriers_recover_incidence", all_carriers == incidence == refinement)
            check("sole_lieu_is_a", lieux == {"a"})
            check("open_lieu_sets_exact", opens == dict(a={"a"}, t=set()))
            check("divisibility_fails_exactly_at_self_top", l2_failures == [("t", "t")])
        results.append(dict(name=spec["name"], closure_table=[dict(subset=sorted(s), perp=sorted(perp(s)), closure=sorted(close(s))) for s in powerset],
                            labels={x: sorted(v) for x, v in labels.items()},
                            deployments={x: dict(labels=sorted([sorted(a) for a in deployment_labels[x]]),
                                                 order=sorted([[sorted(a), sorted(b)] for a, b in deployment_orders[x]])) for x in names},
                            carrier_domains=carrier_domains, lieux=sorted(lieux),
                            open_lieu_sets={x: sorted(v) for x, v in opens.items()},
                            point_law_failures=l2_failures))
    return dict(author_model="GPT-6 Astra (OpenAI), ChatGPT Pro mode", project="TOME_V", session="SERIES_BOOK_V_C6",
                executor=executor, exposure=exposure, started_utc=started,
                completed_utc=datetime.now(timezone.utc).isoformat(),
                program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                assertion_count=len(checks), all_expected_checks_passed=all(c["passed"] for c in checks),
                scope="Only two exact two-object models: all subsets, orthoclosures, typed ordered deployments and every candidate carrier. Existing0341 supplies the separately proved full strong/local/extension package; this is not a new whole-model extension check.",
                checks=checks, models=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    args = parser.parse_args()
    result = run(args.executor, args.exposure)
    Path(__file__).with_name("spatial_separations_control_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["started_utc", "completed_utc", "executor", "assertion_count", "all_expected_checks_passed", "program_sha256"]}, indent=2))
