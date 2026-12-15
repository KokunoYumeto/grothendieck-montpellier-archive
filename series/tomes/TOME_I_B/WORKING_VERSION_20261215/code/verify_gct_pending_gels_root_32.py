#!/usr/bin/env python3
"""Root material check of FINAL28 and targeted audit27; no admission."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,difflib,stat
B=Path(__file__).resolve().parents[1];R=B/'records';rows=[]
def checked(path,expected,scope):
    data=path.read_bytes();digest=sha256(data).hexdigest()
    assert len(data)==expected['bytes'],str(path)
    assert digest==expected['sha256'],str(path)
    rows.append({'scope':scope,'path':str(path),'bytes':len(data),'sha256':digest,
                 'mode':oct(stat.S_IMODE(path.stat().st_mode))})
    return data

P28=R/'independent/GCT_FOUR_BLOCK_CLEAN_SECOND_REVIEW_28'
initial=json.loads((P28/'INITIAL.manifest.json').read_text())
for row in initial['files']: checked(P28/row['path'],row,'INITIAL28 still unchanged')
final=json.loads((P28/'FINAL.manifest.json').read_text())
for row in final['files']:
    checked(Path(final['roots'][row['scope']])/row['path'],row,'FINAL28 '+row['scope'])
seal=json.loads((P28/'FINAL.seal.json').read_text())
for key in ['report','manifest','unified_diff']:
    p=P28/seal[key]
    checked(p,{'bytes':p.stat().st_size,'sha256':seal[key+'_sha256']},'FINAL28 seal')
initial_text=(P28/'INITIAL.md').read_text().splitlines(keepends=True)
final_text=(P28/'FINAL.md').read_text().splitlines(keepends=True)
actual=(P28/'INITIAL_to_FINAL.diff').read_text()
header=actual.splitlines()[:2]
assert header[0].startswith('--- ') and header[1].startswith('+++ ')
expected=''.join(difflib.unified_diff(initial_text,final_text,fromfile=header[0][4:],tofile=header[1][4:]))
assert expected==actual,'INITIAL28 to FINAL28 exact diff'

P27=R/'independent/GCT_NEXT_EVEN_POST_TARGETED_AUDIT_27'
manifest=json.loads((P27/'MANIFEST.json').read_text())
for row in manifest['files']:checked(P27/row['path'],row,'audit27 frozen payload')
freeze=json.loads((P27/'FREEZE.json').read_text())
for key in ['manifest','report','final_validation','reading_scope','closed_references']:
    row=freeze[key];checked(P27/row['path'],row,'audit27 freeze binding')
all_files=sorted(str(p.relative_to(P27)) for p in P27.rglob('*') if p.is_file())
assert all_files==sorted(freeze['all_readonly_files'])
assert all(stat.S_IMODE((P27/p).stat().st_mode)==0o444 for p in all_files)
dirs=[P27]+[p for p in P27.rglob('*') if p.is_dir()]
assert all(stat.S_IMODE(p.stat().st_mode)==0o555 for p in dirs)
assert manifest['payload_count']==len(manifest['files'])==409
assert sum(row['bytes'] for row in manifest['files'])==manifest['logical_payload_bytes']

out=R/'GCT_PENDING_GELS_ROOT_VERIFICATION_32.json';assert not out.exists()
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS material verification',
 'bindings':rows,'binding_count':len(rows),'INITIAL28_payload_count':len(initial['files']),
 'FINAL28_payload_count':len(final['files']),'true_diff_INITIAL28_FINAL28':True,
 'audit27_payload_count':409,'audit27_all_files':len(all_files),'audit27_all_readonly_directories':len(dirs),
 'reading_scope':'Root has read all mathematical prose of FINAL28, its full primary-source audit, and the full mathematical audit27 report. Manifest validation is a material check, not a new mathematical replay. POST28 is still active and this record does not close its comparison.',
 'central_admission':False,'new_progress_units':0,
 'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({k:v for k,v in record.items() if k!='bindings'},indent=2))
