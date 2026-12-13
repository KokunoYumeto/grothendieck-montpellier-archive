"""Integrate the six fully reviewed BASIC07 occurrences, preserving sealed inputs."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re

R=Path(__file__).resolve().parents[1]
C=R/'records/C2_INTEGRATION'
Q=R.parent/'records/C2/KNOWN_AG_BASIC_07'
F=R.parent/'records/C2/KNOWN_AG_BASIC_07_DISTINCT_REVIEW_FRESH04TU'
E=C/'KNOWN_AG07_EDITORIAL'
SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
csv.field_size_limit(10000000)

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as s:
        for b in iter(lambda:s.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def j(p): return json.loads(p.read_text())
def dump(p,d): p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def read(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

state=j(C/'CURRENT_STATE.json')
assert (state['printed_occurrences'],state['printed_units'])==(463,302)
assert not (C/'UNIT_MANIFEST_KNOWN_AG07.json').exists()
assert sha(Q/'AUTHOR_PACKET_SEAL.json')=='f002585f726343b0242444aff7568cae7e822ae854166540932e5da5a22e8998'
for x in j(Q/'AUTHOR_PACKET_SEAL.json')['files']:
    p=Q/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
assert sha(F/'DISTINCT_REVIEW_SEAL.json')=='ba1d4676ad767709dced9af80c1032ade9b284687479af4880837fe7e7054b31'
for x in j(F/'DISTINCT_REVIEW_SEAL.json')['files']:
    p=F/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
root=j(Q/'ROOT_DISTINCT_REVIEW.receipt.json')
fresh=j(F/'REVIEW_RESULT.json')
assert root['decision']=='PASS for integration of six existing complete scopes' and fresh['mathematical_verdict']=='PASS'
assert sha(Q/'ROOT_DISTINCT_REVIEW.md')==root['review_sha256']=='43766a2cde0f728621a8f0ceb306531e7a4e761ca11336780ace0927350400e0'
assert sha(E/'SOURCE_AWARE_REVIEW_MATH_MODE.md')=='c9c948527e80f74840819d6b76717e3dd17be6b09ffcdba867c39ce81d2992e7'
rows=j(Q/'BINDING_PROPOSALS.json')['rows'];assert len(rows)==6
ids={x['row_id'] for x in rows}
assert ids=={x['row_id'] for x in root['source_bindings_and_unprinted_preconditions']}
source=Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
assert sha(source)=='855e0ecf54c8f6d4793f16a4085c8a1b66794f94d0258ccdaf0a57ca5e60c6b6'
wanted={x['original_input']['id']:x for x in rows};found={}
with source.open() as stream:
    for n,line in enumerate(stream,1):
        v=json.loads(line)
        if v.get('id') in wanted:
            x=wanted[v['id']]
            assert n==x['source_jsonl_line']
            assert hashlib.sha256(line.encode()).hexdigest()==x['raw_line_with_terminator_sha256']
            assert hashlib.sha256(v['statement'].encode()).hexdigest()==x['statement_sha256']
            for k in ['id','title','statement','literature','origin']: assert v.get(k)==x['original_input'].get(k)
            found[x['row_id']]={'source_line':n,'original_statement_sha256':x['statement_sha256'],'raw_line_sha256':x['raw_line_with_terminator_sha256']}
assert set(found)==ids
_,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv}
assert all(not im[r]['status'] and im[r]['printed_label']=='not printed' for r in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids & {x['row_id'] for x in ad}

fragment=(Q/'ANALYTIFICATION_CONDITION3_FRAGMENT.tex').read_text()
pattern=re.compile(r'\\begin\{(proposition|lemma|definition|theorem|remark)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
blocks={m[3]:m[4].strip() for m in pattern.finditer(fragment)}
assert set(blocks)=={x['proposed_label'] for x in rows}
for x in rows:
    assert blocks[x['proposed_label']]==x['proposed_statement']
    assert hashlib.sha256(blocks[x['proposed_label']].encode()).hexdigest()==x['proposed_statement_sha256']
chapter='chapters/03_known_analytic_geometry.tex'
oldchapter=(R/chapter).read_text();anchor='\\subsection{Analytification of modules}'
assert oldchapter.count(anchor)==1
newchapter=oldchapter.replace(anchor,fragment+'\n'+anchor)
assert all(newchapter.count('\\label{'+x['proposed_label']+'}')==1 for x in rows)
oldbib=(R/'TOME_BIBLIOGRAPHY.tex').read_text()
oldlocator=r'DOI: 10.5802/aif.59. \S1, nos.~1--4, and \S3, no.~9, Definition~2.'
newlocator=r'''DOI: 10.5802/aif.59. \S1, nos.~1--4; \S2, nos.~5--6, pp.~7--11;
\S3, no.~9, Definition~2; Appendix, nos.~22--24, pp.~36--40.
\url{https://doi.org/10.5802/aif.59}.'''
assert oldbib.count(oldlocator)==1
newbib=oldbib.replace(oldlocator,newlocator)

before=C/'KNOWN_AG07_BEFORE';assert not before.exists();before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (before/name).write_bytes((C/name).read_bytes())
dump(before/'AFFECTED_INVENTORY_ROWS.json',{rid:im[rid] for rid in sorted(ids)})
for rel,old,new in [(chapter,oldchapter,newchapter),('TOME_BIBLIOGRAPHY.tex',oldbib,newbib)]:
    (R/rel).write_text(new)
    (C/('KNOWN_AG07_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))

tier_a={'c2agbasic07:charts','c2agbasic07:closed-ideal','c2agbasic07:completed-local'}
tiers={x['row_id']:('a' if x['proposed_label'] in tier_a else 'd') for x in rows}
prop=j(Q/'BINDING_PROPOSALS.json')
for x in prop['rows']:x['proposed_tier']=tiers[x['row_id']]
dump(E/'BINDING_PROPOSALS_TIER_CORRECTED.json',prop)
(E/'BINDING_PROPOSALS_TIER_CORRECTED.diff').write_text(''.join(difflib.unified_diff((Q/'BINDING_PROPOSALS.json').read_text().splitlines(True),(E/'BINDING_PROPOSALS_TIER_CORRECTED.json').read_text().splitlines(True),fromfile='sealed/BINDING_PROPOSALS.json',tofile='editorial/BINDING_PROPOSALS_TIER_CORRECTED.json')))
dump(E/'TIER_CORRECTION.receipt.json',{'at_utc':NOW,'who':WHO,'original_sha256':sha(Q/'BINDING_PROPOSALS.json'),'derivative_sha256':sha(E/'BINDING_PROPOSALS_TIER_CORRECTED.json'),'exact_tiers':tiers,'root_authorized':True,'mathematical_changes':False,'new_review_events':0,'original_seal_unchanged':True})

extra=j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json');manifest=[];bindings=[]
evidence='records/C2_INTEGRATION/KNOWN_AG07_EDITORIAL/SOURCE_AWARE_REVIEW_MATH_MODE.md; ../records/C2/KNOWN_AG_BASIC_07/ROOT_DISTINCT_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_07_DISTINCT_REVIEW_FRESH04TU/DISTINCT_REVIEW_BASIC07.md'
def source_names(x):
    names=['Jean-Pierre Serre, Géométrie algébrique et géométrie analytique, Annales de l’Institut Fourier 6 (1956), 1–42, DOI 10.5802/aif.59']
    if any('SGA1' in s for s in x['human_sources']): names.append('Michèle Raynaud, SGA 1, Exposé XII, from unpublished notes of Alexander Grothendieck')
    if any('Stacks' in s for s in x['human_sources']): names.append('The Stacks Project Authors, The Stacks Project, named tags only')
    return '; '.join(names)
conventions=r'Separated reduced finite-type schemes over \(\mathbf C\), classical point sets \(X(\mathbf C)\), the canonical locally ringed-space morphism, and maximal-ideal completions.'
for x in rows:
    rid=x['row_id'];label=x['proposed_label'];statement=blocks[label];tier=tiers[rid]
    loc='; '.join(x['human_sources'])
    key='C2KnownAG07_'+x['original_input']['id'].replace('-','_');assert key not in extra['sources']
    clauses=[s.replace('X(C)',r'\(X(\mathbf C)\)') for s in x['complete_clause_mapping']]
    scope=conventions+' '+'; '.join(clauses)
    component={'tier':'a','full_source':source_names(x),'locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root/integrate_tome_a, /root/fresh_substack_04tu, /root','actual_scope_read':scope,'access_boundary':'Bounded complete primary passages and exact original comparisons in the three named reviews. The whole-statement tier may be (d) for a compound formulation. No historical proof/check bodies used; no whole-source reading claimed.'}
    extra['sources'][key]=component
    cluster='C2 known AG07:'+rid
    credit=x['credited_to']+'. Known human result or explicit assembly of cited human statements; no novelty claim.'
    ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':scope,'proof_record':chapter,'comparison_record':evidence,'credited_to':credit,'human_source_placement':'Tier('+tier+'): '+loc,'remaining_admission_work':'Complete exact scope admitted; new exact-pair build and visual gates pending.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_AG07:'+rid,'proof_sha256':sha(R/chapter),'comparison_sha256':sha(E/'SOURCE_AWARE_REVIEW_MATH_MODE.md')})
    human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':tier,'placement_status':'Complete exact known statement or cited compound; author and two distinct source reviews passed.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact GAGA, SGA 1 and named Stacks passages inspected. Three whole scopes are directly covered; three compound formulations retain their cited components and explicit short deductions. See the dated tier correction.','evidence':evidence,'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_AG_BASIC_07/ROOT_DISTINCT_REVIEW.md','printed_label':label})
    manifest.append([label,Path(chapter).name,[cluster],[rid]])
    bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'source':found[rid],'shared_conventions':conventions,'complete_clause_mapping':clauses,'tier':tier,'new_row':False,'statement_changed_since_author_seal':False})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human)
dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra);dump(C/'UNIT_MANIFEST_KNOWN_AG07.json',manifest)
labels=[x['proposed_label'] for x in rows]
events=[]
for actor,date,ev,scope in [
('/root/integrate_tome_a',j(Q/'AUTHOR_PACKET_SEAL.json')['sealed_at_utc'],'records/C2_INTEGRATION/KNOWN_AG07_EDITORIAL/SOURCE_AWARE_REVIEW_MATH_MODE.md; ../records/C2/KNOWN_AG_BASIC_07/AUTHOR_PACKET_SEAL.json','Author primary-source comparison of six exact descriptive rows; seven original images, bounded complete GAGA and SGA 1 passages and three official Stacks pages.'),
('/root/fresh_substack_04tu',fresh['completed_at_utc'],'../records/C2/KNOWN_AG_BASIC_07_DISTINCT_REVIEW_FRESH04TU/DISTINCT_REVIEW_BASIC07.md; ../records/C2/KNOWN_AG_BASIC_07_DISTINCT_REVIEW_FRESH04TU/REVIEW_RESULT.json','Distinct primary-source review of six scopes, including a separately downloaded SGA 1 publication and ten actual primary-page images.'),
('/root',root['actual_at_utc'],'../records/C2/KNOWN_AG_BASIC_07/ROOT_DISTINCT_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_07/ROOT_DISTINCT_REVIEW.receipt.json','Distinct full source-aware comparison of all six original statements and proposed bodies, exact bounded French sources and three official Stacks pages.')]:
    events.append({'statement_id':labels[0],'date':date,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS six exact known scopes with all clauses and current explicit conventions','scope':scope+' One actual review with six scopes; no blind reproof or novelty claim.','evidence':ev,'independence':'Source-aware Condition 3 review; no fresh main-theorem reproof claimed.','linked_statement_ids':';'.join(labels)})
write(C/'KNOWN_AG07_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_AG07_EXACT_BINDINGS.json',{'at_utc':NOW,'who':WHO,'before':[463,302],'expected_after':[469,308],'new_inventory_rows':0,'new_occurrences':6,'new_units':6,'new_actual_review_events':3,'bindings':bindings,'all_original_statement_and_rawline_hashes_verified':True,'historical_proof_fields_read':False,'new_findings':False,'pdf_gate':'Pending new exact source pair; old 457 PDF review does not transfer.','bibliography_reused':['C2AGBasic02GAGA','C2AGBasic02SGA1XII','Stacks'],'bibliography_added':[],'tier_correction_record':'records/C2_INTEGRATION/KNOWN_AG07_EDITORIAL/TIER_CLASSIFICATION_CORRECTION.md','documentary_corrections_without_movement':['Original SGA 1 pagination distinguished from the recomposed publication; existing bibliography already explicit.','Original no-terminal-newline statement diff preserved; separate readable and dry-run-checked derivative supplied by the distinct reviewer.','Formatting-only mathematical LaTeX derivative preserves the original author review.']})
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C/('KNOWN_AG07_'+name+'.diff')).write_text(''.join(difflib.unified_diff((before/name).read_text().splitlines(True),(C/name).read_text().splitlines(True),fromfile=name+' before',tofile=name+' after')))
print(json.dumps({'at_utc':NOW,'expected_after':[469,308],'actual_batch_review_events':3,'chapter':chapter,'build_status':'pending'}))
