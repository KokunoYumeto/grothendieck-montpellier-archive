"""Independent audit computations for unit074; no writer script is imported.

These are finite algebraic checks, supplemental to the direct proof/source audit.
They do not certify representability, descent, or all possible ranks.
"""
from pathlib import Path
import json
import sympy as s

checks = []


def record(name, condition, scope):
    assert condition, name
    checks.append({"check": name, "scope": scope, "result": "PASS"})


def zero(matrix):
    return all(s.expand(x) == 0 for x in matrix)


def gallery(m):
    """Construct from images of vertices, independently of outer-product code."""
    basis = s.eye(m + 1)
    parameters = s.symbols(f'a0:{m-1}')
    generators = []
    for i in range(m):
        columns = []
        for j in range(m + 1):
            if j < i:
                col = basis[:, j]
            elif j == i:
                col = basis[:, i + 1]
            elif j == i + 1:
                col = basis[:, i]
            else:
                col = basis[:, j] + (1 + parameters[i]) * (basis[:, i + 1] - basis[:, i])
            columns.append(col)
        generators.append(s.Matrix.hstack(*columns))
    return basis, parameters, generators


for m in range(2, 7):
    basis, parameters, generators = gallery(m)
    I = s.eye(m + 1)
    record(f'gallery involutions rank {m}', all(zero(g*g-I) for g in generators), 'symbolic polynomial coefficients')
    record(f'distant commutation rank {m}', all(zero(generators[i]*generators[j]-generators[j]*generators[i]) for i in range(m) for j in range(i+2,m)), 'all nonadjacent pairs')
    record(f'affine hyperplane rank {m}', all(zero(s.ones(1,m+1)*g-s.ones(1,m+1)) for g in generators), 'sum of homogeneous coordinates preserved')
    for i in range(m - 1):
        T = generators[i]*generators[i+1]
        D = s.Matrix.hstack(basis[:,i+1]-basis[:,i],basis[:,i+2]-basis[:,i+1])
        B = s.Matrix([[parameters[i]+1,-parameters[i]-2],[1,-1]])
        record(f'adjacent trace block rank {m}, edge {i}', zero(T*D-D*B) and s.expand(B.det()) == 1 and B.trace() == parameters[i], 'direct matrix intertwiner')

U = s.symbols('U')
S = {-1:s.Integer(0),0:s.Integer(1)}
for j in range(1,9):
    S[j] = s.expand(U*S[j-1]-S[j-2])

# The full affine map includes the constant translation. The gcd of all
# entries detects whether the scheme ideal is exactly the claimed principal
# ideal, not just whether the displayed polynomial is sufficient over fields.
M = s.Matrix([[U,-1,1],[1,0,0],[0,0,1]])
for N in range(3,14):
    k = N//2
    F = S[k-1] if N%2 == 0 else s.expand(S[k]+S[k-1])
    entries = [s.expand(x) for x in M**N-s.eye(3) if x != 0]
    quotients = [s.div(x,F,U) for x in entries]
    integral = all(rem == 0 and s.Poly(q,U).domain.is_ZZ for q,rem in quotients)
    ideal = s.groebner(entries,U,domain=s.ZZ)
    record(f'full affine order ideal N={N}', integral and len(ideal.polys)==1 and ideal.polys[0].as_expr()==F, 'Groebner basis over Z, including translation')

A = s.Matrix([[1,0,0],[2,-1,1],[0,0,1]])
B = s.Matrix([[1,0,0],[0,1,0],[0,1,-1]])
v = s.Matrix([1,0,0])
frame = s.Matrix.hstack(v,A*v,B*A*v)
record('nonunit gallery determinant', A*A == s.eye(3) and B*B == s.eye(3) and frame.det()==4, 'integral counterexample to independence implies basis')
record('nonunit gallery collapses at two', all(int(x)%2==0 for x in frame[:,1]-frame[:,0]) and all(int(x)%2==0 for x in frame[:,2]-frame[:,0]), 'all three columns coincide modulo two')

t = s.symbols('t')
P = t*t+t-1
red = lambda x:s.rem(s.expand(x),P,t)
R0 = s.Matrix([[-1,-1,-1,1],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
R1 = s.Matrix([[0,1,-1-t,0],[1,0,1+t,0],[0,0,1,0],[0,0,0,1]])
R2 = s.Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
Q0 = s.Matrix([-t,1,1,1])
Q1,Q2 = R0*Q0,R1*R0*Q0
Q3 = R2*Q2
record('golden second pin fixed parabolic', zero(R1*Q0-Q0) and zero(R2*Q0-Q0), 'exact polynomial identity')
record('golden gallery scale', all(red(x)==0 for j,Q in enumerate([Q1,Q2,Q3]) for x in Q-Q0-(2*t-1)*s.eye(4)[:,j]), 'Z[t]/(t^2+t-1)')
record('golden scale is unit', red((2*t-1)*(2*(-1-t)-1)) == -1, 'norm equals minus one')
H = s.diag(2*t-1,2*t-1,2*t-1,1)
H[:3,3] = Q0[:3,0]
record('second pin homothety centralizes generators', all(red(x)==0 for R in [R0,R1,R2] for x in H*R-R*H), 'all three full affine matrices')

# A concrete even-index characteristic-two kernel model with nondegenerate
# polar form: q=x*y+z*w, pi=(1,1,0,0), ell=x+y. Exhaustively solve the
# marked identity-on-V conditions among every matrix I+a*ell.
from itertools import product
pts = list(product(range(2),repeat=4))
pi = (1,1,0,0)
ell = lambda x:(x[0]+x[1])%2
q = lambda x:(x[0]*x[1]+x[2]*x[3])%2
kernel = []
for a in pts:
    transform = lambda x:tuple((x[i]+ell(x)*a[i])%2 for i in range(4))
    if transform(pi)==pi and all(ell(transform(x))==ell(x) and q(transform(x))==q(x) for x in pts):
        kernel.append(a)
record('even characteristic-two marked kernel', set(kernel)=={(0,0,0,0),pi}, 'exhaustive all sixteen rank-one candidates over F2; exceptional map swaps x,y')

# Exhaustive two-dimensional fibres establish the small-field step needed
# in the local pin argument, including the otherwise delicate F_2 case.
for p in [2,3,5,7]:
    vectors = [(x,y) for x in range(p) for y in range(p)]
    lines = [{((a*x)%p,(a*y)%p) for a in range(p)} for x,y in vectors if (x,y)!=(0,0)]
    lines = list({frozenset(L) for L in lines})
    record(f'two excluded lines over F_{p}', all(any(v not in L and v not in M for v in vectors) for L in lines for M in lines), 'all ordered pairs of projective lines')

result = {"unit":"074","auditor":"quadratic_writer","checks":checks,"passed":len(checks),"limitations":"Finite algebraic checks supplement the separately recorded direct proof/source audit; no general proof is inferred from sampled ranks."}
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({"unit":"074","passed":len(checks),"report":str(out)}))
