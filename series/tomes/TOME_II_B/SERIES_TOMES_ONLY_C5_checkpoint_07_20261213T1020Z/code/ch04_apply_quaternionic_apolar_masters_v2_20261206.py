"""Root-reviewed, scoped publication transaction; untouched TSV records remain byte-exact."""
from pathlib import Path
import csv,datetime,hashlib,io,json,os,re,shutil,tempfile,itertools,resource
R=Path(__file__).resolve().parents[1]
P=R/'records/THIRD_OUTAGE_RETAINED_20261206/s2/post_v1/merged_inventory_application_v1'
D=R/'records/CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed; TOME_II_B; no human verification'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def ident(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)}
def readrows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def serialize(rows,fields,header=False,newline='\n'):
    f=io.StringIO(newline='');w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator=newline)
    if header:w.writeheader()
    w.writerows(rows);return f.getvalue().encode()
class CapturedLines:
    def __init__(self,f):self.f=f;self.parts=[]
    def __iter__(self):return self
    def __next__(self):
        s=next(self.f);self.parts.append(s);return s
    def take(self):s=''.join(self.parts);self.parts=[];return s.encode('utf-8')
def raw_records(p):
    with p.open('r',encoding='utf-8',newline='') as f:
        lines=CapturedLines(f);reader=csv.reader(lines,delimiter='\t')
        fields=next(reader);yield fields,None,lines.take()
        for row in reader:
            raw=lines.take();assert len(row)==len(fields)
            yield fields,dict(zip(fields,row)),raw
