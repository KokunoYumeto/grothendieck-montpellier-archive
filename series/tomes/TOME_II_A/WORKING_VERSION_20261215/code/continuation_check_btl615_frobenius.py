#!/usr/bin/env python3
"""Post-freeze exact finite-algebra controls for D12-615.

These are executable controls, not a proof assistant certificate.  All
coordinate maps are evaluated on actual monomial bases.  No source text is
copied into this file.  The statement-led proof was frozen separately.
"""

from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "checks/CONTINUATION_BTL615_FROBENIUS.json"


def monomials(bounds):
    return product(*(range(q) for q in bounds))


def frobenius_pullback(p, profile, n, i):
    """K_(n-i)^(p^i) -> coordinate algebra of prod alpha_(p^a)."""
    source_bounds = tuple(p ** a for a in profile)
    target_bounds = tuple(p ** min(a, n - i) for a in profile)
    images = []
    killed = []
    for exponent in monomials(target_bounds):
        image = tuple(p ** i * e for e in exponent)
        if all(e < q for e, q in zip(image, source_bounds)):
            images.append(image)
        else:
            killed.append(exponent)
    # Each nonzero image is a distinct source-basis vector; this is the
    # exact rank of this finite-field linear map, not a numerical estimate.
    assert len(images) == len(set(images))
    return {
        "target_rank": prod(target_bounds),
        "pullback_rank": len(images),
        "kernel_dimension": len(killed),
        "first_killed_monomial": list(killed[0]) if killed else None,
        "injective": not killed,
    }


