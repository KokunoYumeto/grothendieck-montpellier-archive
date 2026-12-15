#!/usr/bin/env python3
"""Validate the neutral actor definitions and emit enumeration input."""
from itertools import product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
source=HERE.parent/'c6_rank_two'/'rank_two_eight_images_definition.json'
data=json.loads(source.read_text())['images']
assert len(data)==8

def comp(f,g):
    return tuple(f[x] for x in g)

with (HERE/'neutral_tables.txt').open('w') as stream:
    stream.write(str(len(data))+'\n')
    for image in data:
        actors=[(tuple(s),tuple(t)) for s,t in image['actors']]
        table=image['multiplication']
        assert len(actors)==len(set(actors))==20
        assert actors[0]==(tuple(range(4)),tuple(range(4)))
        assert actors[1:17]==[((i,)*4,(j,)*4)
                              for i in range(4) for j in range(4)]
        for a,b in product(range(20),repeat=2):
            s,t=actors[a];u,v=actors[b]
            assert actors[table[a][b]]==(comp(s,u),comp(v,t))
        for a,b,c in product(range(20),repeat=3):
            assert table[table[a][b]][c]==table[a][table[b][c]]
        for row in table:stream.write(' '.join(map(str,row))+'\n')
print('PASS: 8 neutral20-element tables, actor multiplication and8000 triples each')
