"""Source-credit and reader-prose corrections; preserve all formal mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

R = Path(__file__).resolve().parents[1]
rec = R / 'records/regular'
out = R / 'records/REGULAR_EDITORIAL_ADDENDUM.json'
assert not out.exists()
now = datetime.now(timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
p = R / 'chapters/03_regular.tex'
old = p.read_text()
assert hashlib.sha256(old.encode()).hexdigest() == '761af2175dcef72311f9c03aaefb00769b1326a97fbcd96f62ec2585a5ed1ac2'
new = old
replacements = [
("Their earlier authorship and checking records remain attached to those sources. The present chapter supplies reconstructed proofs and current exact arithmetic checks. ", ""),
("The source does not identify every assertion as having received human review, and the present chapter records no human expert review of its own proofs.", "Its stated review scope does not identify every assertion as human-checked."),
("The earlier finite-model description and its recorded correction are retained; the explicit maps and the finite checks below were reconstructed for this tome.", "The trace-product identity and the primitive-column map below identify the corrected finite models explicitly."),
("Two current exact implementations independently enumerate the same finite inputs and all \\(9{,}907\\) forbidden tests.", "The calculation enumerates the finite inputs and all \\(9{,}907\\) forbidden tests; its complete algorithm is described below.")
]
for a,b in replacements:
    assert a in new, a
    new = new.replace(a,b,1)
anchor = r'The proof below supplies the exact homogeneous-space map, its five explicit Klein groups, and a faithful five-object permutation action.'
addition = r"Cardona and Nart identify the same characteristic-five group as the reduced automorphism group of \(y^2=x^5-x\) \citep[Theorem~3.1, PDF p.~9]{CardonaNart2007}; the reduction is the homomorphism induced by the double-cover coordinate, with kernel the hyperelliptic involution \citep[\S2, PDF p.~7]{CardonaNart2007}. "
assert anchor in new
new = new.replace(anchor, addition + anchor, 1)
pattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|definition|remark|example|proof)\}.*?\\end\{\1\}', re.S)
before = [m.group(0) for m in pattern.finditer(old)]
after = [m.group(0) for m in pattern.finditer(new)]
assert before == after
rec.mkdir(exist_ok=True)
(rec/'03_regular_admitted_20261211T004046.tex').write_text(old)
p.write_text(new)
bib = R/'TOME_references.bib'
bt = bib.read_text()
assert '@misc{CardonaNart2007,' not in bt
bt += r'''
@misc{CardonaNart2007,
 author={Cardona, Gabriel and Nart, Enric},
 title={Zeta function and cryptographic exponent of supersingular curves of genus 2},
 year={2007},howpublished={arXiv:0704.1951v1, 16 April 2007},
 url={https://arxiv.org/abs/0704.1951v1},
 note={Section 2, physical PDF p. 7, defines the reduced automorphism homomorphism and its central kernel; Theorem 3.1, PDF p. 9, gives the characteristic-five group; section 3.2, PDF p. 11, gives the six branch points}
}
'''
bib.write_text(bt)
prov = R/'PROVENANCE.tsv'
with prov.open(newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
changed=[]
for row in rows:
    if '[rf:thm:six-point-reconstruction]' in row['statement']:
        previous=dict(row)
        row['new_and_whose']=row['new_and_whose'].replace(
            'Historical cote67 wording remains unverified.',
            'The original cote67 central proposition has now been inspected; its complete surrounding field qualifier remains partly unclear, as recorded in the root source receipt.')
        row['locators']=row['locators'].replace(
            'CardonaNart2007: Version1, 16April2007, §2 p.7, §3.2 p.11',
            'CardonaNart2007: Version1, 16April2007; §2 physicalPDFp7, Theorem3.1 physicalPDFp9, §3.2 physicalPDFp11')
        changed.append({'before':previous,'after':dict(row)})
with prov.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
findings=R/'NEW_FINDINGS.md'
s=findings.read_text().replace('The regular-figure, basis-triangle, incidence, profinite, conformal and arithmetic packets remain working material until their sequential manuscript admissions.',
    'The basis-triangle, incidence, profinite, conformal and arithmetic packets remain working material until their sequential manuscript admissions.')
findings.write_text(s)
g=R/'GATES.md'
s=g.read_text().replace(
    "The first chapter's mathematical checks cover 21 printed statements; the remaining corpus is not covered by this gate decision.",
    "The first three admitted chapters contain 108 printed formal statements. Their separate chapter gates below apply only to their stated scopes; the remaining corpus is not covered by those decisions.")
s=s.replace('## Tome-level finding and abstract at this stage','## First chapter admission: finding and abstract')
g.write_text(s)
receipt={'at':now,'who':who,
    'before_sha256':hashlib.sha256(old.encode()).hexdigest(),
    'after_sha256':hashlib.sha256(new.encode()).hexdigest(),
    'formal_and_proof_blocks_identical':True,'compared_blocks':len(before),
    'formal_and_proof_sha256':hashlib.sha256('\n'.join(before).encode()).hexdigest(),
    'changes':['Added the already-inspected Cardona–Nart primary citation at the exact use and its bibliography entry.',
       'Removed four production-history phrases while preserving mathematical source credit.',
       'Clarified the physical PDF page convention and original cote67 inspection scope in provenance.',
       'Removed an obsolete working-packet sentence and clarified the historical scope of the first gate abstract.'],
    'provenance_changes':changed,
    'status':'Editorial delta awaits independent confirmation and the next clean shared PDF build; prior admission remains an immutable historical receipt.'}
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='provenance_changes'},ensure_ascii=False,indent=2))
