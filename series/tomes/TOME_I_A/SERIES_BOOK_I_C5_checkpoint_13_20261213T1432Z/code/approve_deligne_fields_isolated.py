#!/usr/bin/env python3
"""Freeze the root's completed field-lifting review; never decide mathematics by hash."""
from pathlib import Path
import datetime, hashlib, json, os

R=Path(__file__).resolve().parents[1]
W=R.parents[1]
D=R/'records'
I=D/'independent'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def freeze(p,obj):
    assert not p.exists(),p
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    p.chmod(0o444)
    return sha(p)

comparison=I/'DELIGNE_FIELDS_ISOLATED_COMPARISON_RECEIPT_20261210T063640Z.json'
c=json.loads(comparison.read_text())
assert sha(comparison)=='8269af675467be532590101c31381d3c4fde83082e3dc574feb3fbade757bf3b'
artifacts=c['preserved_independent_files']+c['new_frozen_artifacts']+c['capture_manifest']
for a in artifacts:
    p=Path(a['path'])
    assert sha(p)==a['sha256'] and p.stat().st_size==a['bytes']
    assert p.stat().st_mode&0o777==0o444
bindings=json.loads((I/'DELIGNE_FIELDS_ISOLATED_COMPARISON_BINDINGS_20261210T063640Z.json').read_text())
for x in bindings['actual_source_files']:
    p=W/x['path'];assert sha(p)==x['whole_file_sha256']
    lines=p.read_text().splitlines()
    for key in ('statement','proof'):
        lo,hi=x[key+'_line_range']
        assert hashlib.sha256('\n'.join(lines[lo-1:hi]).encode()).hexdigest()==x[key+'_sha256']
cache={}
for x in bindings['registration_bindings']:
    if x['cache_path'] not in cache:
        cache[x['cache_path']]=(W/x['cache_path']).read_text().splitlines()
    obj=json.loads(cache[x['cache_path']][x['cache_line']-1])
    raw=obj.get('raw_text',obj.get('raw_statement',obj.get('statement','')))
    assert raw and hashlib.sha256(raw.encode()).hexdigest()==x['raw_statement_sha256']

proof=I/'DELIGNE_FIELDS_ISOLATED_FINAL_20261210T062140Z.md'
review=I/'DELIGNE_FIELDS_ISOLATED_ROOT_COMPARISON.md'
assert review.exists();review.chmod(0o444)
rows=[
 'PAPER:a2e9a6c5a208:theorem-deligne-fields',
 'PAPER:834f8b2ba46f:theorem-deligne-fields',
 'E:RESEARCH_SA23:SA23-B2-2',
 'E:VOL_III_D_SCHEMES:theorem-algebraic-field-universal-artinian-lifting']
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt={
 'checked_at':stamp,
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'independent_worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_fields_isolated',
 'exact_rows':rows,'complete_independent_main_groups':1,'registered_occurrences':4,
 'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),
 'comparison_record':str(review.relative_to(R)),'comparison_sha256':sha(review),
 'initial_proof_freeze_utc':'2026-12-10T06:32:02.577242Z',
 'independent_final_freeze_utc':'2026-12-10T06:34:10.470671Z',
 'first_target_exposure_utc':'2026-12-10T06:36:40Z',
 'independent_initial_and_final_preserved':True,
 'root_read_scope':'Complete initial/final independent proof and their difference previously read; complete current target field proof previously read; complete root controls and actual human-source reading record; all 190 comparison lines, 266 binding lines, 398 exposure lines, 275 receipt lines now read; exact modern statement and two older Artinian statements reread. Capture hashes are integrity checks, not newly claimed whole-source semantic readings.',
 'root_source_aware':True,
 'frozen_artifacts_and_captures_verified':len(artifacts),
 'actual_target_files_and_blocks_verified':len(bindings['actual_source_files']),
 'exact_raw_cache_bindings_verified':len(bindings['registration_bindings']),
 'worker_comparison_receipt':str(comparison.relative_to(R)),
 'worker_comparison_receipt_sha256':sha(comparison),
 'statement_bindings':bindings,
 'control_record':'records/DELIGNE_FIELDS_CONTROL.json',
 'control_sha256':sha(D/'DELIGNE_FIELDS_CONTROL.json'),
 'control_program':'code/check_deligne_fields_controls.py',
 'control_program_sha256':sha(R/'code/check_deligne_fields_controls.py'),
 'control_wording_correction':'The zero-flag controls still contain epsilon times x to the fourth power in the second equation; they are monic triangular controls, not zero-error controls. Frozen original bytes retained; exact LaTeX explanation in the root human-reading record.',
 'control_limits':'Eight finite full polynomial quotient calculations and twelve finite squarefree checks; the infinite classifications and infinite adverse construction are proved separately, not certified by finite enumeration.',
 'human_source_record':'records/DELIGNE_FIELDS_ROOT_HUMAN_READING_01.md',
 'human_source_record_sha256':sha(D/'DELIGNE_FIELDS_ROOT_HUMAN_READING_01.md'),
 'older_proof_access_limit':'Exact cached older statements read; absent older original proof files not newly audited.',
 'human_placement_approval':'records/APPROVED_DELIGNE_VARIANTS_HUMAN_PLACEMENTS_01.json',
 'deligne_credit_precision':'Scan 063 asserts the existential Artinian lifting property; retain its human statement credit, separate from the later full classifications.',
 'mathematical_verdict':'proved at exact complete modern scope and both older Artinian specializations',
 'formal_certificate':False,'human_expert_review':'none recorded',
 'printed_admission':False,'strict_progress_review_movement':False,
 'strict_progress_reason':'All four inherited occurrences already asserted theorems; this is additional verification, not an inherited open-row decision.'}
