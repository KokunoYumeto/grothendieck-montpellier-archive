#!/usr/bin/env python3
"""Approve the reviewed finite human-provenance packet, without math admission."""
from pathlib import Path
import collections,csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'records';BASE=R.parents[1]
OUT=D/'APPROVED_NETWORKS_VARIANTS_HUMAN_PLACEMENTS_04.json'
assert not OUT.exists()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
rp=D/'NETWORKS_VARIANTS_04_RECEIPT.json'
assert sha(rp)=='0977bf5a3f6e0de33baa82cbd076f5507f7d39011f63a79af9ba0a0dc42d6c3a'
receipt=json.loads(rp.read_text())
for m in receipt['files']:assert sha(BASE/m['path'])==m['sha256'],m['path']
maps=rows(D/'HUMAN_NETWORKS_VARIANTS_04_ENTRY_MAP.tsv')
src=json.loads((D/'NETWORKS_VARIANTS_04_SOURCE_RECEIPTS.json').read_text())
sources={x['key']:x for x in src['human_readings']}
census={x['row_id']:x for x in rows(D/'HUMAN_ENTRY_CENSUS.tsv')}
assert len(maps)==len({x['eid'] for x in maps})==49
assert collections.Counter(x['tier'] for x in maps)=={'a':9,'d':40}
adju_before=sha(D/'ADJUDICATIONS.tsv');inventory_before=sha(R/'INVENTORY.tsv')
approved=[]
for m in maps:
    eid=m['eid'];assert census[eid]['whole_entry_tier']==''
    keys=json.loads(m['human_source_keys'])
    assert keys and all(sources[k]['human_source'] is True for k in keys)
    assert not any('Hua' in k or '1966' in k for k in keys)
    approved.append({
      'eid':eid,'whole_entry_tier':m['tier'],'checked_statement_scope':m['placed_scope'],
      'human_source_keys':'; '.join(keys),
      'human_exact_locations':json.dumps({k:sources[k]['exact_locator'] for k in keys},ensure_ascii=False),
      'human_component_tiers':json.dumps({k:{a:sources[k][a] for a in ['bibliography','component_tier','reader','read_scope','boundary']} for k in keys},ensure_ascii=False),
      'whole_statement_search':m['whole_statement_search'],
      'whole_entry_tier_reason':m['tier_reason'],'assembly':m['source_aware_method_comparison'],
      'scope_limit':m['scope_limit'],'credit_correction':m['credit_correction'],
      'who':m['reader']+'; root approval: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
      'actual_source_readers':m['actual_source_readers'],
      'exact_variant_bindings':'records/NETWORKS_VARIANTS_04_VARIANT_BINDINGS.tsv; records/NETWORKS_VARIANTS_04_LIBRARY_BINDINGS.tsv; records/NETWORKS_VARIANTS_04_PAPER_PROOF_BINDINGS.tsv',
      'mathematical_status_changed':False,'printed_admission':False})
reads=[
 ('work/provenance_networks_variants_04/Groth42_scan004.png','Entire original sheet image, manuscript folio3','The locally Noetherian phrase, unique generic points, local injectivity condition, proposition and agreement-locus lemma were visually compared with the supplied transcription. No reading of every deleted glyph is asserted.'),
 ('work/provenance_networks_variants_04/Groth42_scan005.png','Entire original sheet image, manuscript folio4','Corollary1, both module annotations, Lemma2 and finite-generation annihilation proof; heavily cancelled lower lines remain under their stated transcription uncertainty.'),
 ('work/provenance_networks_variants_04/Groth42_scan006.png','Entire original sheet image, manuscript folio5','Continuation of injectivity argument, Corollary2 and proposed Lemma3. The unrestricted latter claims are historical statements, not adopted theorems.'),
 ('inputs/TOME_I_A/his_french/42/42_scan004.tex','Entire transcription','Compared with the image; no input changed.'),
 ('inputs/TOME_I_A/his_french/42/42_scan005.tex','Entire transcription','Compared with the image; all uncertainty markers retained.'),
 ('inputs/TOME_I_A/his_french/42/42_scan006.tex','Entire transcription','Compared with the image; no input changed.'),
 ('inputs/TOME_I_A/library/arXiv_1101.3199/Prufer.tex','Lines1950–1985','Complete local-spectra gluing example and adjacent context. The first boundary example is exactly human; the additional square-zero example is distinct. No whole-paper audit.'),
 ('inputs/TOME_I_A/library/D11_Held2025/Ron_Held_-_An_Alternative_Model_for_Coherent_Sheaves_over_Noetherian_Schemes_-_Arxiv_Version.tex','Lines130–241; potentially truncated interval172–193 reread separately','Definitions, full Claim3.1 proof, full finite-module lemma and finite-detection remark. Noetherian fixed scheme and finite global affine cover retained. No adoption of unrestricted closed-support wording outside its finite Noetherian use.'),
 ('inputs/TOME_I_A/stacks/morphisms.tex','Lines10338–10422, complete statement and proof','Tag0BX6 gives the stated locally Noetherian-source alternatives. It does not establish arbitrary network effectivity.')]
obj={
 'root_approved_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'root_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'human_placements':approved,'counts':{'a':9,'b':0,'c':0,'d':40},
 'packet_receipt_sha256':sha(rp),'evidence_sha256':{x['path']:x['sha256'] for x in receipt['files']},
 'root_map_review':'Entire279-line grouped map and entire427-line scope comparison read in bounded chunks. All eight new human-access receipts read completely. Seventeen inherited readings keep their named original readers; root does not claim a new reading of them. Whole packet hashes and individual selected-ID census state verified.',
 'root_additional_readings':[{'path':p,'sha256':sha(BASE/p),'scope':s,'boundary':b} for p,s,b in reads],
 'prior_root_primary_reading':'Ferrand2004 complete primary text, all three pages and all printed proofs, already read by root during the separate network-main acceptance; see NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json. Not counted as a second present reading.',
 'bibliography_only':src['bibliography_only'],
 'variant_boundary':'62 registered variants,21 cleaned witnesses,36 manuscript statement/proof bindings. Fourteen v1 statements and proofs are byte-identical to their current counterparts but retain their version identities. One narrower unramified locally finitely presented occurrence remains separate from six separated locally finite type occurrences.',
 'human_origin_decisions':'Five whole-entry placements credit the actual locally Noetherian Grothendieck proposition. Four credit Chen Proposition87.2.2 through its named reader. Temkin–Tyomkin receives exact first-example credit. Ferrand1966 has bibliographic credit only. Hua and Claude proof-production credits remain outside effective human provenance.',
 'preserved_historical_events':187,
 'adjudications_sha256_unchanged':adju_before,'inventory_sha256_unchanged':inventory_before,
 'no_tier_c':True,'no_AI_as_human_provenance':True,
 'mathematical_status_changed':False,'printed_admission':False,
 'strict_progress_review_movement':False,'human_expert_review':'none recorded','formal_verification':'none'}
assert sha(D/'ADJUDICATIONS.tsv')==adju_before and sha(R/'INVENTORY.tsv')==inventory_before
OUT.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');OUT.chmod(0o444)
print(json.dumps({'approved':len(approved),'tiers':obj['counts'],'sha256':sha(OUT),'at':obj['root_approved_at']}))
