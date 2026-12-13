"""Replay inherited definition-based programs without modifying historical output."""
from pathlib import Path
import subprocess,sys,json,datetime,hashlib,csv,concurrent.futures
R=Path(__file__).resolve().parents[1];rec=R/'records/C2_INTEGRATION/COMPUTATION_REPLAY';rec.mkdir(exist_ok=True)
copyroot=R/'code/C2_replay_copies';copyroot.mkdir(exist_ok=True)
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / integrate_tome_a; inherited program replay'
jobs=[('check_uniform_presentation_controls.py','theorem-uniform-adic-presentations','Exact liftable block-matrix stabilization and adverse relation-base-change controls.'),('check_positive_characteristic_controls.py','theorem-positive-characteristic-power-series-criterion','Exact finite Frobenius coefficient assembly and square-zero obstruction controls.'),('check_deligne_pro_tor_controls.py','theorem-deligne-tor','Canonical polynomial-resolution Tor transitions, common-index failures, free cases and finiteness boundary witnesses.'),('check_deligne_fields_controls.py','theorem-deligne-fields','Finite nilpotent polynomial lifts, quotient monomial bases, nonflat and nil-versus-T-nil controls.')]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(job):
 name,label,scope=job;src=R/'code'/name;outroot=rec/name.removesuffix('.py');outroot.mkdir(exist_ok=True);(outroot/'records').mkdir(exist_ok=True)
 text=src.read_text();new=text.replace('Path(__file__).resolve().parents[1]',repr(str(outroot)))
 # Root variables must remain Path objects after relocation.
 new=new.replace('ROOT = '+repr(str(outroot)),'ROOT = Path('+repr(str(outroot))+')').replace('R='+repr(str(outroot)),'R=Path('+repr(str(outroot))+')')
 new=new.replace('GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',WHO)
 dst=copyroot/name;dst.write_text(new)
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();command=[sys.executable,str(dst)]
 p=subprocess.run(command,cwd=R,capture_output=True,text=True);end=datetime.datetime.now(datetime.timezone.utc).isoformat()
 (outroot/'stdout.txt').write_text(p.stdout);(outroot/'stderr.txt').write_text(p.stderr)
 receipts=[{'path':str(q.relative_to(R)),'sha256':sha(q)} for q in sorted((outroot/'records').glob('*.json'))]
 data={'command':command,'cwd':str(R),'start':start,'end':end,'exit_code':p.returncode,'who':WHO,'original_program':str(src.relative_to(R)),'original_sha256':sha(src),'replay_copy':str(dst.relative_to(R)),'replay_sha256':sha(dst),'edits':'Output root and current executor attribution only. Mathematical code unchanged.','scope':scope,'independent_program':False,'independent_proof':False,'outputs':receipts,'stdout':str((outroot/'stdout.txt').relative_to(R)),'stderr':str((outroot/'stderr.txt').relative_to(R)),'statement_id':label}
 (outroot/'EXECUTION.json').write_text(json.dumps(data,indent=2)+'\n');return data
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:data=list(pool.map(run,jobs))
(rec/'REPLAY_RECEIPT.json').write_text(json.dumps(data,indent=2)+'\n')
f=R/'records/C2_INTEGRATION/REPLAY_CHECK_EVENTS.tsv'
with f.open('w',newline='') as stream:
 w=csv.DictWriter(stream,fieldnames=['statement_id','date','who','type','outcome','evidence','independence'],delimiter='\t',lineterminator='\n');w.writeheader()
 for d in data:w.writerow({'statement_id':d['statement_id'],'date':d['end'],'who':WHO,'type':'computation replay','outcome':('Passed' if d['exit_code']==0 else 'Failed')+': '+d['scope']+' Finite checks do not prove the infinite universal theorem.','evidence':'records/C2_INTEGRATION/COMPUTATION_REPLAY/REPLAY_RECEIPT.json; '+d['stdout'],'independence':'Replay of a preserved earlier program; not independently written code and not statement-blind proof credit.'})
print(json.dumps([{'statement':d['statement_id'],'exit_code':d['exit_code'],'outputs':len(d['outputs'])} for d in data],indent=2))
if any(d['exit_code'] for d in data):sys.exit(1)