rp=I/'DELIGNE_FIELDS_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
rh=freeze(rp,receipt)
scope=r'For every algebraic extension \(K/k\), triangular presentations exist. For a fixed local \((A,\mathfrak m,k)\), all arbitrary lifted algebras for every such presentation are flat exactly when \(A_{\mathfrak p}\) is a field at every nonmaximal prime. If \(\mathfrak m\) is nil, every finite lifted subsystem in the full polynomial ring has its actual reduced monomial free basis. All full lifted algebras are free exactly when \(\mathfrak m\) is \(T\)-nilpotent. The two-variable flatness test and countable freeness test have the stated sufficiency for necessity. The distinct older Artinian statements follow as specializations.'
credit='Human Artinian assertion: Pierre Deligne, letter to Grothendieck, 17 October 1966, cote 23 scan 063, letter p. 4, archive folio 62. Human components: EGA IV, chapter zero, Proposition 15.1.16, p. 18; Stacks Tags 0470, 046Z, 046Y, 00HT, 051G, 0593, 0BID, 09GN; Hyman Bass, Transactions AMS 95 (1960), Theorem P and Sections 1–2 through Proposition 2.7, original pp. 466–475. Historical AI authorship and method credits: GPT-6 Astra (OpenAI), ChatGPT Pro mode, with the first version retaining its recorded GPT-6 Astra Pro/effort-undisclosed wording; Claude Opus 5.5 (Anthropic), maximum effort, recorded nilpotent-base contribution; Claude Fable 5.2 (Anthropic), effort max, editorial work, checked by Claude Opus 5.5 (Anthropic), effort max, 5 December 2026. Exact version-specific records and earlier check events preserved. Fresh statement-only reconstruction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_fields_isolated. Root source-aware comparison: same model and mode; TOME_I_A; /root.'
relations=[
 'The current standalone theorem is bound by its exact statement and full-proof hashes; every modern clause is covered.',
 'The prepared first-version theorem and its complete proof are byte-identical for this assigned result; different historical credit prose remains separately recorded.',
 'Both the older SA23 Artinian existential statement and the explicitly cross-linked modern classification are covered, with their different quantifiers retained; no reading of an absent old proof is claimed.',
 'Both the older volume Artinian lifting theorem and its modern paper variant are covered; the older witness-existence claim is a specialization, not an identical statement of the classifications.']
reasons=[
 'The standalone lifting-residue-field-equations theorem is mathematically verified by a separately frozen statement-only proof and full target comparison; its full classification awaits complete-chapter admission.',
 'The prepared first-version lifting-residue-field-equations theorem has the same checked mathematical block and its own preserved authorship record; its occurrence awaits complete-chapter admission.',
 'SA23-B2-2 retains its Artinian witness-existence scope beside the later general-base variant; both assertions follow from the checked independent proof, while their printed placement remains pending.',
 'The volume universal-Artinian-lifting occurrence is proved by the modern theorem at its older Artinian scope, with the stronger linked variant separately checked; complete-chapter placement remains pending.']
approved=[]
for rid,rel,why in zip(rows,relations,reasons):
 approved.append({'row_id':rid,'cluster':'DELIGNE_FIELDS_FULL_UNIVERSAL_CLASSIFICATION','mathematical_status':'proved','checked_scope':scope,'relation_to_input':rel,'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),'comparison_record':str(review.relative_to(R)),'comparison_sha256':sha(review),'credited_to':credit,'human_source_placement':'Whole modern classification: tier (d), assembled from cited human components. Older Artinian assertion: Deligne human tier (a). Exact variant placements already approved in APPROVED_DELIGNE_VARIANTS_HUMAN_PLACEMENTS_01.json.','remaining_admission_work':'Whole-volume human provenance and complete chapter text/admission remain pending; not printed.','individual_reason':why})
ap=D/'APPROVED_DELIGNE_FIELDS_ISOLATED.json'
ah=freeze(ap,{'root_review_completed':True,'root_approved_at':stamp,'root_reader':receipt['who'],'root_receipt':str(rp.relative_to(R)),'root_receipt_sha256':rh,'approved_rows':approved,'strict_progress_review_movement':False})
print(json.dumps({'root_receipt_sha256':rh,'approval_sha256':ah,'comparison_sha256':sha(review),'approved_at':stamp,'approved_rows':len(rows)},indent=2))
