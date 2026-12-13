#!/usr/bin/env python3
"""Persist the public unscaled-polarization addendum and postfreeze comparison."""
import pathlib,hashlib,datetime,json,base64,re,sys
BASE=pathlib.Path("/workspace/scratch/5bf771930fc0");TOME=BASE/"TOME_II_B"
OUT=TOME/"records/derivations"
STEM="ch04_surface_primaryonly_picalb_unscaled_and_jacobian_candidate_v1_2026-12-06"
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def meta(p):
 b=p.read_bytes();return {"path":str(p),"bytes":len(b),"sha256":sha(b)}
def put(p,b):
 if p.exists():
  if p.read_bytes()!=b:raise RuntimeError("Refusing to overwrite "+str(p))
 else:p.write_bytes(b)
 got=meta(p)
 assert got["sha256"]==sha(b)
 return got
payload=json.loads(base64.b64decode(sys.stdin.read()));begin=utc()
init=TOME/"records/derivations/ch04_surface_primaryonly_picalb_unscaled_polarization_initial_v1_2026-12-06.md"
assert sha(init.read_bytes())=="0bfb926ca5d204c4c57e4701f482fc38e7e7d1765792686b393e535a81d959ba"
protected=[TOME/x for x in ["chapters/04_picard_albanese_integral.tex","INVENTORY.tsv","CHECK_EVENTS.tsv","LIBRARY_LINKS.tsv","TOME_references.bib"] if (TOME/x).is_file()]
before=[meta(p) for p in protected]
text=payload["tex"]
newlabels=re.findall(r"\\label\{([^}]+)\}",text)
if len(newlabels)!=len(set(newlabels)):raise RuntimeError("Duplicate candidate label")
existing=set()
for p in (TOME/"chapters").glob("*.tex"):
 existing.update(re.findall(r"\\label\{([^}]+)\}",p.read_text()))
if set(newlabels)&existing:raise RuntimeError("Candidate label collides with existing production")
refs=set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}",text))
missing_refs=sorted(refs-set(newlabels)-existing)
if missing_refs:raise RuntimeError("Missing external references: "+str(missing_refs))
citations=sorted({k.strip() for group in re.findall(r"\\cite[pt](?:\[[^\]]*\])?\{([^}]+)\}",text) for k in group.split(",")})
bib=(TOME/"TOME_references.bib").read_text()
bibkeys=set(re.findall(r"@\w+\s*\{\s*([^,\s]+)",bib))
missing_cites=sorted(set(citations)-bibkeys)
if missing_cites:raise RuntimeError("Missing bibliography keys: "+str(missing_cites))
stack=[]
for match in re.finditer(r"\\(begin|end)\{(lemma|proposition|proof|remark|enumerate|equation|split)\}",text):
 action,env=match.groups()
 if action=="begin":stack.append(env)
 elif not stack or stack.pop()!=env:raise RuntimeError("Environment nesting error")
if stack:raise RuntimeError("Unclosed environments")
artifacts=[
 put(OUT/(STEM+".tex"),text.encode()),
 put(OUT/(STEM+"_comparison.md"),payload["comparison"].encode()),
 put(OUT/(STEM+"_source_ledger.json"),(json.dumps(payload["ledger"],ensure_ascii=False,indent=2)+"\n").encode()),
 put(TOME/"code/ch04_surface_primaryonly_picalb_credit_fetch_v1.py",payload["fetch_script"].encode())]
after=[meta(p) for p in protected]
if before!=after:raise RuntimeError("Protected snapshot changed during candidate persistence")
receipt={"kind":"Public candidate and postfreeze comparison physical freeze",
 "memory_finalized_utc":payload["memory_utc"],"actual_write_begin_utc":begin,
 "actual_readback_complete_utc":utc(),"artifacts":artifacts,"writer":meta(pathlib.Path(__file__)),
 "unchanged_initial":meta(init),"new_labels":newlabels,"external_refs":sorted(refs-set(newlabels)),
 "citation_keys":citations,"structural_checks":{"unique_labels":True,"external_refs_resolved":True,
 "existing_bibkeys_verified":True,"balanced_environments":True,"compiled":False},
 "protected_files_unchanged":after,"primary_scope":"Exact opened Milne and supplied EGA locators in separate ledger",
 "no_shared_production_edit":True,"no_admission_claim":True,"no_new_priority_or_human_check_claim":True}
rp=OUT/(STEM+"_receipt.json")
rm=put(rp,(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n").encode())
print(json.dumps({"receipt":rm,"artifacts":artifacts,"labels":len(newlabels),
 "actual_write_begin_utc":begin,"actual_readback_complete_utc":receipt["actual_readback_complete_utc"]}))