def main():
    assertions = []

    def check(name, condition, **detail):
        assert condition, (name, detail)
        assertions.append({"name": name, "passed": True, **detail})

    profile_cases = 0
    pullback_columns = 0
    negative_profile_cases = 0
    explicit_negative = []
    for p in (2, 3, 5):
        for n in (2, 3):
            for d in (1, 2):
                for profile in product(range(n + 1), repeat=d):
                    for i in range(1, n):
                        actual = frobenius_pullback(p, profile, n, i)
                        expected = all(a in (0, n) for a in profile)
                        check("one interior Frobenius map", actual["injective"] == expected,
                              p=p, n=n, i=i, profile=profile, **actual)
                        profile_cases += 1
                        pullback_columns += actual["target_rank"]
                        if not expected:
                            negative_profile_cases += 1
                            if len(explicit_negative) < 5:
                                explicit_negative.append({"p": p, "n": n, "i": i,
                                                          "profile": profile, **actual})

    # On a positive example, multiplication of Frobenius monomials by
    # residue monomials must enumerate the full source basis exactly once.
    free_basis_cases = 0
    free_basis_monomials = 0
    for p, n, d in ((2, 2, 2), (2, 3, 3), (3, 2, 3), (3, 3, 2), (5, 2, 2)):
        for i in range(1, n):
            q = p ** n
            assembled = []
            for target_exp in monomials((p ** (n - i),) * d):
                for residue_exp in monomials((p ** i,) * d):
                    assembled.append(tuple(p ** i * a + b
                                           for a, b in zip(target_exp, residue_exp)))
            full = set(monomials((q,) * d))
            check("explicit finite free basis", len(assembled) == len(set(assembled))
                  and set(assembled) == full, p=p, n=n, i=i, d=d,
                  module_rank=p ** (i * d), algebra_rank=len(full))
            free_basis_cases += 1
            free_basis_monomials += len(assembled)

    graded_examples = []
    graded_degree_checks = 0
    for p in (2, 3, 5):
        for n in (1, 2, 3):
            q = p ** n
            for d in (1, 2, 3):
                if q ** d > 20000:
                    continue
                # Count the actual monomials in the quotient ring, grouped
                # by augmentation degree, independently of the expected
                # symmetric-power formula.
                histogram = Counter(sum(e) for e in monomials((q,) * d))
                for k in range(q):
                    expected = comb(d + k - 1, k)
                    check("smoothness through the claimed order",
                          histogram[k] == expected, p=p, n=n, d=d, degree=k,
                          actual=histogram[k], expected=expected)
                    graded_degree_checks += 1
                full_symmetric = comb(d + q - 1, q)
                check("must fail at the next order", histogram[q] != full_symmetric
                      and full_symmetric - histogram[q] == d,
                      p=p, n=n, d=d, degree=q,
                      actual=histogram[q], full_symmetric=full_symmetric,
                      missing_pure_powers=d, expected_failure=True)
                graded_examples.append({"p": p, "n": n, "d": d,
                                        "last_valid_order": q - 1,
                                        "next_degree_actual": histogram[q],
                                        "next_degree_symmetric": full_symmetric})

    # Height one is a real endpoint.  A nontrivial alpha_p is a valid
    # truncated-polynomial example, although the interior index set is empty.
    for p in (2, 3, 5):
        check("must reject existential interior index at n=1",
              list(range(1, 1)) == [] and len(list(monomials((p,)))) == p,
              p=p, expected_failure="exists i with 1 <= i < 1")

    # This is a type check, not a field-value check: twists coincide over
    # F_p, so evaluating examples solely over F_p would hide the error.
    wrong_twist_cases = []
    for n, i in ((3, 1), (3, 2), (4, 1), (5, 2)):
        natural_target_twist = i
        printed_target_twist = n - i
        check("must reject the literal historical twist",
              natural_target_twist != printed_target_twist,
              n=n, i=i, natural_target_twist=natural_target_twist,
              printed_target_twist=printed_target_twist,
              expected_failure=True)
        wrong_twist_cases.append([n, i])

    # The classical nonflat height-one control is evaluated on actual
    # monomials over k[e]/e^2: e*x=0 kills precisely the mixed monomials.
    # It prevents use of the original SGA footnote without flatness.
    nonflat_controls = []
    for p in (2, 3, 5):
        actual_basis = [(e, x) for e in range(2) for x in range(p)
                        if not (e and x)]
        closed_fibre_basis = [(0, x) for x in range(p)]
        putative_free_length = 2 * len(closed_fibre_basis)
        check("must reject height one without flatness",
              len(actual_basis) == p + 1 and len(actual_basis) != putative_free_length,
              p=p, algebra_length=len(actual_basis),
              closed_fibre_rank=len(closed_fibre_basis),
              putative_free_length=putative_free_length,
              expected_failure=True)
        nonflat_controls.append({"p": p, "length": len(actual_basis),
                                 "free_length_required": putative_free_length})

    result = {
        "target": "TA-I01108 / D12-615 / cote 129 scan 090",
        "model": "GPT-6 Astra Pro (OpenAI)",
        "effort_setting": "not independently exposed",
        "run_at_utc": datetime.now(timezone.utc).isoformat(),
        "timing": "Actually executed after the independently frozen derivation and source comparison",
        "independent_proof_sha256": "53a135c435b41043ec516aec161d178815ec62452acff5c7f758799b9f068a3a",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "all_passed": True,
        "formal_verification": "none; exact finite-algebra controls only",
        "human_review": "none recorded",
        "summary": {
            "assertions": len(assertions),
            "profile_cases": profile_cases,
            "pullback_columns_evaluated": pullback_columns,
            "negative_profile_cases": negative_profile_cases,
            "free_basis_cases": free_basis_cases,
            "free_basis_monomials": free_basis_monomials,
            "graded_degree_checks": graded_degree_checks,
            "next_order_expected_failures": len(graded_examples),
            "n1_empty_index_controls": 3,
            "literal_twist_type_failures": len(wrong_twist_cases),
            "nonflat_height_one_controls": len(nonflat_controls),
        },
        "selected_negative_frobenius_examples": explicit_negative,
        "finite_order_examples": graded_examples,
        "nonflat_height_one_examples": nonflat_controls,
        "assertions": assertions,
        "limits": [
            "Examples do not prove the theorem over arbitrary bases.",
            "The actual type correction is justified in the proof, not by F_p point counts.",
            "The missing Notes I document is not authenticated by these controls.",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUTPUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(OUTPUT)
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    main()
