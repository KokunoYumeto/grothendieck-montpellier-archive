"""Exact characteristic-two identities for the independent surface reconstruction."""
import json
from pathlib import Path
from datetime import datetime, timezone
import sympy as s

a,b,c,d,t = s.symbols('a b c d t')
F = b**2 + (t**5+t**2*a**2)*b+a**5
G = d**2+(c**4+t**3+t**4*c**2)*d+t*c**5+t**2*c**7+t**4*c**6+t**6*c**5
aa=c**2+t**2*c
bb=t**2*d+c**5
cc=c+t**2
dd=d+c**4+t**6*c+t**8
zero=lambda f: s.Poly(s.expand(f),c,d,t,modulus=2).is_zero
checks={
    'pullback_F_equals_t4G':zero(F.subs({a:aa,b:bb}, simultaneous=True)-t**4*G),
    'involution_preserves_G':zero(G.subs({c:cc,d:dd}, simultaneous=True)-G),
    'involution_square_c':zero(cc.subs({c:cc,d:dd}, simultaneous=True)-c),
    'involution_square_d':zero(dd.subs({c:cc,d:dd}, simultaneous=True)-d),
    'invariant_a':zero(aa.subs({c:cc,d:dd}, simultaneous=True)-aa),
    'invariant_b':zero(bb.subs({c:cc,d:dd}, simultaneous=True)-bb),
    'G_t_equals_b':zero(s.diff(G,t)-bb),
    'G_d':zero(s.diff(G,d)-(c**4+t**3+t**4*c**2)),
    'G_c':zero(s.diff(G,c)-c**4*(t+t**2*c**2+t**6)),
}
assert all(checks.values()),checks
out={'checked_utc':datetime.now(timezone.utc).isoformat(),
     'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
     'method':'Exact symbolic polynomial arithmetic in F_2[c,d,t]; no numerical sampling.',
     'checks':checks}
dest=Path(__file__).resolve().parents[1]/'records/C6_fierce_surface_computation.json'
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
