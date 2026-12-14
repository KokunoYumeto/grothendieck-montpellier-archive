"""Literal actor products and exact finite-field two-sided bar witnesses.

The two-sided bar has C_d=W tensor (A/Q1)^tensor d tensor V,
where the two augmentation dimensions are inferred from the literal
transformation pairs, and A is the rectangular-band quotient. The
three-by-five wrappers below still use that shape; Bar itself also
supports the four-by-four calculation without repeating its method.
Only arithmetic in F5 is used for ranks; integer module identities give
d squared=0, so maximal rank sums also prove rational vanishing.
"""
from itertools import product
from flint import fmpz_mat

from classify import augmentation


def multiply(a,b):
    sigma,tau=a; alpha,beta=b
    return tuple(sigma[x] for x in alpha),tuple(beta[x] for x in tau)


def monoid(raw_actors):
    lex=[tuple(map(tuple,a)) for a in raw_actors]
    band=[((i,)*3,(j,)*5) for i in range(3) for j in range(5)]
    actors=band+[a for a in lex if a not in band]
    index={a:i for i,a in enumerate(actors)}
    table=[[index[multiply(a,b)] for b in actors] for a in actors]
    identity=index[((0,1,2),(0,1,2,3,4))]
    return actors,table,identity


def restricted(actors,table,subset):
    indices=list(range(15))+list(sorted(subset))
    inverse={a:i for i,a in enumerate(indices)}
    return [actors[a] for a in indices],[[inverse[table[a][b]] for b in indices] for a in indices]


