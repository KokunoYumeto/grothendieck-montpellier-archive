from pathlib import Path
import subprocess,tempfile,re,hashlib,csv,os
from itertools import product
from collections import Counter
source=Path('limits.tex').read_text()
ws=Path('../../../../')
def read(name):
    with open(name+'.tsv') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    assert all(None not in r and None not in r.values() for r in rows),name
    return rows
assert hashlib.sha256(Path('FIRST.md').read_bytes()).hexdigest()==Path('FIRST.sha256').read_text().split()[0]
print('Seal verified.')
inv=read('INVENTORY_candidate')
assert [r['row_id'] for r in inv]==['B-04118','B-04122','B-04125']
retained=read('RETAINED')
assert [r['row_id'] for r in retained]==['B-04116','B-04119','B-04120','B-04121','B-04123','B-04124']
origin={r['row_id']:r for r in read('../../INVENTORY')}
for r in inv:
    assert all(r[k]==origin[r['row_id']][k] for k in ['source_id','source_title','kind'])
for r in retained:assert r['source_id']==origin[r['row_id']]['source_id']
print('New inventory decisions',len(inv),'earlier decisions checked',len(retained))
for table in ('INVENTORY','CHECK_EVENTS','METHOD_CREDITS','PROVENANCE','SOURCE_TIERS','READING_FLAGS'):
    rows=read(table+'_candidate')
    assert list(rows[0])==Path('../../'+table+'.tsv').open().readline().strip().split('\t')
    print(table,len(rows))
refs=set(re.findall(r'\\(?:page|eq)?ref\{([^}]+)\}',source))
existing=set()
for f in Path('../../chapters').glob('*.tex'):
    existing.update(re.findall(r'\\label\{([^}]+)\}',f.read_text()))
labels=set(re.findall(r'\\label\{([^}]+)\}',source))
assert refs<=existing|labels,refs-existing-labels
assert all(set(r['printed_components'].split('; '))<=existing|labels for r in inv)
assert all(r['complementary_label'] in existing|labels for r in retained)
assert all(r['printed_label'] in labels for r in read('SOURCE_TIERS_candidate'))
bib=Path('../../TOME_references.bib').read_text()
citations=set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',source))
assert all(re.search(r'@\w+\s*\{\s*'+k+r'\s*,',bib) for k in citations)
assert citations=={r['key'] for r in read('SOURCE_RECEIPTS')},citations
print('Cross-references',len(refs),'citations',len(citations),'anchors',len(labels))
for r in read('READING_FLAGS_candidate'):
    p=ws/'input/B/his_french'/r['cote']/r['page_file']
    assert p.exists() and len(p.read_text().splitlines())>=int(re.split('[ ,–]',r['line'])[0])
for r in read('SOURCE_RECEIPTS'):
    if r['format']=='TEX':
        assert hashlib.sha256((ws/r['source']).read_bytes()).hexdigest()==r['sha256']
print('Scan identifiers and supplied page records checked.')
# A pair of subsets of a three-point discrete category, with A contained in B.
pairs=[(a,b) for a,b in product(range(8),repeat=2) if a&b==a]
assert len(pairs)==27
right=[(p,q) for p,q in product(pairs,repeat=2) if all(x&y==x for x,y in zip(p,q))]
cross=[(p,q) for p,q in product(pairs,repeat=2) if p[0]&p[1]==p[0] and q[0]&q[1]==q[0]]
assert len(cross)==729 and len(right)==216
print('Componentwise order on bounded pairs',len(right),'crossed tests',len(cross),'false positives',len(set(cross)-set(right)))
# All small sets including the initial set. Empty source and target paired cases.
def maps(n,m):return list(product(range(m),repeat=n))
def compose(g,f):return tuple(g[i] for i in f)
def surj(f,m):return set(f)==set(range(m))
def fibres(f,m):return [{i for i,x in enumerate(f) if x==j} for j in range(m)]
count=0
for n,m in product(range(5),repeat=2):
    for f in maps(n,m):
        assert surj(f,m)==all(fibres(f,m))
        count+=1
f=(0,);g=(0,0)
assert surj(g,1) and surj(compose(g,f),1) and not surj(f,2)
print('Nonempty fibres versus surjectivity',count,'maps, cancellation counterexample verified.')
# Finite projections may have empty fibre at some old point. Success at an
# intermediate stage alone is insufficient for many classes. Here each point
# has a good intermediate singleton fibre, while every common cocone stage
# has two elements over each old point. The image relation then collapses
# the two at the next successful stage.
length=6
for r in range(1,length+1):
    for pt in range(r):
        source=[(j,t) for j in range(r) for t in range(2)]
        mid=[(j,t) for j,t in source if j!=pt or t==0]
        target=[(j,t) for j in range(r+1) for t in range(2)]
        first={x:((pt,0) if x[0]==pt else x) for x in source}
        second={x:(x[0],0) for x in mid}
        assert all(first[x] in mid and second[first[x]]==(x[0],0) for x in source)
        assert len([x for x in mid if x[0]==pt])==1
        assert len([x for x in target if x[0]==pt])==2
print('Independent intermediate witnesses with new points',length*(length+1)//2,'factorizations. Good fibres can fail at every common stage.')
# Take a diagram consisting of the inclusion of one vertex in a discrete pair.
assert 1 not in {0} and 1 in {0,1}
# For empty input an empty index would have an empty colimit even if the
# bounded stage class is empty. Filtered indices below are explicitly nonempty.
assert all([True]) and all([]) and not any([])
with tempfile.TemporaryDirectory(dir='.') as d:
    env=os.environ.copy()
    cache=str(Path(d).resolve())
    env.update(TEXMFCACHE=cache+':'+env.get('TEXMFCACHE',''),TEXMFVAR=cache,TEXMFCONFIG=cache)
    tex=r'\documentclass{book}\usepackage{amsmath,amssymb,amsthm}\newtheorem{theorem}{Theorem}\newtheorem{proposition}{Proposition}\newtheorem{lemma}{Lemma}\newtheorem{corollary}{Corollary}\begin{document}\chapter{Test}\input{limits.tex}\end{document}'
    run=subprocess.run(['lualatex','-halt-on-error','-interaction=nonstopmode','-output-directory='+d,tex],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    assert run.returncode==0,run.stdout.decode(errors='replace')[-950:]
    print('Standalone LaTeX check passed. External citations and references tested separately.')
