#!/usr/bin/env python3
"""Small matrix certificates for zero or even squares in B581.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
Source-exposed: the old B581 proof and its dispositions were read.
Root previously mentioned matrix-valued primitives, but its implementation
and CP2 proof have not been read. The matrix equation is re-derived in
work_notes/four_by_four_cp2_derivation.md. No old certificate is input.

We put C_n=L alpha_n beta_n^t L+X_n, with X zero on band and identity,
and P(m,n,p)=beta_m^t C_n alpha_p. Exact matrix equations then give
delta P=u_L^2 over Q or modulo2. A modulo2 solution lifts to an integral
identity u_L^2-delta P=2v, with v an integral4-cocycle.
"""
from fractions import Fraction
from itertools import product
from math import gcd,isqrt,lcm
from pathlib import Path
from time import monotonic
import json,sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'c6_rank_two'))
from recover_rank_two_hulls import augmentation

PRIME=2147483647


def reconstruction(value):
    if not value:return Fraction(0)
    bound=isqrt(PRIME//2)
    r0,r1=PRIME,value;b0,b1=0,1
    while abs(r1)>bound:
        quotient=r0//r1
        r0,r1=r1,r0-quotient*r1
        b0,b1=b1,b0-quotient*b1
    assert b1 and abs(b1)<=bound and gcd(r1,b1)==1
    answer=Fraction(r1,b1)
    assert (answer.numerator-value*answer.denominator)%PRIME==0
    return answer


class Problem:
    def __init__(self,h):
        self.h=h
        self.actors=[tuple(map(tuple,a)) for a in h['actors_band_first']]
        self.table=h['table_band_first'];self.identity=h['identity']
        self.letters=[a for a in range(16,len(self.actors)) if a!=self.identity]
        self.index={a:i for i,a in enumerate(self.letters)}
        self.variables=9*len(self.letters)
        vector=h['balanced_form']
        self.L=[vector[3*i:3*i+3] for i in range(3)]
        self.A=[augmentation(a[0]) for a in self.actors]
        self.B=[augmentation(a[1]) for a in self.actors]
        self.alpha=[[int(a[0][0]==i) for i in (1,2,3)] for a in self.actors]
        self.beta=[[int(a[1][0]==i) for i in (1,2,3)] for a in self.actors]

    def rows(self):
        L=self.L
        for n,p in product(self.letters,repeat=2):
            a,b=self.A[n],self.B[p]
            row_displacement=[sum(a[i][j]*self.alpha[p][j] for j in range(3)) for i in range(3)]
            col_displacement=[sum(b[i][j]*self.beta[n][j] for j in range(3)) for i in range(3)]
            left=[sum(L[i][k]*row_displacement[k] for k in range(3)) for i in range(3)]
            right=[sum(col_displacement[k]*L[k][j] for k in range(3)) for j in range(3)]
            for i,j in product(range(3),repeat=2):
                row={}
                def add(actor,k,l,value):
                    if not value or actor not in self.index:return
                    at=9*self.index[actor]+3*k+l
                    row[at]=row.get(at,0)+value
                    if not row[at]:del row[at]
                add(self.table[n][p],i,j,1)
                for k in range(3):
                    add(p,k,j,-self.B[n][k][i])
                    add(n,i,k,-self.A[p][k][j])
                yield row,-left[i]*right[j],(n,p,i,j)

    def solve_binary(self):
        pivots={};rhs_bit=1<<self.variables
        for row,rhs,position in self.rows():
            bits=sum(1<<j for j,x in row.items() if x%2)
            if rhs%2:bits|=rhs_bit
            while bits&(rhs_bit-1):
                pivot=(bits&-bits).bit_length()-1
                if pivot not in pivots:
                    pivots[pivot]=bits;break
                bits^=pivots[pivot]
            if bits==rhs_bit:
                return {'consistent':False,'first_inconsistent_equation':position}
        solution=0
        for pivot,bits in sorted(pivots.items(),reverse=True):
            value=int(bool(bits&rhs_bit))^((bits&solution).bit_count()%2)
            if value:solution|=1<<pivot
        return {'consistent':True,'rank':len(pivots),
                'values':[int(bool(solution&(1<<i))) for i in range(self.variables)]}

    def solve_rational(self):
        pivots={}
        for raw,rhs,position in self.rows():
            row={j:x%PRIME for j,x in raw.items() if x%PRIME};rhs%=PRIME
            while row:
                pivot=min(row)
                if pivot not in pivots:
                    inverse=pow(row[pivot],-1,PRIME)
                    pivots[pivot]=({j:x*inverse%PRIME for j,x in row.items()},rhs*inverse%PRIME)
                    break
                other,value=pivots[pivot];scale=row[pivot]
                for j,x in other.items():
                    v=(row.get(j,0)-scale*x)%PRIME
                    if v:row[j]=v
                    else:row.pop(j,None)
                rhs=(rhs-scale*value)%PRIME
            if not row and rhs:
                return {'consistent':False,'first_inconsistent_equation':position}
        solution=[0]*self.variables
        for pivot,(row,rhs) in sorted(pivots.items(),reverse=True):
            solution[pivot]=(rhs-sum(x*solution[j] for j,x in row.items() if j!=pivot))%PRIME
        rational=[reconstruction(x) for x in solution]
        denominator=lcm(*(x.denominator for x in rational))
        return {'consistent':True,'rank':len(pivots),'denominator':denominator,
                'values':[int(x*denominator) for x in rational]}

    def verify(self,solution,modulus):
        denominator=solution.get('denominator',1)
        L=self.L;C=[]
        for n in range(len(self.actors)):
            left=[sum(L[i][k]*self.alpha[n][k] for k in range(3)) for i in range(3)]
            right=[sum(self.beta[n][k]*L[k][j] for k in range(3)) for j in range(3)]
            c=[[denominator*left[i]*right[j] for j in range(3)] for i in range(3)]
            if n in self.index:
                offset=9*self.index[n]
                for i,j in product(range(3),repeat=2):c[i][j]+=solution['values'][offset+3*i+j]
            C.append(c)
        assert not any(x for row in C[self.identity] for x in row)
        checked=0
        for n,p in product(range(len(self.actors)),repeat=2):
            left=[sum(L[i][k]*self.alpha[n][k] for k in range(3)) for i in range(3)]
            right=[sum(self.beta[p][k]*L[k][j] for k in range(3)) for j in range(3)]
            for i,j in product(range(3),repeat=2):
                residual=(C[self.table[n][p]][i][j]
                          -sum(self.B[n][k][i]*C[p][k][j] for k in range(3))
                          -sum(C[n][i][k]*self.A[p][k][j] for k in range(3))
                          -denominator*left[i]*right[j])
                assert (residual%modulus==0 if modulus else residual==0),(self.h['orbit'],n,p,i,j,residual)
                checked+=1
        return {'outside_indices':self.letters,'correction_coefficients':solution['values'],
                'denominator':denominator,'matrix_equations_checked':checked,
                'maximum_absolute_correction':max(map(abs,solution['values']),default=0),
                'all_matrix_equations_hold':True}


def main():
    start=monotonic()
    data=json.loads((HERE/'h4_results.json').read_text());assert data['complete']
    output={'scope':'Explicit matrix cochains on every remaining positive-H4 hull outside the allowed targets',
            'source_exposure':'Old B581proof read, expected zero/even dispositions known; no old certificate or root implementation input',
            'hulls':[],'complete':False}
    for h in data['hulls']:
        if not h['H2_H4_F5'][2]:continue
        problem=Problem(h)
        binary=problem.solve_binary()
        item={'orbit':h['orbit'],'order':h['order'],'binary_system_consistent':binary['consistent']}
        if binary['consistent']:
            item['conclusion']='integral square divisible by2 in cohomology'
            item.update(problem.verify(binary,2))
        else:
            rational=problem.solve_rational()
            item['rational_system_consistent']=rational['consistent']
            if rational['consistent']:
                item['conclusion']='rational square zero'
                item.update(problem.verify(rational,None))
            else:item['conclusion']='restricted matrix ansatz unresolved'
        output['hulls'].append(item)
        output['seconds']=round(monotonic()-start,3)
        (HERE/'matrix_primitives.json').write_text(json.dumps(output,indent=2)+'\n')
        print(h['orbit'],item['conclusion'],item.get('denominator'),item.get('maximum_absolute_correction'),flush=True)
    output['complete']=True
    (HERE/'matrix_primitives.json').write_text(json.dumps(output,indent=2)+'\n')
    print('seconds',output['seconds'],flush=True)


if __name__=='__main__':main()