def rows(p):
    with p.open('r',encoding='utf-8',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')
def stage_append(stage,name,suffix):
    p=stage/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:
        with (R/name).open('rb') as source:shutil.copyfileobj(source,f,1024*1024)
        f.write(suffix)
    return p
def prefix_sha(p,length):
    h=hashlib.sha256();left=length
    with p.open('rb') as f:
        while left:
            b=f.read(min(left,1024*1024));assert b
            h.update(b);left-=len(b)
    return h.hexdigest()

def main():
    resource.setrlimit(resource.RLIMIT_AS,(192*1024*1024,192*1024*1024))
    started=now();assert not D.exists();D.mkdir()
    inputs=json.loads((P/'INPUTS_AND_BEFORE.json').read_text())
    evbind=json.loads((P/'EVIDENCE_BINDINGS.json').read_text())
    for item in inputs['master_fingerprints']+inputs['existing_complete_replay_backups']:
        p=R/item['path'];assert sha(p)==item['sha256'] and p.stat().st_size==item['bytes'],item['path']
    for item in list(evbind['receipts'].values())+list(evbind['public_sources'].values()):
        assert sha(R/item['path'])==item['sha256'],item['path']
    before_fingerprints={item['path']:item for item in inputs['master_fingerprints']}
    # The four large complete before files already exist and are hash-verified above.
    shutil.copy2(R/'LITERATURE.tsv',D/'LITERATURE_BEFORE.tsv')
    inviter=raw_records(R/'INVENTORY.tsv');invfields,_,invheader=next(inviter)
    oldkeys=set();original_index_ids=[];selected_actual={};targetkeys={r['row_id'] for r in inputs['selected_before_inventory_rows']}
    for _,row,raw in inviter:
        assert row['row_id'] not in oldkeys;oldkeys.add(row['row_id'])
        if row['source']=='index':original_index_ids.append(row['source_id'])
        if row['row_id'] in targetkeys:selected_actual[row['row_id']]=row
    assert len(oldkeys)==9756 and len(original_index_ids)==8436
    proposals=readrows(P/'INVENTORY_ROWS_PROPOSED.tsv');new={r['row_id']:r for r in proposals}
    assert len(new)==12
    selected={r['row_id']:r for r in inputs['selected_before_inventory_rows']}
    assert len(selected)==4 and selected_actual==selected
    for k,r in selected.items():
        for field in ('row_id','source','source_id','kind','statement'):assert new[k][field]==r[field]
        assert json.loads(new[k]['checks'])['inherited_checks_text_exact']==r['checks']
        assert r['reason'] in new[k]['reason']
    assert set(new)-oldkeys=={r['row_id'] for r in proposals if r['row_id'].startswith('TOME-II-B-CH04-QUAT-')}
    assert new['IDEA-3c42befe44a86eb6']['status'].startswith('partially placed;')
    gate=evbind['receipts']['public_gate'];g=json.loads((R/gate['path']).read_text())
    aux=(R/'TOME.aux').read_text()
    def placement(label):
        m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux);assert m,label
        return {'number':m.group(1),'page':m.group(2)}
    assert sha(R/'TOME.aux')==g['editions']['TOME']['aux_sha256']
    assert sha(R/'TOME.pdf')==g['editions']['TOME']['pdf_sha256']
    # Adjudicate project attribution while retaining the exact former attribution text.
    credits={
        'IDX-07878':'ours: AXES quaternionic exterior theorem, with explicit corrected admissibility. Alesker and Verbitsky provide narrower classical context; Amini–Huh–Larson and Cattani provide the explicitly cited formal inputs; our positive-form paper supplies a related method. No claim of external priority is made.',
        'SOURCE001-e5a1331e63361157':'ours: the same AXES quaternionic exterior theorem as IDX-07878, with its named classical/formal inputs. This documentary witness is not another independent proof and is not assigned separate priority.',
        'SOURCE001-84bc78ee5ef0d733':'ours: the explicit binary apolar example in AXES and the incoming unit, checked here from definitions. The distinct geometric Appendix A example in our positive-form paper is not identified with this construction. No external-priority claim is made.'
    }
    for key,credit in credits.items():
        r=new[key];c=json.loads(r['checks']);c['historical_credited_to_exact']=r['credited_to']
        c['current_attribution_decision']=credit;r['credited_to']=credit
        r['reason']+='\n\nRoot attribution decision: '+credit+' Historical attribution retained exactly in checks.historical_credited_to_exact.'
        r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
    events=readrows(P/'CHECK_EVENTS_PROPOSED.tsv')
    type_overlay=[]
    for e in events:
        original=e['type'];suffix=e['event_id'].split('20261206-',1)[1]
        if suffix in ('MAIN-ACCEPTANCE','APOLAR-ACCEPTANCE') or suffix.startswith('AUX-'):kind='targeted proof check'
        elif suffix.startswith('KNOWN-'):kind='carried as background without fault found'
        else:kind='used and rechecked in this run'
        e['type']=kind
        e['provenance']+=' Exact staging category retained here: '+original+'. Root serializes the previously performed event; no new proof performance is inferred from this application.'
        if e['statement_id'].startswith('TOME-II-B-CH04-QUAT-KNOWN-') or e['statement_id']=='IDEA-3c42befe44a86eb6':e['statement_id']='sec:ch04-quaternionic-cones'
        type_overlay.append({'event_id':e['event_id'],'proposed_type':original,'applied_type':kind})
    additions=[
      ('MAIN-INDEPENDENT','thm:ch04-quaternionic-boundary','independent re-proof','records/CH04_S1_BOUNDARY_INDEPENDENT_20261206/ARBITRARY_BOUNDARY_MAIN_STATEMENT_ONLY_DERIVATION_V2_20261206.md','S1 separate same-model full arbitrary-boundary derivation. Target statement plus accepted named scalar-lift and central-image lemma statements; earlier strict/formal inputs already exposed. Memory freeze18:10:44, physical18:12:05 UTC; accepted18:17:55.562295. No boundary proof body read before freeze; not a different-model or human proof.'),
      ('STRICT-INDEPENDENT','thm:ch04-quaternionic-strict','independent re-proof','records/CH04_S2_SECOND_ALL_WEIGHT_STRICT_STATEMENT_PLUS_LEMMAS_REPROOF_FROZEN_2026-12-06.md','S2 separate same-model all-weight strict derivation from statement and accepted lemma statements, before root/Li/general proof access. Exact endpoint-radical curvature and sharp Hermitian addition differ from root constant-inertia/hyperplane method. Root accepted17:08:30.466151 UTC.'),
      ('APOLAR-INDEPENDENT','ex:ch04-apolar-real-wall','independent re-proof','records/THIRD_OUTAGE_RETAINED_20261206/s2/post_v1/apolar_warning_v1/derivations/APOLAR_WARNING_STATEMENT_ONLY_COMPLETE_DERIVATION_V1_20261206.md','S2 separate same-model complete derivation from the algebra definition and assertion, physically frozen19:41:44.390269 UTC before computation and inherited-proof access. Later exposed comparison does not retroactively alter this chronology.'),
      ('JOINT-INDEPENDENT','lem:ch04-quaternionic-joint-inverse','independent re-proof','records/THIRD_OUTAGE_RETAINED_20261206/s1/mathematics/joint_inverse_form_proof_v1.md','S1 same-model independent joint inverse-sum derivation; its later functional-descent addendum is separately retained. Root initial conditional acceptance16:15:07 and functional-descent addendum16:29:52.898 UTC are not conflated.'),
      ('JOINT-EXACT','lem:ch04-quaternionic-joint-inverse','computation or formal certificate','records/THIRD_OUTAGE_RETAINED_20261206/root/root_general_joint_exact_result_json_v1_20261206.json','Exact noncommuting exterior test from definitions:38,614 assertions; actual kernel dimension170 versus smaller first-factor kernel100; joint negative index5 versus direct-sum negative index6. Finite corroboration of the indispensable common-source estimate.'),
      ('STRICT-ADVERSE','thm:ch04-quaternionic-strict','computation or formal certificate','records/CH04_STRICT_RANK_JUMP_SHARP_ADDITION_CONTROL_RESULT_20261206.json','Exact exterior rank-jump and sharp-addition program:71 assertions. Wrong restricted-only negative-index hypothesis and missing semidefinite-average hypothesis are rejected. No finite computation substitutes for the all-weight proof.'),
      ('NORMALIZATION-EXACT','lem:ch04-quaternionic-ordinary-normalization','computation or formal certificate','records/THIRD_OUTAGE_RETAINED_20261206/s2/post_v1/records/controls/S2_ORDINARY_STAR_NORMALIZATION_EXACT_D4_OUTPUT_20261206.json','Exact d=0,...,4 exterior/adjoint/star computation:17,253 assertions and5,339 primitive Gram entries, executed19:10:35.749479–19:10:37.114468 UTC. Sign and missing-factorial controls fail as required; general proof remains separate.'),
      ('APOLAR-INTEGER-CONTROL','ex:ch04-apolar-real-wall','computation or formal certificate','records/THIRD_OUTAGE_RETAINED_20261206/s2/post_v1/apolar_warning_v1/EXACT_CONTROL_OUTPUT_V1_20261206.json','Dependency-free integer-polynomial and permutation-determinant control:52 assertions passed19:43:28 UTC. Factorial and degree-one sign errors are adverse controls. Exact quotient dimensions and primitive norms agree with the separate differential program.'),
      ('APOLAR-DIFFERENTIAL-CONTROL','ex:ch04-apolar-real-wall','computation or formal certificate','records/CH04_ROOT_APOLAR_DIFFERENTIAL_CROSSCHECK_V1_20261206.json','Distinct root SymPy1.14.0 ordinary-differentiation and actual-annihilator program:25 assertions passed19:49:03.353539–19:49:03.832116 UTC. It was written before root read the worker integer program. Root had already read the worker proof and inherited fragments; computation is not a clean main reproof.'),
      ('ROOT-APPLICATION','sec:ch04-quaternionic-cones','used and rechecked in this run','records/CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206/ROOT_REVIEW.md','Root reviewed the complete candidate row scopes, all proposed events and six citations, retained the exact packet, and applies only the four targeted records plus eight explicit new rows. Prior attribution text remains exact in history; event types follow the task vocabulary; actual independent derivations and computations have separate events. All backlink pages are refreshed from the accepted final aux, without new mathematical admission of the old rows.')
    ]
    for suffix,label,kind,path,description in additions:
        if suffix!='ROOT-APPLICATION':assert (R/path).is_file(),path
        events.append({'event_id':'TOME-II-B-CH04-QUAT-APOLAR-ROOT-V2-20261206-'+suffix,'statement_id':label,'date':'2026-12-06','who':WHO,'type':kind,'outcome':description,'record':path,'provenance':'Historical performed event serialized at '+started+('; evidence SHA-256 '+sha(R/path) if suffix!='ROOT-APPLICATION' else ''),'source_ids':'; '.join(r['source_id'] for r in proposals if label in r['printed_label'].split('; ')) or 'twelve scoped quaternionic/apolar rows'})
    assert len(events)==25 and len({e['event_id'] for e in events})==25
    old_event_ids={e['event_id'] for e in rows(R/'CHECK_EVENTS.tsv')}
    assert not old_event_ids.intersection(e['event_id'] for e in events)
    for r in proposals:
        c=json.loads(r['checks']);labs=r['printed_label'].split('; ')
        c['root_application_utc']=started
        c['root_application_record']='records/CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206/APPLICATION_RECEIPT.json'
        c['compiled_placements']={label:placement(label) for label in labs}
        c['current_run_events']=list(dict.fromkeys(c.get('current_run_events',[])+[e['event_id'] for e in events if e['statement_id'] in labs]))
        r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
    # Stream individual raw records; no full master byte or row dictionary is retained.
    stage=Path(tempfile.mkdtemp(prefix='tome_quaternionic_master_application_v2_',dir='/tmp'))
    invpath=stage/'INVENTORY.tsv';changed=[]
    with invpath.open('xb') as f:
        source=raw_records(R/'INVENTORY.tsv');fields,_,header=next(source)
        assert fields==invfields and header==invheader;f.write(header)
        for _,row,raw in source:
            key=row['row_id']
            if key in selected:f.write(serialize([new[key]],invfields));changed.append(key)
            else:f.write(raw)
        for row in proposals:
            if row['row_id'] not in oldkeys:f.write(serialize([row],invfields))
    assert set(changed)==set(selected)
    # Pairwise reread proves exact preservation of every historical unaffected record.
    original=raw_records(R/'INVENTORY.tsv');updated=raw_records(invpath)
    assert next(original)==next(updated)
    untouched=0;seen=set();index_after=[];total=0
    for fields,oldrow,oldraw in original:
        newfields,newrow,newraw=next(updated)
        assert fields==newfields and oldrow['row_id']==newrow['row_id']
        key=oldrow['row_id'];assert key not in seen;seen.add(key);total+=1
        if key in selected:assert newrow==new[key]
        else:assert oldrow==newrow and oldraw==newraw;untouched+=1
        if newrow['source']=='index':index_after.append(newrow['source_id'])
    added=[]
    for fields,row,raw in updated:
        key=row['row_id'];assert key not in seen and row==new[key]
        seen.add(key);total+=1;added.append(key)
        if row['source']=='index':index_after.append(row['source_id'])
    assert total==9764 and untouched==9752 and len(added)==8
    assert index_after==original_index_ids
    event_fields=inputs['event_fields']
    stage_append(stage,'CHECK_EVENTS.tsv',serialize(events,event_fields,newline='\r\n'))
    literature=readrows(P/'LITERATURE_PROPOSED.tsv');assert len(literature)==6
    old_lit={r['identifier'] for r in rows(R/'LITERATURE.tsv')};assert not old_lit.intersection(r['identifier'] for r in literature)
    assert next(r for r in literature if r['identifier']=='CH04quatOwnPositiveForms2026')['authors']==''
    stage_append(stage,'LITERATURE.tsv',serialize(literature,inputs['literature_fields'],newline='\r\n'))
    links=readrows(R/'LIBRARY_LINKS.tsv');assert len(links)==146
    oldlinks={r['eid']:dict(r) for r in links};link_changes=[]
    for r in links:
        p=placement(r['label']);r['theorem_number']=p['number'];r['page']=p['page']
        if r!=oldlinks[r['eid']]:link_changes.append({'before':oldlinks[r['eid']],'after':dict(r)})
    c=json.loads((P/'LIBRARY_LINK_CANDIDATE_UNNUMBERED.json').read_text())
    assert c['eid'] not in oldlinks and c['library_number']=='465.38'
    p=placement(c['label']);extra={k:c[k] for k in ('eid','library_number','tome','label')};extra.update(theorem_number=p['number'],page=p['page']);links.append(extra)
    link_fields=list(links[0]);new_links=serialize(links,link_fields,header=True,newline='\r\n')
    amendments=[]
    for r in proposals:
        amendments.append({'event':'CH04_QUATERNIONIC_APOLAR_ROOT_APPLICATION_V2','recorded_utc':started,'row_id':r['row_id'],'operation':'update' if r['row_id'] in selected else 'insert','before_record':selected.get(r['row_id']),'after_record':r,'proposal_manifest_sha256':'7b0eb09439f0e14bf63bb310dbea04135ffb9ac2e563e517b2499adc6c5c55e7','root_overlay':'Precise source attribution with prior text retained; task event taxonomy; separately serialized independent derivations/computations; final aux bindings. Statements and inherited checks remain unchanged.','chapter_admitted':False})
    amendment_suffix=b''.join((json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n').encode() for x in amendments)
    (stage/'LIBRARY_LINKS.tsv').write_bytes(new_links)
    stage_append(stage,'records/INVENTORY_AMENDMENTS.jsonl',amendment_suffix)
    outputs=('INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl')
    for name in ('CHECK_EVENTS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl'):
        item=before_fingerprints[name];assert prefix_sha(stage/name,item['bytes'])==item['sha256']
    review='''# Root scoped application review

The exact frozen candidate scopes, twelve proposed statements, all fifteen documentary events, six primary citations and source-binding evidence were read. Four existing rows keep their complete original statements, identities, kind and historical checks. Five auxiliaries are exact public statements; three known inputs retain their already-polarized and pairing/weight restrictions. The compound IDEA stays partial. No other original index row is promoted, and no chapter admission is made.

Three original attribution fields were pending initial-census text. Root records the source identity now established by the exact AXES and incoming concordance: these are our project results with the stated known inputs. Their exact earlier attribution strings remain in the checks metadata and before records. This is not a priority claim. The own positive-form paper remains authorless; the geometric Appendix A example is distinct from the binary apolar example. The main quaternionic claim is not attributed to the narrower external inputs.

The fifteen proposed events are mapped to the task's event vocabulary with every proposed type retained in provenance. Nine additional separately typed events bind the actual independent same-model derivations and exact computations; the tenth extra event is this scoped root application. No historical event is edited, and no newly performed proof is invented. Nonstatement known-input and IDEA events use the actually printed section label and retain exact source IDs.

All 146 existing backlink identities remain. Their theorem numbers and pages are refreshed only from the accepted final aux because the quaternionic insertion renumbered subsequent results. This mechanical refresh is not a new check or promotion of those statements. The sole new backlink is465.38. Every untouched serialized inventory record is reused byte-for-byte; events, literature and amendments retain their entire old byte prefix. The four complete master before backups already exist and are verified; only the small literature before file is copied here. All candidate and root differences remain reviewable.
'''
    (D/'ROOT_REVIEW.md').write_text(review)
    (D/'EVENT_TYPE_OVERLAY.json').write_text(json.dumps(type_overlay,indent=2)+'\n')
    (D/'APPLIED_INVENTORY_ROWS.tsv').write_bytes(serialize(proposals,invfields,header=True))
    (D/'APPLIED_CHECK_EVENTS.tsv').write_bytes(serialize(events,event_fields,header=True))
    (D/'APPLIED_AMENDMENTS.jsonl').write_bytes(amendment_suffix)
    (D/'BACKLINK_REFRESH.json').write_text(json.dumps({'updated_existing':link_changes,'added':extra},indent=2)+'\n')
    (D/'BEFORE_BINDINGS.json').write_text(json.dumps(inputs,indent=2)+'\n')
    # Prepare in the separate /tmp capacity domain, then publish one verified local temporary file at a time.
    staged={}
    for name in outputs:
        p=stage/name
        staged[name]={'bytes':p.stat().st_size,'sha256':sha(p),'external_path':str(p)}
    (D/'PREPUBLICATION_PLAN.json').write_text(json.dumps({'started_utc':started,'staged':staged,'old_fingerprints':inputs['master_fingerprints']},indent=2)+'\n')
    for item in inputs['master_fingerprints']:assert sha(R/item['path'])==item['sha256']
    for name in outputs:
        dst=R/name;tmp=dst.with_name(dst.name+'.quat_apolar_publish_tmp')
        assert not tmp.exists()
        free=os.statvfs(dst.parent).f_bavail*os.statvfs(dst.parent).f_frsize
        assert free>staged[name]['bytes']+8*1024*1024,(name,free)
        with tmp.open('xb') as f:
            with (stage/name).open('rb') as src:shutil.copyfileobj(src,f,1024*1024)
        os.chmod(tmp,dst.stat().st_mode & 0o777)
        assert sha(tmp)==staged[name]['sha256'];os.replace(tmp,dst)
        with (D/'PUBLICATION_JOURNAL.jsonl').open('a') as f:f.write(json.dumps({'published_utc':now(),'path':name,'sha256':sha(dst)})+'\n')
    for name in outputs:
        assert sha(R/name)==staged[name]['sha256'] and (R/name).stat().st_size==staged[name]['bytes']
    for name in ('CHECK_EVENTS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl'):
        item=before_fingerprints[name];assert prefix_sha(R/name,item['bytes'])==item['sha256']
    counts={n:sum(1 for _ in rows(R/n)) for n in ('INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv')}
    assert counts['INVENTORY.tsv']==9764 and counts['CHECK_EVENTS.tsv']==18768 and counts['LIBRARY_LINKS.tsv']==147
    receipt={'started_utc':started,'completed_utc':now(),'authorship':WHO,'candidate_manifest_sha256':'7b0eb09439f0e14bf63bb310dbea04135ffb9ac2e563e517b2499adc6c5c55e7','updates':4,'inserts':8,'events_appended':25,'literature_appended':6,'backlinks_added':1,'existing_backlinks_mechanically_refreshed':len(link_changes),'original_index_rows_preserved':8436,'unaffected_inventory_records_byte_exact':9752,'all_previous_events_byte_exact':True,'previous_master_backups':inputs['existing_complete_replay_backups'],'counts_after':counts,'after':[ident(R/n) for n in outputs],'chapter_admitted':False,'public_gate':gate,'external_stage':str(stage),'address_space_cap_bytes':192*1024*1024,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'prior_v1_exit':137,'prior_v1_publication_performed':False}
    (D/'APPLICATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    with (R/'REPORT.md').open('a') as f:f.write('\n\n### Scoped quaternionic and apolar master application — '+receipt['completed_utc']+'\n\nFour existing rows were updated and eight explicit rows added; all8,436 original EIDs and9,752 untouched serialized records remain exact. Twenty-five typed events separately preserve targeted checks, independent same-model derivations, computations and documentary bindings. Six verified literature rows and the465.38 backlink were added; '+str(len(link_changes))+' old backlinks were mechanically refreshed from the accepted final aux. No unrelated mathematical row or whole IDEA was promoted. The complete before records, root attribution/type overlay, exact applied rows, publication journal and readback receipt are retained under records/CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206. Chapter4 remains unadmitted.\n')
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
