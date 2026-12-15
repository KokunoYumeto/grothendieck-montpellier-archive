#!/usr/bin/env python3
"""Read-only replay of the second Picard packet and independent diff application."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import ast, contextlib, difflib, io, json, re, zipfile

B=Path(__file__).resolve().parents[1]
W=B.parents[1]
P=B/'records/independent/PICARD_QFACTORIAL_SECOND_REVIEW_04'
OUT=B/'records/PICARD_QFACTORIAL_SECOND_PACKET_ROOT_VERIFICATION_01.json'
assert not OUT.exists()
started=datetime.now(timezone.utc).isoformat()
bindings={}
def bind(path, expected=None, size=None):
    path=Path(path).resolve(); data=path.read_bytes(); digest=sha256(data).hexdigest()
    if expected is not None: assert digest==expected,(str(path),digest,expected)
    if size is not None: assert len(data)==size,(str(path),len(data),size)
    bindings[str(path)]={'path':str(path),'bytes':len(data),'sha256':digest}
    return data

manifest=json.loads(bind(P/'FINAL_MANIFEST.json','9e8836afe4776ee9b33a0ef58b2171fc5d0f165fd2957f80f4e90833faa673fb'))
receipt=json.loads(bind(P/'FINAL_FREEZE_RECEIPT.json','b79e2749d23d674d3accfa3fbc9bd9eb59f43f91233d399808c3501c59ab9962'))
for e in manifest['files']:
    bind(P/e['path'],e['sha256'],e['bytes'])
    assert (P/e['path']).stat().st_mode&0o222==0
sources=json.loads((P/'FINAL_SOURCE_RECEIPTS.json').read_text())
for e in sources['sources']:bind(e['path'],e['sha256'],e['bytes'])
im=json.loads((P/'INITIAL_MANIFEST.json').read_text())
for e in im['files']:bind(P/e['path'],e['sha256'],e['bytes'])
for name in ['INITIAL','FINAL']:
    archive=W/f'work/picard_qfactorial_second_review_04/freezes/{name}_FROZEN.zip'
    expected=receipt['archive_sha256'] if name=='FINAL' else '3e3ac3f8d96491c34c5275988998bd805e442d4d995fbdf0af393f5de225d522'
    bind(archive,expected)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(set(z.namelist()))
        for member in z.namelist():
            assert not Path(member).is_absolute() and '..' not in Path(member).parts
            relative=Path(member)
            if relative.parts[0]==P.name:relative=Path(*relative.parts[1:])
            assert z.read(member)==(P/relative).read_bytes(),member

old=(P/'INITIAL.md').read_text(); new=(P/'FINAL.md').read_text()
diff=(P/'INITIAL_TO_FINAL.diff').read_text()
assert diff==''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='INITIAL.md',tofile='FINAL.md'))
lines=old.splitlines(True); dl=diff.splitlines(True); reconstructed=[];pos=0;i=2;hunks=0;added=0;removed=0
while i<len(dl):
    match=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',dl[i]); assert match,dl[i]
    a,b,c,d=[int(x) if x is not None else 1 for x in match.groups()]
    start=a-1 if b else a;assert start>=pos
    reconstructed.extend(lines[pos:start]);pos=start;i+=1;seen_old=seen_new=0
    while i<len(dl) and not dl[i].startswith('@@ '):
        sign=dl[i][0];text=dl[i][1:]
        if sign in ' -':assert lines[pos]==text;pos+=1;seen_old+=1
        if sign in ' +':reconstructed.append(text);seen_new+=1
        assert sign in ' +-'
        added+=sign=='+';removed+=sign=='-';i+=1
    assert (seen_old,seen_new)==(b,d)
    hunks+=1
reconstructed.extend(lines[pos:]);assert ''.join(reconstructed)==new

class CaptureWrites(ast.NodeTransformer):
    def visit_Call(self,node):
        self.generic_visit(node)
        if isinstance(node.func,ast.Attribute) and node.func.attr=='write_text':
            assert len(node.args)==1 and not node.keywords
            return ast.copy_location(ast.Call(func=ast.Name(id='_capture_write',ctx=ast.Load()),args=[node.func.value,node.args[0]],keywords=[]),node)
        return node

ignored_times={'started_utc','finished_utc','completed_utc'}
def clean(value):
    if isinstance(value,dict):return {k:clean(v) for k,v in value.items() if k not in ignored_times}
    if isinstance(value,list):return [clean(x) for x in value]
    return value
replays=[]
for name,output in [('exact_controls_initial.py','INITIAL_CONTROLS.json'),('audit_controls_final.py','FINAL_AUDIT_CONTROLS.json')]:
    captures=[]
    def capture(path,text):
        assert Path(path).resolve()==(P/output).resolve(),path
        captures.append(text)
        return len(text)
    tree=CaptureWrites().visit(ast.parse((P/name).read_text()));ast.fix_missing_locations(tree)
    ns={'__file__':str(P/name),'__name__':'__main__','_capture_write':capture}
    stdout=io.StringIO()
    with contextlib.redirect_stdout(stdout):exec(compile(tree,str(P/name),'exec'),ns)
    assert len(captures)==1
    fresh=json.loads(captures[0]);saved=json.loads((P/output).read_text())
    assert clean(fresh)==clean(saved),(name,'non-time output changed')
    assert fresh['all_assertions_passed']
    replays.append({'program':name,'output':output,'all_non_time_fields_identical':True,
                    'ignored_keys':sorted(ignored_times),'all_assertions_passed':True,
                    'frozen_output_sha256':sha256((P/output).read_bytes()).hexdigest(),
                    'replay_normalized_sha256':sha256(json.dumps(clean(fresh),sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
                    'writes_intercepted_not_executed':len(captures)})

for name in ['PICARD_QFACTORIAL_ROOT_PRECOMPARISON_01.md','PICARD_QFACTORIAL_ROOT_CONTROLS_01.json','PICARD_QFACTORIAL_FIRST_PACKET_ROOT_VERIFICATION_01.json','PICARD_QFACTORIAL_ROOT_PRIMARY_READING_01.json']:
    bind(B/'records'/name)
for e in list(bindings.values()):bind(e['path'],e['sha256'],e['bytes'])
record={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'not exposed; not inferred',
 'status':'PASS','bindings_count':len(bindings),'bindings':list(bindings.values()),
 'payloads':len(manifest['files']),'raw_source_bindings':len(sources['sources']),
 'actual_diff':{'hunks':hunks,'added_lines':added,'removed_lines':removed,'regenerated_byte_identically':True,'independent_parser_reconstruction_byte_identical':True},
 'replays':replays,'all_frozen_bindings_unchanged':True,
 'reading':'Root read complete INITIAL/FINAL content through the actual diff, complete FINAL, exposure, SOURCE_AUDIT, both mathematical programs and the complete diff and verification code before this receipt.',
 'mathematical_comparison':'Own pre-comparison proof and controls preceded opening this packet. The normal/Q-Cartier vertical-divisor argument, positive integral-fibre case, nonisogeny, explicit blowup and diagonal obstruction agree. Root also has the Picard-of-blowup route. Source scope remains proper for the negative direction and projective for the positive direction.',
 'cohomology_limit':'Finite Cech monomial tests and serialized H2 dimensions are not standalone proofs. The uniform two-chart Cech argument, flat etale transport, Kunneth and union exact sequence in the complete text prove the claimed special H2=1.',
 'human_import_limits':'Source receipts identify the exact versions read; no recursive rereading of all references and no independent replay of human external computations is asserted.',
 'central_admission':False,'post_comparison_not_part_of_this_receipt':True,
 'implementation_incident':'The first root run stopped before replay or receipt because FINAL ZIP members have a dossier prefix whereas INITIAL members do not. The checked path map now accepts precisely these two layouts; no frozen file was modified.',
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
with OUT.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
OUT.chmod(0o444)
print(json.dumps({'path':str(OUT),'sha256':sha256(OUT.read_bytes()).hexdigest(),'status':'PASS','bindings':len(bindings),'replays':len(replays),'diff':record['actual_diff']},ensure_ascii=False))
