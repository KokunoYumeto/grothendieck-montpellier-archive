"""Publish the exact completed PDFs after measured draft stability; retain and correct the draft-output assumption."""
from pathlib import Path
import datetime,hashlib,json,re,shutil
R=Path(__file__).resolve().parents[1]
S=R/'records/CH04_GEOMETRIC_SUCCESSFUL_PAIR_STABILITY_V1_20261206/successful_pair_before_stability'
V=R/'records/CH04_GEOMETRIC_SUCCESSFUL_PAIR_STABILITY_V3_20261206/ACTUAL_RUNTIME_RECEIPT.json'
D=R/'records/CH04_GEOMETRIC_COMPLETE_PDF_PAIR_PUBLICATION_V1_20261206';assert not D.exists();D.mkdir()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def fp(p):return dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha(p))
v=json.loads(V.read_bytes());expected={'TOME':'8bd0920a8e83b89788b1a5d12419faf3fbabfedfae9453ec2357386396971b0b','TOME_WITH_HIS_TEXT':'a65a42e757c97ee7874efe56eb8d1f06a4285279ff0d76935cdb56f505c84bad'}
assert set(v['editions'])==set(expected)
record={'actual_started_utc':now(),'draft_stability_receipt':fp(V),'correction':'The V3 draft stability runs actually succeeded and left both auxiliary byte streams unchanged. Contrary to the V2/V3 program assumption, this LuaLaTeX draftmode truncates the named PDF to zero bytes. Thus the V3 phrase WITH_COMPLETE_FULL_PDFS and delivered_pdf_preserved_from_complete_full_build flag are false at that intermediate point. This receipt corrects those two claims, preserves the empty generated files and draft logs, and now restores the exact complete full-build PDFs and their full-build logs. No draft PDF is accepted or delivered.','editions':{}}
old=R/'records/BUILD_REPORT.json';shutil.copy2(old,D/'BEFORE_BUILD_REPORT.json');report={}
for stem,digest in expected.items():
 e=v['editions'][stem];assert e['exit_code']==0 and e['auxiliary_bytes_stable']
 assert (R/(stem+'.aux')).read_bytes()==(S/(stem+'.aux')).read_bytes()
 assert sha(S/(stem+'.pdf'))==digest
 preserved=[]
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  p=R/(stem+'.'+ext);q=D/'draft_outputs'/p.name;q.parent.mkdir(exist_ok=True);shutil.copy2(p,q);preserved.append(fp(q))
 for ext in ('pdf','log'):
  shutil.copy2(S/(stem+'.'+ext),R/(stem+'.'+ext))
 assert sha(R/(stem+'.pdf'))==digest
 log=(R/(stem+'.log')).read_text(errors='replace');w=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',log)];vert=[float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)',log)]
 q=dict(horizontal_overflows=w,horizontal_overflows_above_2pt=[x for x in w if x>2],vertical_overflows=vert,missing_characters=[s for s in log.splitlines() if 'Missing character:' in s],unresolved_references=[s for s in log.splitlines() if 'undefined' in s.lower() and ('Reference' in s or 'Citation' in s)],full_build_passes=3,measured_additional_stability_draft_passes=1,auxiliary_bytes_stable=True,pdf=fp(R/(stem+'.pdf')),aux=fp(R/(stem+'.aux')),full_build_log=fp(R/(stem+'.log')),draft_stability_log=fp(D/'draft_outputs'/(stem+'.log')),visual_review='pending actual root rendered-page inspection')
 assert not q['horizontal_overflows_above_2pt'] and not vert and not q['missing_characters'] and not q['unresolved_references']
 report[stem]=q;record['editions'][stem]={'full_build_attempt':'V3 main' if stem=='TOME' else 'V2 reader','restored_pdf':q['pdf'],'restored_full_log':q['full_build_log'],'unchanged_aux':q['aux'],'retained_draft_outputs':preserved}
record.update(actual_completed_utc=now(),outcome='PASS_COMPLETE_FULL_BUILD_PDFS_AND_MEASURED_AUXILIARY_STABILITY')
(D/'PUBLICATION_RECEIPT.json').write_text(json.dumps(record,indent=2)+'\n');old.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'actual_completed_utc':record['actual_completed_utc'],'outcome':record['outcome'],'pdfs':{k:x['pdf'] for k,x in report.items()}},indent=2))
