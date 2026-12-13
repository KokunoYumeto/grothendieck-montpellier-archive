#!/usr/bin/env python3
"""Persist the authored S1 placement proposal; never edit production or census files."""
import base64,csv,datetime,hashlib,io,json,pathlib,sys
BASE=pathlib.Path("/workspace/scratch/5bf771930fc0")
TOME=BASE/"TOME_II_B"
OUT=TOME/"records/derivations"
STEM="ch04_surface_primaryonly_s1_placement_proposal_v1_2026-12-06"
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def meta(path):
 b=path.read_bytes()
 return {"path":str(path),"bytes":len(b),"sha256":sha(b)}
def checked(rel,expected):
 got=meta(BASE/rel)
 if got["sha256"]!=expected: raise RuntimeError("Snapshot changed: "+rel+" "+got["sha256"])
 return got
def write_new(path,text):
 b=text.encode()
 if path.exists():
  if path.read_bytes()!=b: raise RuntimeError("Refusing to overwrite: "+str(path))
 else:
  with path.open("xb") as f: f.write(b);f.flush()
 got=meta(path)
 if got["sha256"]!=sha(b): raise RuntimeError("Readback mismatch")
 return got
def code(s): return chr(96)+str(s)+chr(96)
def compact(x): return json.dumps(x,ensure_ascii=False,separators=(",",":"))
def ranges(x): return "; ".join(str(a)+"-"+str(b) for a,b in x)
payload=json.loads(base64.b64decode(sys.stdin.read()))
p=payload["proposal"];began=utc()
tb=[checked(r["path"],r["sha256"]) for r in p["current_target_files"]]
hk=["frozen_35_row_basis","frozen_30_row_history","frozen_23_event_history"]
hb=[checked(p[k]["path"],p[k]["sha256"]) for k in hk]
pn=["INVENTORY.tsv","CHECK_EVENTS.tsv","LIBRARY_LINKS.tsv","TOME_references.bib"]
pb=[meta(TOME/n) for n in pn if (TOME/n).is_file()]
p["physical_persistence"]={"write_begin_utc":began,"completion_in_separate_receipt":True,
 "no_change_to_historical_records":True,"no_shared_production_or_master_edit":True}
if len(p["rows"])!=35 or len({r["occurrence_id"] for r in p["rows"]})!=35: raise RuntimeError("Wrong occurrence set")
headers=["occurrence_id","historical_binding","proposed_state","source_path","source_sha256",
 "source_label","source_intervals","source_proof_intervals","exact_source_eids","exact_incoming_eid",
 "related_result_eids","target_anchors","target_proof_passages","current_scope","retained_methods","caveat"]
tab=io.StringIO(newline="");w=csv.writer(tab,delimiter="\t",lineterminator="\n");w.writerow(headers)
for r in p["rows"]:
 w.writerow([r["occurrence_id"],r["historical_binding_in_unchanged_35_row_audit"],
 r["proposed_placement_state"],r["source_path"],r["source_sha256"],r["source_label"] or "",
 ranges(r["source_statement_or_occurrence_intervals"]),ranges(r["source_proof_intervals"]),
 compact(r["exact_known_source_eids"]),r["exact_incoming_eid"] or "",
 compact(r["related_canonical_result_eids"]),compact(r["current_target_anchors"]),
 compact(r["target_proof_passages"]),r["current_scope"],compact(r["retained_methods"]),r["caveat"] or ""])
