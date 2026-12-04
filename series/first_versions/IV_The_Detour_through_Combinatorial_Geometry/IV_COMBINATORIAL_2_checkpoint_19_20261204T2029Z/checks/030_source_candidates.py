"""Bounded source-only observations; no result here is inserted into unit030."""
from pathlib import Path
import hashlib,json
import sympy as s
z,zb=s.symbols('z zb');alpha=s.symbols('alpha',real=True)
phi=s.Integer(0);T=-s.diff(phi,z)**2/2+s.diff(phi,z,2)
assert s.diff(T,zb)==0
liouville=s.diff(phi,z,zb)-s.exp(phi)/2
assert liouville==-s.Rational(1,2)
# The explicit upper-half-plane formula and its claimed descended power.
printed=s.exp(-2*s.pi*s.I*alpha*z)
desired=s.exp(-s.I*alpha*z)
assert s.simplify(s.diff(printed,z)/printed)==-2*s.pi*s.I*alpha
assert s.simplify(s.diff(desired,z)/desired)==-s.I*alpha
assert s.simplify(printed.subs(z,z+1)/printed).subs(alpha,1)==1
# Monodromy e^(-i) is not1: its angle -1 is not an integer multiple of2pi.
assert s.pi>3
# Principal logarithm of2i has squared modulus log(2)^2+pi^2/4.
assert s.simplify(s.log(2*s.I)-s.log(2)-s.I*s.pi/2)==0
assert s.simplify(s.expand_complex(s.log(2*s.I)*s.conjugate(s.log(2*s.I)))-s.log(2)**2)==s.pi**2/4
sources=['external_sources/root_030/Firat2021v2.pdf','external_sources/root_030/GhoshGupta2025_published.pdf']
images=['tmp/030_primary/Firat2021v2_page08.png','tmp/030_primary/Firat2021v2_page10.png','tmp/030_primary/GhoshGupta2025_published_page15.png','tmp/030_primary/GhoshGupta2025_published_page18.png','tmp/030_primary/GhoshGupta2025_published_page20.png']
rows=[{'id':'030-Firat-holomorphic-converse','printed_page':7,'witness':'phi=0','holomorphic_stress':0,'Liouville_residual':'-1/2','scope':'Literal reverse implication lacks a curvature/normalization hypothesis; no claim that the actual normalized construction fails.'},{'id':'030-GhoshGupta-cusp-exponent','printed_page':4800,'witness':'alpha=1, w=exp(2*pi*i*z)','printed_deck_multiplier':1,'claimed_descended_model_multiplier':'exp(-i)','scope':'The displayed upper-half-plane exponential differs by factor2pi in its exponent from the next descended formula and angle convention. The subsequent Schwarzian agrees with the descended formula.'},{'id':'030-GhoshGupta-complex-length','printed_page':4805,'witness':'complex multiplier lambda=2i; real boundary length log2; grafting angle pi/2','squared_difference':'pi^2/4','scope':'Under the literal complex-logarithm meaning, |Log(lambda)| differs from the translation length |log|lambda||. This is a local wording/formula clarification, not a counterexample to the global grafting theorem.'}]
out={'status':'first-reader exact checks PASS; independent source confirmation pending','date':'2026-12-04','reader':'root','record_count':3,'records':rows,'sources':[{'path':p,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in sources],'images':[{'path':p,'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest(),'personally_viewed':True} for p in images]}
Path('book/checks/030_source_candidates.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'records':3},indent=2))
