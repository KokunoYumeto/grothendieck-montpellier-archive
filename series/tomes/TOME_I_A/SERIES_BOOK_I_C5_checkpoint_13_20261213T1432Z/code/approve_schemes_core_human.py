#!/usr/bin/env python3
"""Record the root's completed 35-entry source review and the Hua origin correction."""
from pathlib import Path
import collections, csv, datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
D = R / 'records'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
STAMP = datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        q = csv.DictReader(f, delimiter='\t')
        return q.fieldnames, list(q)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        q = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        q.writeheader(); q.writerows(rows)

out = D / 'APPROVED_SCHEMES_CORE_HUMAN_PLACEMENTS_01.json'
origin_out = D / 'APPROVED_HUA_ORIGIN_CORRECTIONS_01.json'
assert not out.exists() and not origin_out.exists()
_, maps = read(D / 'HUMAN_SCHEMES_CORE_ENTRY_MAP.tsv')
fa, adj = read(D / 'ADJUDICATIONS.tsv')
fi, inv = read(R / 'INVENTORY.tsv')
aa = {x['row_id']: x for x in adj}
ii = {x['row_id']: x for x in inv}
catalog = {x['source_key']: x for x in json.loads((D / 'HUMAN_SCHEMES_CORE_SOURCE_CATALOG.json').read_text())['sources']}
excluded = {'HuaCote37-public', 'HuaCote42-public', 'Hua-power-series-infinite-coefficients'}
rows, changes = [], []
for m in maps:
    eid = m['inventory_id']; a = aa[eid]
    assert a['proof_sha256'] == m['proof_sha256'] == sha(R / m['proof_record'])
    assert a['comparison_sha256'] == m['comparison_sha256'] == sha(R / m['comparison_record'])
    keys = m['human_source_keys'].split('; ')
    human_keys = [k for k in keys if k not in excluded]
    assert human_keys and all(k in catalog for k in human_keys)
    locators = json.loads(m['human_exact_locations'])
    components = json.loads(m['human_component_tiers_roles_readers'])
    ai = {k: components[k] for k in keys if k in excluded}
    for v in ai.values():
        v['human_source'] = False
        v['tier'] = 'not applicable: AI-produced mathematics'
        v['origin_correction'] = 'Michel Hua, contributor and editor; Claude Opus 5.5, formal and prose proofs; declaration printed p. 430. Effort not specified in that declaration. No local Lean replay.'
    rows.append({
        'eid': eid, 'whole_entry_tier': m['whole_entry_tier'],
        'checked_statement_scope': m['checked_statement_scope_latex'],
        'human_source_keys': '; '.join(human_keys),
        'human_exact_locations': json.dumps({k: locators[k] for k in human_keys}, ensure_ascii=False),
        'human_component_tiers': json.dumps({k: components[k] for k in human_keys}, ensure_ascii=False),
        'whole_statement_search': m['whole_statement_search'] + ' Hua comparisons are AI-source comparisons only, under HUA_SOURCE_ORIGIN_ADDENDUM.md; they do not establish human provenance.',
        'who': m['who'] + '; root approval: ' + WHO,
        'assembly': m['human_methods_and_assembly_latex'],
        'whole_entry_tier_reason': m['whole_entry_tier_reason'],
        'version_boundary': m['version_boundary'],
        'retained_ai_comparison_sources': ai,
        'mathematical_evidence': {k: a[k] for k in ('event_id','proof_record','proof_sha256','comparison_record','comparison_sha256')}
    })
    old = {k: a[k] for k in ('checked_scope','credited_to','human_source_placement')}
    human_credit = '; '.join(dict.fromkeys(catalog[k]['full_source'] for k in human_keys))
    a['credited_to'] += ' Human provenance placement: ' + human_credit + ' Exact roles, access and readers in APPROVED_SCHEMES_CORE_HUMAN_PLACEMENTS_01.json. No novelty claim.'
    if ai:
        a['credited_to'] += ' Origin correction: Michel Hua remains credited as contributor/editor of hexagon:2611.00125v3; its relevant formal and prose proofs are declared to be by Claude Opus 5.5, not human mathematical provenance. HUA_SOURCE_ORIGIN_ADDENDUM.md preserves their comparison roles and actual reading limits.'
    ii[eid]['credited_to'] = a['credited_to']
    a['human_source_placement'] = 'Whole-entry tier (' + m['whole_entry_tier'] + '), individually approved in APPROVED_SCHEMES_CORE_HUMAN_PLACEMENTS_01.json. Exact human sources, access limits, actual readers and separately credited AI comparisons retained. Full-volume admission remains pending.'
    if eid in {'PAPER:48599e97114e:lemma-network-affine-target','PAPER:48599e97114e:example-network-skyscrapers'}:
        a['checked_scope'] = m['checked_statement_scope_latex']
    changes.append({'row_id': eid, 'before': old,
                    'after': {k: a[k] for k in old},
                    'scope_correction': m['scope_paraphrase_correction'],
                    'raw_binding_evidence': json.loads(m['required_raw_bindings_json'])})

