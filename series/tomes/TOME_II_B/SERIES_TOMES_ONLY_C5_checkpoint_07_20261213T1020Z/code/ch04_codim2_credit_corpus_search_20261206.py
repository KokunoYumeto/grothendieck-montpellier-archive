"""Bounded reproducible statement-credit search; outputs locators, not source copies."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re
R=Path(__file__).resolve().parents[1]
S=R.parent/'source'
out=R/'records/CH04_CODIM2_CREDIT_CORPUS_SEARCH_20261206.json'
assert not out.exists()
patterns={
 'codim_and_trace':r'codimension(?:[ -]|\s)*two.{0,240}(?:trace|fixed[ -]part)',
 'trace_and_codim':r'(?:trace|fixed[ -]part).{0,240}codimension(?:[ -]|\s)*two',
 'representative_pencil':r'algebraic representatives?.{0,180}(?:pencil|fixed[ -]part)',
 'pencil_representative':r'(?:pencil|fixed[ -]part).{0,180}algebraic representatives?',
}
compiled={k:re.compile(v,re.I|re.S) for k,v in patterns.items()}
groups={}
for base in ['our_papers','ours','library','field']:
    paths=sorted(p for p in (S/base).rglob('*') if p.is_file() and p.suffix in {'.tex','.txt','.md'})
    manifest=[];hits=[]
    for p in paths:
        b=p.read_bytes();s=b.decode('utf-8',errors='replace')
        manifest.append({'path':str(p.relative_to(S)),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
        for key,pattern in compiled.items():
            matches=list(pattern.finditer(s))
            if matches:
                hits.append({'path':str(p.relative_to(S)),'pattern':key,'match_count':len(matches),'line_numbers':[s.count('\n',0,m.start())+1 for m in matches]})
    groups[base]={'file_count':len(paths),'files':manifest,'hits':hits}
record={'completed_utc':datetime.now(timezone.utc).isoformat(),'actor':'TOME_II_B root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed','patterns':patterns,'groups':groups,'scope':'Automated bounded text search only. Hits require exact statement reading; absence of a match is not a full-paper semantic review or historical priority claim. No source text is copied into this output.'}
out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:{'file_count':v['file_count'],'hit_files':sorted({x['path'] for x in v['hits']}),'match_count':sum(x['match_count'] for x in v['hits'])} for k,v in groups.items()},indent=2))
