#!/usr/bin/env python3
"""Adopt the individually inspected nerve source maps; no mathematical verdict change."""
from pathlib import Path
import csv,json,hashlib,datetime
R=Path(__file__).resolve().parents[1];D=R/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:
  q=csv.DictReader(f,delimiter='\t');return q.fieldnames,list(q)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  q=csv.DictWriter(f,fieldnames=fields,delimiter='\t');q.writeheader();q.writerows(rows)
_,maps=read(D/'HUMAN_NERVE_DEFECTS_ENTRY_MAP.tsv');fa,adj=read(D/'ADJUDICATIONS.tsv');fi,inv=read(R/'INVENTORY.tsv');lookup={x['row_id']:x for x in adj};ii={x['row_id']:x for x in inv}
cat=json.loads((D/'HUMAN_NERVE_DEFECTS_SOURCE_CATALOG.json').read_text())['sources']
def author(k):
 if k.startswith('Illusie'):return 'Luc Illusie'
 if k.startswith('Stacks') or k.startswith('nerve-root-Stacks'):return 'The Stacks Project Authors'
 if k.startswith('Hatcher') or k=='nerve-root-Hatcher2002Moore':return 'Allen Hatcher'
 return {'nerve-root-Segal1968':'Graeme Segal','nerve-root-Groth2013':'Moritz Groth','nerve-root-GPS2014':'Moritz Groth; Kate Ponto; Michael Shulman','nerve-root-Maltsiniotis2011':'Georges Maltsiniotis','Chakhvashvili2025-nerve-comparison':'Gaga Chakhvashvili'}[k]
rows=[];changes=[]
for m in maps:
 eid=m['inventory_id'];a=lookup[eid];assert m['whole_entry_tier']=='d';keys=m['human_source_keys'].split('; ')
 assert all(k in cat for k in keys)
 rows.append({'eid':eid,'whole_entry_tier':'d','checked_statement_scope':m['checked_statement_scope_latex'],'human_source_keys':m['human_source_keys'],'human_exact_locations':m['human_exact_locations'],'human_component_tiers':m['human_component_tiers_roles_and_readers'],'whole_statement_search':m['whole_statement_search'],'who':m['who']+'; root approval: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root','literal_fault_boundary':m['literal_fault_boundary'],'mathematical_evidence':{k:a[k] for k in ['event_id','proof_record','proof_sha256','comparison_record','comparison_sha256']},'assembly':m['human_methods_and_assembly_latex'],'whole_entry_tier_reason':m['whole_entry_tier_reason']})
 credit='; '.join(dict.fromkeys(author(k) for k in keys))+'. Exact theorem/method/corrected-assertion roles, locators and reader limits in HUMAN_NERVE_DEFECTS_ENTRY_MAP.tsv and HUMAN_NERVE_DEFECTS_SOURCE_CATALOG.json. '
 if m['label']=='proposition-derived-decalage':credit+='Illusie VI6.6.2 supplies the derived-existence and standard-bar theorem; the explicit corrected coefficient/augmentation assembly is separate. '
 if 'IllusieII-induced-assertion-nerve' in keys:credit+='Illusie VI8.3.3 is the precise overbroad assertion corrected, not a theorem supporting its false conclusion. '
 credit+='The construction retains its preceding GPT-6 Astra (OpenAI), ChatGPT Pro mode credit and all recorded Claude Opus 5.5 checks. Current source-aware review: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root and /root/sources. No novelty claim.'
 changes.append({'row_id':eid,'before_credit':a['credited_to'],'after_credit':credit,'before_human_placement':a['human_source_placement']})
 a['credited_to']=credit;ii[eid]['credited_to']=credit;a['human_source_placement']='Whole-entry tier (d), individually approved in APPROVED_NERVE_HUMAN_PLACEMENTS_01.json; exact human components, actual readers, proof-access limits and literal variant faults retained. The false old modulus-zero clause remains false.' if m['label']=='cor-torsion' and eid.startswith('PAPER:ffae') else 'Whole-entry tier (d), individually approved in APPROVED_NERVE_HUMAN_PLACEMENTS_01.json; exact human components, actual readers and proof-access limits retained.'
assert len(rows)==28 and len({x['eid'] for x in rows})==28
files=['HUMAN_NERVE_DEFECTS_ENTRY_MAP.tsv','HUMAN_NERVE_DEFECTS_ENTRY_MAP.md','HUMAN_NERVE_DEFECTS_CURRENT_STATEMENT_MAP.tsv','HUMAN_NERVE_DEFECTS_SOURCE_CATALOG.json','NERVE_DEFECTS_HUMAN_SOURCE_ADDENDUM.md','HUMAN_NERVE_DEFECTS_PLACEMENT_RECEIPT.json','HUMAN_NERVE_DEFECTS_PLACEMENT_RECEIPT_REVISION_02.json','NERVE_ROOT_ADDITIONAL_READINGS_03.json','independent/NERVE_DEFECTS_ROOT_COMPARISON.md','independent/NERVE_DEFECTS_REVIEW_BY_SOURCES.md']
p=D/'APPROVED_NERVE_HUMAN_PLACEMENTS_01.json';assert not p.exists()
obj={'root_approved_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root','human_placements':rows,'evidence_sha256':{n:sha(D/n) for n in files},'metadata_changes':changes,'boundary':'Root read all map scope families, complete source addendum and source catalog, and all mathematical proof/review packets. Seven earlier root readings and four additional root readings are separately recorded. Other named-source-worker readings retain that identity. Whole-entry assembly placement is not a novelty claim or approval of the old false clause. No proof file, verdict, historical event, checked mathematical scope, or printed field changed.'}
p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');write(D/'ADJUDICATIONS.tsv',fa,adj);write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'approved':28,'tier_d':28,'sha256':sha(p)},indent=2))
