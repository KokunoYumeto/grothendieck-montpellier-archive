#!/usr/bin/env python3
"""Additive immutable Picard08 builder. Preserves frozen07; binds blank-label events through explicit crosswalk only."""
from __future__ import annotations
import argparse, collections, copy, csv, datetime, hashlib, importlib.util, io, json, os
from pathlib import Path
import sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
B = ROOT / 'SERIES_BOOK_I/TOME_I_B'
R = B / 'records'
V = ROOT / 'inputs/TOME_I_B/volumes/VOL_III_C_PICARD'
CACHE = ROOT / 'work/input_registration_cache_B/PAPER_STATEMENTS.jsonl'
READER = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session'
SUFFIXES = ['SCOPE_INVENTORY.json','HISTORICAL_BINDINGS.json','ENTRY_MAP.json','SOURCE_RECEIPTS.json','SEARCH_RECORDS.json','AI_EXPOSURE.json','SCOPE_COMPARISON.md','ENTRY_MAP.tsv','VALIDATION.json','FREEZE.json']
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(p): return json.loads(Path(p).read_text())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rel(p): return str(Path(p).resolve().relative_to(ROOT))
def bind(p):
    p=Path(p); return dict(path=rel(p),sha256=sha(p),bytes=p.stat().st_size)
def check(b):
    p=ROOT/b['path']; assert sha(p)==b['sha256'],b
    if 'bytes' in b: assert p.stat().st_size==b['bytes'],b
def span(p,a,z=None):
    p=Path(p); lines=p.read_bytes().splitlines(keepends=True); z=z or len(lines)
    assert 1<=a<=z<=len(lines),(p,a,z,len(lines))
    return dict(path=rel(p),line_start=a,line_end=z,sha256=hashlib.sha256(b''.join(lines[a-1:z])).hexdigest(),whole_file_sha256=sha(p),byte_rule='UTF-8 splitlines(keepends=True), one-based inclusive bounds')
def checkspan(s):
    t=span(ROOT/s['path'],s['line_start'],s['line_end']); assert t==s,(t,s)
def new(p,obj):
    data=obj if isinstance(obj,bytes) else (json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o444)
    with os.fdopen(fd,'wb') as f:f.write(data)
    return bind(p)
def rows(p):
    p=Path(p);out=[];raw=p.read_bytes();lines=raw.splitlines(keepends=True)
    whole=hashlib.sha256(raw).hexdigest()
    with Path(p).open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t'); previous=1
        for row in rd:
            s=dict(path=rel(p),line_start=previous+1,line_end=rd.line_num,sha256=hashlib.sha256(b''.join(lines[previous:rd.line_num])).hexdigest(),whole_file_sha256=whole,byte_rule='UTF-8 splitlines(keepends=True), one-based inclusive bounds')
            out.append(dict(raw_payload=dict(row),raw_row_binding=s))
            previous=rd.line_num
    return out
def load(n):
    path=B/'code'/f'picard_human_{n:02}_data.py'
    spec=importlib.util.spec_from_file_location(f'picard_human_{n:02}_data',path)
    d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
    assert d.NUMBER==n
    return d,path
def cached():
    ans={}
    for line in CACHE.open():
        item=json.loads(line)
        for eid in item['row_ids']:
            assert eid not in ans;ans[eid]=item
    return ans
def approvals():
    ids={};bs=[]
    for p in sorted(R.glob('APPROVED_HUMAN_*PLACEMENTS*.json')):
        obj=read(p);assert obj.get('root_approval') is True,p
        bs.append(bind(p))
        for e in obj['human_placements']:
            assert e['eid'] not in ids,(p,e['eid']);ids[e['eid']]=dict(tier=e['human_tier'],approval=rel(p))
    return ids,bs
def old_bindings(n):
    paths=set()
    for i in range(1,n):paths.update(R.glob(f'HUMAN_PICARD_{i:02}_*'))
    paths.update(R.glob('PICARD_ROOT_PROVENANCE_REVIEW_*.md'))
    return [bind(p) for p in sorted(paths) if p.is_file()]
