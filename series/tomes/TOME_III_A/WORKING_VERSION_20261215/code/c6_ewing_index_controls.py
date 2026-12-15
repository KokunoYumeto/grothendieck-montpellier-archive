from fractions import Fraction as F

def matrix(p):
    m=(p-1)//2
    out=[]
    for j in range(1,m+1):
        row=[F(0) for _ in range(m)]
        for k in range(1,m+1):
            r=j*k%p
            sign=1 if r<=m else -1
            r=r if sign==1 else p-r
            row[r-1]+=F(sign*(2*k-p),p)
        out.append(row)
    return out

B=matrix(5)
assert B==[[F(-3,5),F(-1,5)],[F(1,5),F(-3,5)]]
det=B[0][0]*B[1][1]-B[0][1]*B[1][0]
assert det==F(2,5)
for coefficients,target in [((-2,-1),(1,1)),((-1,2),(1,-1))]:
    assert [sum(coefficients[i]*B[i][j] for i in range(2)) for j in range(2)]==list(target)
assert 5*abs(det)/2==1
assert F(2,5)*10==4 and F(1,10)*10==1
print('PASS p5: residue-derived B, determinant2/5, both lattice generators, true index1 versus printed4.')
B3=matrix(3)
assert B3==[[F(-1,3)]] and 3*abs(B3[0][0])==1 and 3*B3[0][0]==-1
print('PASS p3: signed determinant-1/3; true index1 versus signed expression-1.')
print('Exact rational diagnostics only; no general class-number computation or theorem review.')
