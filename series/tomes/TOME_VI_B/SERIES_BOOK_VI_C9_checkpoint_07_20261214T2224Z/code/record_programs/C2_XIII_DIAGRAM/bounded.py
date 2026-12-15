from itertools import product
P=set(product((0,1),repeat=2))
def mul(x,y):return (x[0]*y[0],(x[0]*y[1]+x[1]*y[0])%2)
e=(0,1)
z=(0,0)
ker={x for x in P if mul(e,x)==z}
im={mul(e,x) for x in P}
assert ker==im=={z,e} and mul(e,e)==z
assert {mul((1,0),x) for x in P}==P
assert {x[0] for x in im}=={0}
assert all(mul(e,x)[0]*v==0 for x in P for v in (0,1))
print('kernel=image',sorted(ker),'identity image',len(P),'induced operators zero')