def make_sources(d,moment):
    result=[]
    for original in d.SOURCES:
        s=copy.deepcopy(original)
        s['local_files']=[bind(ROOT/p) for p in s.pop('files')]
        s['viewed_image_bindings']=[bind(ROOT/p) for p in s.pop('images',[])]
        s['held_source_read_bindings']=[span(ROOT/p,a,z) for p,a,z in s.pop('held_spans',[])]
        s.update(actual_reader=READER,reading_confirmed_as_of_utc=moment,fresh_current_read=True,human_source=True,recursive_all_references_read=False)
        s['clock_boundary']='Actual current confirmation; no per-page start/end clocks were invented.'
        result.append(s)
    for reuse in d.REUSE_SOURCES:
        p=R/reuse['receipt'];old=next(x for x in read(p)['sources'] if x['source_key']==reuse['old_key'])
        s=dict(source_key=reuse['key'],full_source=old['full_source'],primary_url=old['primary_url'],exact_locator=reuse['locator'],access_and_scope_boundary=reuse['scope'],printed_proof_boundary=old['printed_proof_boundary'],local_files=old['local_files'],viewed_image_bindings=old.get('viewed_image_bindings',[]),held_source_read_bindings=old.get('held_source_read_bindings',[]),actual_text_read_pdf_pages=old.get('actual_text_read_pdf_pages',[]),actual_visual_read_pdf_pages=old.get('actual_visual_read_pdf_pages',[]),actual_reader=old['actual_reader'],reading_confirmed_as_of_utc=old['reading_confirmed_as_of_utc'],fresh_current_read=False,human_source=True,earlier_receipt=bind(p),earlier_source_key=reuse['old_key'],recursive_all_references_read=False,clock_boundary='Prior exact bounded reading reused at its original recorded clock; no fresh rereading invented.')
        result.append(s)
    assert len({x['source_key'] for x in result})==len(result)
    for s in result:
        for b in s['local_files']+s['viewed_image_bindings']:check(b)
        for b in s['held_source_read_bindings']:
            if 'path' in b:checkspan(b)
            else:
                actual=span(ROOT/b['source_path'],b['line_start'],b['line_end']);assert actual['sha256']==b['sha256']
    return result
