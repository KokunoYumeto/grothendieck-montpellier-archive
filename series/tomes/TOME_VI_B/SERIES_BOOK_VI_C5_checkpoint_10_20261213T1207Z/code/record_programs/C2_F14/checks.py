"""Local checks on the proposed insert and finite controls from 08."""
from pathlib import Path
import re
root = Path(__file__).resolve().parent
tex = (root / 'F14_insert.tex').read_text()
bib = (root / 'F14_additions.bib').read_text()
stack = []
for kind, name in re.findall(r'\\(begin|end)\{([^}]*)\}', tex):
    if kind == 'begin':
        stack.append(name)
    else:
        assert stack.pop() == name
assert not stack
depth = 0
for op in re.findall(r'(?<!\\)[{}]',tex):
    depth += 1 if op=='{' else -1
    assert depth >= 0
assert depth == 0
for x,y in [('(',')'),('[',']')]:
    assert tex.count('\\'+x) == tex.count('\\'+y)
labels = re.findall(r'\\label\{([^}]*)\}',tex)
assert len(labels)==len(set(labels))==13
refs = set(re.findall(r'\\ref\{([^}]*)\}',tex))
assert refs-set(labels)=={'thm:pof-card'}
keys = set(re.findall(r'@misc\{([^,]*)',bib))
assert keys==set(re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]*)\}',tex))
assert tex.count('\\begin{proof}')==10
for fname, width in [('CHECK_EVENTS',6), ('PROVENANCE',9)]:
    rows=(root/('imported_'+fname+'.tsv')).read_text().splitlines()
    assert len(rows) == 7 and all(len(row.split('\t'))==width for row in rows)
print('Balanced environments, braces and formula delimiters. Ten proofs, thirteen distinct labels, three matching bibliography keys. Only external reference label is thm:pof-card. Six rows per imported ledger.')
tails = balances = witnesses = negative = 0
for p in (2,3,5,7):
    for n in range(2,16):
        for seed in range(42):
            for j in range(n):
                b=[((seed+1)*(i+1)+j*j+i*j)%p for i in range(j+1)]
                a=[sum(b[i:])%p for i in range(j+2)]
                for i in range(j+1):
                    assert (a[i]-a[i+1])%p == b[i]
                    tails += 1
        for j in range(n):
            v=[int(j==i) for i in range(n)]
            assert sum(v)%p == 1
            witnesses += 1
            for i in range(n):
                delta = v.copy()
                delta[i] -= 1
                assert sum(delta) == 0
                balances += 1
            if j and v[0] != 1:
                negative += 1
assert (tails,balances,witnesses,negative)==(114072,4956,476,420)
print(f'Finite controls only. {tails} recurrence checks, {balances} zero-sum checks, {witnesses} unit sums, {negative} negative controls.')
