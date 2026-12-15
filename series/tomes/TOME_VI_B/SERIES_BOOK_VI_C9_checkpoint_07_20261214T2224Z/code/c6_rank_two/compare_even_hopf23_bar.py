"""Build and check the actual integral bar comparison and cup-square pairing."""
from collections import defaultdict
from pathlib import Path
from itertools import product
import json
import sympy as sp
from reconstruct_even_hopf23 import DATA, TABLE, N, ROOT, PROJECTIVES, Module

RES = json.loads((ROOT/'even_hopf23_resolution.json').read_text())
DIFFS = [sp.Matrix(d) for d in RES['differentials']]
MODULES = [Module(types) for types in RES['modules']]


def clean(c):
    return {t:int(v) for t,v in c.items() if v}


def combine(terms):
    answer = defaultdict(int)
    for scalar, chain in terms:
        if scalar:
            for term, value in chain.items():
                answer[term] += int(scalar)*value
    return clean(answer)


def act(m, c):
    ans=defaultdict(int)
    for term,value in c.items():
        ans[(TABLE[m][term[0]],)+term[1:]] += value
    return clean(ans)


def poly_act(p,c):
    return combine((coefficient,act(m,c)) for m,coefficient in enumerate(p) if coefficient)


def boundary(c):
    ans=defaultdict(int)
    for term,value in c.items():
        a,*bar=term
        n=len(bar)
        assert n>=1
        ans[(TABLE[a][bar[0]],)+tuple(bar[1:])] += value
        for i in range(1,n):
            b=TABLE[bar[i-1]][bar[i]]
            if b:
                ans[(a,)+tuple(bar[:i-1])+ (b,) + tuple(bar[i+1:])] += (-1)**i*value
        ans[(a,)+tuple(bar[:-1])] += (-1)**n*value
    return clean(ans)


def contraction(c):
    ans=defaultdict(int)
    for term,value in c.items():
        if term[0]:
            ans[(0,)+term] += value
    return clean(ans)


def image_of_vector(images,v):
    return combine((v[j],images[j]) for j in range(len(images)) if v[j])


def module_generator(mod,j):
    v=sp.zeros(mod.rank,1)
    offset=mod.offsets[j]
    gen=mod.parts[j].generator
    v[offset:offset+len(gen),0]=gen
    return v


def cocycle(m,n):
    sigma_n=DATA['actors'][n][0]
    tau_m=DATA['actors'][m][1]
    i,j=tau_m[0],sigma_n[0]
    return DATA['L'][i-1][j-1] if i and j else 0


def main():
    base=PROJECTIVES['P']
    images=[{(m,):int(base.basis[m,j]) for m in range(N) if base.basis[m,j]}
            for j in range(base.rank)]
    all_generators=[[{(1,):1}]]
    degree_terms=[sum(len(c) for c in images)]
    chain_squares=0
    equivariance_tests=0
    pairings={}
    fourth_pairing_groups=defaultdict(int)
    for n in range(1,5):
        module=MODULES[n]
        gens=[]
        new_images=[]
        for j,p in enumerate(module.parts):
            v=module_generator(module,j)
            expected=image_of_vector(images,DIFFS[n]*v)
            g=poly_act(p.epsilon,contraction(expected))
            assert poly_act(p.epsilon,g)==g
            assert boundary(g)==expected
            gens.append(g)
            for b in range(p.rank):
                new_images.append(poly_act(p.basis[:,b],g))
        for j,c in enumerate(new_images):
            assert boundary(c)==image_of_vector(images,DIFFS[n][:,j])
            chain_squares+=1
            for m in range(N):
                assert act(m,c)==image_of_vector(new_images,module.actions[m][:,j])
                equivariance_tests+=1
        if n==2:
            g=gens[module.types.index('P')]
            pairings['degree_two']=sum(value*cocycle(term[1],term[2]) for term,value in g.items())
        if n==4:
            g=gens[module.types.index('P')]
            pairings['degree_four_square']=sum(value*cocycle(term[1],term[2])*cocycle(term[3],term[4])
                                                for term,value in g.items())
            for term,value in g.items():
                fourth_pairing_groups[(cocycle(term[1],term[2]),cocycle(term[3],term[4]))] += value
        all_generators.append(gens)
        images=new_images
        degree_terms.append(sum(len(c) for c in images))
        print('bar_degree',n,'basis_terms',degree_terms[-1], 'generator_terms',[len(c) for c in gens],flush=True)
    for a,b,c in product(range(N), repeat=3):
        assert cocycle(b,c)-cocycle(TABLE[a][b],c)+cocycle(a,TABLE[b][c])-cocycle(a,b)==0
    assert abs(pairings['degree_two'])==1
    assert abs(pairings['degree_four_square'])==2
    # A local perturbation of the formula is detected by the cocycle identity.
    def wrong(a,b):
        return cocycle(a,b)+int(a==1 and b==1)
    bad=any(wrong(b,c)-wrong(TABLE[a][b],c)+wrong(a,TABLE[b][c])-wrong(a,b)
            for a,b,c in product(range(N),repeat=3))
    assert bad
    summary={
        'bar_basis_term_counts':degree_terms,
        'all_chain_squares_checked':chain_squares,
        'all_equivariance_equations_checked':equivariance_tests,
        'cocycle_triples_checked':N**3,
        'pairings':pairings,
        'perturbed_cocycle_rejected':bad,
        'periodic_resolution_verified':RES['period_two_from_degree_six'],
        'degree_four_pairing_groups': [
            {'cochain_values': list(pair), 'coefficient_sum': value}
            for pair,value in sorted(fourth_pairing_groups.items())],
    }
    records=[[[{'term':list(term),'coefficient':value} for term,value in sorted(c.items())]
                for c in gens] for gens in all_generators]
    (ROOT/'even_hopf23_bar_comparison.json').write_text(json.dumps({'summary':summary,'generator_images':records},indent=2)+'\n')
    (ROOT/'even_hopf23_pairing_result.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)


if __name__=='__main__':
    main()
