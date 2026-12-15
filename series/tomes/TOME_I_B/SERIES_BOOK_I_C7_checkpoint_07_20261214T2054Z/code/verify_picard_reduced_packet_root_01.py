#!/usr/bin/env python3
"""Check material integrity and apply the actual independent-reader diff."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,subprocess

ROOT=Path(__file__).resolve().parents[3]
B=ROOT/'SERIES_BOOK_I/TOME_I_B';R=B/'records'
P=R/'independent/PICARD_REDUCED_CLOSEDNESS_REVIEW'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((P/'FREEZE_MANIFEST.json').read_text())
checked=[]
for x in manifest['files']:
    p=ROOT/x['path']
    assert p.stat().st_size==x['bytes'] and digest(p)==x['sha256']
    checked.append(x)
post=json.loads((P/'POST.seal.json').read_text())
assert digest(P/post['file'])==post['sha256'] and (P/post['file']).stat().st_size==post['bytes']
old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
new=(P/'FINAL.md').read_text().splitlines(keepends=True)
patch=(P/'INITIAL_FINAL.diff').read_text()
result=subprocess.run(['diff','-u','--label','INITIAL.md','--label','FINAL.md',str(P/'INITIAL.md'),str(P/'FINAL.md')],capture_output=True,text=True)
assert result.returncode==1 and not result.stderr
generated=result.stdout
assert generated==patch
lines=patch.splitlines(keepends=True)
out=[];cursor=0;hunks=0;plus=0;minus=0;i=2
while i<len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i])
    assert m,lines[i]
    start=int(m[1])-1
    assert start>=cursor
    out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
    while i<len(lines) and not lines[i].startswith('@@ '):
        line=lines[i];i+=1
        if line.startswith(' '):
            assert old[cursor]==line[1:];out.append(old[cursor]);cursor+=1
        elif line.startswith('-'):
            assert old[cursor]==line[1:];cursor+=1;minus+=1
        elif line.startswith('+'):
            out.append(line[1:]);plus+=1
        else:raise AssertionError(line)
out.extend(old[cursor:]);assert out==new
exposure=json.loads((P/'POST_FIRST_EXPOSURE.json').read_text())
report=dict(verified_at_utc=datetime.now(timezone.utc).isoformat(),
    credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode',reader='/root',
    all_material_checks_passed=True,files_checked=checked,post_checked=post,
    actual_diff_regenerated=True,actual_diff_applied_exactly=True,
    diff_generator='GNU diff -u with exact labels, matching the reader original generator; an initial difflib regeneration used different hunk alignment and was not accepted as identical.',
    diff_hunks=hunks,added_lines=plus,removed_lines=minus,
    root_reading='Entire INITIAL, FINAL, POST and exposure log read. Diff regenerated and applied; no separate claim of reading every repeated line of the diff.',
    primary_reading='Kleiman theorem 6.3 including (h) to (b), closure part of theorem 6.16, B.21, B.27 and B.28; Yuan-Zhang theorem 5.20; Stacks 0DMD, 054F and 0B9T. Other primary imports remain to be read by root.',
    first_target_exposure=exposure,mathematical_adjudication='pending; no central verdict',
    strict_movement_added=0,independent_event_added=0)
target=R/'PICARD_REDUCED_CLOSEDNESS_ROOT_PACKET_VERIFICATION_01.json'
with target.open('x') as h:json.dump(report,h,ensure_ascii=False,indent=2);h.write('\n')
target.chmod(0o444)
print(json.dumps({'report':str(target.relative_to(B)),'sha256':digest(target),'files':len(checked),'hunks':hunks,'added_lines':plus,'removed_lines':minus,'pass':True},indent=2))
