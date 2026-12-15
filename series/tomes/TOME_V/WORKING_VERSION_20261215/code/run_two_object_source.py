"""Run only the original SA21 two-object certificate; do not run unrelated models."""
import argparse, contextlib, hashlib, io, json, runpy
from datetime import datetime, timezone
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("source",type=Path);p.add_argument("--executor",required=True);a=p.parse_args()
started=datetime.now(timezone.utc).isoformat(); source=a.source.resolve()
namespace=runpy.run_path(str(source)); m=namespace["Magasin"](["a","x"],[],[(0,1)],[])
out=io.StringIO()
with contextlib.redirect_stdout(out):
 m.magaxioms();m.core();m.all_later_for_two_point()
result={"source":str(source),"source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),"executor":a.executor,"started_utc":started,"completed_utc":datetime.now(timezone.utc).isoformat(),"scope":"Original Magasin two-object instance only: magaxioms/core/all_later_for_two_point. No other original run() model executed.","stdout":out.getvalue(),"passed":True}
Path(__file__).with_name("extension_source_control_results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
