#!/usr/bin/env python3
"""Exact algebra controls for square-zero retractions and faithful descent."""
from pathlib import Path
import datetime, hashlib, itertools, json

R = Path(__file__).resolve().parents[1]
OUT = R / 'records/FORMAL_SMOOTH_DESCENT_CONTROLS.json'
assert not OUT.exists(), 'Frozen control result already exists'

# F_4=F_2[u]/(u^2+u+1), encoded by its two binary coefficients.
def fm(a, b):
    p = 0
    for i in range(2):
        for j in range(2):
            if (a >> i) & 1 and (b >> j) & 1:
                p ^= 1 << (i + j)
    if p & 4:
        p ^= 7
    return p

def plus(a, b):
    return tuple(x ^ y for x, y in zip(a, b))

def times(a, b):
    n = len(a)
    out = [0] * n
    for i in range(n):
        for j in range(n - i):
            out[i + j] ^= fm(a[i], b[j])
    return tuple(out)

def retract(a):
    return tuple(x & 1 for x in a)

assert fm(2, 2) == 3
assert (fm(2, 2) & 1) != fm(2 & 1, 2 & 1)

# The residue of every element in the lifted image belongs to the base ring.
# Over the square-zero ideal this is exactly the locus on which the merely
# additive coefficient retraction becomes multiplicative.
S2 = [(a, b) for a in range(2) for b in range(4)]
squarezero_pairs = 0
for x, y in itertools.product(S2, repeat=2):
    assert retract(times(x, y)) == times(retract(x), retract(y))
    squarezero_pairs += 1

# The identical mechanism must fail if the coefficient ideal is not square-zero.
x = (0, 2, 0)
non_squarezero_left = retract(times(x, x))
non_squarezero_right = times(retract(x), retract(x))
assert non_squarezero_left == (0, 0, 1)
assert non_squarezero_right == (0, 0, 0)

# A split but nonflat scalar extension: A=Z/4, A'=A x F_2, with
# diagonal structure map. r(a,b)=a+2(b-a mod 2) is A-linear, r(1)=1,
# and is not multiplicative. Tensor E=A[e]/(e^2) gives E x (E/2E).
def e4mul(a, b):
    return ((a[0] * b[0]) % 4, (a[0] * b[1] + a[1] * b[0]) % 4)

def e2mul(a, b):
    return (a[0] * b[0] % 2, (a[0] * b[1] + a[1] * b[0]) % 2)

def splitmul(x, y):
    return (e4mul(x[0], y[0]), e2mul(x[1], y[1]))

def splitretract(x):
    a, b = x
    return tuple((a[i] + 2 * (b[i] ^ (a[i] % 2))) % 4 for i in range(2))

E4 = list(itertools.product(range(4), repeat=2))
E2 = list(itertools.product(range(2), repeat=2))
split_image = [(a, b) for a in E4 for b in E2 if b[0] == a[0] % 2]
split_pairs = 0
for x, y in itertools.product(split_image, repeat=2):
    assert splitretract(splitmul(x, y)) == e4mul(splitretract(x), splitretract(y))
    split_pairs += 1
w = ((0, 0), (1, 0))
assert splitretract(splitmul(w, w)) != e4mul(splitretract(w), splitretract(w))

# Test lifting equations in E=F_2[e]/(e^3), N=(e^2), and its
# faithfully flat extension to F_4. Corrections are enumerated directly,
# and each proposed root is tested by polynomial multiplication.
def lifting_case(coefficients, initial, polynomial):
    solutions = []
    for c in coefficients:
        delta = (0, 0, c)
        candidate = plus(initial, delta)
        if polynomial(candidate) == (0, 0, 0):
            solutions.append(c)
    return solutions

def smooth_polynomial(z):
    return plus(times(z, z), z)

def singular_polynomial(z):
    return times(z, z)

known_base = lifting_case(range(2), (0, 0, 1), smooth_polynomial)
known_extension = lifting_case(range(4), (0, 0, 1), smooth_polynomial)
adverse_base = lifting_case(range(2), (0, 1, 0), singular_polynomial)
adverse_extension = lifting_case(range(4), (0, 1, 0), singular_polynomial)
assert known_base == known_extension == [1]
assert adverse_base == adverse_extension == []

