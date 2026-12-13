#!/usr/bin/env python3
"""Rerun unchanged proof controls in isolated scratch copies; preserve first outputs."""
from pathlib import Path
import tempfile,subprocess,shutil,json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
tmp=Path(tempfile.mkdtemp(prefix='ch03_root_rerun_',dir=R.parent))
(tmp/'code').mkdir();(tmp/'records').mkdir()
results=[]
for src,dest in [('ch03_critical_retraction_controls.py','CH03_CRITICAL_RETRACTION_EXACT_CONTROLS.json'),('ch03_incidence_bivariant_checks.py','CH03_INCIDENCE_BIVARIANT_CHECKS.json')]:
 p=R/'code'/src;shutil.copy2(p,tmp/'code'/src)
 z=subprocess.run(['python',str(tmp/'code'/src)],capture_output=True,text=True,check=True)
 a=json.loads((tmp/'records'/dest).read_text());first=json.loads((R/'records'/dest).read_text())
 assert a['all_passed'] and a['checks']==first['checks']
 saved=R/'records'/('ROOT_RERUN_'+dest)
 out={'root_rerun_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_program':'code/'+src,'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'first_output':'records/'+dest,'first_output_sha256':hashlib.sha256((R/'records'/dest).read_bytes()).hexdigest(),'exact_check_results_identical_to_first_run':True,'rerun_context':'Fresh scratch copy of unchanged program; first-save outputs not overwritten. Root rerun is post-comparison, not another blind reproof.','result':a}
 saved.write_text(json.dumps(out,indent=2)+'\n')
 results.append({'program':src,'positive_count':a['positive_count'],'negative_count':a['negative_count'],'identical_checks':True})
print(json.dumps(results,indent=2))
