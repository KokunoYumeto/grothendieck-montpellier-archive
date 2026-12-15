#!/usr/bin/env python3
"""Final root binding and documentary checks; no scientific program is rerun."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,subprocess,ast,copy

B=Path(__file__).resolve().parents[1];R=B/'records'
I=R/'independent';start=datetime.now(timezone.utc).isoformat()
out=R/'PICARD_CONTROLLED_SPLITTING_ROOT_FINAL_VERIFICATION_01.json'
assert not out.exists()
D=R/'derived/PICARD_COMBINED_ROOT_FINAL_EXECUTION_74_V2'
assert not D.exists();D.mkdir()
bindings={};mode_history=[];checks=[];diffs=[]
def sha(p):return sha256(p.read_bytes()).hexdigest()
def bind(p,h=None,n=None,ro=False):
    p=Path(p).resolve();data=p.read_bytes()
    z={'path':str(p),'bytes':len(data),'sha256':sha256(data).hexdigest(),
       'mode':oct(p.stat().st_mode&0o777),'mtime_ns':p.stat().st_mtime_ns}
    assert h is None or h==z['sha256'],(p,'sha256')
    assert n is None or int(n)==z['bytes'],(p,'bytes')
    assert not ro or not p.stat().st_mode&0o222,(p,'readonly')
    if str(p) in bindings:assert bindings[str(p)]==z,(p,'changed during root check')
    bindings[str(p)]=z;return z
def load(p):
    bind(p);return json.loads(Path(p).read_text())
def historical(x,base=None,ro=False):
    p=Path(x['path'])
    if not p.is_absolute():p=Path(base)/p
    z=bind(p,x.get('sha256'),x.get('bytes'),ro)
    if 'mode' in x and int(x['mode'],8)!=int(z['mode'],8):
        old=int(x['mode'],8);new=int(z['mode'],8)
        assert old&0o222 and not new&0o222,(p,'unexplained mode change')
        mode_history.append({'path':str(p),'historical_mode':x['mode'],'current_mode':z['mode'],
          'classification':'write bits removed after historical observation; bytes unchanged'})
    return z
def check(name,test):
    assert test,name;checks.append(name)
def compare(a,b,p='$',stats=None):
    if stats is None:stats={'scalars':0,'containers':0}
    if type(a) is not type(b):return [{'path':p,'old':a,'new':b,'reason':'type'}],stats
    if isinstance(a,dict):
        stats['containers']+=1;assert list(a)==list(b),(p,'keys/order')
        ds=[]
        for k in a:
            z,_=compare(a[k],b[k],p+'.'+k,stats);ds+=z
        return ds,stats
    if isinstance(a,list):
        stats['containers']+=1;assert len(a)==len(b),(p,'length')
        ds=[]
        for j,(x,y) in enumerate(zip(a,b)):
            z,_=compare(x,y,p+'['+str(j)+']',stats);ds+=z
        return ds,stats
    stats['scalars']+=1
    return ([] if a==b else [{'path':p,'old':a,'new':b,'reason':'value'}]),stats
def apply_diff(source,target,diff,name):
    source=Path(source);target=Path(target);diff=Path(diff)
    sb=bind(source);tb=bind(target);db=bind(diff)
    dest=D/(name+target.suffix)
    cmd=['patch','--batch','--silent','--fuzz=0','--output',str(dest),str(source),'--input',str(diff)]
    run=subprocess.run(cmd,capture_output=True,text=True)
    assert run.returncode==0,(name,run.stdout,run.stderr)
    assert dest.read_bytes()==target.read_bytes(),name
    dest.chmod(0o444)
    diffs.append({'name':name,'source':sb,'target':tb,'diff':db,'command':cmd,
                  'exit_code':0,'stdout':run.stdout,'stderr':run.stderr,'output':bind(dest,ro=True),'byte_identical':True})

for p in [R/'PICARD_ROOT74_FIRST_EXECUTION_INCIDENT.json',B/'code/verify_picard_combined_root_74.py',R/'derived/PICARD_ROOT74_V1_TO_V2.diff']:
    bind(p,ro=True)
c=load(R/'PICARD_ROOT_READING_CLOSURE_74.json')
check('Root complete semantic readings and no unresolved objection',
      c['status']=='PASS' and c['all_required_reports_fully_read_by_root'] and c['no_unresolved_mathematical_objection'])
for x in c['bindings']:historical(x)
old_receipts=[]
for p in sorted(R.glob('*_GATE_DECISION_RECEIPT_*.json')):
    old_receipts.append(bind(p))
check('Exactly nineteen previous decision receipts',len(old_receipts)==19)
summary=load(R/'ADJUDICATION_SUMMARY.json')
check('Central state still nineteen strict reductions and173 events',
      summary['strict_main_gate_reductions']==19 and summary['gct_gate_reductions']==15 and summary['current_check_events']==173)
for name,h in c['prior_root_verifications'].items():
    p=R/name;bind(p,h,ro=True);v=load(p);check(name+' PASS',v['status']=='PASS')
    for x in v['bindings']:historical(x)
packet_counts=[]
for packet in c['closed_packets']:
    mp=Path(packet['manifest']);m=load(mp);bind(mp,packet['manifest_sha256'],ro=True)
    sp=Path(packet['seal']);bind(sp,packet['seal_sha256'],ro=True)
    rows=m['files'];check(packet['name']+' payload count',len(rows)==packet['payload_count'])
    root=Path(packet['root'])
    for x in rows:historical(x,root,True)
    payload_paths={str(Path(x['path']).resolve() if Path(x['path']).is_absolute() else (root/x['path']).resolve()) for x in rows}
    if packet.get('exact_total') is not None:
        actual=[p for p in root.rglob('*') if p.is_file()]
        check(packet['name']+' exact total files',len(actual)==packet['exact_total'])
        for p in actual:bind(p,ro=True)
    for x in m.get('previous_gels',[]):historical(x,root,True)
    for x in m.get('external_work_artifacts',[]):historical(x,root,True)
    for x in m.get('external_work_files',[]):historical(x,root,True)
    packet_counts.append({'name':packet['name'],'payload_count':len(rows),'root':str(root)})
# Recheck every precisely authorized original observed by73, including the83
# external byte-only artifacts; this is not a new semantic source reading.
observations73=load(I/'PICARD_FINAL66_67_MATERIAL_AUDIT_73/ALL_INPUT_OBSERVATIONS_73.json')
check('199 exact original observations73',len(observations73['observations'])==199)
for x in observations73['observations']:
    z=historical(x,ro=True)
    check('73 original mtime '+x['path'],z['mtime_ns']==x['mtime_ns'])
# The complete POST66 capture is also compared against its actual originals.
captures66=load(I/'PICARD_POSITIVE_GRAM_SECOND_REVIEW_66/POST_01/CAPTURE_BEFORE_READ_POST_66.json')
check('66 authorized POST captures',len(captures66['files'])==66)
for x in captures66['files']:
    source=bind(x['source'],x['sha256'],x['bytes'],True)
    captured=bind(x['capture'],x['sha256'],x['bytes'],True)
    check('66 original mtime '+x['source'],source['mtime_ns']==x['source_mtime_ns'])
# Recheck the two final source inventories without claiming additional semantic reading.
for x in load(I/'PICARD_POSITIVE_GRAM_PRIMARY_AUDIT_67/PUBLIC_SOURCE_BINDINGS_67.json')['bindings']:historical(x)
for x in load(I/'PICARD_POSITIVE_GRAM_SECOND_REVIEW_66/FINAL/MANIFEST_FINAL_66.json')['external_work_artifacts']:historical(x)
for x in load(R/'PICARD_COMPARISON_05_ROOT_PRIMARY_SUPPLEMENT.json').get('raw_responses',[]):
    historical(x)
for p in (B.parent.parent/'work/root_picard_comparison05_primary_supplement').glob('WEB_RESPONSE_*.json'):bind(p,ro=True)
# Root compares every scalar and container of the authentic576 replay, without running it again.
P59=I/'PICARD_CONTROLLED_SPLITTING_SECOND_REVIEW_59'
A71=I/'PICARD_POST59_MATERIAL_AUDIT_71'
original=P59/'POST_01/POST59_ALL_MATHEMATICAL_COMPARISONS.json'
replayed=A71/'REPLAY_COMPARISONS_71.json'
a=load(original);b=load(replayed);delta71,stats71=compare(a,b)
check('576 replay exact permitted fields',
      {x['path'] for x in delta71}=={'$.started_at_utc','$.finished_at_utc','$.input_bindings[5].own_path'})
check('576 comparison entries fully equal',a['checks']==b['checks'] and len(a['checks'])==576)
check('576 all comparison counts',stats71=={'scalars':5304,'containers':1639})
run71=load(A71/'REPLAY_EXECUTION_RECEIPT_71.json')
check('One scientific execution71 with no root60 rerun',
      run71['exit_code']==0 and run71['execution_count']==1 and run71['root60_executions_in71']==0)
code59=P59/'POST_01/compare_mathematics59.py'
bind(code59,'f70b4eb33988d42b12818a68646ed036f8afc096fee057b1a9923cc7193d932b',ro=True)
ast.parse(code59.read_text())
# Root authentic79 replay is likewise compared again as data only.
P66=I/'PICARD_POSITIVE_GRAM_SECOND_REVIEW_66'
a66=load(P66/'INITIAL/EXACT_CONTROLS_INITIAL_66.json')
b66=load(R/'derived/PICARD_INITIAL66_ROOT_EXECUTION_70/EXACT_CONTROLS_INITIAL_66.json')
delta66,stats66=compare(a66,b66)
check('79 replay only two dates',{x['path'] for x in delta66}=={'$.started_at_utc','$.finished_at_utc'})
# Documentary diffs are actually applied, retaining all frozen versions.
for source,target,diff,name in [
 (P66/'INITIAL/REPORT_INITIAL_66.md',P66/'POST_01/REPORT_POST_66.md',P66/'POST_01/INITIAL_TO_POST_66.diff','01_initial66_to_post'),
 (P66/'FINAL/REPORT_FINAL_66.md',P66/'POST_01/REPORT_POST_66.md',P66/'POST_01/FINAL_TO_POST_66.diff','02_final66_to_post'),
 (A71/'MATERIAL_AUDIT_EXHAUSTIVE_71.json',A71/'MATERIAL_AUDIT_EXHAUSTIVE_FINAL_71.json',A71/'MATERIAL_RECEIPT_INITIAL_TO_FINAL_71.diff','03_material71_correction'),
 (R/'derived/PICARD_ROOT_COMPARISON_05_DRAFT_CORRECTED_01.md',R/'PICARD_ROOT_COMPARISON_05.md',R/'derived/PICARD_COMPARISON_05_CORRECTED01_TO_FINAL.diff','04_root05_final')
]:apply_diff(source,target,diff,name)
# All remaining initial/final and typographic diffs were actually applied by73.
audit73=load(Path(c['audit73_validation']))
check('Audit73 PASS',audit73['status']=='PASS')
final=R/'PICARD_ROOT_COMPARISON_05.md'
bind(final,ro=True)
approval=load(R/'PICARD_CONTROLLED_SPLITTING_HUMAN_PLACEMENT_APPROVAL_01.json')
check('Human placement remains supplement to existing tier d',
      approval['root_approval'] and approval['human_tier']=='d' and approval['newly_counted_human_occurrences']==0)
for p in [R/'PICARD_ROOT_COMPARISON_05_FINAL_DERIVATION.json',R/'PICARD_ROOT_COMPARISON_05.md.seal.json',
          B/'code/finalize_picard_comparison_05.py',Path(__file__)]:bind(p,ro=True)
# Every recorded source remains identical throughout this verification.
for x in list(bindings.values()):
    p=Path(x['path']);assert sha(p)==x['sha256'] and p.stat().st_size==x['bytes']
    assert p.stat().st_mtime_ns==x['mtime_ns'] and oct(p.stat().st_mode&0o777)==x['mode']
result={'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; effort non exposé, non inféré',
 'complete_root_comparison':bind(final,ro=True),'bindings':list(bindings.values()),
 'distinct_verified_artifacts':len(bindings),'checks':checks,'closed_packet_counts':packet_counts,
 'preserved_previous_nineteen_decisions':old_receipts,'historical_modes_now_more_restrictive':mode_history,
 'authentic576_replay_all_fields_compared':{'differences':delta71,'counts':stats71,'reexecuted_by74':False},
 'authentic79_replay_all_fields_compared':{'differences':delta66,'counts':stats66,'reexecuted_by74':False},
 'new_actual_documentary_diff_applications':diffs,'no_new_scientific_program_executed':True,
 'mathematical_assessment':{
  'criterion':r'The signed edge Gram removes exactly \(r-1\) positive directions; \(h\) removes the last. The numerical orthogonal is strictly negative, including the real-coefficient issue.',
  'base_scope':'Euler and finite-list proper detection on arbitrary bases; block specialization globalized only locally noetherian. Target Picard representability is the audited human corollary61.',
  'strictness':r'The explicit normal Legendre double cover splits from one geometric component to two, has \(E_X\ne V_X\), and no individual \(\mathbf Q\)-Cartier special component. The four previous domains and any C40 cover are excluded by full proofs.',
  'independence':'46,59,66 receive only the scopes reconstructed before contemporary proof exposure. Subsequent POSTs, source audits, material verification and root synthesis are exposed.',
  'folding':'Persistent components40, proportional splitting53, positive Gram65, standard representability61 and all obvious consequences form ONE proposed Picard domain5.',
  'whole_question':'Original row remains open; no chapter or printed row is admitted here.'},
 'human_expert_review':'none recorded','lean_certificate':False,
 'central_mutation':False,'strict_movement_added':0}
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
for p in D.rglob('*'):
    if p.is_file():p.chmod(0o444)
for p in sorted([x for x in D.rglob('*') if x.is_dir()],reverse=True):p.chmod(0o555)
D.chmod(0o555)
print(json.dumps({'status':'PASS','distinct_verified_artifacts':len(bindings),
 'documentary_diffs':len(diffs),'scientific_programs_reexecuted':0,'verification_sha256':sha(out)},indent=2))

