"""Independent exact check of the bounded Wolpert v1 normalization issue."""
from pathlib import Path
import json
import sympy as s

z,w,t,a=s.symbols('z w t a')
pi=s.pi
f=a*z*w
fzw=s.diff(f,z,w).subs({z:0,w:0})
laurent=4*a*t
direct=s.simplify(-pi*laurent/t)
printed=s.simplify(-pi*fzw)
assert direct==-4*pi*a and printed==-pi*a
frame_coefficient=-1/(4*pi)
frame_direct=s.simplify(direct.subs(a,frame_coefficient))
frame_printed=s.simplify(printed.subs(a,frame_coefficient))
assert frame_direct==1 and frame_printed==s.Rational(1,4)
alpha,beta=s.symbols('alpha beta',nonzero=True)
normal_ratio=s.simplify((-4*pi*a/(alpha*beta))/(-4*pi*a))
assert normal_ratio==1/(alpha*beta)
out=dict(source='arXiv:1204.3680v1',source_sha256='f47f8462b79642093a99ce22541fc81ca9276a349c8769f9bcc948dd5dcc6cbb',
    status='Independent confirmation of a bounded internal normalization discrepancy',
    local_coefficient=str(f),definition2_lemma4=str(direct),identity_theorem16=str(printed),
    second_frame_lemma6_9={'coefficient_at_node':str(frame_coefficient),'direct_pairing':str(frame_direct),'printed_identity_pairing':str(frame_printed)},
    normal_cocycle=str(normal_ratio),all_checks_pass=True,
    scope='Only the identity specialization is certified. No blanket corrected formula or claim about other versions. Chapters 025 and 026 use the independently verified normal cocycle, which is unaffected.')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
