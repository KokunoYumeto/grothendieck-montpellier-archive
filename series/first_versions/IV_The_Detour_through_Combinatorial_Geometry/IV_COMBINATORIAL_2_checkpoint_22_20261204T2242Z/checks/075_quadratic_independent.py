"""Independent unit 075 audit. No writer code or predicted lists imported."""
from itertools import product
from pathlib import Path
import hashlib
import json
import math
import random
import sympy as s

checks = []


def record(name, condition, **detail):
    assert condition, (name, detail)
    checks.append(dict(name=name, status="PASS", **detail))


def chain(diagonal, coupling):
    m = len(diagonal)
    covectors = s.zeros(m, m + 1)
    covectors[0, 0] = -1
    for i, d in enumerate(diagonal):
        covectors[i, i + 1] = d
        if i:
            covectors[i, i] = -1
        if i + 1 < m:
            covectors[i, i + 2] = -coupling[i]
    operators = [s.eye(m + 1) - s.eye(m + 1)[:, i + 1] * covectors[i, :]
                 for i in range(m)]
    return covectors, operators


def rank_mod(rows, p):
    rows = [[int(x) % p for x in row] for row in rows]
    if not rows:
        return 0
    r = 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        q = pow(rows[r][c], -1, p)
        rows[r] = [x * q % p for x in rows[r]]
        for i in range(r + 1, len(rows)):
            q = rows[i][c]
            if q:
                rows[i] = [(x - q * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
        if r == len(rows):
            break
    return r


def commute_equations(operators):
    D = operators[0].rows
    basis = []
    for i, j in product(range(D), repeat=2):
        B = s.zeros(D)
        B[i, j] = 1
        basis.append(B)
    return [list(row) for row in s.Matrix.hstack(*[
        s.Matrix([x for R in operators for x in (B * R - R * B)]) for B in basis
    ]).tolist()]


for n in range(1, 6):
    d = s.symbols(f'd0:{n+1}')
    b = s.symbols(f'b0:{n}')
    H, Rs = chain(d, b)
    M = H[:, 1:]
    coords = [s.Integer(0)] * (n + 2)
    coords[n] = 1
    for j in range(n, 0, -1):
        coords[j-1] = s.expand(d[j] * coords[j] - (b[j] * coords[j+1] if j < n else 0))
    rho = s.expand(d[0] * coords[0] - b[0] * coords[1])
    P = s.Matrix([rho] + coords[:n+1])
    N = P * s.eye(n+2)[0, :]
    record(f'continuant_and_primitive_kernel_n{n}',
           s.expand(M.det() - rho) == 0 and (H * P).applyfunc(s.expand) == s.zeros(n+1, 1))
    record(f'commuting_rank_one_square_n{n}',
           all((R*N-N*R).applyfunc(s.expand) == s.zeros(n+2) for R in Rs)
           and (N*N-rho*N).applyfunc(s.expand) == s.zeros(n+2))

rng = random.Random(75113)
for p, n, k in product([2, 3, 5], [1, 2, 3], range(5)):
    d = [rng.choice([x for x in range(p) if x != 1]) for _ in range(n+1)]
    b = [rng.randrange(p) for _ in range(n)]
    H, Rs = chain(d, b)
    D = n + 2
    equations = commute_equations(Rs)
    record(f'full_commutant_F{p}_n{n}_model{k}',
           rank_mod(equations, p) == D*D - 2, diagonal=d, coupling=b)

# Enumerate the whole commuting algebra over a ring with zero divisors.
H, Rs = chain([2, 2], [0])
equations = [[(i, int(a) % 4) for i, a in enumerate(row) if a % 4]
             for row in commute_equations(Rs)]
equations = [r for r in equations if r]
actual = {x for x in product(range(4), repeat=9)
          if all(sum(a*x[i] for i, a in row) % 4 == 0 for row in equations)}
P = s.Matrix([4, 2, 1])
N = P*s.Matrix([[1, 0, 0]])
predicted = {tuple(int(z) % 4 for z in a*s.eye(3)+b*N)
             for a, b in product(range(4), repeat=2)}
record('whole_commuting_algebra_over_Z4', actual == predicted, matrices=len(actual))

# Identity on the effective divisor is checked coefficientwise, including
# nilpotents. Matrices are then quotiented by unit scalar multiplication.
for q in [4, 6, 8]:
    for rho in range(q):
        good = set()
        for A, B, C, D in product(range(q), repeat=4):
            if math.gcd(A*D-B*C, q) != 1:
                continue
            if B % q == 0 and (A-D+C*rho) % q == 0:
                assert math.gcd(A, q) == 1
                ai = pow(A, -1, q)
                good.add(tuple(z*ai % q for z in (A, B, C, D)))
        expected = {(1, 0, t, (1+rho*t) % q) for t in range(q)
                    if math.gcd(1+rho*t, q) == 1}
        record(f'divisor_stabilizer_Z{q}_rho{rho}', good == expected,
               projective_matrices=len(good))
        U = [t for t in range(q) if math.gcd(1+rho*t, q) == 1]
        record(f'torsor_action_Z{q}_rho{rho}',
               all(sorted((t+v+rho*t*v) % q for t in U) == U for v in U))


def binary_subspaces(D):
    spaces = {frozenset([0])}
    frontier = list(spaces)
    while frontier:
        W = frontier.pop()
        for v in range(1 << D):
            if v not in W:
                Z = W | frozenset(x ^ v for x in W)
                if Z not in spaces:
                    spaces.add(Z)
                    frontier.append(Z)
    return spaces


def image_binary(R, x):
    D = R.rows
    return sum((sum(int(R[i, j]) * ((x >> j) & 1) for j in range(D)) % 2) << i
               for i in range(D))


space_counts = []
for n in [2, 3]:
    D = n + 2
    all_spaces = binary_subspaces(D)
    for b in product(range(2), repeat=n):
        H, Rs = chain([0]*(n+1), b)
        # Images of all vectors are constructed before classification.
        maps = [{x: image_binary(R, x) for x in range(1 << D)} for R in Rs]
        stable = {W for W in all_spaces if all(all(f[x] in W for x in W) for f in maps)}
        common = frozenset(x for x in range(1 << D) if all(f[x] == x for f in maps))
        V = frozenset(x for x in range(1 << D) if not (x & 1))
        predicted = {frozenset([0]), common, V, frozenset(range(1 << D))}
        for i in range(n):
            if not b[i]:
                predicted.add(frozenset(x for x in range(1 << D) if x % (1 << (i+2)) == 0))
                predicted.add(frozenset(x for x in range(1 << D)
                    if all(sum(int(H[j,k])*((x >> k)&1) for k in range(D)) % 2 == 0
                           for j in range(i+1))))
        z = b.count(0)
        nu = sum((i == 0 or b[i-1] == 0) and (i == n or b[i] == 0) for i in range(n+1))
        no_hyper = not any(W < V and len(W) == 1 << n for W in stable)
        prefix = bool(b[0]) and (bool(b[1]) or bool(b[0]))
        record(f'exhaustive_binary_flag_n{n}_b{b}', stable == predicted
               and len(stable) == 4+2*z-nu and no_hyper == prefix,
               all_subspaces=len(all_spaces), invariant_subspaces=len(stable))
        if n == 2 and b == (0, 0):
            expected = {frozenset(range(0, 16, 1 << j)) for j in range(5)}
            record('source081_endpoint_counterexample', stable == expected and len(stable) == 5)
        space_counts.append(len(all_spaces))

h, x, y, t, b = s.symbols('h x y t b')
F = x*x-b*x*y+b*y*y-h*x
substituted = F.subs({h:(1+(4-b)*t)*h, x:x+2*t*h, y:y+t*h}, simultaneous=True)
record('two_generator_quadratic_displacement',
       s.expand(substituted-F+t*(2+(4-b)*t)*h*h) == 0)
eps = s.symbols('eps')
record('mu2_infinitesimal_characteristic_two',
       s.Poly((1+eps)**2-1, eps, modulus=2).rem(s.Poly(eps**2, eps, modulus=2)).is_zero)

H = 3*s.eye(3)-s.ones(3)
Rs = [s.eye(3)-s.eye(3)[:,i]*H[i,:] for i in range(3)]
record('affine_A2_relations_radical', all(R*R == s.eye(3) for R in Rs)
       and all((Rs[i]*Rs[j])**3 == s.eye(3) for i in range(3) for j in range(3) if i != j)
       and H.rank() == 2 and H*s.ones(3,1) == s.zeros(3,1))
record('affine_A2_scalar_commutant', s.Matrix(commute_equations(Rs)).rank() == 8)

root = Path(__file__).resolve().parents[1]
chapter = root/'chapters/075_reflection_centralizers.tex'
result = {'unit':'075', 'reader':'quadratic_writer',
          'main_sha256':hashlib.sha256(chapter.read_bytes()).hexdigest(),
          'status':'PASS', 'checks':checks, 'check_count':len(checks),
          'exhaustively_tested_binary_subspaces':sum(space_counts),
          'scope':'Fresh certificate; no writer verification code imported.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k != 'checks'}, indent=2))
