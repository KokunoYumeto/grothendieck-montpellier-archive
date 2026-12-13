#!/usr/bin/env python3
"""Admit the two completely checked composite path aliases, with exact scopes."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil

B=Path(__file__).resolve().parents[1]
S=B/'records/C3_FINMON_RECONCILIATION_03'
C=B/'records/C3_FINMON_PATH_SECOND_CHECK'
R=B/'records/C3_FINMON03_PHASE3_ADMISSION'
A='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
N=datetime.now(timezone.utc).isoformat()
ids=['B-01132','B-01133']

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read(p):
    with p.open(newline='') as f:
        z=csv.DictReader(f,delimiter='\t')
        return z.fieldnames,list(z)

assert not R.exists()
assert sha(S/'FINAL_MANIFEST.sha256')=='87ed2391985089c054098d7aed9bfb72af6e9c51995c968c4f8dd351e88dff3e'
for line in (S/'FINAL_MANIFEST.sha256').read_text().splitlines():
    h,name=line.split(None,1)
    assert sha(S/name.strip().lstrip('*'))==h
assert sha(C/'SEAL.json')=='7e72a55183395faebdc8ebd3187dd33f2a7b62c8fbe8ede7ebc9110a14a96d41'
second=json.loads((C/'SEAL.json').read_text())
for item in second['files']:
    p=C/item['file'];assert sha(p)==item['sha256'] and p.stat().st_size==item['bytes']
_,source_hashes=read(C/'SOURCE_HASHES.tsv')
for item in source_hashes:
    p=B.parent.parent/item['path'];assert sha(p)==item['sha256'] and p.stat().st_size==int(item['bytes'])

fields,rows=read(B/'INVENTORY.tsv')
_,candidates=read(S/'INVENTORY_CANDIDATE.tsv')
ef,events=read(B/'CHECK_EVENTS.tsv')
diff=[]
for rid in ids:
    old=next(r for r in rows if r['row_id']==rid)
    new=next(r.copy() for r in candidates if r['row_id']==rid)
    assert old['status']=='' and new['status']=='proved'
    new['place']='Chapters 4 and 13; exact clause-to-label and complete source/printed proof ranges in records/C3_FINMON_PATH_SECOND_CHECK/SECOND_CHECK.tex'
    new['processing_state']='Individually adjudicated at the complete candidate scope by original/printed reconciliation and a second exposed proof check; no new numbered theorem or core change.'
    new['checks']+=' Source-exposed second full check by /root/cover_statement_independent completed 2026-12-12T11:00:42.495293Z. All exact new and reused read scopes, including repaired truncated displays and proof endings, are in C3_FINMON_PATH_SECOND_CHECK. Root read that entire 29418-byte LaTeX report, both complete candidates and exact authoritative index rows, and checked all sealed files and 39 source/provenance hashes at admission '+N+'. Root does not claim a fresh full reading of every underlying source proof or human input.'
    outcome=('Complete composite path/source assertion checked at its exact scope: marked all-type inclusion, actual type sequence and specified comparison maps, exact right-cone and full parallel-pair examples, global versus finite tests, local/fibrant presentations, strict unions, representability and the three distinct retraction conclusions.' if rid=='B-01132' else 'Complete composite audit checked at its exact scope: crown-to-parallel-pair nerve weak equivalence, primitive infinite-order loop obstruction, five-arrow pointed example without a finite-product premise, countable rational complexes and bounded finite-poset resolution, canonical global ind-unit and specified path comparisons. The rational sphere and point are not used as weakly equivalent tests.')
    outcome+=' Full exposed second proof check and exact dependencies: records/C3_FINMON_PATH_SECOND_CHECK. Root admission reasoning: records/C3_FINMON03_PHASE3_ADMISSION/ROOT_REVIEW.tex. No new blind FIRST, fresh human review or all-ancestor certification is claimed.'
    for when,who,kind in [('2026-12-12T11:00:42.495293+00:00','/root/cover_statement_independent','source-exposed second proof check'),(N,'root','proof-check admission review')]:
        events.append(dict(statement_id=rid,date=when,who=A+'; '+who,type=kind,outcome=outcome,original_statement_id=old['source_id']))
    rows[rows.index(old)]=new;diff.append(dict(before=old,after=new))

review=r'''\section*{Root admission of the two remaining FINMON03 path aliases}
Root read the complete sealed second-check report, both complete candidate
statements, and both authoritative index records. The exact source and
printed proofs were read by the two named exposed workers. The second
worker's full clause map, new and reused reading events, proof-ending
supplements, and limitations are retained. Root verified every sealed file
and all $39$ recorded source/provenance hashes. This is not a claim that
root freshly read every original proof or every human ancestor.

\paragraph{B-01132.}
The marking is a wide subcategory; it need not already contain all
isomorphisms or be saturated. The marked-reduction and local-reflection
proofs establish the specified inclusion and effect map, with units,
composition and endpoint actions. The projective type sequence is an actual
diagram reaching every type. Mapping-poset clamps and bounded finite
homotopy data prove the specified sequential comparison without falsely
assuming that the whole type category is filtered. The separate
Grothendieck-to-filtered-colimit argument uses filteredness of the sequence.

The right-cone example retains its exact arrow direction and marking. Gauge
normalization gives the group category times a contractible interval poset,
and the contractions remain categorical after applying functor categories
on arbitrary small tests. Its localization mapping space is the stated
classifying space. The fully marked parallel pair gives finite-image
functions from the component set to the integers. Its actual symmetric
path union is nonlocal: a finite zigzag changes the chosen fence height by
a uniformly bounded amount, whereas admissible maps have unbounded height.
Thus the infinite discrete comparison really omits infinite-image functions.

For an arbitrary globally invariant sequential ind-object, the canonical
groupoid-completion unit gives the stated telescope comparison on the
original sequence. Finite presentation of the test's fundamental groupoid
is the hypothesis needed to realize generators, relations and natural
isomorphisms at one stage. No assertion that every finite category has a
finite CW nerve is used. Local fibrant full-inclusion presentations exist,
but locality and representation by the union do not follow from fibrancy.
The finitary-symmetric-group shift has the same ind-morphism and a different
union map, establishing the necessary distinction between strict equality
and equality modulo finite zigzags.

Stage-bounded union functors are precisely the strict ind-morphisms for
literal full-inclusion systems. Representability on the categorical
homotopy category is equivalence to a constant ind-object. The retraction
argument first proves realized homotopy using a fibrant path object and the
given cofibration, without requiring the ambient category to be cofibrant.
Locality strengthens this to categorical homotopy. For a groupoid target,
conjugation gives a natural isomorphism under the weaker full-inclusion
hypothesis. These three conclusions remain distinct in the admitted row.

\paragraph{B-01133.}
The crown map to the parallel pair is a nerve weak equivalence of degree
$\pm1$, not an equivalence of categories. The suspension-poset functor
category over the parallel pair retracts to the sphere and has trivial
fundamental group, while the crown test supplies a loop pairing to one
with the primitive integral sphere class. This proves infinite order and
failure of the specified restriction comparison.

The pointed-set example has exactly five arrows and identities marked.
Its constant-endpoint presheaves are powers of the ordinary hom-sets
indexed by connected components, including the empty test. The zero object
represents the trivial loop-group functors coherently, while the distinct
zero and identity endomorphisms keep the localization nonterminal. No
finite-product hypothesis is silently added.

For bounded finite-dimensional rational complexes, the mapping space from
degree zero to degree two has type $K(\mathbb Q,2)$. The finite-poset
resolution is a bounded complex of representable summands indexed by strict
chains; its augmentation and last-face transport identify the localized
Hom group with $H^2$ of the poset nerve. Boundedness is essential and is
actually checked. The failure of all-small-test invariance follows from the
global groupoid criterion or the nonzero second mapping homotopy group,
not from comparing a sphere and a point as if they were weakly equivalent.
The reused global ind-unit and the path/sequential clauses keep their
precise earlier proofs and hypotheses.

Both exact composite claims are proved by their inherited printed proofs.
No new numbered result, core text, priority claim, human review or fresh
statement-blind derivation is created by this metadata admission.
'''
R.mkdir()
for p,cols,data in [(B/'INVENTORY.tsv',fields,rows),(B/'CHECK_EVENTS.tsv',ef,events)]:
    shutil.copy2(p,R/(p.name+'.before'))
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
(R/'ROOT_REVIEW.tex').write_text(review)
(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff,indent=2)+'\n')
orig=[r for r in rows if r['source']=='index'];opened=lambda r:any(s in r['status'].lower() for s in ('open','partial'))
counts=dict(determinate=sum(bool(r['status']) and not opened(r) for r in orig),open_or_partial=sum(opened(r) for r in orig),pending=sum(not r['status'] for r in orig))
assert counts==dict(determinate=2983,open_or_partial=28,pending=1612)
receipt=dict(at_utc=N,attribution=A,source_rows=ids,numbered_added=0,core_changed=False,counts=counts,source_manifest_sha256=sha(S/'FINAL_MANIFEST.sha256'),second_check_seal_sha256=sha(C/'SEAL.json'),source_hashes_verified=len(source_hashes),inventory_sha256=sha(B/'INVENTORY.tsv'),root_review_sha256=sha(R/'ROOT_REVIEW.tex'),scope='The two complete original composite path/audit entries at the exact candidate scopes; all nine FINMON03 candidates now individually adjudicated.',new_human_review=False,new_independent_first=False)
(R/'ADMISSION.json').write_text(json.dumps(receipt,indent=2)+'\n')
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
    p=B/name
    if not p.exists():continue
    t=p.read_text();cut=t.find('\n## ',1);cut=len(t) if cut<0 else cut
    p.write_text(t[:cut].replace('2981 determinate, 28 open or partial, and 1614 pending','2983 determinate, 28 open or partial, and 1612 pending')+t[cut:])
entry='\n## Remaining FINMON03 path aliases reconciled — '+N+'\n\nB-01132 and B-01133 are proved at their complete exact source scopes after the named exposed full-proof checks and root admission review. All nine candidates from FINMON03 now have individual decisions. No new numbered theorem or core text. Original inventory: 2983 determinate, 28 open or partial, 1612 pending. Evidence: records/C3_FINMON03_PHASE3_ADMISSION and records/C3_FINMON_PATH_SECOND_CHECK.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with p.open('a') as f:f.write(entry)
(R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.name+'\n' for p in sorted(R.iterdir()) if p.is_file()))
print(json.dumps(receipt,indent=2))
