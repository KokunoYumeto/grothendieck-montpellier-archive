#!/usr/bin/env python3
"""Read only selected map lines or bibliography metadata entries, with a postfreeze log."""
import datetime, hashlib, json, os, re, sys
from pathlib import Path
ROOT=Path("/workspace/scratch/5bf771930fc0")
LOG=ROOT/"TOME_II_B"/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_exposure_log.jsonl"
OUT=Path("/tmp/ch04_surface_primaryonly_sources/project_read_captures")
req=json.load(sys.stdin)
path=Path(req["path"]).resolve()
if not path.is_relative_to(ROOT):
    raise ValueError("Workspace source required")
raw=path.read_bytes()
lines=raw.decode("utf-8").splitlines()
patterns=[re.compile(x,re.I) for x in req["patterns"]]
ranges=[]
if req["mode"]=="bib_entries":
    starts=[i for i,line in enumerate(lines) if re.match(r"^\s*@\w+\s*\{",line)]
    for j,start in enumerate(starts):
        end=starts[j+1] if j+1<len(starts) else len(lines)
        block="\n".join(lines[start:end])
        if any(p.search(block) for p in patterns):
            ranges.append([start+1,end])
elif req["mode"]=="matching_lines":
    ranges=[[i+1,i+1] for i,line in enumerate(lines) if any(p.search(line) for p in patterns)]
else:
    raise ValueError("Unknown selector mode")
stamp=datetime.datetime.now(datetime.timezone.utc)
record={
 "utc":stamp.isoformat(),"phase":"POSTFREEZE_SOURCE_COMPARISON",
 "authorization":"Root authorized inherited-source comparison, map use, and exact shared-bibliography metadata reads after the independent proof freeze.",
 "independent_proof_v2_sha256":"decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda",
 "path":str(path),"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),
 "mode":req["mode"],"patterns":req["patterns"],"selected_ranges":ranges,
 "total_lines":len(lines),"purpose":req["purpose"]
}
OUT.mkdir(parents=True,exist_ok=True)
output_path=OUT/("ch04_surface_primaryonly_read_"+stamp.strftime("%Y%m%dT%H%M%S%fZ")+"_"+record["sha256"][:8]+".txt")
record["captured_output"]=str(output_path)
with LOG.open("a",encoding="utf-8") as stream:
    stream.write(json.dumps(record,sort_keys=True)+"\n")
    stream.flush()
    os.fsync(stream.fileno())
result=[json.dumps(record,sort_keys=True)]
for first,last in ranges:
    result.extend(str(i)+": "+lines[i-1] for i in range(first,last+1))
out="\n".join(result)+"\n"
output_path.write_text(out,encoding="utf-8")
print(out,end="")
