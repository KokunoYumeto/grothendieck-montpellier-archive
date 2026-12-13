"""Integrate exactly one freshly checked current Q27 occurrence.

The original 282-decision ledger remains unchanged. Historical E-alias
context is deliberately not inferred from theorem-body equality.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

R=Path(__file__).resolve().parents[1]
REC=R/'records/C2_INTEGRATION'
SRC=Path('/tmp/series_book_i_c2/fresh_q27_full')
DST=REC/'Q27_FULL'
DST.mkdir(exist_ok=True)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_a'
CHECKER='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_q27_full'
RID='PAPER:d62d89e1cccd:theorem-derived'
LABEL='thm:c2q27:derived-lower-shriek'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tsv(p):
 with p.open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

delivery=json.loads((SRC/'DELIVERY_RECEIPT.json').read_text())
copied=[]
for name,expected in delivery['files'].items():
 p=SRC/name
 assert p.stat().st_size==expected['bytes'] and sha(p)==expected['sha256'],name
 target=DST/name
 if target.exists():assert sha(target)==expected['sha256'],name
 else:shutil.copy2(p,target)
 copied.append({'path':str(target.relative_to(R)),**expected})
shutil.copy2(SRC/'DELIVERY_RECEIPT.json',DST/'DELIVERY_RECEIPT.json')

chapter=R/'chapters/10_q27_derived_lower_shriek.tex'
old=REC/'Q27_OLD_COMMUTATIVE_SECTION.tex'
if not old.exists():shutil.copy2(chapter,old)
shutil.copy2(DST/'10_q27_derived_lower_shriek_full.tex',chapter)
tex=chapter.read_text()
match=re.search(r'\\begin\{theorem\}(?:\[[^\]]*\])?\s*\\label\{'+re.escape(LABEL)+r'\}(.*?)\\end\{theorem\}',tex,re.S)
assert match
statement=match.group(1).strip()
tome=R/'TOME.tex';s=tome.read_text()
if '\\input{chapters/10_q27_derived_lower_shriek.tex}' not in s:
 anchor='\\chapter{Derived and divided-power constructions}'
 assert s.count(anchor)==1
 s=s.replace(anchor,anchor+'\n\\input{chapters/10_q27_derived_lower_shriek.tex}')
 tome.write_text(s)

fields,_=tsv(R/'records/ADJUDICATIONS.tsv')
decision={k:'' for k in fields}
decision.update(row_id=RID,cluster='C2 full current derived lower shriek',mathematical_status='proved',
 checked_scope=statement,
 relation_to_input='Exact current paper SHA d62d89e1cccdd200dade56e1cd1af9a51d2684c55df4a95923e8d03c69eee56b: conventions plus full theorem-derived; all noncommutative and extra clauses checked. E alias body matches but surrounding original conventions remain unavailable and unadmitted.',
 proof_record='records/C2_INTEGRATION/Q27_FULL/FINAL.md',
 comparison_record='records/C2_INTEGRATION/Q27_FULL/POST_FINAL_COMPARISON.md',
 credited_to='The Stacks Project Authors: general free-sheaf, adjunction-bar, derived-resolution, K-injectivity and category-homology inputs at the exact tags in SOURCE_AUDIT.md. Earlier current paper: GPT-6 Astra (OpenAI), ChatGPT Pro mode. Fresh full reconstruction: '+CHECKER+'. Distinct source-aware mathematical review and integration: '+WHO+'. The roof and target Ext proofs are both retained. No priority claim.',
 human_source_placement='Tier (d): checked assembly of explicitly named general human homological inputs. Exact current general-source readings are recorded; no search-completeness or novelty assertion.',
 remaining_admission_work='Per-occurrence mathematical gates passed; whole-volume provenance, complete visual/line-edge review and final manuscript readings remain open. Older E alias remains unbound.',
 who=WHO,human_expert_review='none recorded',formal_certificate='none',printed_label=LABEL,
 recorded_at=NOW,event_id='C2:Q27_FULL_CURRENT_ADMISSION',proof_sha256=sha(DST/'FINAL.md'),comparison_sha256=sha(DST/'POST_FINAL_COMPARISON.md'))
current=REC/'C2_ADJUDICATIONS.tsv'
other=tsv(current)[1] if current.exists() else []
other=[x for x in other if x['row_id']!=RID]+[decision]
write(current,fields,other)
(REC/'UNIT_MANIFEST_Q27_FULL_CURRENT.json').write_text(json.dumps([[LABEL,chapter.name,[decision['cluster']],[RID]]],indent=2)+'\n')

hfields,_=tsv(R/'records/HUMAN_ENTRY_CENSUS.tsv')
locations='03CQ; 0GMW; 03EQ (commutative corroboration only); 00AQ; 05T7; 05T6; 06XN; 08N8; 0132; 079H; 070J; 070I; post-FINAL 0FND, 0DVC, 08PG, 08ND'
component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, individual primary pages at the exact tags in the recorded audit.',
 'locator':locations,'actual_reader':CHECKER+'; distinct reviewer '+WHO+' independently reopened only 05T7, 06XN and 070J',
 'actual_scope_read':'Exact statements and displayed proofs on the named general primary pages; individual scope boundaries, including commutative-only corroboration and category-homology specialization, are retained in Q27_FULL/SOURCE_AUDIT.md and POST_FINAL_COMPARISON.md.',
 'access_boundary':'Current web readings during C2, after INITIAL and before FINAL except four explicitly post-FINAL source checks. No recursive review of all cited prerequisites and no whole-source reading claim.'}
h={k:'' for k in hfields};h.update(row_id=RID,whole_entry_tier='d',placement_status='C2 individually checked assembly; no novelty claim',
 checked_scope=statement,human_source_keys='C2Q27Stacks',human_exact_locations=locations,
 human_component_tiers=json.dumps({'C2Q27Stacks':component},ensure_ascii=False),
 whole_statement_search='The present claim is credited as an assembly; no exhaustive search for every earlier complete statement is claimed.',
 evidence='records/C2_INTEGRATION/Q27_FULL/SOURCE_AUDIT.md; records/C2_INTEGRATION/Q27_FULL/POST_FINAL_COMPARISON.md; records/C2_INTEGRATION/Q27_FULL_DISTINCT_REVIEW.md',
 original_reader=CHECKER,root_approval_record='C2 current check and integration; parent authorized current PAPER scope; E alias context not admitted',printed_label=LABEL)
hp=REC/'C2_HUMAN_ENTRY_CENSUS.tsv';others=tsv(hp)[1] if hp.exists() else []
write(hp,hfields,[x for x in others if x['row_id']!=RID]+[h])

common={'statement_id':LABEL}
events=[
 dict(common,date='2026-12-11T05:35:52.567924+00:00',who=CHECKER,type='statement-only INITIAL, primary-source phase and sealed full FINAL',outcome='PASS full current noncommutative assertion',evidence='records/C2_INTEGRATION/Q27_FULL/INITIAL.md; records/C2_INTEGRATION/Q27_FULL/FINAL.md; records/C2_INTEGRATION/Q27_FULL/FINAL.seal.json; records/C2_INTEGRATION/Q27_FULL/SOURCE_AUDIT.md',independence='Fresh isolated checker, target released after FINAL; one unrelated generic search-snippet exposure is disclosed, not used.'),
 dict(common,date=delivery['completed_utc'],who=CHECKER,type='post-FINAL exact target comparison, full derivative and two standalone LuaLaTeX passes',outcome='PASS current PAPER; E alias context unresolved',evidence='records/C2_INTEGRATION/Q27_FULL/POST_FINAL_COMPARISON.md; records/C2_INTEGRATION/Q27_FULL/DELIVERY_RECEIPT.json; records/C2_INTEGRATION/Q27_FULL/BUILD_PASS_1.log; records/C2_INTEGRATION/Q27_FULL/BUILD_PASS_2.log',independence='Target-aware comparison after immutable FINAL; standalone typesetting is not a mathematical certificate.'),
 dict(common,date='2026-12-11T05:46:06.876549+00:00',who=WHO,type='distinct source-aware full mathematical review',outcome='PASS all clauses; no correction to sealed FINAL',evidence='records/C2_INTEGRATION/Q27_FULL_DISTINCT_REVIEW.md; records/C2_INTEGRATION/Q27_FULL_DISTINCT_REVIEW.receipt.json',independence='Separate source-aware review; not a second blind reconstruction.'),
 dict(common,date=NOW,who=WHO,type='complete derivative reading and exact current occurrence integration',outcome='PASS full proof and both enriched-Hom methods retained',evidence='records/C2_INTEGRATION/Q27_FULL_CURRENT_INTEGRATION.json',independence='Source-aware editorial integration; no count or scope inherited by E alias.')]
write(REC/'Q27_FULL_CURRENT_CHECK_EVENTS.tsv',list(events[0]),events)

extra=REC/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';edata=json.loads(extra.read_text()) if extra.exists() else {'sources':{}}
receipt=json.loads((R/'records/INTEGER_TENSOR_SOURCE_RECEIPTS.json').read_text())
bw=next(x for x in receipt['sources'] if x['author']=='James Borger and Ben Wieland')
edata['sources']['BorgerWieland']={'full_source':bw['author']+', '+bw['work']+'. '+bw['url'],
 'locator':bw['locator'],'actual_reader':receipt['worker'],'actual_scope_read':bw['access'],
 'access_boundary':'Metadata normalization of original recorded reading at '+receipt['recorded_at']+'; no new primary-source reading is claimed.'}
extra.write_text(json.dumps(edata,ensure_ascii=False,indent=2)+'\n')

record={'at':NOW,'who':WHO,'current_occurrence':RID,'current_label':LABEL,'new_C2_decisions':1,
 'historical_adjudication_ledger_unchanged':True,'older_E_alias_not_admitted':True,
 'full_FINAL_read':True,'full_POST_FINAL_COMPARISON_read':True,'full_derivative_read':True,
 'derivative_sha256':sha(chapter),'original_commutative_derivative_preserved_at':str(old.relative_to(R)),
 'original_commutative_derivative_sha256':sha(old),'copied_frozen_evidence':copied,
 'mathematical_methods_retained':['free sheaf/presentation adjoint','explicit cone-cycle resolution','disk-sum resolution','composed-transition bar exactness','noncommutative flat-kernel proof','relative roof enriched Hom','Ext and dimension-shift enriched Hom','arbitrary-small-category induced resolution','reversed-face and total cone signs','all target examples and distinct total-flat control'],
 'next_gate':'Actual full-tome LuaLaTeX build and later all-page visual review; no whole-chapter admission'}
(REC/'Q27_FULL_CURRENT_INTEGRATION.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'current_occurrence':RID,'new_decisions':1,'chapter_sha256':sha(chapter),'at':NOW},indent=2))
