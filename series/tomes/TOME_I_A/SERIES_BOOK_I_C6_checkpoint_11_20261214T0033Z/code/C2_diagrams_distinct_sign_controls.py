"""Definition-based finite controls for the two actual Hom total signs.

These checks test integer signs directly from the displayed total/Hom
differentials. They do not certify any unbounded exactness assertion.
"""
from pathlib import Path
import datetime,json
R=Path(__file__).resolve().parents[1]
def e(n):return -1 if n%2 else 1
tests=0;fail=[]
for n in range(11):
 for p in range(-5,6):
  for a in range(-5,6):
   d=a+n
   actual=[-e(d)*e(n),-e(d)*e(n+1),
           -e(d)*e(n*(p+1))*e(n*p),
           e(n*p)*e(p+a)*e((n+1)*p)]
   expected=[-e(a),e(a),-e(a),e(a)]
   for k,(x,y) in enumerate(zip(actual,expected)):
    tests+=1
    if x!=y:fail.append({'n':n,'p':p,'a':a,'identity':k,'actual':x,'expected':y})
out={'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_a',
 'tests':tests,'failures':fail,
 'ranges':{'cosimplicial_n':[0,10],'source_cochain_p':[-5,5],'internal_Hom_a':[-5,5]},
 'identities':['first Hom internal source sign','first Hom cosimplicial sign','second Hom internal sign after (-1)^(np)','second Hom cosimplicial sign after (-1)^(np)'],
 'scope_limit':'Finite direct evaluations of the actual defining parity formulas; not a proof of unbounded convergence, existence or category equivalence.'}
(R/'records/C2_INTEGRATION/DIAGRAMS_DISTINCT_SIGN_CONTROLS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
assert not fail
