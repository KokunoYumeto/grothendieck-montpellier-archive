#!/usr/bin/env python3
"""Verify frozen REGIMM/PD records and adopt the root-reviewed human placements.

This operation never adds a mathematical verdict, independent proof or progress
movement. The frozen source-aware readings retain their named readers.
"""
from pathlib import Path
import collections, csv, datetime, hashlib, json, sys

R=Path(__file__).resolve().parents[1]
D=R/'records'
W=R.parents[1]
P='HUMAN_REGIMM_PD_VARIANTS_01'
OUT=D/'APPROVED_REGIMM_PD_VARIANTS_HUMAN_PLACEMENTS_01.json'
def sha(b): return hashlib.sha256(b).hexdigest()
def digest(p): return sha(p.read_bytes())
def th(s): return sha(s.encode())
def get(n): return json.loads((D/(P+'_'+n+'.json')).read_text())
def rows(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def check(f):
    p=Path(f['path']); p=p if p.is_absolute() else W/p
    assert digest(p)==f['sha256'],str(p)
    if 'bytes' in f: assert p.stat().st_size==f['bytes'],str(p)
    return p
def region(p,a,b,h,strip=True):
    s=''.join(p.read_text().splitlines(keepends=True)[a-1:b])
    if strip=='rstrip_newline': s=s.rstrip('\n')
    elif strip: s=s.strip()
    assert th(s)==h,(str(p),a,b)
    return s
def tex(s):
    # The worker's frozen JSON contains doubled TeX escapes. Preserve its
    # bytes, but serialize new presentation fields with one backslash.
    return s.replace('\\\\','\\')

freeze=get('FREEZE')
for f in freeze['files']: check(f)
assert len(freeze['files'])==28
entries=get('ENTRY_MAP')['entries']
variants=get('REGISTERED_VARIANT_BINDINGS')['variants']
sources=get('SOURCE_RECEIPTS')['sources']
cases={x['case_key']:x for x in get('SCOPE_CASES')}
assert (len(entries),len(variants),len(sources),len(cases))==(69,69,37,26)
ids={x['row_id'] for x in entries}
assert len(ids)==69 and not any('MELLIN' in x for x in ids)
assert collections.Counter(x['whole_entry_tier_proposed'] for x in entries)=={'a':13,'d':56}
assert all(not x['new_mathematical_verdict'] for x in entries)
byline={x['source_jsonl_line']:x for x in variants}; verified=[]
for lineno,line in enumerate((W/'work/input_registration_cache/SOURCE_RECORDS.jsonl').open(),1):
    if lineno not in byline: continue
    x=byline[lineno]; old=json.loads(line); raw=old.pop('raw_text')
    assert old==x['record_metadata_exact'],(lineno,'metadata')
    assert th(raw)==x['raw_text_sha256'] and len(raw)==x['raw_characters']
    assert len(raw.encode())==x['raw_utf8_bytes'] and x['full_statement_read']
    verified.append((old['row_id'],th(raw)))
assert len(verified)==69 and len({h for _,h in verified})==39
assert {i for i,_ in verified}==ids

locals_={}; sk={x['source_key']:x for x in sources}
for s in sources:
    for f in s['local_files']: check(f); locals_[f['path']]=f
for e in entries:
    assert e['case_key'] in cases
    assert all(sk[k]['human_source'] for k in e['human_source_keys'])
    assert set(e['human_source_keys'])==set(e['human_exact_locators'])==set(e['component_access'])
paper=get('PAPER_BINDINGS')['bindings']; proof_hashes=set(); paper_regions=0
for b in paper:
    for rel in b['source_paths']:
        p=W/'inputs/TOME_I_A'/rel
        assert digest(p)==b['whole_file_sha256']
        region(p,b['line_start'],b['line_end'],b['statement_sha256'])
        for q in b['proof_regions']:
            region(p,q['line_start'],q['line_end'],q['sha256'],'rstrip_newline')
            proof_hashes.add(q['sha256']);paper_regions+=1
    assert set(b['selected_row_ids'])<=ids
assert len(paper)==69 and len(proof_hashes)==40
contexts=get('CONTEXT_BINDINGS')
for c in contexts['contexts']:
    p=check(c['file']);region(p,c['line_start'],c['line_end'],c['text_sha256'],False)
check(contexts['earlier_own_review'])
credits=get('METHOD_CREDITS')+get('ADDITIONAL_CREDITS')['credits']
for c in credits:
    p=W/'inputs/TOME_I_A'/c['source_path'];assert digest(p)==c['whole_file_sha256']
    s=region(p,c['line_start'],c['line_end'],c['sha256'],'rstrip_newline');assert s==c['exact_credit_notice']
    assert c['human_mathematical_source'] is False and not c['current_run_replay']
assert len(credits)==11
credit_hashes={c['sha256'] for c in credits}
assert all(set(e['method_credit_sha256s'])<=credit_hashes for e in entries)
bibliog=get('BIBLIOGRAPHY_BINDINGS')
for b in bibliog:
    p=W/'inputs/TOME_I_A'/b['source_path']
    # The extractor locates the next bibliography item's start as line_end.
    # The exact stored body ends before that token, not at an inclusive line.
    s=b['exact_inherited_bibliography'];assert th(s)==b['text_sha256']
    body=p.read_text();assert s in body
    pos=body.index(s);assert body[:pos].count('\n')+1==b['line_start']
    assert body[:pos+len(s)].count('\n')+1<=b['line_end']
assert len(bibliog)==58 and len({b['exact_inherited_bibliography'] for b in bibliog})==36
history=get('HISTORICAL_EVENT_BINDINGS')['events']
original={x['input_check_id']:x for x in rows(D/'INPUT_CHECKS.tsv')}
for h in history:
    old=original[h['input_check_id']]
    assert old==h['original_metadata_exact']
    assert json.loads(old['recorded_event'])==h['recorded_event_exact']
    assert old['event_sha256']==h['event_sha256']
    assert set(h['selected_row_ids'])<=ids & set(json.loads(old['source_row_ids']))
assert len(history)==40
gp_path=D/'DELIGNE_SA12_COMPLETION_PROVENANCE_AUDIT.receipt.json'
gp=json.loads(gp_path.read_text());assert digest(W/gp['audit_note'])==gp['audit_note_sha256']
assert {x['row_id'] for x in gp['exact_occurrences']}=={e['row_id'] for e in entries if e['case_key']=='completion'}
for f,h in gp['packet_metadata_hashes'].items(): assert digest(W/f)==h
for f,h in gp['local_work_capture_hashes'].items(): assert digest(W/f)==h
for p in gp['primary_readings']:
    if p.get('local_file'): assert digest(W/p['local_file'])==p['whole_file_sha256']
census={x['row_id']:x for x in rows(D/'HUMAN_ENTRY_CENSUS.tsv')}
if not OUT.exists(): assert all(not census[i]['whole_entry_tier'] for i in ids)
validation={'frozen_files_verified':28,'source_catalog_entries':37,
 'distinct_local_witness_files_verified':len(locals_),'raw_variants_verified':69,'distinct_raw_bodies':39,
 'paper_bindings_verified':69,'paper_proof_regions_verified':paper_regions,'distinct_proof_regions':40,
 'ambient_context_bindings_verified':len(contexts['contexts']),'ai_method_credit_blocks_verified':11,
 'bibliography_bindings_verified':58,'distinct_bibliography_bodies':36,'historical_events_preserved':40,
 'completion_audit_verified':True,'tier_counts':{'a':13,'b':0,'c':0,'d':56}}
if '--verify-only' in sys.argv:
    print(json.dumps(validation,indent=2));sys.exit(0)
assert not OUT.exists(),'Immutable approval already exists'
protected=[R/'INVENTORY.tsv',D/'ADJUDICATIONS.tsv',D/'INPUT_CHECKS.tsv']
before={str(p.relative_to(R)):digest(p) for p in protected}
placements=[]
for e in entries:
    c=cases[e['case_key']]
    placements.append({'eid':e['row_id'],'whole_entry_tier':e['whole_entry_tier_proposed'],
      'checked_statement_scope':tex(e['checked_scope_latex']),
      'human_source_keys':'; '.join(e['human_source_keys']),
      'human_exact_locations':tex('; '.join(k+': '+v for k,v in e['human_exact_locators'].items())),
      'human_component_tiers':'; '.join(k+': '+v['tier'] for k,v in e['component_access'].items()),
      'whole_statement_search':tex(e['row_id']+': '+e['whole_statement_reason']+' Comparison: '+e['source_aware_comparison']+' Scope boundary: '+e['scope_limit']),
      'who':e['actual_reader'],
      'source_relation_and_limits':tex(e['variant_comparison']+' '+e['exact_identity_boundary']),
      'variant_sha256s':[e['raw_text_sha256']],
      'historical_check_ids':e['registered_historical_check_ids'],
      'new_mathematical_verdict':'none','printed_label':'not printed'})
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt={'root_review_completed':True,'root_approved_at':now,
 'root_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'packet_freeze':str((D/(P+'_FREEZE.json')).relative_to(R)),
 'packet_freeze_sha256':digest(D/(P+'_FREEZE.json')),
 'root_review_scope':'All 69 ID/case/tier mappings; all 26 complete scope comparisons in the 520-line report; all 39 distinct raw statements bound to 69 occurrences; all 37 source access/reader/role/limit records; all 7 method and 4 additional AI-credit blocks; all 36 distinct inherited bibliography bodies represented by 58 bindings; the complete search record. All bindings were rehashed. Root did not reread every source-aware AI proof: those full readings remain credited to /root/sources. No mathematical adjudication follows from this provenance operation.',
 'root_current_reading_time_boundary':'Current review after packet freeze at 07:30:30.883669 UTC and before this approval, with earlier partial review retained in ROOT_REVIEW_PROGRESS_CP09. Per-read times are not reconstructed.',
 'root_additional_primary_readings':[
  {'path':'work/provenance_regimm_pd_variants_01/human/GwilliamPavlov2018.pdf','sha256':digest(W/'work/provenance_regimm_pd_variants_01/human/GwilliamPavlov2018.pdf'),'scope':'Pages 5–7 complete extracted text, including proofs 2.9, 2.14 and 2.15; original rendered page 6 additionally read to distinguish bars and hats. No whole-paper or root Lurie-source reading claimed.'},
  {'path':'inputs/TOME_I_A/ours/E_IIID_10_REGIMM/src/paper.tex','sha256':digest(W/'inputs/TOME_I_A/ours/E_IIID_10_REGIMM/src/paper.tex'),'scope':'Ambient context lines 56–107 and 220–275, and complete lines 920–1003 including nonflatness examples, coherent completion and degree-zero proof. Other complete proof readings belong to the source worker.'},
  {'path':'inputs/TOME_I_A/ours/E_IIID_26_DIVPOW/src/paper.tex','sha256':digest(W/'inputs/TOME_I_A/ours/E_IIID_26_DIVPOW/src/paper.tex'),'scope':'Lines 57–119: ring/topos, weak regularity, homological signs, absolute and relative PD definitions.'}],
 'completion_audit':str(gp_path.relative_to(R)),'completion_audit_sha256':digest(gp_path),
 'human_placements':placements,'held_rows':[],
 'scope_clarifications':[
  'The 13 tier-(a) occurrences comprise the Noetherian Quillen/Deligne criterion, Berthelot valid converse, ordinary-ring Mao comparison, coherent derived completion, and the textbook degree-zero Koszul calculation. Their exact statements remain distinct from the stronger assembled packages.',
  'The other 56 entries are tier (d): the inspected human sources supply components but do not state the whole modern claim in its exact scope. This is not a priority claim, a claim of absence from the literature, or a mathematical verdict.',
  'For completion, the human stable-category proof covers both every finite cofiber quotient and the derived inverse limit after natural reindexing. No ordinary sheaf limit, exact-products assumption, initial completeness or left completeness is inserted.',
  'Quillen quasiregularity includes flat conormal module and the entire canonical exterior-to-Tor algebra map. It is not replaced by the EGA symmetric-to-associated-graded criterion. The finite-weight assertion is over characteristic-p A with arbitrary specified PD base.',
  'The entire PD-stable compatibility ideal, its graded initial ideal, local finite generation, the sharpness family, and the Frobenius-semilinear discrepancy retain their exact coefficients and bounds. Ambient nonflatness concerns the absolute envelope, without imposing prescribed canonical base powers.',
  'Inherited Stacks bibliography short revision a04446e is historical metadata. The actual held top-level source read has README revision d3e53496bbd24b82a1d87ce513c913923ebbebb2, as the source receipt explicitly records; no source bytes or old receipt is changed.',
  'The first historical-check attachment misparsed JSON lists and found zero. Its bytes remain preserved; the additive HISTORICAL_EVENT_BINDINGS record restores 40 exact original events. They are historical attributions and have not been replayed.',
  'All original AI method and rewrite credits remain separate, including the expressly unresolved model identity in K32-01. OpenAI Artinian Lex-Plus-Powers is AI material, not a human provenance source. The unsigned postscript supplies neither a date nor certain authorship.'
 ],
 'validation':validation,'protected_files_before':before,'new_mathematical_checks':0,
 'new_strict_progress':0,'printed_admission':False,'tome_b_opened':False,'all_prior_freezes_preserved':True}
OUT.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');OUT.chmod(0o444)
assert before=={str(p.relative_to(R)):digest(p) for p in protected}
print(json.dumps({'approved_at':now,'placements':69,'held':0,'approval_sha256':digest(OUT),'validation':validation},indent=2))