class Bar:
    def __init__(self,actors,table):
        self.actors=actors
        self.table=table
        rows,columns=len(actors[0][0]),len(actors[0][1])
        self.vdim,self.wdim=rows-1,columns-1
        self.dimension=self.vdim*self.wdim
        self.band=rows*columns
        self.one=next(a for a,f in enumerate(actors)
                      if f==(tuple(range(rows)),tuple(range(columns))))
        self.letters=[a for a in range(self.band,len(actors)) if a!=self.one]
        self.q=len(self.letters)
        index={a:i for i,a in enumerate(self.letters)}
        self.products=[[index.get(table[a][b],-1) for b in self.letters] for a in self.letters]
        self.v=[augmentation(actors[a][0]) for a in self.letters]
        self.w=[augmentation(actors[a][1]) for a in self.letters]
        # Literal pair composition already proves associativity. Check the
        # two module identities and that every band element acts by zero.
        all_v=[augmentation(a[0]) for a in actors]
        all_w=[augmentation(a[1]) for a in actors]
        assert all(not any(x for row in all_v[a]+all_w[a] for x in row) for a in range(self.band))
        for a,b in product(range(len(actors)),repeat=2):
            assert actors[table[a][b]]==multiply(actors[a],actors[b])
            assert all(all_v[table[a][b]][i][j]==sum(all_v[a][i][k]*all_v[b][k][j] for k in range(self.vdim))
                       for i,j in product(range(self.vdim),repeat=2))
            assert all(all_w[table[a][b]][i][j]==sum(all_w[b][i][k]*all_w[a][k][j] for k in range(self.wdim))
                       for i,j in product(range(self.wdim),repeat=2))

    def columns(self,degree):
        q=self.q
        powers=[q**i for i in range(degree+1)]
        for j in range(self.wdim):
            for word in product(range(q),repeat=degree):
                encoded=sum(a*powers[degree-1-z] for z,a in enumerate(word))
                tail=encoded%powers[degree-1]
                prefix=encoded//q
                for i in range(self.vdim):
                    col={}
                    def add(at,value):
                        if value:
                            col[at]=col.get(at,0)+value
                            if not col[at]:del col[at]
                    for jj in range(self.wdim):
                        add((jj*powers[degree-1]+tail)*self.vdim+i,self.w[word[0]][jj][j])
                    for z in range(degree-1):
                        p=self.products[word[z]][word[z+1]]
                        if p<0:continue
                        new=word[:z]+(p,)+word[z+2:]
                        middle=sum(a*powers[degree-2-k] for k,a in enumerate(new))
                        add((j*powers[degree-1]+middle)*self.vdim+i,(-1)**(z+1))
                    for ii in range(self.vdim):
                        add((j*powers[degree-1]+prefix)*self.vdim+ii,(-1)**degree*self.v[word[-1]][ii][i])
                    yield col

    def h2_integral(self):
        a=fmpz_mat(self.dimension,self.dimension*self.q)
        for j,col in enumerate(self.columns(1)):
            for i,x in col.items():a[i,j]=x
        smith=a.snf()
        diagonal=[abs(int(smith[i,i])) for i in range(min(smith.nrows(),smith.ncols())) if smith[i,i]]
        return {'rank':self.dimension-len(diagonal),'torsion':[x for x in diagonal if x>1]}

    def rank_witness(self,degree,upper_bound=None):
        basis={};selected=[];processed=0
        for column,raw in enumerate(self.columns(degree)):
            processed=column+1
            vector={a:x%5 for a,x in raw.items() if x%5}
            while vector:
                pivot=max(vector);value=vector[pivot]
                if pivot not in basis:
                    inverse=pow(value,-1,5)
                    basis[pivot]={a:x*inverse%5 for a,x in vector.items()}
                    selected.append(column)
                    break
                for a,x in basis[pivot].items():
                    y=(vector.get(a,0)-value*x)%5
                    if y:vector[a]=y
                    else:vector.pop(a,None)
            if upper_bound is not None and len(basis)==upper_bound:
                break
        return {'rank':len(basis),'independent_columns':selected,
                'columns_examined':processed,'total_columns':self.dimension*self.q**degree,
                'pivot_nonzero_entries':sum(len(v) for v in basis.values()),
                'largest_pivot_support':max(map(len,basis.values()),default=0)}

    def homology(self):
        d1=self.rank_witness(1)
        d2=self.rank_witness(2,self.dimension*self.q-d1['rank'])
        d3=self.rank_witness(3,self.dimension*self.q*self.q-d2['rank'])
        ranks=[d1['rank'],d2['rank'],d3['rank']]
        betti=[self.dimension-ranks[0],self.dimension*self.q-ranks[0]-ranks[1],self.dimension*self.q*self.q-ranks[1]-ranks[2]]
        assert all(x>=0 for x in betti)
        return {'H2_H4_F5':betti,'bar_ranks':ranks,'rank_witnesses':[d1,d2,d3]}


def cocycles_and_characters(actors,table,forms):
    n=len(actors)
    cocycles=[]
    for form in forms:
        u=[[form[2*(a[1][0]-1)+b[0][0]-1] if a[1][0] and b[0][0] else 0
            for b in actors] for a in actors]
        assert all(u[b][c]-u[table[a][b]][c]+u[a][table[b][c]]-u[a][b]==0
                   for a,b,c in product(range(n),repeat=3))
        cocycles.append(u)
    characters=[]
    for a in range(n):
        powers=[];x=a
        while x not in powers:
            powers.append(x);x=table[x][a]
        group=powers[powers.index(x):]
        identity=next(g for g in group if table[g][g]==g)
        generator=table[identity][a]
        residues=[sum(u[g][generator] for g in group)%len(group) for u in cocycles]
        if any(residues):
            characters.append({'actor':a,'group':group,'identity':identity,
                               'generator':generator,'residues':residues})
    return cocycles,characters


def allowed_closed_subsets(table,identity,forbidden):
    optional=sorted(set(range(15,len(table)))-set(forbidden)-{identity})
    safe=[]
    for mask in range(1<<len(optional)):
        subset=(identity,)+tuple(a for j,a in enumerate(optional) if mask>>j&1)
        full=set(range(15))|set(subset)
        if all(table[a][b] in full for a,b in product(subset,repeat=2)):
            safe.append(tuple(sorted(subset)))
    return sorted(safe,key=lambda s:(len(s),s)),1<<len(optional)
