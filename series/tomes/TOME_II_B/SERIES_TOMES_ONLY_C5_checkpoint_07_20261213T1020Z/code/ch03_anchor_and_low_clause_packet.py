#!/usr/bin/env python3
"""Exact inherited-ID anchor map and proof-free low-factor/editorial packet."""
import csv,json,hashlib
from pathlib import Path
from collections import defaultdict
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[2];BOOK=ROOT/'TOME_II_B';R=BOOK/'records/research'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def wr(name,rr):
 p=R/name
 with p.open('w',newline='')as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rr)
 return p
fams=tab(R/'CH03_CURRENT80_SCOPE_DESTINATIONS.tsv')
idx=tab(R/'CH03_SEMANTIC_INDEX_CENSUS.tsv')
res=tab(R/'CH03_ALL_RESULT_OCCURRENCES.tsv')
ideas=tab(R/'CH03_ALL_IDEA_OCCURRENCE_DECISIONS.tsv')
leaves=tab(R/'CH03_MANUSCRIPT_SCOPE_JOINS.tsv')
lib=tab(R/'CH03_LIBRARY_SCOPE_PROPOSAL.tsv');libby={x['row_id']:x for x in lib}
entr={x['eid']:x for x in tab(ROOT/'source/index/ENTRIES_TOME.tsv')}
summary=[];detail=[]
for f in fams:
 if f['actual_candidate_anchor_labels']=='not yet printed':continue
 fid=f['family_id'];ii=[x for x in idx if fid in x['scope_families'].split(';')]
 rr=[x for x in res if fid in x['scope_families'].split(';')]
 aa=[x for x in ideas if fid in x['scope_families'].split(';')]
 ll=[x for x in leaves if fid in x['scope_families'].split(';')]
 survivors=sorted(set(libby[x['row_id']]['surviving_library_number']for x in ii if x['row_id']in libby))
 summary.append(dict(family_id=fid,title=f['title'],candidate_labels=f['actual_candidate_anchor_labels'],
  current_anchor_locators=f['exact_current_anchor_locators'],
  exact_inventory_rows=';'.join(x['row_id']for x in ii),
  exact_inherited_eids=';'.join(x['source_id_as_census']for x in ii),
  exact_result_ledger_ids=';'.join(dict.fromkeys(x['source_id']for x in rr)),
  exact_idea_ids=';'.join(dict.fromkeys(x['source_id']for x in aa)),
  separate_idea_occurrences=';'.join(x['occurrence_id']for x in aa),
  manuscript_clause_ids=';'.join(x['clause_id']for x in ll),
  exact_library_survivor_numbers=';'.join(survivors),
  scope_limit=f['exact_retained_scope'],
  reading_limit='Exact existing semantic census joins reused; a label/ID join is not proof equivalence or admission. Source clauses and mixed scopes remain separate.',
  master_action='none'))
 for x in ii:
  b=libby.get(x['row_id'],{})
  detail.append(dict(family_id=fid,row_id=x['row_id'],source_eid=x['source_id_as_census'],
   actual_master_source_id=x['master_source_id_unchanged'],
   candidate_labels=f['actual_candidate_anchor_labels'],
   exact_source_statement_locator=entr.get(x['source_id_as_census'],{}).get('statement_at',x['statement_locator']),
   source_witness_limit=x['source_witness_limit'],
   source_library_number=b.get('source_library_number',''),
   surviving_eid=b.get('surviving_eid',''),
   surviving_library_number=b.get('surviving_library_number',''),
   surviving_url=b.get('surviving_url',''),exact_alias_chain=b.get('exact_alias_chain',''),
   admission='none; complete exact row scope must still be compared with the printed proposition'))

