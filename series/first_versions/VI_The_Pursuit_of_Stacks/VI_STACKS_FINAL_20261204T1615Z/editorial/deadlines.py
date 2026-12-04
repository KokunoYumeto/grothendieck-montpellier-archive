"""Create each scheduled independent snapshot, while work is ongoing."""
import argparse,datetime as dt,json,subprocess,sys,time
from pathlib import Path
ap=argparse.ArgumentParser()
ap.add_argument('start')
ap.add_argument('upload_helper',type=Path)
arg=ap.parse_args()
start=dt.datetime.fromisoformat(arg.start).timestamp()
n=1
while not Path('work/COMPLETED').exists():
    due=start+2700*n
    while time.time()<due:
        if Path('work/COMPLETED').exists(): sys.exit(0)
        time.sleep(min(30,max(0,due-time.time())))
    subprocess.run([sys.executable,'work/editorial/checkpoint.py',str(n)],check=True)
    archive=(Path('archives')/f'HEXAGON_SERIES_VI_STACKS_checkpoint_{n:02}.zip').resolve()
    r=subprocess.run([sys.executable,str(arg.upload_helper)],text=True,input=json.dumps(
       {'uploads':[{'local_path':str(archive),'purpose':'create_library_file','library_artifact_type':'other'}]}),
       capture_output=True)
    receipt=Path('archives')/f'receipt_{n:02}.json'
    receipt.write_text(r.stdout)
    if r.returncode: sys.exit('upload helper returned '+str(r.returncode))
    print(f'Checkpoint {n} archive validated. Inspect upload receipt.',flush=True)
    n+=1
