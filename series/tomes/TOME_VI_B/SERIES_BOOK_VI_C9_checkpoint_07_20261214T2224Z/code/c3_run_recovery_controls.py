"""Rerun inspected finite controls; this is not a general proof certificate."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,subprocess,time

workspace=Path(__file__).resolve().parents[3]
out=workspace/'SERIES_BOOK_VI_C3/TOME_VI_B/records/C3_RECOVERY/controls'
out.mkdir(parents=True,exist_ok=True)
packets=['C2_NET','C2_XVI_SIMPLE','C2_XVI_INTER','C2_XVI_SIZE','C2_XVI_END']

def run(packet):
    cwd=workspace/'candidate_cp11/TOME_VI_B/records'/packet
    target=out/(packet+'.json')
    if target.exists():
        raise ValueError('Refusing to overwrite '+str(target))
    before=datetime.now(timezone.utc).isoformat();start=time.monotonic()
    source=cwd/'controls.py'
    execution=subprocess.run(['python','controls.py'],cwd=cwd,text=True,
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=240)
    log=out/(packet+'.out')
    log.write_text(execution.stdout)
    historical=[(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
                for p in (cwd/'controls.out',cwd/'run2.out') if p.exists()]
    report={'packet':packet,'started_at':before,
            'ended_at':datetime.now(timezone.utc).isoformat(),
            'seconds':time.monotonic()-start,'exit_code':execution.returncode,
            'program_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'output_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),
            'historical_output_hashes':historical,
            'scope':'fresh rerun of inherited finite calculations, source-label/seal checks and standalone TeX controls where present; not an independent general reproof',
            'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B, coordinator'}
    target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('packet','exit_code','seconds')}),flush=True)
    return report

with ThreadPoolExecutor(max_workers=3) as pool:
    results=list(pool.map(run,packets))
(out/'RUN.json').write_text(json.dumps(results,indent=2)+'\n')
if any(r['exit_code'] for r in results):
    raise SystemExit(1)
