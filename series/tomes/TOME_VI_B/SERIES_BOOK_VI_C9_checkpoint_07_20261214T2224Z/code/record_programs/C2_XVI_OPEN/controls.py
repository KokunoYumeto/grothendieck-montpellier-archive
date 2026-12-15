from pathlib import Path
import subprocess, tempfile, re, hashlib, csv, os
from itertools import product
from collections import Counter
source=Path('opening.tex').read_text()
ws=Path('../../../../')
def read(name):
    with open(name+'.tsv') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    assert all(None not in r and None not in r.values() for r in rows),name
    return rows
assert hashlib.sha256(Path('FIRST.md').read_bytes()).hexdigest()==Path('FIRST.sha256').read_text().split()[0]
print('Seal verified.')
inv=read('INVENTORY_candidate')
nums=[3474,3477,3481,3483,3485,3486,3489,3501,3502,3504]
assert [r['row_id'] for r in inv]==[f'B-0{n}' for n in nums]
origin={r['row_id']:r for r in read('../../INVENTORY')}
for r in inv:
    assert all(r[k]==origin[r['row_id']][k] for k in ['source_id','source','source_title','kind'])
print('Inventory',Counter(x['status'] for x in inv))
for table in ('INVENTORY','CHECK_EVENTS','METHOD_CREDITS','PROVENANCE','SOURCE_TIERS','READING_FLAGS'):
    rows=read(table+'_candidate')
    assert list(rows[0])==Path('../../'+table+'.tsv').open().readline().strip().split('\t')
    print(table,len(rows))
refs=set(re.findall(r'\\ref\{([^}]+)\}',source))
existing=set()
for f in [*Path('../../chapters').glob('*.tex'),*Path('../C2_XVI_FIB').glob('*.tex')]:
    existing.update(re.findall(r'\\label\{([^}]+)\}',f.read_text()))
labels=set(re.findall(r'\\label\{([^}]+)\}',source))
assert refs<=existing,(refs-existing)
assert all(set(r['printed_components'].split('; '))<=existing|labels|{'not printed'} for r in inv)
assert labels=={r['printed_label'] for r in read('SOURCE_TIERS_candidate')}
bib=Path('../../TOME_references.bib').read_text()+'\n'+Path('sources.bib').read_text()
citations=set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',source))
assert all(re.search(r'@\w+\s*\{\s*'+k+r'\s*,',bib) for k in citations)
assert citations=={r['key'] for r in read('SOURCE_RECEIPTS')}
print('Cross-references',len(refs),'citations',len(citations),'anchors',len(labels))
for r in read('READING_FLAGS_candidate'):
    p=ws/'input/B/his_french'/r['cote']/r['page_file']
    assert p.exists() and len(p.read_text().splitlines())>=int(re.split('[ ,–]',r['line'])[0])
for cote,scans,pages in [('157-3',[63,64,65,71,72,73],[12,13,14,20,21,22]),('157-4',[242,243,244,250,258,259,260,265,266,267,269,270,271,275,276,277,290,293,303,312,334,336,347,356,359,361,362],[116,117,118,124,132,133,134,135,136,137,1,2,3,5,6,7,16,17,27,36,58,60,71,80,83,85,86])]:
    for scan,page in zip(scans,pages,strict=True):
        p=ws/f'input/B/his_french/{cote}/{cote}_scan{scan:03}.tex'
        assert re.search(r'\\mspage\{'+str(page)+r'\}',p.read_text()),(p,page)
assert 'Loc 6' in (ws/'input/B/his_french/157-4/157-4_scan293.tex').read_text()
assert 'Loc 6' not in (ws/'input/B/his_french/157-4/157-4_scan291.tex').read_text()
print('Foliation checked on 33 transcription headers, including both occurrences of page 17 by content.')
rs=(ws/'reading/XVI_OPEN/RS.txt').read_text()
assert rs.index('p. P23')<rs.index('intense27')<rs.index('p. P24')<rs.index('p. P30')<rs.index('p. P31')
print('Historical text confirms the position of the note call.')
count=0
def arrows(P,Q):
    return {f for f in product(range(len(Q)),repeat=len(P)) if all(f[y] in Q[f[x]] for x,S in enumerate(P) for y in S)}
def opposite(P):
    return [set(x for x,S in enumerate(P) if y in S) for y in range(len(P))]
def orders(n):
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    for bits in product((0,1),repeat=len(pairs)):
        P=[{i} for i in range(n)]
        for (i,j),b in zip(pairs,bits):
            if b:P[i].add(j)
        if all(P[j]<=P[i] and (i==j or i not in P[j]) for i,S in enumerate(P) for j in S):
            yield P
allorders=[p for n in range(4) for p in orders(n)]
for X in allorders:
    assert opposite(opposite(X))==X
    for T in allorders:
        assert arrows(T,opposite(X))==arrows(opposite(T),X)
        count+=1
print('Opposition Hom identities for ordered posets of size at most three:',count)
# For the inclusion of the top object in a two-element chain, the coslice at 0
# contains its unique incoming arrow, despite the strict fibre at 0 being empty.
S=[{0,1},{1}]
strict=[sum(x==s for x in (1,)) for s in (0,1)]
coslice=[sum(x in S[s] for x in (1,)) for s in (0,1)]
slice=[sum(s in S[x] for x in (1,)) for s in (0,1)]
assert (strict,coslice,slice)==([0,1],[1,1],[0,1])
print('Strict, coslice and slice sizes:',strict,coslice,slice)
for p,q in product([False,True],repeat=2):
    classes=[('ordinary',True,p),('total',False,q)]
    actual=[name for name,c,v in classes if c and v]
    assert actual==(['ordinary'] if p else [])
print('Four predicate checks after classification.')
with tempfile.TemporaryDirectory(dir='.') as d:
    env = os.environ.copy()
    cache = str(Path(d).resolve())
    env.update(TEXMFCACHE=cache+':'+env.get('TEXMFCACHE',''),TEXMFVAR=cache,TEXMFCONFIG=cache)
    tex=r'\documentclass{book}\usepackage{amsmath,amssymb}\begin{document}\chapter{Test}\input{opening.tex}\end{document}'
    run=subprocess.run(['lualatex','-halt-on-error','-interaction=nonstopmode','-output-directory='+d,tex],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    assert run.returncode==0,run.stdout.decode(errors='replace')[-950:]
    print('Standalone LaTeX check passed, external citations and references tested separately.')
