"""All stabilizer orbits, row lifts and faithful literal source tables.

Source-exposed reconstruction of the B622 coverage calculation. Inputs are
the new column solutions and the completed current B618 module records.
Six outside labels are always retained, even for equal action profiles.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import gzip
import json
import sys
import time

HERE = Path(__file__).parent
BASE = HERE.parent
sys.path.insert(0,str(BASE/'c6_six_row_census'))
from algebra_census import flint, null_rows


@lru_cache(None)
def decode(code):
    result=[]
    for i in range(6):
        result.append(code%6);code//=6
    return tuple(result)


def encode(f):
    return sum(x*6**i for i,x in enumerate(f))


def compose(f,g):
    return tuple(f[x] for x in g)


def augmentation(f):
    return [[int(f[j]==i)-int(f[0]==i) for j in range(1,len(f))] for i in range(1,len(f))]


def check_action(maps,table,right=False):
    for i,j in product(range(6),repeat=2):
        image=compose(maps[j],maps[i]) if right else compose(maps[i],maps[j])
        z=table[i][j]
        invalid = len(set(image))!=1 if z<0 else image!=maps[z]
        if invalid:
            return False
    return True


PERMUTATIONS=[]
for p in permutations(range(6)):
    inverse=[0]*6
    for i,j in enumerate(p):inverse[j]=i
    PERMUTATIONS.append((p,tuple(inverse)))


@lru_cache(None)
def conjugate(code,p,inverse):
    f=decode(code)
    return encode(tuple(p[f[inverse[i]]] for i in range(6)))


@lru_cache(None)
def stabilizer(code):
    return [(p,ip) for p,ip in PERMUTATIONS if conjugate(code,p,ip)==code]


def row_lifts(module,target,table):
    answer=set()
    for full in module['literal_homomorphisms']:
        indices=full[:6]
        zeros=[i for i,x in enumerate(indices) if x==0]
        for values in product(range(3),repeat=len(zeros)):
            rows=[tuple(target[x]) if x else None for x in indices]
            for i,v in zip(zeros,values):rows[i]=(v,)*3
            if check_action(rows,table):answer.add(tuple(rows))
    return sorted(answer)


def balanced_forms(rows,cols):
    equations=[]
    for f,g in zip(rows,cols):
        a,b=augmentation(f),augmentation(g)
        for j,i in product(range(5),range(2)):
            row=[0]*10
            for h in range(5):row[2*h+i]+=b[h][j]
            for h in range(2):row[2*j+h]-=a[h][i]
            equations.append(row)
    return null_rows(equations,10)


def source_table(rows,cols,quotient):
    actors=[(tuple(a),tuple(b)) for a,b in zip(rows,cols)]
    actors += [((i,)*3,(j,)*6) for i in range(3) for j in range(6)]
    table=[]
    for a in range(24):
        row=[]
        for b in range(24):
            if a<6 and b<6 and quotient[a][b]>=0:
                z=quotient[a][b]
            elif a<6 and b>=6:
                i,j=divmod(b-6,6);z=6+6*rows[a][i]+j
            elif a>=6 and b<6:
                i,j=divmod(a-6,6);z=6+6*i+cols[b][j]
            elif a>=6 and b>=6:
                z=6+6*((a-6)//6)+(b-6)%6
            else:
                alpha=compose(rows[a],rows[b]);beta=compose(cols[b],cols[a])
                assert len(set(alpha))==len(set(beta))==1
                z=6+6*alpha[0]+beta[0]
            assert actors[z] == (compose(actors[a][0],actors[b][0]),compose(actors[b][1],actors[a][1]))
            row.append(z)
        table.append(row)
    assert table[0]==list(range(24)) and [r[0] for r in table]==list(range(24))
    assert all(table[table[a][b]][c]==table[a][table[b][c]] for a,b,c in product(range(24),repeat=3))
    return table,actors


def main():
    start=time.monotonic()
    definitions=json.loads((BASE/'c6_squarezero_literal/eight_triangle_definitions.json').read_text())
    with gzip.open(BASE/'c6_six_row_census/row_modules.jsonl.gz','rt') as f:
        modules={m['type_index']:m for m in map(json.loads,f)}
    target=json.loads((BASE/'c6_six_row_census/row_target.json').read_text())['maps']
    summaries=[];number=0
    with gzip.open(HERE/'full_source_cases.jsonl.gz','wt') as output:
        for definition in definitions:
            sid=definition['source_index'];q=definition['contracted_table']
            source_summary=json.loads((HERE/f'columns_{sid}.summary.json').read_text())
            first=source_summary['normalizing_idempotent']
            raw=[tuple(map(int,line.split())) for line in (HERE/f'columns_{sid}.tsv').read_text().splitlines()]
            keys=set()
            for codes in raw:
                cols=[decode(code) for code in codes]
                assert check_action(cols,q,True)
                key=min(tuple(conjugate(code,p,ip) for code in codes) for p,ip in stabilizer(codes[first]))
                keys.add(key)
            rows=row_lifts(modules[definition['row_type_index']],target,q)
            counts=Counter();discarded=[]
            for ci,key in enumerate(sorted(keys)):
                cols=[decode(code) for code in key]
                matrices=[sum(augmentation(f),[]) for f in cols]
                rank=flint.fmpq_mat(matrices).rank()
                assert rank<=5
                if rank<5:
                    counts['outside_faithful_branch']+=1
                    discarded.append({'column_index':ci,'rank':rank,'column_maps':cols})
                    continue
                forms=balanced_forms(rows[0],cols)
                if len(forms)!=2:
                    counts['wrong_H2_dimension']+=1
                    discarded.append({'column_index':ci,'H2_dimension':len(forms),'column_maps':cols})
                    continue
                counts['faithful_column_orbits']+=1
                for ri,alpha in enumerate(rows):
                    forms=balanced_forms(alpha,cols)
                    assert len(forms)==2
                    table,actors=source_table(alpha,cols,q)
                    record={'case_index':number,'source_index':sid,'column_index':ci,'row_index':ri,
                        'table':table,'actors':actors,'balanced_forms':forms,
                        'outside_labels':list(range(6)),'band_labels':list(range(6,24))}
                    output.write(json.dumps(record)+'\n');number+=1;counts['full_source_cases']+=1
            summary={'source_index':sid,'raw_columns':len(raw),'column_orbits':len(keys),
                     'row_lifts':len(rows),'row_actions':rows,'counts':dict(counts),'discarded_columns':discarded}
            summaries.append(summary)
            print({k:v for k,v in summary.items() if k not in ('row_actions','discarded_columns')},flush=True)
    answer={'complete':True,'full_source_cases':number,'families':summaries,'seconds':time.monotonic()-start}
    (HERE/'source_case_coverage.json').write_text(json.dumps(answer,indent=2)+'\n')
    print('complete cases',number,'seconds',answer['seconds'],flush=True)


if __name__ == '__main__':main()
