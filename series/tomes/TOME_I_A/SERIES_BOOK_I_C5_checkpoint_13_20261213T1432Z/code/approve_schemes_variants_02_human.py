#!/usr/bin/env python3
"""Approve exact variant-aware human placements, without mathematical propagation."""
from pathlib import Path
import csv,datetime,hashlib,json,collections
R=Path(__file__).resolve().parents[1];D=R/'records';BASE=R.parents[1]
out=D/'APPROVED_SCHEMES_VARIANTS_HUMAN_PLACEMENTS_02.json';assert not out.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
receipt=json.loads((D/'SCHEMES_VARIANTS_02_RECEIPT.json').read_text())
assert sha(D/'SCHEMES_VARIANTS_02_RECEIPT.json')=='eb5f72d90727f13f720269068b73bb587302c23e1cf0acd71465f2b2b3467ec6'
for name,meta in receipt['files'].items():assert sha(D/name)==meta['sha256'],name
maps=rows(D/'HUMAN_SCHEMES_VARIANTS_02_ENTRY_MAP.tsv');sources={x['key']:x for x in rows(D/'HUMAN_SCHEMES_VARIANTS_02_SOURCES.tsv')}
census={x['row_id']:x for x in rows(D/'HUMAN_ENTRY_CENSUS.tsv')}
assert len(maps)==len({x['eid'] for x in maps})==53
assert collections.Counter(x['tier'] for x in maps)=={'b':17,'d':36}
approved=[]
for m in maps:
    eid=m['eid'];assert census[eid]['whole_entry_tier']==''
    keys=json.loads(m['human_source_keys']);assert all(sources[k]['human_source']=='True' for k in keys)
    scope=m['placed_scope'];limit=m['scope_limit']
    if eid=='E:VOL_III_D_SCHEMES_papers:lemma-mixed-model':
        scope+=' The indexed/paper variant assumes goodness; the integrated and cleaned variants do not assume it. Whole occurrence tier (d); the good subcase alone retains tier (b).'
        limit+=' Root clarification: the shared map paragraph saying that Illusie directly covers the entire current lemma applies only to the good indexed/paper subcase. It never covers the integrated no-goodness variant as a whole.'
    approved.append({'eid':eid,'whole_entry_tier':m['tier'],'checked_statement_scope':scope,
     'human_source_keys':'; '.join(keys),
     'human_exact_locations':json.dumps({k:sources[k]['exact_locator'] for k in keys},ensure_ascii=False),
     'human_component_tiers':json.dumps({k:{a:sources[k][a] for a in ['bibliography','component_tier','role','reader','boundary']} for k in keys},ensure_ascii=False),
     'whole_statement_search':m['whole_statement_search']+' Exact search order, inherited source boundaries and exclusions are in SCHEMES_VARIANTS_02_SEARCH_LOG.json. No memory-only placement.',
     'who':m['original_reader']+'; root approval: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
     'whole_entry_tier_reason':m['tier_reason'],'assembly':m['source_aware_method_comparison'],
     'scope_limit':limit,'credit_correction':m['credit_correction'],
     'exact_variant_bindings':'records/SCHEMES_VARIANTS_02_VARIANT_BINDINGS.tsv; records/SCHEMES_VARIANTS_02_LIBRARY_VARIANT_BINDINGS.tsv',
     'mathematical_status_changed':False,'printed_admission':False})
readings=[
 ('inputs/reference/latex_sources/illusie-cotangent-complex-editions/tex/volume-II-francais-corrige.tex','7126–7203;13101–13177','Goodness definition, opposite evaluation adjoints and finite-Hom footnote; mixed model 8.4.6 and its explicit good-topos and bounded-target hypotheses, with the start of 8.4.7. Held corrected transcription only, no original-print collation.'),
 ('work/provenance_schemes_variants_02/human/Spaltenstein1988.txt','355–451','Definition 1.1, Bernstein attribution, Propositions 1.2–1.5 and visible proof prose. Text extraction omits displayed morphism formulas; root does not claim image inspection. The source worker independently inspected original page images as recorded in its receipt.')]
obj={'root_approved_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'root_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'human_placements':approved,'counts':{'a':0,'b':17,'c':0,'d':36},
 'packet_receipt_sha256':sha(D/'SCHEMES_VARIANTS_02_RECEIPT.json'),
 'evidence_sha256':{name:sha(D/name) for name in receipt['files']},
 'root_map_review':'Complete 53-ID map and all 22 mathematical groups read through the final access section; entire scope comparison read; all source keys and their actual-reader/new-reading boundaries checked. Full source readings remain attributed to the named source worker. No new proof verdict or equivalence is inferred from exact statement identity.',
 'root_additional_readings':[{'path':p,'sha256':sha(BASE/p),'ordinary_line_ranges':loc,'scope':scope} for p,loc,scope in readings],
 'variant_boundary':'67 registered variants and 15 cleaned witnesses remain distinct. Two absent historical archive paths are not claimed directly read. The good mixed-model subcase, the general integrated variant, bounded historical images and unbounded paper images remain separate.',
 'access_boundary':'Illusie component tier (b) retains the held AI-prepared corrected human-work transcription boundary, with no new original-print collation. Spaltenstein and Stacks components retain their actual open-source access and readers. Transcribers are not human mathematical authors.',
 'preserved':'All 307 historical events and original human/AI contributions remain in the frozen credit bundle and crosswalk. Frozen maps, receipts, mathematical verdicts and printed fields are unchanged.',
 'no_tier_c':True,'no_ai_human_provenance':True,'mathematical_status_changed':False,
 'printed_admission':False,'strict_progress_review_movement':False,
 'human_expert_review':'none recorded','formal_verification':'none'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'approved':len(approved),'tiers':obj['counts'],'sha256':sha(out)}))
