#!/usr/bin/env python3
"""Summarize only individually approved human placements. No heuristic admission."""
from pathlib import Path
import csv,json,datetime,hashlib,collections
R=Path(__file__).resolve().parents[1]; D=R/'records'
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
snap=json.loads((D/'APPROVED_ARITHMETIC_BATCH_01.json').read_text())
approved={x['eid']:dict(x,evidence='records/APPROVED_ARITHMETIC_BATCH_01.json') for x in snap['rows']}
c=json.loads((D/'APPROVED_DIAGRAMS_CURVE_BATCH_01.json').read_text())['curve_row']
approved[c['eid']]=dict(c,evidence='records/APPROVED_DIAGRAMS_CURVE_BATCH_01.json')
extra=D/'APPROVED_CONSTRUCTIBLE_BATCH_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['rows']:approved[x['eid']]=dict(x,evidence='records/APPROVED_CONSTRUCTIBLE_BATCH_01.json')
extra=D/'APPROVED_HENSELIAN_B_PRIME_BATCH_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_HENSELIAN_B_PRIME_BATCH_01.json')
extra=D/'APPROVED_HENSELIAN_HUMAN_PLACEMENTS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_HENSELIAN_HUMAN_PLACEMENTS_01.json')
extra=D/'APPROVED_DEPTH_DIAGRAMS_NATURAL_HUMAN_PLACEMENTS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_DEPTH_DIAGRAMS_NATURAL_HUMAN_PLACEMENTS_01.json')
extra=D/'APPROVED_HUMAN_SCOPE_CLARIFICATIONS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['clarifications']:
  approved[x['eid']]['checked_statement_scope']=x['checked_statement_scope']
  approved[x['eid']]['evidence']+='; records/APPROVED_HUMAN_SCOPE_CLARIFICATIONS_01.json'
extra=D/'APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json')
extra=D/'APPROVED_NERVE_HUMAN_PLACEMENTS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_NERVE_HUMAN_PLACEMENTS_01.json')
for filename in ('APPROVED_FIXED_BOUNDARY_HUMAN_PLACEMENTS_01.json', 'APPROVED_SCHEMES_CORE_HUMAN_PLACEMENTS_01.json', 'APPROVED_HUA_ORIGIN_CORRECTIONS_01.json', 'APPROVED_SA12_SUPPLEMENT_HUMAN_PLACEMENTS_01.json', 'APPROVED_SCHEMES_VARIANTS_HUMAN_PLACEMENTS_02.json', 'APPROVED_POSITIVE_CHARACTERISTIC_MAIN_01.json', 'APPROVED_SCHEMES_VARIANTS_HUMAN_PLACEMENTS_03.json', 'APPROVED_VALUATION_INERTIA_01.json', 'APPROVED_NETWORK_MAIN_ISOLATED_RECONSTRUCTION.json', 'APPROVED_NETWORKS_VARIANTS_HUMAN_PLACEMENTS_04.json', 'APPROVED_NETWORK_SOURCE_ISOLATED_RECONSTRUCTION.json', 'APPROVED_MONODROMY_VARIANTS_HUMAN_PLACEMENTS_01.json', 'APPROVED_PROARTINIAN_LIFTING_ISOLATED_RECONSTRUCTION.json', 'APPROVED_DELIGNE_VARIANTS_HUMAN_PLACEMENTS_01.json'):
 extra=D/filename
 if extra.exists():
  for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/'+filename)
extra=D/'APPROVED_COHEN_VARIANTS_HUMAN_PLACEMENTS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_COHEN_VARIANTS_HUMAN_PLACEMENTS_01.json')
extra=D/'APPROVED_REGIMM_PD_VARIANTS_HUMAN_PLACEMENTS_01.json'
if extra.exists():
 for x in json.loads(extra.read_text())['human_placements']:approved[x['eid']]=dict(x,evidence='records/APPROVED_REGIMM_PD_VARIANTS_HUMAN_PLACEMENTS_01.json')
extra=D/'APPROVED_HENSELIAN_B_CLEAN_HUMAN_SUPPLEMENT.json'
if extra.exists():
 supplement=json.loads(extra.read_text())
 for eid in supplement['exact_rows']:
  p=approved[eid]
  p['human_source_keys']+='; HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM'
  p['human_exact_locations']+='; Additional independent construction: Lipman, Stacks Theorem54.14.5 (0BGP); Stacks0BIC/0BI4/03GX/031T/025L/07QS/04GG/03QO/03AJ/0A6G/0BQ8/00KV, exact statements and boundaries in HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM.md.'
  p['human_component_tiers']+='; Additional components: (a), official human Stacks text, root readings recorded separately; no change to whole-entry tier.'
  p['evidence']+='; records/APPROVED_HENSELIAN_B_CLEAN_HUMAN_SUPPLEMENT.json'