md=["# Exact S1 placement proposal after full-scope integration","",
"This new post-integration proposal preserves the unchanged 35-row audit. It does not amend INVENTORY, CHECK_EVENTS, LIBRARY_LINKS, any production chapter, or any earlier frozen concordance. Chapter 4 admission remains with the root reviewer.","",
"## Result and residual limits","",
"Within the bounded 35-row set, every mathematical source assertion now has a full printed target. Six previously partial statement scopes and the separately open cyclic strictness proposition are covered. This is not a census of every source in the archive.","",
"The proposed current count is 29 whole, 4 duplicate results or warnings, 1 historically partial attempt, and 1 provenance-only record. The original audit remains 22 WHOLE, 4 DUPLICATE, 7 PARTIAL, 1 PROVENANCE_ONLY, and 1 OPEN.","",
"- No exact incoming EID was located. Incoming occurrence IDs and exact source intervals are retained. Related original/paper EIDs are not presented as incoming EIDs.",
"- The characteristic-two boundary remark has an exact source label and interval, but no exact inventory EID was found.",
"- The auxiliary-prime equivalence is proved within the numerical-Tate argument and used in the closing Hilbert corollary; it is not separately numbered.",
"- The earlier partial attempt remains amplification-only. Later completion does not retroactively close its own original gap.",
"- The geometric-Tate corollary remains separate, with its all-finite-fields hypothesis and precise Morrow/Ambrosi imports.",
"- Compilation, page review, and final admission remain separate root-owned gates; no human check is claimed.","",
"## Seven changes from the historical audit","",
"| Source label | Historical status | Current printed anchor | Strongest restored clause |",
"|---|---|---|---|"]
for r in p["rows"]:
 if r["proposed_placement_state"]=="WHOLE_NOW_INTEGRATED":
  md.append("| "+code(r["source_label"])+" | "+r["historical_binding_in_unchanged_35_row_audit"]+" | "+code(r["current_target_anchors"][0]["label"])+" | "+r["current_scope"].replace("|",r"\|")+" |")
md+=["",
"The cyclic generic construction gives C2 in odd characteristic and C3 in characteristic two. Its distinct Fermat construction gives C5/C7 for the original existence assertion; it is not represented as a proof of the stronger C2/C3 refinement.","",
"## Production snapshot and integration chronology","",
"Hilbert production was first observed byte-identical to frozen v3, SHA256 "+code("aad776c1bbd5ad3e624206d7badf39e3d7b40dca837561f444399aea940eb5d3")+
". The complete subsequent layout diffs were read at "+p["read_scope"]["postlayout_delta"]["read_utc"]+
". All bindings below use the later hashes. The edits change equivalent application prose/paragraphing, the fibration section title, and Euler-characteristic prose only.","",
"| Production file | SHA256 | Lines |","|---|---|---:|"]
for t in p["current_target_files"]:
 md.append("| "+code(t["path"])+" | "+code(t["sha256"])+" | "+str(t["lines"])+" |")
md+=["","## Exact occurrence bindings","",
"The JSON and TSV retain each source hash, statement/proof interval, exact known EID, current target hash and label, and containing proof span. Containing spans are not claimed to be shortest ranges. Complete source-proof reads refer to the bounded supplied paper and incoming passage recorded in the unchanged audit. Original-volume aliases were additionally checked at statement-metadata level only.","",
"| Occurrence | Historical status | Proposed state | Current labels |","|---|---|---|---|"]
for r in p["rows"]:
 labels="; ".join(code(a["label"]) for a in r["current_target_anchors"]) or "Provenance only"
 md.append("| "+code(r["occurrence_id"])+" | "+r["historical_binding_in_unchanged_35_row_audit"]+" | "+r["proposed_placement_state"]+" | "+labels+" |")
md+=["","## Exact original/paper EIDs","",
"There are 31 distinct known source EIDs: fifteen original/paper pairs and the paper-only geometric-Tate corollary. All fifteen pairs have identical whitespace-normalized statements in the inspected metadata. This does not claim both original-volume and paper proof files were reread during this placement step.","",
"| Source label | Exact EID and row |","|---|---|"]
for r in p["rows"]:
 if r["occurrence_id"].startswith("paper_full_"):
  es="; ".join(code(e["eid"])+" ("+e["row_id"]+")" for e in r["exact_known_source_eids"]) or "No exact EID located"
  md.append("| "+code(r["source_label"])+" | "+es+" |")
