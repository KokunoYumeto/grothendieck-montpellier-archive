#!/usr/bin/env python3
"""Finite exact controls from monomial multiplication and module-map definitions."""
from pathlib import Path
import datetime, hashlib, itertools, json

R = Path(__file__).resolve().parents[1]
OUT = R / 'records/FORMAL_PROJECTIVITY_CONTROLS.json'
assert not OUT.exists(), 'Frozen control result already exists'
cases = []
for a, b, d in itertools.product(range(1, 5), range(1, 5), (1, 2)):
    basis = [(i, j, z) for z in range(d) for j in range(b) for i in range(a)]
    for q in range(1, 7):
        for r in range(1, q + 1):
            # A=F_2[t]/(t^a), B=A[x]/(x^b), M=B^d.
            # Define W by its monomial basis, then check the inclusions.
            W = {v for v in basis if v[0] >= q or v[1] >= r}
            mq = {v for v in basis if v[0] >= q}
            nr = {v for v in basis if v[0] + v[1] >= r}
            assert mq <= W <= nr
            openness_exponent = q + r - 1
            ns = {v for v in basis if v[0] + v[1] >= openness_exponent}
            assert ns <= W
            quotient = set(basis) - W
            qeff = min(q, a)
            rank = d * min(r, b)
            generators = [(0, j, z) for z in range(d) for j in range(min(r, b))]
            # Direct multiplication by each power of t yields disjoint chains,
            # not an inference from the target theorem.
            chains = [[(i, j, z) for i in range(qeff)] for _, j, z in generators]
            assert set().union(*(set(c) for c in chains)) == quotient
            assert sum(map(len, chains)) == len(quotient) == qeff * rank
            for h in range(1, qeff + 1):
                killed = sum(i + h >= qeff for i, j, z in quotient)
                assert killed == min(h, qeff) * rank
            cases.append({'a': a, 'b': b, 'module_rank_over_B': d, 'q': q, 'r': r,
                          'openness_exponent': openness_exponent,
                          'quotient_rank_over_A_mod_mq': rank,
                          'quotient_F2_dimension': len(quotient)})

# Known free lift: A=F_2[e]/(e^2). A-linear maps A -> A lift
# the identity of A/(e), and are determined by the image of 1.
free_lifts = [y for y in range(4) if y & 1]
assert free_lifts == [1, 3]
# Adverse nonflat module M=A/(e): its generator is killed by e.
# A-linear candidate images y must satisfy e*y=0, hence have zero
# constant term. None reduces to 1; the identity map cannot lift.
def e_times(y):
    return (y & 1) << 1
linear_candidate_images = [y for y in range(4) if e_times(y) == 0]
nonflat_lifts = [y for y in linear_candidate_images if y & 1]
assert linear_candidate_images == [0, 2] and not nonflat_lifts

# q < r must fail even for a free module: t*A is not in t^2*A
# in F_2[t]/(t^3), so there can be no intermediate W.
mq_bad = {1, 2}
nr_bad = {2}
assert not mq_bad <= nr_bad

# An allowed open A-submodule need not be a B-submodule.
# A=F_2, B=F_2[x]/(x^3), M=B, W=span(x+x^2).
W_vectors = {0, 0b110}
def x_times(y):
    return (y << 1) & 0b111
assert x_times(0b110) == 0b100 and 0b100 not in W_vectors
assert all((v & 1) == 0 for v in W_vectors)

out = {
    'recorded_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'program': str(Path(__file__).relative_to(R)),
    'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'method': 'Exact finite monomial bases and direct enumeration of images of a module generator; no target-proof implementation or numerical approximation.',
    'known_family_latex': r'For \(A=\mathbf F_2[t]/(t^a)\), \(B=A[x]/(x^b)\), and \(M=B^d\), use \(W=(t^q,x^r)M\). Every prescribed \(q\ge r\) tested retains that same \(q\). The monomial quotient is explicitly free over \(A/(t^q)\).',
    'finite_cases': cases,
    'finite_case_count': len(cases),
    'known_lift': {'images_of_one': free_lifts, 'count': len(free_lifts)},
    'nonflat_adverse_control': {
        'scope_latex': r'For \(A=\mathbf F_2[e]/(e^2)\) and \(M=A/(e)\), the continuous identity \(M\to A/(e)\) has no \(A\)-linear lift to \(A\). The ideal map \((e)\otimes_A M\to M\) has nonzero source and zero image. For \(q=2,r=1\), necessarily \(W=0\), and \(M\) is not free over \(A\).',
        'candidate_images': linear_candidate_images, 'lifting_images': nonflat_lifts,
        'tensor_source_F2_dimension': 1, 'tensor_map_rank': 0,
        'failed_as_required': True
    },
    'bad_exponent_control': {'q': 1, 'r': 2, 'inclusion_failed_as_required': True},
    'non_B_stable_allowed_submodule': {
        'scope_latex': r'Over \(A=\mathbf F_2\), take \(B=\mathbf F_2[x]/(x^3)\), \(M=B\), and \(W=\mathbf F_2(x+x^2)\). The topology is discrete, \(W\subseteq (x)\), and \(M/W\) is free over \(A\), although \(xW\nsubseteq W\).',
        'vectors': sorted(W_vectors), 'multiplication_witness': x_times(0b110)
    },
    'scope_limit': 'These exact finite controls can detect mistakes in the lifting property, the fixed exponent, and module stability. They do not prove the infinite-rank theorem, the Noetherian generality, Artin–Rees, or Krull intersection. Those are proved in the independently frozen mathematical argument.',
    'formal_verification': 'none recorded', 'new_inventory_statuses': 0, 'strict_movement': 0
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
OUT.chmod(0o444)
print(json.dumps({'finite_cases': len(cases), 'known_lifts': len(free_lifts),
                  'adverse_lifts': len(nonflat_lifts), 'all_expected_controls_passed': True,
                  'result_sha256': hashlib.sha256(OUT.read_bytes()).hexdigest()}, indent=2))
