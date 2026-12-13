#!/usr/bin/env python3
"""Record root's completed twenty-entry provenance review, without math admission."""
from pathlib import Path
import csv, datetime, hashlib, json

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT/'records'
BASE = ROOT.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

target = REC/'APPROVED_SA12_SUPPLEMENT_HUMAN_PLACEMENTS_01.json'
assert not target.exists()
receipt = json.loads((REC/'SA12_SUPPLEMENT_01_RECEIPT.json').read_text())
for name, meta in receipt['files'].items():
    assert sha(REC/name) == meta['sha256'], name
maps = read(REC/'HUMAN_SA12_SUPPLEMENT_01_ENTRY_MAP.tsv')
sources = {x['key']: x for x in read(REC/'HUMAN_SA12_SUPPLEMENT_01_SOURCES.tsv')}
current = {x['row_id']: x for x in read(REC/'HUMAN_ENTRY_CENSUS.tsv')}
assert len(maps) == 20
assert len({x['eid'] for x in maps}) == 20
rows = []
for m in maps:
    eid = m['eid']
    assert current[eid]['whole_entry_tier'] == ''
    keys = json.loads(m['human_source_keys'])
    assert all(sources[k]['human_source'] == 'True' for k in keys)
    assert m['tier'] in ('a', 'd')
    rows.append({
        'eid': eid, 'whole_entry_tier': m['tier'],
        'checked_statement_scope': m['placed_scope'],
        'human_source_keys': '; '.join(keys),
        'human_exact_locations': json.dumps({k: sources[k]['exact_locator'] for k in keys}, ensure_ascii=False),
        'human_component_tiers': json.dumps({k: {a: sources[k][a] for a in ['names','component_tier','reader','read_scope','access_limit']} for k in keys}, ensure_ascii=False),
        'whole_statement_search': 'Input credits, attached books and human-library passages, then open primary texts; exact search log in SA12_SUPPLEMENT_01_SEARCH_LOG.json. No memory-only placement. Whole human statements and their absence of printed general proof are distinguished from later AI methods.',
        'who': m['actual_reader']+'; root approval: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
        'whole_entry_tier_reason': m['tier_reason'],
        'assembly': m['source_aware_method_comparison'],
        'scope_limit': m['scope_limit'],
        'credit_correction': m['credit_correction'],
        'pending_scope_exception': m['pending_scope_exception'],
        'mathematical_status_changed': False,
        'printed_admission': False
    })

readings = [
 ('inputs/TOME_I_A/library/SGA1/smf_doc-math_3_01.tex',
  '15480–15545;15740–15865;16500–16642;17105–17162',
  'IX.4.12 complete statement/proof; IX.5.1/5.2 descent presentation and corollary; X.1.1–1.4 definitions and printed arguments; X.2.6 statement and positive-characteristic preparation. Earlier archive and SGA readings remain separately recorded.'),
 ('work/sa12_supplement/human/Stacks_054L.body.txt', '5–67',
  'Full smooth-coordinate lemma and printed proof.'),
 ('work/sa12_supplement/human/Stacks_03QO.body.txt', '3–25',
  'Full strict-henselian sections lemma and printed proof.'),
 ('work/sa12_supplement/human/Mitsui2015.txt', '518–765;889–906',
  'Section 4A, Definition 4.9, Lemmas 4.12–4.14 and Proposition 4.15 with their complete printed arguments; Remark 4.26. Root did not reread the intervening Section 4C proof. Source worker read all Section 4. Text extraction has typography loss, so exact notation is taken from the primary PDF identified in the source receipt.'),
 ('inputs/TOME_I_A/runs/grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA12_final_INCOMPLETE_20261120T2310Z_unzipped/parts/D/paper_D.tex',
  '3544–3845',
  'AI predecessor: complete statements and proofs of both vertical fibration propositions, the surface-to-curve theorem and the model-descent corollary. This is source-aware target reading, not human provenance or independent reconstruction.')
]
out = {
    'root_approved_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'root_reader': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'human_placements': rows,
    'counts': {'a':11, 'b':0, 'c':0, 'd':9},
    'evidence_sha256': {name: sha(REC/name) for name in receipt['files']},
    'packet_receipt_sha256': sha(REC/'SA12_SUPPLEMENT_01_RECEIPT.json'),
    'root_readings': [{'path':p,'sha256':sha(BASE/p),'ordinary_line_ranges':loc,'scope':scope} for p,loc,scope in readings],
    'root_map_review': 'Every entry scope, method comparison, version boundary and qualification was read, together with all 42 source catalog locators, reader limits, and the separate numerical-bound control. The 53-entry input-credit crosswalk remains preserved with its named source worker; root does not claim an independent rereading of each underlying source.',
    'human_statement_boundary': 'The eleven tier-(a) conclusions are included in the general theorem explicitly written by Grothendieck at cote29 scan64. The absent general printed human proof is expressly retained; special AI proof constructions are not credited as human.',
    'nonnormal_numerical_boundary': 'The model-descent entry is placed only with normal numerical transfer and nonnormal qualitative finite generation distinguished. The literal unchanged nonnormal bound is excluded and its counterexample remains separate.',
    'no_tier_c': True, 'no_ai_human_provenance': True,
    'mathematical_status_changed': False, 'printed_admission': False,
    'strict_progress_review_movement': False,
    'human_expert_review': 'none recorded', 'formal_verification': 'none',
    'preserved': 'Every frozen source packet, historical check, input credit, mathematical adjudication and printed field remains unchanged.'
}
target.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'approved':len(rows),'tiers':out['counts'],'sha256':sha(target)}))