md+=["","## Preserved methods and source exposure boundary","",
"A retains the finite-cover and smooth-open homotopy arguments. B retains whole-fiber local conditions, the separate two-density argument, and canonical-section and Hilbert-polynomial genus estimates. Hilbert retains canonical characteristic-two conjugation/charts, integral graph equalities, original-field cover, Hilbert--Chow descent, additive-torsor descent, arbitrary chosen polarization, arbitrary suitable fourfold cuts, and both Noether and Hilbert-polynomial genus proofs. The main Jacobian/fixed-field transfer and Hilbert-square methods remain distinct.","",
"The supplied paper was read completely in the prior bounded audit; only incoming lines 682-963 were authorized/read. The preceding incoming incidence proof at lines 568-681 was not opened in this S1 phase. No replacement web copy of the supplied paper was fetched.","",
"An inventory prefix search exposed only the statement and locator metadata for the unrelated exterior-form lemma "+code("lem-surface-stabilizer-witness")+". Its proof was not opened, and it is excluded from S1 placement.","",
"The Fogarty PDF is the original published paper hosted on Cornell's institutional course-reference site, not an author-hosted PDF. This corrects one handoff wording error; the frozen receipt's URL, response host, raw SHA and cited scope were already correct.","",
"Only authored analysis, mappings, hashes and bounded-exposure receipts are persisted here. No raw primary PDF, primary text extraction, or unchanged source excerpt is included.","",
"## Authorship and review scope","",
"GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. No human check is claimed. Parent-reported build/review state is distinguished from this worker's complete text/diff read and exact placement proposal.",""]
OUT.mkdir(parents=True,exist_ok=True)
written=[
 write_new(OUT/(STEM+".json"),json.dumps(p,ensure_ascii=False,indent=2)+"\n"),
 write_new(OUT/(STEM+".tsv"),tab.getvalue()),
 write_new(OUT/(STEM+".md"),"\n".join(md)),
 write_new(OUT/(STEM+"_postlayout_readback.diff"),payload["postlayout_diff"])]
ta=[checked(r["path"],r["sha256"]) for r in p["current_target_files"]]
ha=[checked(p[k]["path"],p[k]["sha256"]) for k in hk]
pa=[meta(pathlib.Path(r["path"])) for r in pb]
if tb!=ta or hb!=ha or pb!=pa: raise RuntimeError("Protected snapshot changed during persistence")
receipt={"kind":"Exact S1 placement proposal physical persistence/readback",
 "actual_write_begin_utc":began,"actual_readback_complete_utc":utc(),
 "original_memory_preparation_utc":p.get("prepared_utc"),
 "finalized_in_memory_utc":p.get("placement_finalized_in_memory_utc"),
 "identity":p["identity"],"artifacts":written,"writer":meta(pathlib.Path(__file__)),
 "production_snapshot_before_after_identical":ta,"unchanged_frozen_history":ha,
 "shared_tables_and_bibliography_unchanged_during_this_write":pa,
 "inventory_metadata_snapshot_sha256_used":p["inventory_metadata_snapshot"]["sha256"],
 "current_inventory_matches_metadata_snapshot":next((x["sha256"] for x in pa if x["path"].endswith("/INVENTORY.tsv")),None)==p["inventory_metadata_snapshot"]["sha256"],
 "row_count":35,"counts":p["counts"],"raw_primary_or_unchanged_source_files_added":False,
 "production_master_inventory_check_events_edits":False,"final_admission_claimed":False}
rm=write_new(OUT/(STEM+"_receipt.json"),json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"receipt":rm,"artifacts":written,"writer":receipt["writer"],
 "actual_write_begin_utc":began,"actual_readback_complete_utc":receipt["actual_readback_complete_utc"],
 "rows":35,"historical_files_unchanged":True,"production_snapshot_unchanged":True,
 "protected_tables_unchanged":True},ensure_ascii=False))

