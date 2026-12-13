#!/usr/bin/env python3
"""Root approval of 43 exact human-provenance placements, with access correction."""
from pathlib import Path
import csv,datetime,hashlib,json,collections
R=Path(__file__).resolve().parents[1];D=R/'records';BASE=R.parents[1]
out=D/'APPROVED_SCHEMES_VARIANTS_HUMAN_PLACEMENTS_03.json';assert not out.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
rp=D/'SCHEMES_VARIANTS_03_RECEIPT.json';receipt=json.loads(rp.read_text())
assert sha(rp)=='87f9c01dbf0d7e96d3031ea03f2f16e2ac233b5931b0aae1cadadfcd8df9f677'
for meta in receipt['files']:assert sha(BASE/meta['path'])==meta['sha256'],meta['path']
maps=rows(D/'HUMAN_SCHEMES_VARIANTS_03_ENTRY_MAP.tsv');sources={x['key']:x for x in rows(D/'HUMAN_SCHEMES_VARIANTS_03_SOURCES.tsv')}
census={x['row_id']:x for x in rows(D/'HUMAN_ENTRY_CENSUS.tsv')}
assert len(maps)==len({x['eid'] for x in maps})==43
assert collections.Counter(x['tier'] for x in maps)=={'a':13,'d':30}
metadata_key='Ax1971-original-bibliography';approved=[]
for m in maps:
 eid=m['eid'];assert census[eid]['whole_entry_tier']==''
 allkeys=json.loads(m['human_source_keys']);keys=[k for k in allkeys if k!=metadata_key]
 assert keys and all(sources[k]['human_source']=='True' for k in keys)
 components={k:{a:sources[k][a] for a in ['bibliography','component_tier','reader','read_scope','boundary']} for k in keys}
 limit=m['scope_limit'];correction=m['credit_correction']
 if metadata_key in allkeys:
  limit+=' Root access correction: the original Ax publisher metadata is bibliographic credit only, with no effective mathematical access tier. The actual accessible human statement is Kuhlmann–Matusinski–Shkop (SD)/Theorem A, not an inspected original Ax proof.'
  correction+=' The frozen packet labels Ax metadata component (b); that label is not adopted. No held paywalled mathematical passage was available. Whole-entry (a) remains justified by the open human statement.'
 approved.append({'eid':eid,'whole_entry_tier':m['tier'],'checked_statement_scope':m['placed_scope'],
  'human_source_keys':'; '.join(keys),'human_exact_locations':json.dumps({k:sources[k]['exact_locator'] for k in keys},ensure_ascii=False),
  'human_component_tiers':json.dumps(components,ensure_ascii=False),
  'bibliographic_credits_without_mathematical_access':[sources[metadata_key]] if metadata_key in allkeys else [],
  'whole_statement_search':m['whole_statement_search']+' Frozen search log and exact-variant bindings retained. No memory-only placement.',
  'who':m['reader']+'; root approval: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
  'whole_entry_tier_reason':m['tier_reason'],'assembly':m['source_aware_method_comparison'],
  'scope_limit':limit,'credit_correction':correction,
  'exact_variant_bindings':'records/SCHEMES_VARIANTS_03_VARIANT_BINDINGS.tsv; records/SCHEMES_VARIANTS_03_LIBRARY_VARIANT_BINDINGS.tsv',
  'mathematical_status_changed':False,'printed_admission':False})
readings=[
 ('inputs/TOME_I_A/his_french/22/22_scan024.tex','entire transcription','Manuscript p.23 proposition and no-left-inverse reduction; previously read in this review.'),
 ('inputs/TOME_I_A/his_french/22/22_scan025.tex','entire transcription','Manuscript p.24 coordinate-series argument; previously read in this review.'),
 ('work/provenance_schemes_variants_03/Groth22_pdfpage_024.png','entire original-sheet image','Proposition with infinite coefficient differentials and positive number of variables, discrete topology, derivation reformulation. Root visually compared the proposition and visible reduction with the held transcription; some handwriting remains faint.'),
 ('work/provenance_schemes_variants_03/Groth22_pdfpage_025.png','entire original-sheet image','Coordinate derivations, direct-sum/product distinction, series-choice sketch and visible deletions. No claim of a fully polished proof in the manuscript; the source-worker completion is separately identified.'),
 ('work/provenance_schemes_variants_03/KMS2012_page1.png','entire first-page image','All hypotheses of (SD) and Theorem A read visually: arbitrary characteristic-zero differential field and constants containing the rationals. Single pair t, exp(t) yields transcendence over K(t). Both margin 13 June2012 and front date18 November2018 visible. Other pages are attributed to source worker.'),
 ('inputs/TOME_I_A/stacks/algebra.tex','ordinary lines18780–18843','Definition and full proof of arbitrary projectives as direct summands of free modules, Tag05CF; root read complete passage.')]
obj={'root_approved_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'root_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'human_placements':approved,'counts':{'a':13,'b':0,'c':0,'d':30},
 'packet_receipt_sha256':sha(rp),'evidence_sha256':{x['path']:x['sha256'] for x in receipt['files']},
 'root_map_review':'Entire380-line grouped map and complete scope comparison read. A potentially truncated map interval140–165 was re-read separately. All six new source receipts read in full; earlier inherited source access is attributed to its named original reader, not newly claimed here.',
 'root_additional_readings':[{'path':p,'sha256':sha(BASE/p),'scope':scope,'boundary':loc} for p,loc,scope in readings],
 'root_access_correction':{'source_key':metadata_key,'frozen_component_tier':'b','effective_mathematical_access_tier':None,'reason':'Publisher metadata/abstract only; original mathematical statement and proof not held/read. Bibliographic authorship remains credited. Actual open statement is Ax-SD-open-KMS2012.'},
 'variant_boundary':'55 registered variants and14 cleaned witnesses. Uniform v1 relation bound2(p+2q) and later2(p+q) remain distinct; no noetherian hypothesis transferred from a neighboring subsection. Positive-characteristic main five IDs excluded from this packet.',
 'preserved':'All219 historical events and original human/AI contributions remain in frozen credit bundle. Hua AI proof material is excluded from effective human sources while its human contributor/editor and AI production credits are preserved.',
 'no_tier_c':True,'mathematical_status_changed':False,'printed_admission':False,'strict_progress_review_movement':False,'human_expert_review':'none recorded','formal_verification':'none'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'approved':len(approved),'tiers':obj['counts'],'sha256':sha(out),'time':obj['root_approved_at']}))