extra=D/'APPROVED_HENSELIAN_A_ISOLATED_HUMAN_SUPPLEMENT.json'
if extra.exists():
 supplement=json.loads(extra.read_text())
 for eid in supplement['exact_rows']:
  p=approved[eid]
  p['human_source_keys']+='; HENSELIAN_A_ISOLATED_HUMAN_SUPPLEMENT'
  p['human_exact_locations']+='; Alternative reconstruction: Stacks0202/03GN/00KQ/0A0C/03SA; HHW Definition1.9, Corollaries2.31,2.34; same-worker stress test Stacks03GX/09XI. Exact scopes and actual readers in HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json and the frozen stress test.'
  p['human_component_tiers']+='; Additional open human components: (a); whole-entry tier unchanged. No claim of recursive reproof of all cited human dependencies.'
  p['evidence']+='; records/APPROVED_HENSELIAN_A_ISOLATED_HUMAN_SUPPLEMENT.json'
_,sources=read(D/'HUMAN_ARITHMETIC_SOURCES.tsv');names={x['source_key']:x['authors'] for x in sources}
fi,inv=read(R/'INVENTORY.tsv');fa,adju=read(D/'ADJUDICATIONS.tsv');lookup={x['row_id']:x for x in inv}
fixes=[]
for x in adju:
 if x['row_id'] not in approved:continue
 old=x['credited_to']
 if old.startswith('Human authors at the exact locators: '):
  p=approved[x['row_id']]; keys=p['human_source_keys'].split('; ')
  author_names=list(dict.fromkeys(names[k] for k in keys))
  marker='; assembly from the preceding input'
  suffix=old[old.index(marker):] if marker in old else ''
  corrected='; '.join(author_names)+'; exact locators in HUMAN_ARITHMETIC_ENTRY_MAP.tsv'+suffix
  x['credited_to']=corrected;lookup[x['row_id']]['credited_to']=corrected
  fixes.append({'row_id':x['row_id'],'before':old,'after':corrected})
if fixes:
 write(R/'INVENTORY.tsv',fi,inv);write(D/'ADJUDICATIONS.tsv',fa,adju)
 (D/'ARITHMETIC_CREDIT_NAME_CORRECTION.json').write_text(json.dumps({'recorded_at':stamp,'kind':'metadata correction only; no mathematical verdict or historical check changed','changes':fixes},ensure_ascii=False,indent=2)+'\n')
fields=['row_id','whole_entry_tier','placement_status','checked_scope','human_source_keys','human_exact_locations','human_component_tiers','whole_statement_search','evidence','original_reader','root_approval_record','printed_label']
rows=[]
for x in inv:
 p=approved.get(x['row_id'])
 if p:
  assert p['whole_entry_tier'] in ('a','b','c','d')
  rows.append(dict(row_id=x['row_id'],whole_entry_tier=p['whole_entry_tier'],placement_status='individually placed; not printed',checked_scope=p['checked_statement_scope'],human_source_keys=p['human_source_keys'],human_exact_locations=p['human_exact_locations'],human_component_tiers=p['human_component_tiers'],whole_statement_search=p['whole_statement_search'],evidence=p['evidence'],original_reader=p['who'],root_approval_record=p['evidence'],printed_label=x['printed_label']))
 else:
  rows.append(dict(row_id=x['row_id'],whole_entry_tier='',placement_status='whole-entry placement pending',checked_scope='',human_source_keys='',human_exact_locations='',human_component_tiers='',whole_statement_search='',evidence='',original_reader='',root_approval_record='',printed_label=x['printed_label']))
write(D/'HUMAN_ENTRY_CENSUS.tsv',fields,rows)
cnt=collections.Counter(x['whole_entry_tier'] for x in rows)
summary={'recorded_at':stamp,'inventory_rows':len(rows),'tiers':{t:cnt[t] for t in ('a','b','c','d')},'pending':cnt[''],'printed_rows':sum(x['printed_label']!='not printed' for x in rows),'complete_volume_census':False,'tier_c_searches':[],'tier_c_test':'No entry has been assigned tier(c); the negative claim is vacuous for admitted placements, not a claim that every source has been searched.','human_provenance_test':'Every individually placed row rests on the named human passages; inherited AI material is credited only as earlier work. Pending rows have not passed the human-provenance test.','count_note':'Whole-entry access tiers, separate from source-passage counts and mathematical verdicts. Printed admission remains zero.'}
(D/'HUMAN_ENTRY_CENSUS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
