"""Definitions-based finite control for the two C11 flag constructions."""
from itertools import combinations, product
from pathlib import Path
from datetime import datetime, timezone
import json
import argparse

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--executor",required=True,help="Actual actor running this control")
parser.add_argument("--exposure",required=True,help="Actual prior proof/source exposure for this execution")
execution=parser.parse_args()

def posets(n):
    pairs=list(combinations(range(n),2))
    for choices in product(range(3),repeat=len(pairs)):
        le={(x,x) for x in range(n)}
        for (a,b),c in zip(pairs,choices):
            if c==1:le.add((a,b))
            if c==2:le.add((b,a))
        if all((a,c) in le for a,b in le for x,c in le if b==x):yield le

def subsets(seq):
    for n in range(len(seq)+1):
        for s in combinations(seq,n):yield frozenset(s)

def check(n,le):
    point=lambda a:('p',a,a)
    cells=[point(a) for a in range(n)]+[('i',a,b) for a,b in sorted(le) if a!=b]
    past={x:{x,point(x[1]),point(x[2])} for x in cells}
    pos=lambda x,y:x!=y and (x[2],y[1]) in le
    primitive=lambda x,y:pos(x,y) or pos(y,x)
    compatible=lambda x,y:all(primitive(u,v) for u in past[x]-past[y] for v in past[y]-past[x])
    refine=lambda x,y:(y[1],x[1]) in le and (x[2],y[2]) in le
    internal=lambda x,y:refine(x,y) and (x==y or not(x[0]=='p' and x in past[y]))
    for x,y,z in product(cells,repeat=3):
        assert not(pos(x,y) and pos(y,z)) or pos(x,z)
    for x,y in product(cells,repeat=2):
        assert compatible(x,y)==(x==y or primitive(x,y))
        if refine(x,y):
            carriers=[z for z in past[y] if refine(x,z)]
            least=[z for z in carriers if all(z in past[w] for w in carriers)]
            assert len(least)==1
            assert internal(x,y)==(least[0]==y)
        if primitive(x,y):
            for u in cells:
                for v in cells:
                    assert not(internal(u,x) and internal(v,y)) or primitive(u,v)
    faces={frozenset([x[1],x[2]]) for x in cells}
    assert len(faces)==len(cells)
    for x,y in product(cells,repeat=2):
        assert (x in past[y])==(frozenset([x[1],x[2]])<=frozenset([y[1],y[2]]))
    pre=fig=0
    for C in subsets(cells):
        clique=all(compatible(x,y) for x,y in combinations(C,2))
        chain=all(primitive(x,y) for x,y in combinations(C,2))
        assert clique==chain
        incidence_closed=all(past[x]<=C for x in C)
        endpoints_closed=all(point(x[1]) in C and point(x[2]) in C for x in C if x[0]=='i')
        assert incidence_closed==endpoints_closed
        if clique:
            pre+=1;fig+=incidence_closed
            closure=set(C)
            for x in C:closure.update(past[x])
            assert all(compatible(x,y) for x,y in combinations(closure,2))
    graph_dim=-1 if not cells else (1 if len(cells)>n else 0)
    ordinary_flags=[s for s in subsets(list(range(n))) if s and all((a,b) in le or (b,a) in le for a,b in combinations(s,2))]
    order_dim=max((len(s)-1 for s in ordinary_flags),default=-1)
    return {'cells':len(cells),'prefigures_including_empty':pre,'figures_including_empty':fig,
            'incidence_graph_dimension':graph_dim,'ordinary_nonempty_flags':len(ordinary_flags),
            'ordinary_order_complex_dimension':order_dim}

started=datetime.now(timezone.utc).isoformat();counts={};examples={};total=0
for n in range(5):
    count=0
    for le in posets(n):
        q=check(n,le);count+=1;total+=1
        if n<=1:examples[f'cardinality_{n}']=q
        if n==3 and le=={(a,b) for a in range(3) for b in range(3) if a<=b}:examples['three_chain']=q
        if n==3 and le=={(a,a) for a in range(3)}:examples['three_antichain']=q
    counts[str(n)]=count
assert examples['cardinality_0']['incidence_graph_dimension']==-1
assert examples['cardinality_1']['incidence_graph_dimension']==0
assert examples['three_antichain']['incidence_graph_dimension']==0
assert examples['three_chain']['cells']==6 and examples['three_chain']['ordinary_nonempty_flags']==7
assert examples['three_chain']['incidence_graph_dimension']==1 and examples['three_chain']['ordinary_order_complex_dimension']==2
output={'program_author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root/continuation_constraints',
        'executor':execution.executor,'exposure':execution.exposure,
        'original_definition_run':{'executor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root/continuation_constraints','started_utc':'2026-12-13T16:58:36.022570+00:00','completed_utc':'2026-12-13T16:58:36.750809+00:00','exposure':'Selected primary definitions and p6 refinement argument; parent conclusion/case-list/three-chain messages disclosed; before primary p7, supplied C11 proof or full root note were opened.'},
        'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
        'scope':'All labelled posets on0--4 elements; compatibility computed independently from exclusive incidence pasts; all cell subsets tested for prefigure/figure equivalence and endpoint closure. Infinite-poset statements are proved in the note, not claimed from this finite test.',
        'posets_by_cardinality':counts,'total_posets':total,'examples':examples,'all_assertions_passed':True,
        'negative_controls':{'exact_dimension_one_for_all_posets_rejected':True,'order_complex_equal_to_incidence_graph_for_three_chain_rejected':True}}
Path(__file__).with_name('c11_control_results.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:v for k,v in output.items() if k not in ['scope','program_author']},indent=2))
