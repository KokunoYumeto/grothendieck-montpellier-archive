"""Exact independent-of-layout calculations for the two ribbon examples."""
from pathlib import Path
import itertools,json

def cycles(p):
    seen=set(); out=[]
    for x in sorted(p):
        if x in seen:continue
        c=[];y=x
        while y not in seen:
            seen.add(y);c.append(y);y=p[y]
        if y!=x:raise AssertionError('not a permutation')
        out.append(c)
    return out

def cyclic(seq):return {x:seq[(i+1)%len(seq)] for i,x in enumerate(seq)}

tau={1:2,2:1,3:4,4:3}
results=[]
for name,order,expected in [('grouped',(1,2,3,4),0),('alternating',(1,3,2,4),1)]:
    sigma=cyclic(order);phi={x:sigma[tau[x]] for x in tau}
    faces=cycles(phi);chi=1-2;genus=(2-len(faces)-chi)//2
    assert genus==expected
    results.append({'name':name,'rotation':list(order),'boundary_cycles':faces,'vertices':1,'edges':2,'boundary_count':len(faces),'genus':genus})
all_orders=[]
for tail in itertools.permutations((2,3,4)):
    sigma=cyclic((1,)+tail);phi={x:sigma[tau[x]] for x in tau};b=len(cycles(phi));g=(3-b)//2
    assert b in (1,3) and b==3-2*g
    all_orders.append({'rotation':[1,*tail],'boundary_count':b,'genus':g})
assert sum(r['genus']==1 for r in all_orders)==2
# Piece Euler characteristics are additive across circle seams.
gluings=[]
for label,ng,nm,seams,piece_genera,punctures,expected in [
 ('two annuli',1,1,2,[0,0],[0,0],1),
 ('pants and three disks',1,3,3,[0,0,0,0],[0,0,0,0],0),
 ('pants and one pants',1,1,3,[0,0],[0,0],2),
 ('punctured torus and disk',1,1,1,[1,0],[0,0],1),
 ('annulus and twice punctured disk pieces',1,2,2,[0,0,0],[0,1,1],0)]:
    cycle_rank=seams-(ng+nm)+1
    genus=sum(piece_genera)+cycle_rank
    assert genus==expected
    chi=2*(ng+nm)-2*sum(piece_genera)-sum(punctures)-2*seams
    assert chi==2-2*genus-sum(punctures)
    gluings.append({'name':label,'piece_genera':piece_genera,'seams':seams,'gluing_cycle_rank':cycle_rank,'genus':genus,'punctures':sum(punctures),'euler_characteristic':chi})
record={'status':'pass','bouquets':results,'all_six_rotations':all_orders,'gluing_examples':gluings}
path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