low=[]
for l in leaves:
 if not set(l['scope_families'].split(';'))&{'CH03-F002','CH03-F076'}:continue
 statement=l['source_clause']
 if l['clause_id']=='CH03-LEAF-002':
  statement='For X²: y1²=y2²=0; y1y2=y1 delta=y2 delta; delta²=chi y1y2.'
 if l['clause_id']=='CH03-LEAF-006':
  statement=('For X³, write d=delta123 and delta31=delta13. '
   'All yi²=0. delta12²=chi y1y2, delta23²=chi y2y3, delta31²=chi y3y1. '
   'delta12 delta23=delta12 delta31=delta23 delta31=d. '
   'delta12 y1=delta12 y2=y1y2; delta23 y2=delta23 y3=y2y3; delta31 y3=delta31 y1=y3y1. '
   'd y1=d y2=d y3=y1y2y3; d²=0; delta12 d=delta23 d=delta31 d=chi y1y2y3.')
 if l['clause_id']=='CH03-LEAF-007':
  statement=('The degree0,D,2D,3D spanning lists are respectively: '
   '1; (y1,y2,y3,delta12,delta23,delta31); '
   '(y1y2,y2y3,y3y1,delta12 y3,delta23 y1,delta31 y2,d); y1y2y3. '
   'Their sizes1,6,7,1 are not asserted dimensions.')
 if l['clause_id']=='CH03-LEAF-005':
  statement='The degree0,D,2D spanning lists on X² are1; (y1,y2,delta); y1y2. The printed source word basis requires correction; on P1, delta=y1+y2.'
 low.append(dict(packet_id=l['clause_id'],scope_families=l['scope_families'],kind='manuscript clause or documentary cancellation',
  exact_statement_or_request=statement,
  shared_setup='Cohomological low-factor formulas: smooth projective connected positive-dimensional X, D=2dimX, normalized top mark y, diagonal class of degreeD, chi=Euler characteristic. Chow versions need separate mark/top-Chern hypotheses; do not extend the cohomology table to arbitrary Chow marks.',
  source_locator=l['french_file']+':'+l['paired_lines']+'; '+l['english_file']+':'+l['paired_lines'],
  manuscript_locator=l['scan']+' (pencil folio one less than scan number where present)',
  original_inventory_rows=l['inventory_rows'],exact_eids=l['eids'],
  required_qualification=l['scope_and_correction'],
  proposed_destination='sec:ch03-diagonal-graphs for live low-factor formulas; sec:ch03-unresolved/documentary note for cancelled or blank fragments',
  proof_text_included='no',admission='none'))
for x in idx:
 if 'CH03-F075'not in x['scope_families'].split(';'):continue
 eid=x['source_id_as_census'];e=entr.get(eid,{})
 low.append(dict(packet_id=eid.rsplit(':',1)[-1],scope_families='CH03-F075',
  kind='editorial literal-completeness request, not a new theorem',
  exact_statement_or_request=x['exact_statement'],
  shared_setup='The numbered N01–N14 notes concern the stated canonical-draft lines; they do not supply a new original-manuscript body.',
  source_locator=e.get('statement_at',x['statement_locator']),
  manuscript_locator=('cote11 scans055/057 explicitly cited by N11; exact paired transcript receipts in CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv'if eid.endswith(':N11')else'not a separate manuscript assertion'),
  original_inventory_rows=x['row_id'],exact_eids=eid,
  required_qualification='Retain the specific editorial request and all source/version limits. Definition, notation, source credit and production repair are not independent theorem admissions.',
  proposed_destination='the exact relevant Chapter3 definition/proof/bibliography/method record; author-facing audit language belongs in records',
  proof_text_included='no inherited mathematical proof body',admission='none'))
outs=[wr('CH03_55_ANCHOR_INHERITED_ID_MAP.tsv',summary),wr('CH03_55_ANCHOR_INHERITED_ID_DETAILS.tsv',detail),
 wr('CH03_LOW_FACTOR_EDITORIAL_STATEMENTS_ONLY.tsv',low)]
md=['# Chapter3 low-factor and editorial clauses','',
 'This packet preserves10 exact paired-leaf clauses and14 numbered editorial requests. It contains statements, corrections and source locators, not inherited proof bodies. The mathematical low-factor table is cohomological under the common setup stated in the TSV; arbitrary Chow marks require the separate printed premises.','']
for x in low:
 md += ['## '+x['packet_id']+' · '+x['scope_families'],'',
 x['exact_statement_or_request'],'',
 '**Locator.** '+x['source_locator']+'; '+x['manuscript_locator']+'.','',
 '**Exact IDs.** '+x['original_inventory_rows']+'; '+x['exact_eids']+'.','',
 '**Limit.** '+x['required_qualification'],'']
p=R/'CH03_LOW_FACTOR_EDITORIAL_STATEMENTS_ONLY.md';p.write_text('\n'.join(md));outs.append(p)
receipt={'saved_utc':datetime.now(timezone.utc).isoformat(),'current_anchor_scope_groups':len(summary),
 'family_index_links':len(detail),'distinct_inventory_rows':len(set(x['row_id']for x in detail)),
 'low_editorial_clauses':len(low),'manuscript_clauses':sum(x['packet_id'].startswith('CH03-LEAF')for x in low),
 'editorial_requests':sum(x['kind'].startswith('editorial')for x in low),
 'outputs':[{'path':str(x.relative_to(BOOK)),'sha256':sha(x)}for x in outs],
 'scope':'55 analytical scope groups mapped to current candidate anchors. Distinct scopes and occurrences are not deduplicated as theorems; no mathematical admissions.',
 'master_mutations':False}
(R/'CH03_55_ANCHOR_LOW_PACKET_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(receipt,ensure_ascii=False))
