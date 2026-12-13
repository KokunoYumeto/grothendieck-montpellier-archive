#!/usr/bin/env python3
"""Approve nine individually reviewed source placements; preserve all eight holds."""
from pathlib import Path
import csv, datetime, hashlib, json, collections
R=Path(__file__).resolve().parents[1]
D=R/'records'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
output=D/'APPROVED_MONODROMY_VARIANTS_HUMAN_PLACEMENTS_01.json'
assert not output.exists()
manifest=D/'HUMAN_MONODROMY_VARIANTS_01_FREEZE.json'
freeze=json.loads(manifest.read_text())
for x in freeze['files']:
    assert sha(Path(x['path']))==x['sha256'], x['path']
for p,digest in freeze['input_selection_hashes'].items():
    assert sha(Path(p))==digest, p
assert sha(Path(freeze['registrar_code']['path']))==freeze['registrar_code']['sha256']
data=json.loads((D/'HUMAN_MONODROMY_VARIANTS_01_ENTRY_MAP.json').read_text())
eligible=[x for x in data['entries'] if x['approval_eligible']]
held=[x for x in data['entries'] if not x['approval_eligible']]
assert len(eligible)==9 and len(held)==8
assert collections.Counter(x['whole_entry_tier'] for x in eligible)=={'a':8,'d':1}
assert all(x['raw_complete'] and not x['missing_tail'] for x in eligible)
assert all(not x['raw_complete'] and not x['whole_entry_tier'] for x in held)
census={x['row_id']:x for x in read(D/'HUMAN_ENTRY_CENSUS.tsv')}
assert all(not census[x['row_id']]['whole_entry_tier'] for x in data['entries'])
assert all(x['row_id']!='E:DOSSIER_EGA_SGA:C-SA13-227' for x in data['entries'])
before={str(p.relative_to(R)):sha(p) for p in [R/'INVENTORY.tsv',D/'ADJUDICATIONS.tsv',D/'INPUT_CHECKS.tsv']}
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
placements=[]
for x in eligible:
    placements.append({'eid':x['row_id'],'whole_entry_tier':x['whole_entry_tier'],
      'checked_statement_scope':x['checked_scope'],
      'human_source_keys':x['human_source_keys'],
      'human_exact_locations':x['human_exact_locations'],
      'human_component_tiers':x['human_component_tiers'],
      'whole_statement_search':x['whole_statement_search'],
      'who':x['original_reader'],
      'source_relation_and_limits':x['source_relation_and_limits'],
      'raw_text_sha256':x['raw_text_sha256'],
      'raw_complete':True,'new_mathematical_verdict':'none','printed_label':'not printed'})
root_reads=[]
for s in ['008','009','031','046','050','078','098','099','100','101']:
    p=R.parents[1]/'inputs/TOME_I_A/his_french/34'/('34_scan'+s+'.tex')
    root_reads.append({'path':str(p),'sha256':sha(p),'scope':'Entire supplied per-scan transcription read; no original-image collation claimed.'})
sg=R.parents[1]/'inputs/TOME_I_A/latex_sources/SGA7_FR/current/expose_IX_body.tex'
root_reads.append({'path':str(sg),'sha256':sha(sg),'scope':'Lines1736–1784, including full Proposition5.14(a,b), proof and Corollary5.15 with proof; collateral paragraphs retained as exposure.'})
receipt={'root_approved_at':now,'root_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'packet_freeze':str(manifest.relative_to(R)),'packet_freeze_sha256':sha(manifest),
 'root_review_completed':True,
 'root_review_scope':'Entire readable17-entry map; complete source catalog, all42 actual-access records and search/download limits; all nine complete raw imported objects including their credits, prior reviews and statement variants; own complete bounded source readings listed below. Hash validation of all frozen packet artifacts. The eight missing tails were not read or reconstructed.',
 'root_human_readings':root_reads,
 'root_reading_interval_utc':['2026-12-10T05:46:38+00:00',now],
 'human_placements':placements,
 'held_rows':[{'eid':x['row_id'],'reason':x['missing_tail'],'whole_entry_tier':''} for x in held],
 'source_recovery_receipt':'records/SOURCE_RECOVERY_DOSSIER_RECEIPT.json',
 'source_recovery_receipt_sha256':sha(D/'SOURCE_RECOVERY_DOSSIER_RECEIPT.json'),
 'source_recovery_reader':'/root/sources; root read the whole recovery report, not every search result',
 'source_boundaries':['SGA7 I Exposé IX5.14(a) states the prime-to-p equivalence;5.14(b),5.15 state the p-adic sufficiency and existence of counterexamples to necessity. Serre communication credit retained; cited original book passage remains unopened.',
  'The exact q=1+5 counterexample remains inherited reviewer assembly, tier(d); no new proof or algebraization/logarithm check asserted.',
  'The manuscript explicitly states the whole conditional resolution route, the H0 descent correction, the complementary duality degree, and the unconditional prime-to-p finite-generation statement. Later finite-presentation and alterations comments remain separately bounded.',
  'Human statements are eligible source passages even without a printed proof; this approval does not become mathematical admission.'],
 'protected_files_before':before,'new_mathematical_checks':0,'new_strict_progress':0,
 'printed_admission':False,'tome_b_opened':False,'all_prior_freezes_preserved':True}
output.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
output.chmod(0o444)
assert before=={str(p.relative_to(R)):sha(p) for p in [R/'INVENTORY.tsv',D/'ADJUDICATIONS.tsv',D/'INPUT_CHECKS.tsv']}
print(json.dumps({'approved_at':now,'placements':9,'tiers':{'a':8,'d':1},'held':8,'approval_sha256':sha(output),'mathematical_files_unchanged':True},indent=2))