assert len(rows) == len({r['eid'] for r in rows}) == 35
assert collections.Counter(r['whole_entry_tier'] for r in rows) == {'a':14, 'd':21}
evidence = ['HUMAN_SCHEMES_CORE_ENTRY_MAP.tsv','HUMAN_SCHEMES_CORE_ENTRY_MAP.md','HUMAN_SCHEMES_CORE_SOURCE_CATALOG.json','SCHEMES_CORE_HUMAN_PLACEMENT_RECEIPT.json','SCHEMES_CORE_VALIDATION_RECEIPT.json','SCHEMES_CORE_SOURCE_SCOPE_CORRECTIONS.json','SCHEMES_CORE_SOURCE_ACCESS_ADDENDUM.json','HUA_SOURCE_ORIGIN_ADDENDUM.md','HUA_SOURCE_ORIGIN_ADDENDUM.json','HUA_SOURCE_ORIGIN_ADDENDUM_RECEIPT.json']
root_reads = [
    {'source':'Gérard Elie Cohen, Profinite Modules (1973)', 'path':'work/sources_next_human/Cohen1973_ProfiniteModules.pdf','sha256':sha(R.parents[1] / 'work/sources_next_human/Cohen1973_ProfiniteModules.pdf'),'scope':'Extracted text through printed p. 410: Definitions 1.3, 1.6, 2.1; Lemma 2.2; complete printed Lemma 2.9 and Propositions 3.1–3.2. The final topological-isomorphism checks are left to the reader in the source. No entire-paper reading claim.'},
    {'source':'Evan Chen, An Infinitely Large Napkin v1.6.20261210','path':'work/sources_next_human/morphism_search_cache/Chen_Napkin_AGII_20261210.pdf','sha256':sha(R.parents[1] / 'work/sources_next_human/morphism_search_cache/Chen_Napkin_AGII_20261210.pdf'),'scope':'Extracted text lines 2950–3095: Definition 87.1.2, Propositions 87.2.1–2 and their complete printed proofs, pp. 913–915. The proof typo in the stalk-map argument is explicitly corrected by the map.'},
    {'source':'Cantlog, MSE question721597 comments','url':'https://math.stackexchange.com/questions/721597/module-of-k%C3%A4hler-differentials-for-a-formal-power-series-ring','ref':'turn179354172view0','scope':'Entire displayed question and comments read. A hidden further comment was not opened. The discrepancy idea is credited; the explicit exponential and full relative theorem are not attributed to this thread.'},
    {'source':'Michel Hua, hexagon2611.00125v3','url':'https://hexagonmath.org/pdf/2611.00125v3','ref':'turn163951430view0','scope':'Complete AI-origin declaration, printed p.430, lines27884–27894; contributor cover separately read. Root does not claim a fresh reading of all mathematical sections in this source-origin check.'}
]
obj = {'root_approved_at':STAMP,'root_reader':WHO,'human_placements':rows,
       'evidence_sha256':{n:sha(D/n) for n in evidence},'root_additional_readings':root_reads,
       'metadata_changes':changes,'printed_admission':False,'strict_progress_review_movement':False,
       'boundary':'Root reviewed all distinct map scopes, methods, access boundaries and all 85 catalog locator/access records. Previously frozen mathematical reviews retain their prior reading witnesses. Two central scope paraphrases are corrected to their exact raw statements without changing proofs or verdicts. Three Hua keys are excluded from effective human provenance. The 82 remaining catalog entries are passage records, not distinct works. No printed entry, theorem proof file, mathematical verdict or historical check is changed.'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

# Correct four already approved PD/integer placements by a new effective projection.
prior = json.loads((D/'APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json').read_text())
fixes, origin_changes = [], []
for p in prior['human_placements']:
    keys = p['human_source_keys'].split('; ')
    if 'Hua' not in keys: continue
    q = dict(p); eid = q['eid']; a = aa[eid]
    q['human_source_keys'] = '; '.join(k for k in keys if k != 'Hua')
    loc = json.loads(p['human_exact_locations']); removed_loc = loc.pop('Hua')
    comp = json.loads(p['human_component_tiers']); removed_comp = comp.pop('Hua')
    q['human_exact_locations'] = json.dumps(loc,ensure_ascii=False)
    q['human_component_tiers'] = json.dumps(comp,ensure_ascii=False)
    q['who'] += '; origin correction approved by ' + WHO
    q['whole_statement_search'] += ' Hua §35 is an AI-origin comparison, not a human theorem source; declaration printed p.430 inspected by root and source worker.'
    q['retained_ai_source'] = {'source':'Michel Hua, hexagon:2611.00125v3','locator':removed_loc,'model':'Claude Opus 5.5; effort not stated in declaration','actual_reader_preserved':removed_comp,'human_source':False}
    fixes.append(q)
    origin_changes.append({'row_id':eid,'previous_credit':a['credited_to'],'previous_human_source_placement':a['human_source_placement']})
    a['credited_to'] += ' Source-origin correction: Michel Hua, hexagon:2611.00125v3 §35, remains credited as contributor/editor; the formal and prose proofs are declared to be by Claude Opus 5.5. This source is AI mathematical material, outside human access tiers. The existing root reading and separate assembly proof remain recorded. Human components are Elliott, Borger–Wieland and the exact Stacks passages.'
    ii[eid]['credited_to'] = a['credited_to']
    a['human_source_placement'] += ' Effective human components corrected in APPROVED_HUA_ORIGIN_CORRECTIONS_01.json; Hua removed from human component tiers and preserved as AI contribution. Whole-entry tier (d) unchanged.'
assert len(fixes) == 4
origin = {'recorded_at':STAMP,'who':WHO,'human_placements':fixes,'metadata_changes':origin_changes,
          'evidence_sha256':{n:sha(D/n) for n in ['HUA_APPROVED_PLACEMENTS_FOLLOWUP.md','HUA_APPROVED_PLACEMENTS_FOLLOWUP.json','HUA_APPROVED_PLACEMENTS_FOLLOWUP_RECEIPT.json','APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json']},
          'root_primary_ref':'turn163951430view0','whole_entry_tiers_unchanged':True,
          'mathematical_verdicts_and_frozen_proofs_unchanged':True,'strict_progress_review_movement':False}
origin_out.write_text(json.dumps(origin,ensure_ascii=False,indent=2)+'\n')
write(D/'ADJUDICATIONS.tsv',fa,adj); write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'approved_new_human_rows':35,'tiers':{'a':14,'d':21},'existing_origin_corrections':4,'new_receipt_sha256':sha(out),'origin_receipt_sha256':sha(origin_out)},indent=2))
