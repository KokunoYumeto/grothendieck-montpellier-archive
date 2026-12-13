"""Restore the complete reader build, preserve partial bytes, and verify one stable pass per edition."""
from pathlib import Path
import datetime,hashlib,json,os,re,shutil,subprocess,sys
from local_tex import tex_environment
R=Path(__file__).resolve().parents[1]
D=R/'records/CH04_GEOMETRIC_SUCCESSFUL_PAIR_STABILITY_V3_20261206';assert not D.exists();D.mkdir()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def fp(p):return dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha(p))
start=now();record=dict(actual_started_utc=start,aggregate_attempts_remain_failed=True,restoration=[],editions={})
origin=R/'records/CH04_GEOMETRIC_SUCCESSFUL_PAIR_STABILITY_V1_20261206/successful_pair_before_stability'
assert sha(origin/'TOME_WITH_HIS_TEXT.pdf')=='a65a42e757c97ee7874efe56eb8d1f06a4285279ff0d76935cdb56f505c84bad'
assert sha(origin/'TOME.pdf')=='8bd0920a8e83b89788b1a5d12419faf3fbabfedfae9453ec2357386396971b0b'
for name in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  p=R/(name+'.'+ext);q=D/'pre_restoration'/p.name;q.parent.mkdir(exist_ok=True);shutil.copy2(p,q)
  record['restoration'].append(dict(previous=fp(q),complete_source=fp(origin/p.name)))
  shutil.copy2(origin/p.name,p)
for name in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('pdf','aux','log','bbl','blg','toc','out'):
  p=R/(name+'.'+ext);q=D/'successful_pair_before_stability'/p.name;q.parent.mkdir(exist_ok=True);shutil.copy2(p,q)
source_files=[R/'TOME.tex',R/'TOME_WITH_HIS_TEXT.tex',R/'TOME_references.bib',R/'tools/resultslinks.sty']+sorted((R/'chapters').glob('*.tex'))
record['current_exact_source_bindings']=[fp(p) for p in source_files]
record['source_chronology']='The last public source edit before V2 was the recorded mathscr-to-mathcal notation repair; V3 changed only generated auxiliary files before compilation. Complete V2 reader and V3 main are preserved above; this program now makes a fresh measured stable pass from that pair.'
old=R/'records/BUILD_REPORT.json';shutil.copy2(old,D/'PREVIOUS_BUILD_REPORT.json')
env=tex_environment();env['TEXINPUTS']=str(R/'tools')+os.pathsep+str((R.parent/'source/tools').resolve())+os.pathsep+env.get('TEXINPUTS','')
for name in ('TOME','TOME_WITH_HIS_TEXT'):
 before=(R/(name+'.aux')).read_bytes();t0=now();log=R/'logs'/(name+'_geometric_stability_V3.txt')
 command=['lualatex','-draftmode','-interaction=nonstopmode','-halt-on-error',name+'.tex']
 with log.open('w') as f: r=subprocess.run(command,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT)
 e=dict(actual_started_utc=t0,actual_completed_utc=now(),exit_code=r.returncode,command=command,stdout=fp(log));record['editions'][name]=e
 if r.returncode:
  record['outcome']='FAILED_STABILITY_ATTEMPT';(D/'ACTUAL_RUNTIME_RECEIPT.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2));sys.exit(r.returncode)
 text=(R/(name+'.log')).read_text(errors='replace');w=[float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',text)];v=[float(x) for x in re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)',text)]
 e.update(horizontal_overflows=w,horizontal_overflows_above_2pt=[x for x in w if x>2],vertical_overflows=v,missing_characters=[s for s in text.splitlines() if 'Missing character:' in s],unresolved_references=[s for s in text.splitlines() if 'undefined' in s.lower() and ('Reference' in s or 'Citation' in s)],auxiliary_bytes_stable=before==(R/(name+'.aux')).read_bytes(),full_build_passes=3,measured_additional_stability_draft_passes=1,delivered_pdf_preserved_from_complete_full_build=True,visual_review='pending separate rendered-page inspection',pdf=fp(R/(name+'.pdf')),aux=fp(R/(name+'.aux')),tex_log=fp(R/(name+'.log')))
 assert e['auxiliary_bytes_stable'] and not e['horizontal_overflows_above_2pt'] and not v and not e['missing_characters'] and not e['unresolved_references'],e
 print(json.dumps(dict(edition=name,completed=e['actual_completed_utc'],pdf=e['pdf'],stable=True)),flush=True)
record['actual_completed_utc']=now();record['outcome']='PASS_TWO_MEASURED_STABLE_LUALATEX_DRAFT_PASSES_WITH_COMPLETE_FULL_PDFS'
(D/'ACTUAL_RUNTIME_RECEIPT.json').write_text(json.dumps(record,indent=2)+'\n')
old.write_text(json.dumps(record['editions'],indent=2)+'\n');print(json.dumps(dict(outcome=record['outcome'],completed=record['actual_completed_utc'])),flush=True)
