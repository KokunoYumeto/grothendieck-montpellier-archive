"""Integrate the two fully reviewed BASIC08 known-result occurrences."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re

R=Path(__file__).resolve().parents[1]
C=R/'records/C2_INTEGRATION'
Q=R.parent/'records/C2/KNOWN_AG_BASIC_08'
D=C/'KNOWN_AG08_A_DISTINCT'
SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
csv.field_size_limit(10000000)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def j(p):return json.loads(p.read_text())
def dump(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def read(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

state=j(C/'CURRENT_STATE.json')
assert (state['printed_occurrences'],state['printed_units'])==(470,309)
assert not (C/'UNIT_MANIFEST_KNOWN_AG08.json').exists()
assert sha(Q/'AUTHOR_PACKET_SEAL.json')=='19bf962ead5c2c379f7d0f1990768a70755001bb88014c57798abe772fca2660'
for x in j(Q/'AUTHOR_PACKET_SEAL.json')['files']:
    p=Q/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
ar=j(D/'DISTINCT_REVIEW_R2.receipt.json');rr=j(Q/'ROOT_DISTINCT_REVIEW.receipt.json')
assert ar['verdict']=='PASS two exact complete source-aware scopes' and rr['verdict']=='PASS'
assert sha(D/'DISTINCT_REVIEW_R2.md')==ar['sha256']=='2343b539b88ec5e6e61d330a3c08cb39a11058179558397ac126fd829e9bae47'
assert sha(Q/'ROOT_DISTINCT_REVIEW.md')==rr['sha256']=='7fe545d3cbb5ad7d5197466952c4871b7a138d950dbeb45818753a2fb167e459'
authorization=j(C/'KNOWN_AG08_ROOT_AUTHORIZATION.json')
assert authorization['admission_authorized'] and authorization['scope']=='two existing BASIC08 occurrences'
rows=j(Q/'ADMISSION_PROPOSAL.json')['rows'];assert len(rows)==2
ids={x['row_id'] for x in rows}
assert ids==set(ar['row_ids'])==set(rr['row_ids'])
bindings=j(D/'INTEGRITY_AND_BINDINGS.json')['original_bindings']
_,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv}
assert all(not im[r]['status'] and im[r]['printed_label']=='not printed' for r in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids & {x['row_id'] for x in ad}
source=(Q/'PRINTABLE_FRAGMENT.tex').read_text()
fragment='\n'.join(s for s in source.splitlines() if not s.lstrip().startswith('%'))+'\n'
fragment=fragment.replace('c2agbasic08:FAC','C2AGBasic02FAC').replace('c2agbasic08:Stacks','Stacks')
assert fragment.count('no.~34; II,')==1
fragment=fragment.replace('no.~34; II,','no.~34, pp.~226--227; II,')
pattern=re.compile(r'\\begin\{(remark)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
blocks={m[3]:m[4].strip() for m in pattern.finditer(fragment)}
assert set(blocks)=={x['fragment_label'] for x in rows}
chapter='chapters/02_known_topology.tex'
oldchapter=(R/chapter).read_text()
assert not any('\\label{'+x['fragment_label']+'}' in oldchapter for x in rows)
newchapter=oldchapter+'\n\\subsection{Small indexing and image cochains}\n\n'+fragment
assert all(newchapter.count('\\label{'+x['fragment_label']+'}')==1 for x in rows)
before=C/'KNOWN_AG08_BEFORE';before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (before/name).write_bytes((C/name).read_bytes())
dump(before/'AFFECTED_INVENTORY_ROWS.json',{rid:im[rid] for rid in sorted(ids)})
(before/'02_known_topology.tex').write_text(oldchapter)
(R/chapter).write_text(newchapter)
(C/'KNOWN_AG08_PRINTABLE_DERIVATIVE.tex').write_text(fragment)
(C/'KNOWN_AG08_PRINTABLE_DERIVATIVE.diff').write_text(''.join(difflib.unified_diff(source.splitlines(True),fragment.splitlines(True),fromfile='sealed/PRINTABLE_FRAGMENT.tex',tofile='printed/KNOWN_AG08_PRINTABLE_DERIVATIVE.tex')))
(C/'KNOWN_AG08_CHAPTER.diff').write_text(''.join(difflib.unified_diff(oldchapter.splitlines(True),newchapter.splitlines(True),fromfile=chapter+' before',tofile=chapter+' after')))
extra=j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json');manifest=[];mapped=[]
evidence='../records/C2/KNOWN_AG_BASIC_08/INDIVIDUAL_SCOPE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_08/ROOT_DISTINCT_REVIEW.md; records/C2_INTEGRATION/KNOWN_AG08_A_DISTINCT/DISTINCT_REVIEW_R2.md'
for x in rows:
    rid=x['row_id'];label=x['fragment_label'];statement=blocks[label]
    loc='; '.join(s['ref']+': '+s['locator'] for s in x['source_locators'])
    if label.endswith('low-degree-exact-sequence'):loc+='; FAC no.34, pp.226–227; no.42, p.234; no.46, Corollary2, p.239'
    key='C2KnownAG08_'+x['source_id'].replace('-','_');assert key not in extra['sources']
    scope='; '.join(x['required_scope_notes'])
    component={'tier':'a','full_source':'Jean-Pierre Serre, Faisceaux algébriques cohérents, Annals of Mathematics 61 (1955), 197–278; The Stacks Project Authors, The Stacks Project, four named official tags','locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root/fresh_substack_04tu, /root, /root/integrate_tome_a','actual_scope_read':scope,'access_boundary':'Exact bounded primary readings in the three dated reviews. The two compound whole formulations have tier(d); directly inspected human components have tier(a). No whole FAC reading or fresh reproof claimed.'}
    extra['sources'][key]=component
    cluster='C2 known AG08:'+rid
    ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':scope,'proof_record':chapter,'comparison_record':evidence,'credited_to':'Jean-Pierre Serre; Alexander Grothendieck through the cited cohomological-dimension theorem; The Stacks Project Authors. Known human components and explicit cited assembly; no novelty claim.','human_source_placement':'Tier(d) whole formulation; tier(a) human components: '+loc,'remaining_admission_work':'Complete exact scope admitted; new exact-pair build and visual review pending.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_AG08:'+rid,'proof_sha256':sha(R/chapter),'comparison_sha256':sha(D/'DISTINCT_REVIEW_R2.md')})
    human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'d','placement_status':'Complete exact known compound; author and two distinct source reviews passed.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Complete relevant FAC statements and four official Stacks pages read. Whole formulas explicitly combine cited sources and retain the small arbitrary-affine-cover deduction.','evidence':evidence,'original_reader':component['actual_reader'],'root_approval_record':'records/C2_INTEGRATION/KNOWN_AG08_ROOT_AUTHORIZATION.json; ../records/C2/KNOWN_AG_BASIC_08/ROOT_DISTINCT_REVIEW.md','printed_label':label})
    manifest.append([label,Path(chapter).name,[cluster],[rid]])
    mapped.append({'row_id':rid,'printed_label':label,'statement':statement,'tier':'d','original_binding':next(z for z in bindings if z['row_id']==rid),'all_clauses_retained':True,'new_inventory_row':False})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human)
dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra);dump(C/'UNIT_MANIFEST_KNOWN_AG08.json',manifest)
labels=[x['fragment_label'] for x in rows]
events=[]
for actor,date,ev,scope in [
('/root/fresh_substack_04tu',j(Q/'AUTHOR_PACKET_SEAL.json')['sealed_at_utc'],'../records/C2/KNOWN_AG_BASIC_08/INDIVIDUAL_SCOPE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_08/AUTHOR_PACKET_SEAL.json','Author source-aware comparison of two exact descriptive rows and all29 mapped clauses; finite-cover source wording and full arbitrary-cover deduction explicit.'),
('/root',rr['recorded_at_utc'],'../records/C2/KNOWN_AG_BASIC_08/ROOT_DISTINCT_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_08/ROOT_DISTINCT_REVIEW.receipt.json','Distinct full comparison of both original statements, proposed bodies, complete29-clause map and bounded primary passages.'),
('/root/integrate_tome_a',ar['at_utc'],'records/C2_INTEGRATION/KNOWN_AG08_A_DISTINCT/DISTINCT_REVIEW_R2.md; records/C2_INTEGRATION/KNOWN_AG08_A_DISTINCT/PRIMARY_ACCESS_RECEIPT.json','Distinct full comparison of two scopes;11 FAC text pages,3 individually displayed original images, explicit French ranges and4 official Stacks pages. Truncated image batch excluded.')]:
    events.append({'statement_id':labels[0],'date':date,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS two exact complete known compound scopes, with whole-entry tier(d) and human components(a)','scope':scope+' One actual review with two scopes; no blind reproof or novelty credit.','evidence':ev,'independence':'Source-aware Condition3 review; no fresh main-theorem reconstruction claimed.','linked_statement_ids':';'.join(labels)})
write(C/'KNOWN_AG08_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_AG08_INTEGRATION_RECEIPT.json',{'at_utc':NOW,'who':WHO,'before':[470,309],'expected_after':[472,311],'new_inventory_rows':0,'new_occurrences':2,'new_units':2,'actual_batch_review_events':3,'bindings':mapped,'all_original_hashes_verified':True,'historical_proof_fields_read':False,'new_findings':False,'bibliography_reused':['C2AGBasic02FAC','Stacks'],'new_bibitems':[],'documentary_changes_without_movement':['FAC no.34 locator completed to pp.226–227.','Auxiliary nonempty finite-set repair retained in the research records; Proposition4 unchanged.'],'sealed_inputs_unchanged':True,'technical_build':'Pending new exact pair;470pair preserved separately without visual PASS.','printable_sha256':sha(C/'KNOWN_AG08_PRINTABLE_DERIVATIVE.tex')})
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C/('KNOWN_AG08_'+name+'.diff')).write_text(''.join(difflib.unified_diff((before/name).read_text().splitlines(True),(C/name).read_text().splitlines(True),fromfile=name+' before',tofile=name+' after')))
print(json.dumps({'at_utc':NOW,'expected_after':[472,311],'actual_review_events':3,'build':'pending'}))
