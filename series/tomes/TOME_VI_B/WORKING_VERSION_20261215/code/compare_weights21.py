"""Compare every label in the independent action table, not just the sizes."""
from split_weights21 import action, tiny, full, M
from pathlib import Path
from csv import DictReader
import json
B=Path(__file__).resolve().parents[1];F=B/'records/independent_splitblind21'
def rename(p,n):
    s,c=p
    if len(set(s))==1:return {'o':'v','p':'u','q':'w'}[c]
    if len(set(s))==2:
        if n==22:c=dict(zip("yzxrstu","yzxbcda"))[c]
        else:c=c.replace('p','r').replace('q','s')
        return c+'_'+''.join(map(str,s))
    if n==22:return 'F'+str([0,2,4,5,1,3,6][c])
    return 'T'+str(c) if c<8 else 'U'+str(c-8)
for spec in (tiny,full):
    pts,R,D,Z=action(*spec());n=len(D)
    rows={r['label']:r for r in DictReader((F/f'action_{n}.csv').open())}
    labels=[rename(p,n) for p in pts[2]]
    assert set(labels)==set(rows) and len(set(labels))==n
    for f in M:
        key=''.join(map(str,f))
        for j,lab in enumerate(labels):
            assert rows[lab][key]==labels[R[f][:,j].argmax()]
    print(n,'labels:',n*len(M),'entries agree after the explicit change of names.')
    if n==22:
        v=json.loads((B/'records/small_sieve21/data.json').read_text())
        def convert(c):
            if len(c)==1:return 'v' if c[0]=='v' else 'F'+str([0,2,4,5,1,3,6][v['relations'].index(c[0])])
            return rename((c[1:],c[0]),22)
        tags=list(map(convert,v['points']))
        for j,s in enumerate(tags):
            for f,r in zip(v['maps'],v['action'][j]):
                assert rows[s][''.join(map(str,f))]==tags[r]
        print('Also matches all entries of the table built by the seven-relation checker.')
    print('Control: exchanging two different triangle names without changing the edges must fail.')
    l,m=labels[-2:]
    assert any(rows[l][k]!=rows[m][k] for k in ['001','002','112'])