out = {
    'recorded_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'program': str(Path(__file__).relative_to(R)),
    'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'method': 'Exact enumeration and direct polynomial multiplication in explicitly represented finite algebras. No numerical approximation and no import of the source proof.',
    'split_squarezero_control': {
        'scope_latex': r'Take \(A=\mathbf F_2\), \(A^{\prime}=\mathbf F_4=\mathbf F_2[u]/(u^2+u+1)\), \(E=A[e]/(e^2)\), and \(L=(e)\). The coefficient retraction \(r(a+bu)=a\) is linear and unital but not multiplicative. Its extension is multiplicative on \(E+L\otimes_A A^{\prime}\), the required image locus.',
        'element_count': len(S2), 'ordered_products_verified': squarezero_pairs,
        'global_retraction_is_multiplicative': False
    },
    'split_nonflat_control': {
        'scope_latex': r'Take \(A=\mathbf Z/4\mathbf Z\), \(A^{\prime}=A\times\mathbf F_2\) with diagonal unit, and \(r(a,b)=a+2(b-\overline a)\). This is a module retraction, but \(A^{\prime}\) is not \(A\)-flat. Over \(E=A[e]/(e^2)\) the required square-zero image locus still has a multiplicative retraction. Nonflatness follows from the direct summand \(\mathbf F_2\): \((2)\otimes_A\mathbf F_2\to\mathbf F_2\) has nonzero source and zero image.',
        'element_count': len(split_image), 'ordered_products_verified': split_pairs,
        'global_retraction_is_multiplicative': False
    },
    'non_squarezero_adverse_control': {
        'scope_latex': r'Replace \(E\) by \(\mathbf F_2[e]/(e^3)\) and retain \(L=(e)\). For \(x=eu\), the retraction of \(x^2\) is \(e^2\), but the square of the retraction of \(x\) is zero. Thus the argument cannot discard \(L^2=0\).',
        'left_coefficients': non_squarezero_left, 'right_coefficients': non_squarezero_right,
        'failed_as_required': True
    },
    'faithfully_flat_known_lift': {
        'scope_latex': r'For \(f=x^2+x\), \(E=\mathbf F_2[e]/(e^3)\), \(N=(e^2)\), and initial lift \(x=e^2\), exactly the correction \(e^2\) makes \(f\) vanish, over both \(\mathbf F_2\) and \(\mathbf F_4\).',
        'base_solution_coefficients': known_base, 'extension_solution_coefficients': known_extension
    },
    'faithfully_flat_obstruction_control': {
        'scope_latex': r'For \(f=x^2\) and initial lift \(x=e\) in the same square-zero lifting problem, every correction \(ce^2\) leaves \(f=e^2\ne0\). The obstruction survives the faithful scalar extension to \(\mathbf F_4\).',
        'base_solution_coefficients': adverse_base, 'extension_solution_coefficients': adverse_extension,
        'failed_as_required': True
    },
    'nonfaithful_boundary': {
        'scope_latex': r'Take \(A=\mathbf F_2\times\mathbf F_2\), \(A^{\prime}=\mathbf F_2\) by first projection, and \(B=\mathbf F_2[x]\times\mathbf F_2[x]/(x^2)\). The scalar extension is flat, being a direct summand, but not faithful. Its base change is a polynomial algebra. The second factor has the explicitly computed obstruction \(x\mapsto e\) above. That target tensors to the zero ring under first projection, so its obstruction is erased. This provides the required failure when faithfulness is removed.',
        'original_problem_lifts': len(adverse_base), 'basechanged_target_cardinality': 1,
        'boundary_argument': 'The product-idempotent tensor identities and direct-summand flatness are elementary mathematical arguments; the program computes the singular factor obstruction, not an infinite universal smoothness certificate.'
    },
    'scope_limit': 'Finite tests do not certify descent for arbitrary topologies, infinitely generated square-zero ideals, or all faithfully flat maps. The independently frozen proof supplies those quantifiers; these controls attack its two decisive mechanisms and the square-zero and faithfulness boundaries.',
    'formal_verification': 'none recorded', 'new_inventory_statuses': 0, 'strict_movement': 0
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
OUT.chmod(0o444)
print(json.dumps({'squarezero_products': squarezero_pairs, 'split_nonflat_products': split_pairs,
                  'known_lift_counts': [len(known_base), len(known_extension)],
                  'obstructed_lift_counts': [len(adverse_base), len(adverse_extension)],
                  'all_expected_controls_passed': True,
                  'result_sha256': hashlib.sha256(OUT.read_bytes()).hexdigest()}, indent=2))