def build(n):
    assert n==8, 'This additive builder writes packet08 only'
    d,dp=load(n);prefix=d.PREFIX
    assert not any((R/(prefix+'_'+s)).exists() for s in SUFFIXES),'Existing freeze is immutable'
    if n==8:assert (R/'HUMAN_PICARD_07_SHEARING_FREEZE.json').is_file(),'Freeze07 before08'
    moment=now();cache=cached();approved,ap=approvals();prior=old_bindings(n)
    ids=[x['eid'] for x in d.CASES];assert len(ids)==len(set(ids))==d.EXPECTED_COUNT
    assert not set(ids)&set(approved),'Already approved occurrence in proposed packet'
    sources=make_sources(d,moment);sourcekeys={s['source_key'] for s in sources}
    cross=rows(V/'CROSSWALK.tsv');events=rows(V/'CHECK_EVENTS.tsv');ours=rows(V/'OUR_EARLIER_WORK.tsv')
    event_by_id={x['raw_payload']['event_id']:x for x in events}
    assert len(event_by_id)==len(events)
    original_events=rows(V/'records/paper08_CHECK_EVENTS.tsv')
    original_by_id={x['raw_payload']['event_id']:x for x in original_events}
    paper_events=[x for x in events if 'records/paper08_CHECK_EVENTS.tsv:' in x['raw_payload'].get('original_records','')]
    assert len(paper_events)==len(original_events)==47
    assert len(original_by_id)==47
    for x in paper_events:
        y=x['raw_payload'];oid=y['original_event_id']
        assert oid in original_by_id
        assert json.loads(y['original_record_json'])==original_by_id[oid]['raw_payload']
    cases=[];event_ids=set();selected_cross=[]
    for item in d.CASES:
        e=copy.deepcopy(item);c=cache[e['eid']];assert e['proposed_human_tier'] in {'a','b','d'}
        assert set(e['source_keys'])<=sourcekeys
        paths=[ROOT/'inputs/TOME_I_B'/p for p in c['source_paths']]
        for p in paths:assert sha(p)==c['whole_file_sha256']
        p=paths[0];raw='\n'.join(p.read_text().splitlines()[c['line_start']-1:c['line_end']]).strip()
        assert raw==c['raw_statement'];assert hashlib.sha256(raw.encode()).hexdigest()==c['statement_sha256']
        e['raw_statement_binding']=dict(eid=e['eid'],label=c['label'],environment=c['environment'],title=c.get('title',''),source_paths=c['source_paths'],whole_file_sha256=c['whole_file_sha256'],cache_statement_sha256=c['statement_sha256'],cache_byte_rule='UTF-8 joined statement lines, strip(), no ending newline',exact_file_span=span(p,c['line_start'],c['line_end']))
        e['argument_bindings']=[span(ROOT/q,a,z) for q,a,z in e.pop('proof_spans')]
        matches=[x for x in cross if x['raw_payload']['paper_label']==c['label'] and x['raw_payload']['paper']==d.PAPER_KEY]
        e['inherited_crosswalk_rows']=matches;selected_cross.extend(matches)
        assert len(matches)==1, (c['label'],len(matches))
        explicit_check_ids={q.strip() for x in matches for q in x['raw_payload'].get('check','').split(';') if q.strip()}
        assert explicit_check_ids<=set(event_by_id), explicit_check_ids-set(event_by_id)
        ev=[event_by_id[q] for q in sorted(explicit_check_ids)]
        assert all(x in paper_events for x in ev)
        e['inherited_check_events']=ev
        e['inherited_event_binding_rule']='Exact CE identifiers explicitly listed in the preserved paper_08 CROSSWALK row. Historical printed_label fields remain unchanged, including blanks; no inferred E/PAPER identity and no newly performed check.'
        event_ids.update(x['raw_payload']['event_id'] for x in ev)
        e.update(root_approved=False,current_mathematical_status='review unfinished; no new verdict from this provenance packet',new_independent_credit=False,strict_movement=False,printed_in_current_tome=False,reader=READER)
        cases.append(e)
    paper_all={eid:c for eid,c in cache.items() if any(d.PAPER_PATH_FRAGMENT in p for p in c['source_paths'])}
    questions={eid:c for eid,c in paper_all.items() if c['environment'] in {'question','conjecture'} or c['label'] in d.EXCLUDED_LABELS}
    unapproved=set(paper_all)-set(approved)-set(questions)
    assert set(ids)==unapproved,(set(ids)-unapproved,unapproved-set(ids))
    history_files=[dict(binding=bind(ROOT/p),read_boundary=scope) for p,scope in d.HISTORY_READINGS]
    assert len(event_ids)==45
    context_events=[x for x in paper_events if x['raw_payload']['event_id'] not in event_ids]
    assert len(context_events)==2
    history=dict(packet=prefix,recorded_at_utc=moment,reader=READER,source_tables=[bind(V/z) for z in ['CROSSWALK.tsv','CHECK_EVENTS.tsv','OUR_EARLIER_WORK.tsv','records/paper08_CHECK_EVENTS.tsv']],whole_paper_normalized_events=paper_events,whole_paper_original_events=original_events,context_events_not_bound_to_selected_crosswalk=context_events,original_payloads_match_normalized_payloads=True,event_binding_rule='The 45 selected CE rows are explicit CROSSWALK relations. All 47 original P8 rows and their 47 normalized CE representations are retained as historical representations of the same inputs, not counted as new events. The two context rows are not forced onto a canonical occurrence.',selected_crosswalk_rows=selected_cross,inherited_events=[x for x in events if x['raw_payload']['event_id'] in event_ids],other_earlier_work_rows=[x for x in ours if x['raw_payload']['paper']==d.PAPER_KEY],history_files=history_files,interpretation=d.HISTORY_NOTE,new_check_events=0,new_independent_credit=0)
    inv=dict(packet=prefix,recorded_at_utc=moment,reader=READER,paper_key=d.PAPER_KEY,total_paper_occurrences=len(paper_all),already_approved_occurrences=len(set(paper_all)&set(approved)),selected_occurrences=len(ids),excluded_questions=[dict(eid=eid,label=c['label'],source_paths=c['source_paths'],statement_sha256=c['statement_sha256']) for eid,c in questions.items()],selected_ids=ids,all_selected_were_unapproved=True,all_other_nonquestion_occurrences_accounted_for=True,current_approval_bindings=ap,approved_union_count=len(approved),raw_cache_binding=bind(CACHE),own_read_boundaries=[span(ROOT/p,a,z) for p,a,z in d.LOCAL_READS],preserved_previous_bindings=prior,scope_note=d.INVENTORY_NOTE)
    source_record=dict(packet=prefix,recorded_at_utc=moment,reader=READER,sources=sources,source_count=len(sources),capture_receipt_bindings=[bind(ROOT/p) for p in d.CAPTURE_LOGS],source_body_policy='All newly captured human source bodies/images remain under work only; supplied originals stay in inputs. Deliverable contains locators, hashes, bounded summaries and own metadata, with no source-body copies.',raw_source_copies_in_deliverable=False,new_mathematical_verdicts=0)
    entries=dict(packet=prefix,recorded_at_utc=moment,reader=READER,root_approved=False,entries=cases,proposed_occurrence_count=len(cases),proposed_tiers=dict(collections.Counter(e['proposed_human_tier'] for e in cases)),accepted_placements=0,mathematical_verdicts=0,independent_proofs=0,strict_movement=False)
    search=dict(packet=prefix,recorded_at_utc=moment,reader=READER,searches=d.SEARCHES,access_failures=d.ACCESS_FAILURES,rejected_source_categories=d.REJECTED_SOURCES,no_tier_c_from_search_failure=True)
    exposure=dict(packet=prefix,recorded_at_utc=moment,reader=READER,exposures=d.EXPOSURES,earlier_model_credits_preserved=True,current_audit_type='source-aware human-provenance comparison; not independent',new_independent_credit=0,prohibited_isolated_packets_read=False,no_new_subagents=True,external_uploads=0)
    objects={'SCOPE_INVENTORY.json':inv,'HISTORICAL_BINDINGS.json':history,'ENTRY_MAP.json':entries,'SOURCE_RECEIPTS.json':source_record,'SEARCH_RECORDS.json':search,'AI_EXPOSURE.json':exposure}
    md=[f'# {prefix} — proposition de provenance humaine',f'\nConfirmation réelle : {moment}.\n\nLecteur : {READER}.\n',d.INTRO,'\n## Périmètre et statut\n',d.INVENTORY_NOTE,'\nAucune approbation racine, aucun verdict mathématique, aucun événement de preuve, aucun crédit indépendant et aucun mouvement strict ne sont créés. Les énoncés ne sont pas imprimés dans un chapitre.\n']
    for e in cases:
        b=e['raw_statement_binding'];md.extend([f"\n## {b['label']}\n",f"Identité exacte : `{e['eid']}`. Proposition de tier : **({e['proposed_human_tier']})**, en attente de racine.\n",f"Énoncé brut : SHA256 `{b['cache_statement_sha256']}` ; fichier entier `{b['whole_file_sha256']}` ; lignes {b['exact_file_span']['line_start']}–{b['exact_file_span']['line_end']}.\n"])
        for key,title in [('checked_scope_latex','Portée exacte'),('human_credits','Crédits humains conservés et précisés'),('scope_comparison','Comparaison de portée'),('proof_route','Lecture de la preuve actuelle et imports'),('access_reason','Motif du tier proposé'),('limits','Limites et questions de validation')]:
            md.extend([f'\n### {title}\n',e[key]+'\n'])
        md.append('\nSources : '+', '.join('`'+x+'`' for x in e['source_keys'])+'.\n')
        for s in e['argument_bindings']:md.append(f"Argument propre : `{s['path']}`, lignes {s['line_start']}–{s['line_end']}, SHA256 `{s['sha256']}`.\n")
    md.append('\n## Cartes des sources\n')
    for s in sources:
        md.extend([f"\n### {s['source_key']}\n",s['full_source']+'\n',f"URL primaire : {s['primary_url']}\n",'Localisateur : '+s['exact_locator']+'\n','Lecture : '+s['printed_proof_boundary']+'\n','Portée : '+s['access_and_scope_boundary']+'\n',f"Confirmation de lecture : {s['reading_confirmed_as_of_utc']}. Lecture fraîche : {s['fresh_current_read']}.\n"])
        for b in s['local_files']:md.append(f"Capture : `{b['path']}` ; SHA256 `{b['sha256']}`.\n")
    md.extend(['\n## Recherches, accès et exposition\n',d.SEARCH_NARRATIVE,'\n',d.HISTORY_NOTE,'\n',d.EXPOSURE_NARRATIVE,'\n'])
    objects['SCOPE_COMPARISON.md']='\n'.join(md).encode()
    out=io.StringIO();writer=csv.writer(out,delimiter='\t',lineterminator='\n');writer.writerow(['eid','label','proposed_human_tier','statement_sha256','source_keys','root_approved','mathematical_status'])
    for e in cases:writer.writerow([e['eid'],e['raw_statement_binding']['label'],e['proposed_human_tier'],e['raw_statement_binding']['cache_statement_sha256'],';'.join(e['source_keys']),'false',e['current_mathematical_status']])
    objects['ENTRY_MAP.tsv']=out.getvalue().encode()
    for b in prior+ap:check(b)
    # Own presentation fields must have actual single LaTeX backslashes.
    own=[e[k] for e in cases for k in ['checked_scope_latex','human_credits','scope_comparison','proof_route','access_reason','limits']]
    assert not any('\\\\(' in s or '\\\\)' in s for s in own),'Double actual delimiters in own presentation'
    val=dict(packet=prefix,validated_at_utc=now(),administrative_only=True,checks={'exact_cache_and_all_file_copies':True,'raw_statement_hashes_and_proof_spans':True,'selected_ids_disjoint_all_current_approvals':True,'paper_nonquestion_completeness':True,'source_and_image_hashes':True,'old_frozen_bytes_unchanged':True,'proper_single_latex_delimiters_in_own_fields':True,'no_central_mutations_by_code':True,'no_source_body_copy':True,'explicit_crosswalk_event_links_without_label_invention':True,'all_47_original_event_payloads_preserved':True,'original_and_normalized_event_payloads_match':True},counts=dict(selected_occurrences=len(cases),proposed_tiers=entries['proposed_tiers'],new_accepted_placements=0,new_mathematical_verdicts=0,new_independent_proofs=0,new_current_check_events=0,inherited_selected_events=len(event_ids),inherited_whole_paper_events=len(paper_events),inherited_context_events_not_selected=len(context_events),raw_original_event_rows=len(original_events),source_cards=len(sources),argument_spans=sum(len(e['argument_bindings']) for e in cases)),code_bindings=[bind(Path(__file__)),bind(dp),bind(B/'code/picard_human_07_08.py')])
    objects['VALIDATION.json']=val
    bs=[]
    for suffix in SUFFIXES[:-1]:bs.append(new(R/(prefix+'_'+suffix),objects[suffix]))
    frozen=dict(packet=prefix,frozen_at_utc=now(),root_approved=False,administrative_only=True,artifact_bindings=bs,code_bindings=val['code_bindings'],prior_bindings=prior,current_approval_bindings=ap,source_bindings=[b for s in sources for b in s['local_files']+s['viewed_image_bindings']]+source_record['capture_receipt_bindings']+history['source_tables']+[x['binding'] for x in history_files],input_span_bindings=[e['raw_statement_binding']['exact_file_span'] for e in cases]+[s for e in cases for s in e['argument_bindings']]+inv['own_read_boundaries']+[x['raw_row_binding'] for x in selected_cross+paper_events+original_events]+[x for s in sources for x in s['held_source_read_bindings']],no_central_mutations=True)
    result=new(R/(prefix+'_FREEZE.json'),frozen)
    print(json.dumps(dict(freeze=result,counts=val['counts'],frozen_at_utc=frozen['frozen_at_utc']),ensure_ascii=False,indent=2))
def verify(n):
    d,_=load(n);p=R/(d.PREFIX+'_FREEZE.json');f=read(p)
    for k in ['artifact_bindings','code_bindings','prior_bindings','current_approval_bindings','source_bindings']:
        for b in f[k]:check(b)
    for s in f['input_span_bindings']:checkspan(s)
    print(json.dumps(dict(packet=d.PREFIX,verified_at_utc=now(),freeze=bind(p),status='PASS: immutable administrative bindings only'),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--packet',type=int,choices=[8],required=True);p.add_argument('--verify-frozen',action='store_true');a=p.parse_args();verify(a.packet) if a.verify_frozen else build(a.packet)
