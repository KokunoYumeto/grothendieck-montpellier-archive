#!/usr/bin/env python3
"""Exact supplied-catalogue 435.x links to separately reviewed printed clauses."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,re
W=Path('/workspace/scratch/5bf771930fc0');R=W/'TOME_II_B';D=R/'records'
read=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
mapping={
 '435.1':('thm:all-albanese-parameters','All four smooth parameter classes, both Albanese conventions, integral in every characteristic.'),
 '435.2':('lem:bloch-kills-albanese-ideal;thm:integral-albanese-cylinder','The two distinct clauses are the N-torsion annihilation and the integral transpose vanishing; all primes invertible in the base field.'),
 '435.3':('prop:albanese-projective-bundle;thm:rational-albanese-families','Integral projective-bundle decomposition and first existence range i>=4,d>=i+2. The rationality range is a separate catalogue entry.'),
 '435.4':('thm:rational-albanese-families','Rational eightfold and range i>=5,d-i>=3; proof also records distinction from projective space under birational equivalence.'),
 '435.5':('lem:suslin-albanese-kernel','Only its movement clause: ordinary Albanese isomorphism, Suslin/kernel surjections, proper-target evaluation preserved.'),
 '435.6':('lem:suslin-albanese-kernel','Only its divisible H and ordinary kernel plus all-n torsion-surjectivity clause, including characteristic-primary torsion.'),
 '435.7':('prop:albanese-surface-generators','Integral generation by smooth projective surfaces in every characteristic.'),
 '435.8':('thm:chow-albanese-sheaf','Large one-motivic sheaf quotient over Z[1/e], including integral characteristic-zero specialization; no finite-type representability inference.'),
 '435.9':('prop:ordinary-chow-rectangles','All three catalogue clauses: finite-field integral products, specified complex infinite-order rectangle, universal abelian additivity implying all rectangles. This is not the earlier quotient square-zero proposition.'),
 '435.10':('thm:albanese-defect','Maximal divisible subgroup and finite quotient, stable birational endpoint-adjacent defects, and finite-degree transfer.'),
 '435.11':('thm:fixed-target-family-converse;lem:generic-albanese-family-test;prop:albanese-product-kernels','Four fixed-target equivalent conditions plus one generic-value criterion. The product-kernel proposition supplies the exact Saito ideal definitions and equality used in condition four.'),
 '435.12':('prop:surface-support-defect','Integral Walker quotients with CH0 supported in dimension<=2 and the specified resolved-diagonal integer annihilating the ordinary one-cycle defect.'),
 '435.13':('thm:albanese-fourfold-even-degree','Specified 72-coefficient determinantal threefold times a generic Legendre curve, exact order-two defect and all projective-stabilization even-degree consequences.')
}
labels={}
for p in sorted((R/'chapters').glob('02*.tex')):
 for n,l in enumerate(p.read_text().splitlines(),1):
  for lab in re.findall(r'\\label\{([^}]+)\}',l):labels[lab]=f'{p.relative_to(R)}:{n}'
rows=[]
for x in read(W/'source/index/LIBRARY.tsv'):
 n=x['library_number']
 if n not in mapping:continue
 labs,scope=mapping[n]
 assert all(l in labels for l in labs.split(';'))
 rows.append({'library_number':n,'eid':x['eid'],'survivor_eid':x['survivor'] or x['eid'],
   'url':x['url'],'printed_labels':labs,'printed_source_locators':';'.join(labels[l] for l in labs.split(';')),
   'matched_scope':scope,'status':'exact catalogue/link placement proposal; no master admission or new proof validation',
   'evidence':'Full supplied LIBRARY_UNITS statement read; current printed statements matched. Canonical proof comparison and exposed referee remain separately recorded.'})
rows.sort(key=lambda r:int(r['library_number'].split('.')[1]));assert len(rows)==13
p=D/'CH02_CANONICAL435_PRINTED_MAP.tsv'
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
(D/'CH02_CANONICAL435_PRINTED_MAP_RECEIPT.json').write_text(json.dumps({
 'created_utc':datetime.now(timezone.utc).isoformat(),'rows':len(rows),'output_sha256':sha(p),
 'catalogue_sha256':sha(W/'source/index/LIBRARY.tsv'),
 'chapter_file_sha256':{str(p.relative_to(R)):sha(p) for p in (R/'chapters').glob('02*.tex')},
 'mathematical_admissions':0,'notes':'Several library statements split across current labels; those distinctions are explicit. Source originals are not copied into the deliverable.'},indent=2)+'\n')
print(p,sha(p))
