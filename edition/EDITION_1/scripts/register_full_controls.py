#!/usr/bin/env python3
"""Record settled diagnostic controls without publishing their PDFs or duplicate masters."""
from pathlib import Path
import argparse,hashlib,json,os,shutil
ED=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--build',type=Path,required=True);p.add_argument('--masters',type=Path,required=True);p.add_argument('--sample',action='store_true');p.add_argument('--book',action='append');a=p.parse_args()
sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest();report=ED/'reports/full_content_oracle';manifest=report/'CONTROL_BUILD_FINAL.json';j=json.loads(manifest.read_text()) if manifest.exists()else{}
section='samples'if a.sample else'books';old={r['book']:r for r in j.get(section,[])};spec=json.loads((report/'CONTROL_STYLE_FINAL.json').read_text());logs=report/'control_logs';logs.mkdir(exist_ok=True)
for folder in sorted(a.build.iterdir()):
 if not folder.is_dir():continue
 stem=folder.name
 if not stem.endswith(('_full','_complet'))or(a.book and stem not in a.book):continue
 results=json.loads((folder/'results.json').read_text());last=results[-1];assert last['result']=='pass'and last['auxiliary_files_stable'],stem
 master=folder/(stem+'.tex');pdf=folder/(stem+'.pdf');assert master.read_bytes()==(a.masters/(stem+'.tex')).read_bytes(),stem
 assert sha(folder/'archive.sty')==spec['control_style_sha256'],stem
 key='SAMPLE_'+stem.removeprefix('I_')if a.sample else stem;prod=('SAMPLE/'if a.sample else'books/')+stem
 target_log=logs/(key+'.log');shutil.copyfile(folder/(stem+'.log'),target_log);(logs/(key+'_results.json')).write_text(json.dumps(results,indent=2)+'\n')
 old[key]={'book':key,'pdf':os.path.relpath(pdf.absolute(),ED),'pdf_sha256':sha(pdf),'master_sha256':sha(master),'style_sha256':sha(folder/'archive.sty'),'auxiliary_files_stable':True,'passes':len(results),'production_path':prod+'.pdf','delivered_master':prod+'.tex','compiler_log':str(target_log.relative_to(ED)),'compile_results':str((logs/(key+'_results.json')).relative_to(ED)),'control_is_published':False}
 if not a.sample:
  flat=ED.parent/'work/full_content_oracle_flat'/(stem+'.pdf');flat.parent.mkdir(exist_ok=True);flat.unlink(missing_ok=True);flat.symlink_to(pdf.resolve())
 print(json.dumps({'book':key,'passes':len(results),'master_sha256':sha(master),'control_sha256':sha(pdf)}))
j[section]=[old[k]for k in sorted(old)];j['body_reference_note']='Each diagnostic control uses the exact delivered full master, with only cancellation stroke drawing disabled. Control PDFs remain outside the delivery; relative paths identify the regeneration destination. Compiler logs, complete body inventories, hashes and the derivation recipe are delivered.'
temporary=manifest.with_suffix('.json.tmp');temporary.write_text(json.dumps(j,indent=2)+'\n');temporary.replace(manifest)
