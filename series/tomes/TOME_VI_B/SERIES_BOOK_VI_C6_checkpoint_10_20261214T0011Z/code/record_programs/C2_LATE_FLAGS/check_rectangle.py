"""Check the four over-comma rows in par:sa42-rectangle, including initial-object claims."""
import itertools,datetime
print(datetime.datetime.now(datetime.timezone.utc))
points=['0','1','2','p','q','r']
def le(x,y,reverse=True):
    v=lambda x:(points.index(x)//3)*(1 if reverse else -1)
    return points.index(x)%3>=points.index(y)%3 and v(x)>=v(y)
def cosieve(a,b,reverse=True):return all(y in a for x in a for y in b if le(x,y,reverse))
u,up,v='012p','01pq','012pq'
assert cosieve(u,v) and cosieve(up,v)
assert not cosieve(u,v,False)
print('The unreversed verticals have 1→1-prime leaving U.')
cases=[('02p',u),('02pr','012pqr'),('12q',v),('12qr','012pqr')]
found=[]
for a,b in cases:
    for z in b:
        if z in a:continue
        c=''.join(i for i in a if le(i,z))
        initial=''.join(x for x in c if all(le(x,y) for y in c))
        terminal=''.join(y for y in c if all(le(x,y) for x in c))
        found.append((c,initial,terminal))
        print(a,b,z,c,'initial',initial or 'none','terminal',terminal or 'none')
assert found==[('2','2','2'),('2r','r','2'),('r','r','r'),('12q','','1'),('q','q','q'),('12qr','r','1'),('qr','r','q')]
print('p, q, r denote primed 0, 1, 2. Seven commas, one with no initial object.')
