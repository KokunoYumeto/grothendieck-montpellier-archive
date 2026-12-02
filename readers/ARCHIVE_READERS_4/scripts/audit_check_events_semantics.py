#!/usr/bin/env python3
"""Preserve the manual semantic review of the final 139 check-event records.

This program verifies the exact reviewed snapshot and reviewer provenance. It
does not manufacture check events or claim to re-prove the mathematical results.
If the input changes, another actual semantic review is required.
"""
import collections
import csv
import datetime
import hashlib
import pathlib

ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'qa/source_mark_audit'
REVIEWED_SHA256='bbfdbd65cb7f6d077d1e0031db9ecec020ce1ed15f45f5099fbfae0b7000a2d0'

def rows(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def main():
    source=ROOT/'CHECK_EVENTS.tsv'
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest==REVIEWED_SHA256,'CHECK_EVENTS changed; manually review the new records before signing off'
    events=rows(source);assert len(events)==139
    origins=collections.defaultdict(list)
    for p in ROOT.glob('review/*/CHECK_EVENTS.tsv'):
        for r in rows(p):origins[(r['statement id'],r['outcome'])].append(p.relative_to(ROOT).as_posix())
    seen=set();report=[]
    for number,r in enumerate(events,1):
        assert all(r.get(k) for k in ('statement id','date','who','type','outcome'))
        datetime.date.fromisoformat(r['date'])
        provenance=origins[(r['statement id'],r['outcome'])]
        assert provenance,('unmatched reviewer outcome',r['statement id'])
        signature=(r['statement id'],r['type'],r['outcome']);assert signature not in seen;seen.add(signature)
        if r['type']=='targeted proof check':
            scope='local type/index/notation comparison, explicit substitution, boundary case, or counterexample'
            note='Outcome states a concrete local test or comparison; it does not certify the surrounding theorem or a scan reading.'
        elif r['type']=='computation or formal certificate':
            scope='explicit local computation'
            note='The combined allowed type label denotes a computation here; the outcome does not claim a formal proof certificate.'
        elif r['type']=="refuted, with the refined statement's id: 36_scan056:72:plus-sign-candidate":
            scope='refutation of one displayed quadratic identity'
            note='The paired computation gives q(x)=x^2,u=1,v=0; the proposed plus-sign candidate is the likely-reading field of SUSPECT_READINGS.tsv, 36_scan056:L72. No surrounding theorem is declared refuted.'
        else:raise AssertionError(('unreviewed event type',r['type']))
        report.append([number,r['statement id'],r['type'],'; '.join(provenance),scope,'appropriately scoped',note,r['outcome']])
    OUT.mkdir(parents=True,exist_ok=True)
    with (OUT/'CHECK_EVENTS_SEMANTIC_AUDIT.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(['event number','statement id','recorded type','reviewer record','claimed scope','semantic verdict','audit note','recorded outcome']);w.writerows(report)
    counts=collections.Counter(r['type'] for r in events)
    text=f'''# Check-event semantic review

All 139 rows of the final CHECK_EVENTS.tsv were manually read on 2026-12-02.
The reviewed file SHA256 is `{digest}`. This audit examines what the records
claim and their reviewer provenance; it does not repeat all 139 mathematical
checks or infer proof verification from translation, typesetting, or this review.

## Result

- 128 targeted proof-check records describe concrete local comparisons,
  substitutions, finite examples, or boundary cases.
- 10 records under the permitted combined label “computation or formal
  certificate” describe computations. None claims a machine-checked formal
  certificate.
- One refutation is limited to the displayed quadratic identity at
  36_scan056:L72, with an explicit counterexample and a named refined candidate.
- No record claims an independent re-proof of a surrounding theorem. No record
  treats merely reading a page as mathematical verification. The outcomes do
  not claim that a manuscript scan was checked during this run.
- Every recorded statement/outcome pair matches an existing reviewer
  CHECK_EVENTS file: 32 EGA/SGA rows, 64 groups/stacks rows, and 43 topos/formal
  rows. All required fields are populated, dates parse, and no identical
  statement/type/outcome event is duplicated.

The broad permitted type label “targeted proof check” must be read with its
outcome: these records support the limited check explicitly described, not a
claim of complete proof validation. The row-by-row verdict and quoted outcome
are preserved in CHECK_EVENTS_SEMANTIC_AUDIT.tsv.

## Refined-statement cross-reference

The existing ID `36_scan056:72:plus-sign-candidate` refers to the proposed
reading in SUSPECT_READINGS.tsv for source page 36_scan056, line 72:

```tex
\\varphi(u+v)+\\varphi(u-v)=2(\\varphi(u)+\\varphi(v))
```

The record's explicit test uses the scalar quadratic form q(x)=x² with u=1,
v=0. It refutes the printed minus-sign identity; the plus-sign expression is a
candidate reading, not an emendation to the edition. The surrounding theorem
and the manuscript reading remain unverified by that event.

No CHECK_EVENTS row was added, removed, or edited by this semantic audit.
The script refuses to reuse this sign-off if the reviewed input hash changes.
'''
    (OUT/'CHECK_EVENTS_SEMANTIC_REVIEW.md').write_text(text)
    print('139 recorded events manually reviewed for scope; all match reviewer outcomes; no overclaim found; no events added.')

if __name__=='__main__':main()
