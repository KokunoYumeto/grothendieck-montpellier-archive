"""Post-exposure check of the source70/71 criterion; not a cold fixation.
Inputs are the independently constructed partial sections in our own certificate.
"""
from pathlib import Path
from itertools import combinations
from datetime import datetime,timezone
import json,hashlib

p=Path(__file__).resolve().parent
start=datetime.now(timezone.utc).isoformat()
d=json.loads((p/'strict_certificate.json').read_text())
v=[frozenset(map(tuple,a)) for a in d['vertices']]
support=[frozenset(i for i,x in a) for a in v]
def edge(i,j):
    if i==j:return False
    return not bool(v[i]&v[j]) if support[i]==support[j] else bool(v[i]&v[j])
adj=[frozenset(j for j in range(27) if edge(i,j)) for i in range(27)]
universe=frozenset(range(27));X=frozenset(d['grid']);outside=universe-X
triads=[frozenset(t) for t in combinations(range(27),3)
        if all(not edge(a,b) for a,b in combinations(t,2))]
assert len(triads)==720
linked={t:{u for u in triads if not t&u and all(not edge(a,b) for a in t for b in u)}
        for t in triads}
assert all(len(u)==2 for u in linked.values())
cycles=[];seen=set();cycleof={}
for t in triads:
    if t in seen:continue
    todo=[t];component=set()
    while todo:
        u=todo.pop()
        if u in component:continue
        component.add(u);todo.extend(linked[u]-component)
    assert len(component)==6
    seen|=component;cycles.append(component)
    for u in component:cycleof[u]=component
assert len(cycles)==120
completion={t:t|{a for a in universe-t if len(adj[a]&t)==2} for t in triads}
assert all(len(g)==9 for g in completion.values())
weak={t for t in triads if completion[t]<=outside}
strong={t for t in triads if all(u<=outside for u in cycleof[t])}
complementary={frozenset(t) for t in d['complementary_triads']}
shadow_fibres={frozenset(int(v) for v,s in d['shadows'].items() if s==t)
               for t in d['X_triads']}
assert len(weak)==12 and len(strong)==6
assert strong==complementary
assert weak-strong==shadow_fibres
opposed={t:frozenset(a for a in universe-t if all(edge(a,b) for b in t))
         for t in weak-strong}
assert all(len(u)==3 and u<=X for u in opposed.values())
finish=datetime.now(timezone.utc).isoformat()
report={'scope':'Post-root/source-exposure exact targeted criterion check; not backdated into independent proof.',
        'start_utc':start,'finish_utc':finish,'all_assertions_passed':True,
        'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'triads':len(triads),'linked_cycles':len(cycles),
        'weak_test_count':len(weak),'strong_test_count':len(strong),
        'weak_only_triads':[sorted(t) for t in sorted(weak-strong,key=lambda t:sorted(t))],
        'their_opposed_triads_inside_X':[sorted(opposed[t]) for t in sorted(opposed,key=lambda t:sorted(t))]}
(p/'targeted_criterion_check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
