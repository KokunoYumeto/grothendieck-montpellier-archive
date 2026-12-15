"""Exact controls for the normalized quadratic functor and binary extension.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, C8, root.
This finite calculation complements the general analytic proofs. It is not a
proof-assistant certificate and makes no claim about unenumerated inputs.
"""
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
import hashlib
import json

started = datetime.now(timezone.utc).isoformat()
vectors = tuple(range(4))
def polar(u, v):
    return (((u & 1) * ((v >> 1) & 1)) +
            (((u >> 1) & 1) * (v & 1))) % 2
def quadratic(u):
    return int(u != 0)
elements = list(product(vectors, vectors, range(2)))
index = {g:i for i,g in enumerate(elements)}
one = (0, 0, 0)
central = (0, 0, 1)
def mul(g, h):
    u,v,z = g
    a,b,t = h
    return (u ^ a, v ^ b, z ^ t ^ polar(a,v))
def inv(g):
    u,v,z = g
    return (u,v,z ^ polar(u,v))
def comm(g,h):
    return mul(mul(mul(g,h),inv(g)),inv(h))
def swap(g):
    u,v,z = g
    return (v,u,z ^ polar(u,v))
def cycle(g):
    u,v,z = g
    return (v,u ^ v,z ^ quadratic(v) ^ polar(u,v))
def generated(generators):
    out = {one}
    frontier = [one]
    while frontier:
        x = frontier.pop()
        for g in generators:
            y = mul(x,g)
            if y not in out:
                out.add(y)
                frontier.append(y)
    return out

assert all(quadratic(u ^ v) ^ quadratic(u) ^ quadratic(v) == polar(u,v)
           for u,v in product(vectors, repeat=2))
assert all(mul(one,g) == mul(g,one) == g and
           mul(g,inv(g)) == mul(inv(g),g) == one for g in elements)
assert all(mul(mul(g,h),k) == mul(g,mul(h,k))
           for g,h,k in product(elements, repeat=3))
center = {g for g in elements if all(mul(g,h) == mul(h,g) for h in elements)}
commutators = {comm(g,h) for g,h in product(elements,repeat=2)}
squares = {mul(g,g) for g in elements}
assert center == commutators == squares == {one, central}
assert all(f(mul(g,h)) == mul(f(g),f(h))
           for f in (swap,cycle) for g,h in product(elements,repeat=2))
assert all(swap(swap(g)) == cycle(cycle(cycle(g))) == g and
           swap(cycle(swap(g))) == cycle(cycle(g)) for g in elements)
splits = [lambda x:(x,0,0),lambda x:(0,x,0),
          lambda x:(x,x,quadratic(x))]
assert all(f(u ^ v) == mul(f(u),f(v))
           for f in splits for u,v in product(vectors,repeat=2))
products = [mul(mul(splits[0](x),splits[1](x)),splits[2](x)) for x in vectors]
assert products == [one,central,central,central]
factors = [generated([splits[0](1),splits[1](2)]),
           generated([splits[0](2),splits[1](1)])]
assert [len(x) for x in factors] == [8,8]
assert factors[0] & factors[1] == center
assert {mul(g,h) for g in factors[0] for h in factors[1]} == set(elements)
assert all(mul(g,h) == mul(h,g) for g in factors[0] for h in factors[1])

# Universal normalized quadratic map F2^2 -> Z/4 + Z/4 + Z/2.
def q_univ(v):
    a,b = v & 1, (v >> 1) & 1
    return (a,b,a*b)
def add(a,b):
    return tuple((x+y)%m for x,y,m in zip(a,b,(4,4,2)))
def neg(a):
    return tuple((-x)%m for x,m in zip(a,(4,4,2)))
def b_univ(u,v):
    return add(add(q_univ(u^v),neg(q_univ(u))),neg(q_univ(v)))
assert all(b_univ(u^v,w) == add(b_univ(u,w),b_univ(v,w))
           for u,v,w in product(vectors, repeat=3))
assert all(b_univ(u,v) == b_univ(v,u) for u,v in product(vectors,repeat=2))

# Full sixteen-pair check of the diagonal-divisibility counterexample.
q4 = [(x*(x-1)//2)%2 for x in range(4)]
assert q4 == [0,0,1,1]
assert all((q4[(x+y)%4]-q4[x]-q4[y])%2 == (x*y)%2
           for x,y in product(range(4),repeat=2))
source = Path(__file__).resolve()
result = {
    'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, C8, root',
    'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
    'program_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
    'scope':'exact finite controls, not a formal proof-assistant certificate',
    'extension_order':len(elements),'associativity_triples':len(elements)**3,
    'automorphism_product_checks':2*len(elements)**2,
    'center':[index[g] for g in sorted(center)],
    'derived_subgroup':[index[g] for g in sorted(commutators)],
    'squares':[index[g] for g in sorted(squares)],
    'dihedral_factor_sizes':[len(f) for f in factors],
    'dihedral_factor_intersection_size':len(factors[0]&factors[1]),
    'element_encoding_u_v_z':elements,
    'multiplication_table':[[index[mul(g,h)] for h in elements] for g in elements],
    'three_split_products_for_x_0_1_2_3':products,
    'universal_F2_squared_group_moduli':[4,4,2],
    'universal_polar_additivity_triples':4**3,
    'Z4_to_Z2_quadratic_values':q4,'Z4_to_Z2_polar_pairs':16,
    'all_assertions_passed':True,
}
destination=source.with_suffix('.json')
destination.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('started_at_utc','finished_at_utc',
      'program_sha256','extension_order','associativity_triples',
      'dihedral_factor_sizes','all_assertions_passed')}))
