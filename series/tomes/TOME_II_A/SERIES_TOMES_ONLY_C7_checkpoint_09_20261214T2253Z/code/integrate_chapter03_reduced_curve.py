"""Apply the root-reviewed, source-verified Chapter 3 reduced-curve delta once."""
from pathlib import Path
import csv
import hashlib
import io
import json
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parents[1]
def sha(b):
    return hashlib.sha256(b).hexdigest()

expected = {
    'chapters/ch03_crystalline_boundaries.tex': 'd6c19f62b1a8ca99a87a667aed840952c8aff863d248e9098618a6e16a9c3e19',
    'chapters/04_crystals_cartier.tex': '14e793256a8e59d59179d7b6cab4a95961c746fa98402440376acb41b1deb22f',
    'TOME_references.bib': '081a8930e3745977efa4c8be494276ed894fc092bf7cbe596d9d1dafce6d00fe',
    'LITERATURE.tsv': '5a434d7082501c8f5ec13e73d09176fbe0ae779b82d700de9bae46f92b2ac935',
}
paths = list(expected) + ['chapters/00_new_findings.tex']
before = {p: (BASE/p).read_bytes() for p in paths}
for p, h in expected.items():
    assert sha(before[p]) == h, p
receipt_path = BASE/'records/CHAPTER03_REDUCED_CURVE_AND_H_SUMMARIES_INTEGRATION.json'
assert not receipt_path.exists()
paragraph = (BASE/'records/CHAPTER03_ARAPURA_KANG_REDUCED_CURVE_PROPOSED.tex').read_text()
assert sha(paragraph.encode()) == 'eae40288b66a6cec5ca4173ddb6f781cc5aaa4441900f257bd58dea0bc83778b'
paragraph = paragraph.replace(r'C:\quad X^5+Y^5+X^2Y^2Z=0', r'C:\quad F(X,Y,Z)=X^5+Y^5+X^2Y^2Z=0')
paragraph = paragraph.replace(' \\ \\geq\\\n', ' \\geq\n')
paragraph = paragraph.replace('shows that the origin is its only singular point.',
    'forces \\(xy=0\\) at a singular point; substitution in \\(f=0\\)\n'
    'then gives \\(x=y=0\\). The origin is indeed singular.')
pd = before[paths[0]].decode()
anchor = '\\begin{definition}[Finite-target differentials]'
assert pd.count(anchor) == 1
pd = pd.replace(anchor, paragraph+'\n'+anchor)
wrapper = before[paths[1]].decode()
old = 'an affine diagonal calculation over an arbitrary base and, for\nseparated \\(X/S\\), a global Zariski hypercohomology description.'
new = 'an affine diagonal calculation with structural coefficients over an\narbitrary base and, for separated \\(X/S\\), a global Zariski\nhypercohomology description with those coefficients.'
assert wrapper.count(old) == 1
wrapper = wrapper.replace(old, new)
findings = before['chapters/00_new_findings.tex'].decode()
old = ('The restricted locally retracting PD site has the precise affine\n'
       'cohomology formula and, for separated \\(X/S\\), a global formula in\n'
       'actual inverse-limit sheaves over an arbitrary base.')
new = ('For structural coefficients, the restricted locally retracting PD site\n'
       'has the precise affine cohomology formula and, for separated \\(X/S\\),\n'
       'a global formula in actual inverse-limit sheaves over an arbitrary base.')
assert findings.count(old) == 1
findings = findings.replace(old, new)
bib_add = (BASE/'records/CHAPTER03_ARAPURA_KANG_BIBLIOGRAPHY_PROPOSED.bib').read_bytes()
assert sha(bib_add) == 'f737cf7aa976e869ff931e0a0d8dc80a0e8aa4854efe4695b5dbb14a7d79639b'
assert b'TomeACh03ArapuraKang2011' not in before['TOME_references.bib']
reader = csv.DictReader(io.StringIO(before['LITERATURE.tsv'].decode()), delimiter='\t')
rows = list(reader)
rows.append(dict(zip(reader.fieldnames, [
    'TomeACh03ArapuraKang2011', 'Arapura, Donu and Kang, Su-Jeong',
    'Kähler–de Rham Cohomology and Chern Classes', '2011',
    'Section 1 p1154; Lemma4.1/Proposition4.2 pp1163–1164; Corollary4.3 p1164; Example4.4 p1165',
    'Chapter3, ex:ch03-reduced-curve-betti',
    'Known reduced projective curve discrepancy for the full exterior algebraic Kähler complex; cited mu=11,tau=10',
    'verified: source-aware agent native1153,1154,1163–1165; root native1154,1163–1165; exact source audit retained; no invariant recomputation claimed',
    'external_sources/chapter03_primary/arapura_kang_2011.pdf',
    'https://www.math.purdue.edu/~arapura/preprints/kahlerdr.pdf',
    '2ed5bb128208b57160b08a5b4470534831858f85fa8da8d2d394a77f37970389',
])))
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=reader.fieldnames, delimiter='\t', lineterminator='\n')
w.writeheader(); w.writerows(rows)
after = {
    paths[0]: pd.encode(), paths[1]: wrapper.encode(),
    'TOME_references.bib': before['TOME_references.bib'].rstrip()+b'\n\n'+bib_add,
    'LITERATURE.tsv': out.getvalue().encode(),
    'chapters/00_new_findings.tex': findings.encode(),
}
receipt = {
    'applied_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': '/root',
    'kind': 'Source-aware integration of known input and full elementary projective hypothesis check; two explicit H summaries',
    'root_native_pages_actually_viewed_before_application': [1154,1163,1164,1165],
    'source_audit_sha256': 'afa7bf096193a5b535e299fd03ba41d27da958c638820b2d78bc331d0e2c2f1c',
    'proposal_deltas': ['Name F in the equation', 'Normalize display spacing', 'Spell out the singular-point implication xy=0 then x=y=0'],
    'mu_tau_recomputed': False,
    'shared_inventory_or_check_events_changed': False,
    'files': [{ 'path':p, 'before_sha256':sha(before[p]), 'after_sha256':sha(after[p])} for p in paths],
    'production_gate': 'Requires successor proof/source comparison, both builds and bounded visual checks before inventory promotion',
}
for p, data in after.items():
    (BASE/p).write_bytes(data)
receipt_path.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
