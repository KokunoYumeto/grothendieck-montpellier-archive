#!/usr/bin/env python3
"""Independent exact rational bar homology for the neutral eight images.

Run with the available python-flint dependency on PYTHONPATH. This module
reads only neutral definitions and this check's own enumerated lift tables.
"""
import argparse
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
from time import monotonic
from flint import fmpz_mat

HERE=Path(__file__).resolve().parent
IMAGES=json.loads((HERE.parent/'c6_rank_two'/'rank_two_eight_images_definition.json').read_text())['images']


def aug(f):
    return [[int(f[j]==i)-int(f[0]==i) for j in range(1,4)]
            for i in range(1,4)]


def reconstructed_table(image,profile,values):
    n=len(profile);h=image['multiplication']
    table=[[0]*n for _ in range(n)]
    pos=0
    for a,b in product(range(n),repeat=2):
        if a==0:table[a][b]=b
        elif b==0:table[a][b]=a
        elif (1<=a<=16) or (1<=b<=16):table[a][b]=h[profile[a]][profile[b]]
        else:table[a][b]=values[pos];pos+=1
    assert pos==len(values)
    return table


def bar_matrix(image,profile,table,degree):
    q=len(profile)-17
    powers=[q**j for j in range(degree+1)]
    rows=9*powers[degree-1];cols=9*powers[degree]
    matrix=fmpz_mat(rows,cols)
    actions=[(aug(image['actors'][profile[a]][0]),
              aug(image['actors'][profile[a]][1])) for a in range(17,len(profile))]
    for word in product(range(q),repeat=degree):
        code=sum(a*q**(degree-1-i) for i,a in enumerate(word))
        first_code=code % powers[degree-1]
        last_code=code//q
        left=actions[word[0]][1];right=actions[word[-1]][0]
        internals=[]
        for i in range(degree-1):
            ab=table[17+word[i]][17+word[i+1]]
            if ab>=17:
                newword=word[:i]+(ab-17,)+word[i+2:]
                newcode=sum(a*q**(degree-2-j) for j,a in enumerate(newword))
                internals.append((newcode,(-1)**(i+1)))
        for w,v in product(range(3),repeat=2):
            col=(w*powers[degree]+code)*3+v
            for j in range(3):
                coefficient=left[j][w]
                if coefficient:
                    row=(j*powers[degree-1]+first_code)*3+v
                    matrix[row,col]+=coefficient
            for newcode,coefficient in internals:
                row=(w*powers[degree-1]+newcode)*3+v
                matrix[row,col]+=coefficient
            for i in range(3):
                coefficient=(-1)**degree*right[i][v]
                if coefficient:
                    row=(w*powers[degree-1]+last_code)*3+i
                    matrix[row,col]+=coefficient
    return matrix


def records():
    with (HERE/'lift_tables.txt').open() as stream:
        for line_number,line in enumerate(stream,1):
            row=list(map(int,line.split()));index,n=row[:2]
            profile=list(range(20))+row[2:2+n-20]
            values=row[2+n-20:]
            image=IMAGES[index-1]
            yield line_number,index,profile,reconstructed_table(image,profile,values)


def signature(index,profile,table):
    actors=IMAGES[index-1]['actors']
    actions=tuple(tuple(v for row in aug(actors[p][k]) for v in row)
                  for p in profile[17:] for k in range(2))
    multiplication=tuple(-1 if 1<=table[a][b]<=16 else
                         (0 if table[a][b]==0 else table[a][b]-16)
                         for a in range(17,len(profile))
                         for b in range(17,len(profile)))
    return actions,multiplication


def exact_homology(index,profile,table,high=False,low_only=False):
    image=IMAGES[index-1];q=len(profile)-17
    d1=bar_matrix(image,profile,table,1)
    d2=bar_matrix(image,profile,table,2)
    assert (d1*d2).is_zero()
    r1,r2=d1.rank(),d2.rank()
    h3=9*q-r1-r2
    result={'order':len(profile),'r1':r1,'r2':r2,'H3_Q':h3}
    if high or (h3==0 and not low_only):
        d3=bar_matrix(image,profile,table,3)
        d4=bar_matrix(image,profile,table,4)
        assert (d2*d3).is_zero() and (d3*d4).is_zero()
        r3,r4=d3.rank(),d4.rank()
        result.update(r3=r3,r4=r4,H5_Q=9*q**3-r3-r4)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--base-only',action='store_true')
    parser.add_argument('--low-only',action='store_true')
    args=parser.parse_args()
    start=monotonic();counts=Counter()
    destination=HERE/('base_homology_output.json' if args.base_only else
                     'lift_low_homology_output.json' if args.low_only else
                     'lift_homology_output.json')
    results=[]
    groups={}
    for record in records():
        line,index,profile,table=record
        if args.base_only and len(profile)!=20:continue
        key=signature(index,profile,table)
        if key not in groups:groups[key]=[record,[]]
        groups[key][1].append(line)
    print('distinct algebra/module data',len(groups),flush=True)
    for group_number,(record,lines) in enumerate(groups.values(),1):
        line,index,profile,table=record
        result=exact_homology(index,profile,table,low_only=args.low_only)
        result.update(image=index,line=line,extra_profiles=profile[20:],
                      group=group_number,member_lines=lines)
        results.append(result)
        counts[index,len(profile),result['H3_Q'],result.get('H5_Q')]+=len(lines)
        if args.base_only or len(results)%100==0:
            print('groups',len(results),'H3',result['H3_Q'],
                  'H5',result.get('H5_Q'),'seconds',round(monotonic()-start,2),flush=True)
    output={'rank_field':'Q; exact fmpz_mat.rank',
            'results':results,'counts':[[list(k),v] for k,v in sorted(counts.items())],
            'seconds':round(monotonic()-start,3)}
    destination.write_text(json.dumps(output,indent=2)+'\n')
    print('completed',len(results),'tables',flush=True)


if __name__=='__main__':main()
