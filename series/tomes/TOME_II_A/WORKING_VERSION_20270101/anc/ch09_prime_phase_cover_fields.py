# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the field facts printed in the degree-17, 19 and 23 covers.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_phase_cover_fields.py    Needs: none (Python 3)
# Field facts printed in the degree-17, 19 and 23 covers.
def pmod(a,m):
    dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm: a^=m<<(a.bit_length()-1-dm)
    return a
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
    return r
def poly(bits): return sum(1<<i for i in bits)
p=poly([8,4,3,2,0])
x=2; sq={}
cur=x
for k in range(1,9):
    cur=pmod(pmul(cur,cur),p); sq[2**k]=cur
printed={16:poly([6,3,2]),32:poly([7,4,3,2,0]),64:poly([6,4,3,2,1,0]),128:poly([7,2,0]),256:poly([1])}
print("deg 17 successive squares as printed:",all(sq[k]==v for k,v in printed.items()))
# Euclid on p and X^16 + X
a,b=p,poly([16,1]); rems=[]
a,b=b,a
while b:
    r=pmod(a,b); rems.append(r); a,b=b,r
print("Euclidean remainders:",[bin(r) for r in rems[:-1]],"(printed X^5+X^2+1, X^2, 1)")
a14=1
for _ in range(14): a14=pmod(pmul(a14,2),p)
a15=pmod(pmul(a14,2),p)
print("alpha^14 = alpha^4+alpha+1:",a14==poly([4,1,0]),"; zeta = alpha^15 =",a15,"= alpha^5+alpha^2+alpha:",a15==poly([5,2,1]))
print("hex of p:",hex(p))
print("deg 19: 2^9 mod 19 =",pow(2,9,19),"(=-1:",pow(2,9,19)==18,"), 2^6 mod 19 =",pow(2,6,19),", 2^18 mod 19 =",pow(2,18,19))
print("deg 19: 3^3*7*19*73 =",27*7*19*73)
print("deg 23: 2^11-1 =",2**11-1,"=23*89:",23*89==2047,"; powers of two mod 23:",sorted({pow(2,k,23) for k in range(11)}))
g=poly([11,9,7,6,5,1,0]); gs=poly([11,10,6,5,4,2,0])
print("deg 23: g encoding",hex(g),"; g*g* = Phi_23:",pmul(g,gs)==(1<<23)-1)
print("tree bounds:",sum(8**j for j in range(7)),sum(9**j for j in range(8)),sum(11**j for j in range(8)))
print("deg 23 internal states 2..8:",sum(11**j for j in range(7)))
# final example: the 7x7 matrix (zeta^{rt})_{r in R0, t in J} kills the all-ones column
J=[0,1,5,6,7,9,11]; R0=[1,2,4,8,16,9,18]
def fmul(a,b): return pmod(pmul(a,b),g)
def fpow(a,e):
    r=1
    for _ in range(e): r=fmul(r,a)
    return r
z=2
print("deg 23 example: all rows sum to zero:",all((lambda r: __import__('functools').reduce(lambda s,t: s^fpow(z,(r*t)%23),J,0))(r)==0 for r in R0))
