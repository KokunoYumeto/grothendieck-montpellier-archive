"""Record the explicitly reviewed henselian A batch; do not edit inventory."""
from pathlib import Path
import csv, hashlib, json
from datetime import datetime, timezone
from henselian_math_prose import format_rows

W = Path("/workspace/scratch/318630248380")
R = W / "SERIES_BOOK_I/TOME_I_A"
D = R / "records"
stamp = datetime.now(timezone.utc).isoformat()
worker = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/inventory_continue"
labels = {
 "theorem-noetherian-henselian-comparison": (
  "proved", "Finite-type henselian comparison",
  "Separated finite-type degree-zero henselian pairs over Noetherian rings have comparison for the specified torsion spaces, profinite shape and all torsion abelian cohomology; the horizontal reduction is proper over the henselization.",
  "Grothendieck cote66 subject21; SGA4 XII 6.13 pp123–125; Nagata as Stacks0F41; Pippi Lemmas7–8; HHW Definition1.9 and Corollaries2.31,2.34",
  "The earlier indexed VOL_III_D_SCHEMES version states only the henselian-base torsion-abelian consequence. The full manuscript proof covers it and the stronger paper version."),
 "proposition-horizontal-properness": (
  "proved", "Horizontal properness",
  "An integral separated finite-type scheme over a Noetherian henselian pair is proper when its generic point avoids the closed fibre and every closed point belongs to that fibre.",
  "Nagata compactification, Stacks0F41; proper henselian connectedness, Stacks0A0B; Krull height theorem, Stacks00KV/0BBZ",
  "The proof uses only local dimension one at the boundary point, then connectedness of the entire closed fibre; no global curve-dimension claim."),
 "lemma-local-curve-avoidance": (
  "proved", "Local curve avoidance",
  "A nonzero nonunit in a Noetherian local domain can be avoided by a prime with one-dimensional quotient and with maximal radical after adjoining that element.",
  "Krull dimension and height results, Stacks00KQ/00KV/0BBZ",
  "The frozen induction and the current parameter-ideal proof both check; the extra radical assertion follows in the one-dimensional local domain."),
 "corollary-closed-point-criterion": (
  "proved", "Closed-point criterion",
  "For a separated finite-type scheme over a Noetherian henselian pair, all-set-sheaf degree-zero comparison, containment of every closed point in the closed fibre, and all-degree torsion-abelian comparison are equivalent.",
  "Stacks04FX and0A0C; the separately checked horizontal comparison proof",
  "Both converse tests were checked: the complement open subterminal object, and direct image of a two-element abelian sheaf from a closed point."),
 "corollary-flat-local-properness": (
  "proved", "Flat local properness",
  "A flat separated finite-type scheme over a positive-dimensional Noetherian henselian local ring is proper if all its closed points lie in its closed fibre. The DVR comparison clause needs no flatness.",
  "Flat going down; Stacks0F41/0A0B; checked main comparison",
  "The expanded paper-labelled DVR clause includes torsion spaces, profinite shape and proper horizontal reduction, all covered by the checked main theorem."),
 "proposition-proper-henselian-comparison": (
  "known, cited", "Proper henselian comparison",
  "A proper scheme over a henselian ring pair satisfies degree-zero comparison for every sheaf of sets and all-degree comparison for every torsion abelian étale sheaf.",
  "Stacks0A0C; HHW Corollary2.34(1), published p24; Definition1.9 p7; Stacks03SA",
  "Known human theorem. The filtered-constructible Eilenberg–Mac Lane argument checks the arbitrary torsion-coefficient scope without a common annihilator."),
 "proposition-pippi-proper-pair": (
  "known, cited", "Pippi proper-pair comparison",
  "A proper scheme over a Noetherian base satisfying the degree-zero henselian-pair condition has all-degree torsion-abelian comparison with its closed fibre, without a henselian assumption on the original base.",
  "Pippi Lemma8 pp8–10, Lemma7 pp7–8, Corollary1/Theorem3 p10; HHW Corollary2.34(1) p24",
  "The current expanded proof and the older direct citation to Pippi Theorem3 were both checked. They are not byte-identical.")
}
freeze = D / "independent/HENSELIAN_CLASSIFICATION_REPROOF.md"
assert hashlib.sha256(freeze.read_bytes()).hexdigest() == "1b31a64f6f0c2e0b7e585403c395b3182d8d4cc2433a4928caf7646d4bb0f871"
records = [json.loads(s) for s in (W/"work/input_registration_cache/SOURCE_RECORDS.jsonl").read_text().splitlines()]
chosen = [x for x in records if x.get("row_id","").split(":")[-1] in labels]
byid = {}
for x in chosen:
 byid.setdefault(x["row_id"], []).append(x)
inventory_ids = {x["row_id"] for x in csv.DictReader((R/"INVENTORY.tsv").open(), delimiter="\t")}
assert len(byid)==28 and set(byid)<=inventory_ids
def write(path, rows):
 with path.open("w",newline="") as f:
  q=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t")
  q.writeheader();q.writerows(format_rows(rows))
entries=[]
for rowid, variants in sorted(byid.items()):
 label=rowid.split(":")[-1]
 verdict,cluster,scope,sources,note=labels[label]
 if rowid=="E:VOL_III_D_SCHEMES:theorem-noetherian-henselian-comparison":
  scope="For a separated finite-type scheme over a Noetherian henselian pair, containment of every closed point in the closed fibre implies all-degree comparison for all torsion abelian étale sheaves. The stronger current theorem is separately identified."
 credit = ("Pippi; Haine, Holzschuh and Wolf; the Stacks Project Authors" if verdict=="known, cited"
           else "Preceding VOL_III_D_SCHEMES AI manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; current frozen reconstruction and source-aware verification, with named human inputs")
 entries.append({
  "row_id":rowid,"label":label,"recommended_mathematical_status":verdict,
  "checked_scope":scope,"proof_basis":"Frozen reconstruction plus current source-aware review; exact main-A region identity verified across the three manuscript versions",
  "source_variant_count":len(variants),
  "source_locators":" ; ".join(p for x in variants for p in x.get("locators",[])),
  "human_sources":sources,"credited_to":credit,"version_note":note,
  "independent_record":"records/independent/HENSELIAN_CLASSIFICATION_REPROOF.md",
  "comparison_record":"records/independent/HENSELIAN_CLASSIFICATION_COMPARISON.md",
  "admission_state":"pending whole-volume human provenance and printed proof; not admitted",
  "checked_by":worker,"checked_at_utc":stamp
 })
write(D/"HENSELIAN_A_ENTRY_CHECKS.tsv",entries)
bindings=[]
for x in chosen:
 label=x["row_id"].split(":")[-1]
 clean=x.get("library_variant",{}).get("statement","")
 bindings.append({
  "row_id":x["row_id"],"source_kind":x["source_kind"],
  "source_locators":" ; ".join(x.get("locators",[])),
  "input_raw_statement_sha256":x.get("raw_text_sha256",""),
  "cleaned_library_statement_sha256":hashlib.sha256(clean.encode()).hexdigest() if clean else "",
  "checked_statement_relation":labels[label][4],
  "scope_verdict":labels[label][0],
  "proof_verification_boundary":"Only the described current and byte-matched main-A regions; known Pippi v1 citation separately read; no blanket certification of other source proof variants",
  "review_record":"records/independent/HENSELIAN_CLASSIFICATION_COMPARISON.md",
  "checked_by":worker,"checked_at_utc":stamp
 })
write(D/"HENSELIAN_A_VARIANT_BINDINGS.tsv",bindings)
receipts = [
 {"source":"Grothendieck Montpellier cote66","url":"https://grothendieck.umontpellier.fr/66.pdf","local":"work/henselian_review/cote66.pdf","place":"scan004; numbered page3; subject21","read":"Original scan visually inspected; all lines of subject21 read","role":"question"},
 {"source":"SGA4 Expose XII original","url":"http://fabrice.orgogozo.perso.math.cnrs.fr/SGA4/originaux/SGA4-XIIo.pdf","local":"work/henselian_review/SGA4_XII_original.pdf","place":"Proposition6.5(i) pp103–104; editorial footnote6.7 p111; Remarques6.13 pp123–125 (PDF pages25,26,33,45–47)","read":"All listed original page images visually read; no claim of reading the complete proof of6.5 in this run","role":"question and definition; direction correction"},
 {"source":"Pippi 2017","url":"https://arxiv.org/pdf/1710.01908v1","local":"work/henselian_review/Pippi_v1.pdf","place":"Lemma7 pp7–8; Lemma8 pp8–10; Corollary1 and Theorem3 p10; Remark3 p3","read":"Exact statements and the factorization/global-sections arguments read; page9 diagram visually checked","role":"method and known proper result"},
 {"source":"Haine–Holzschuh–Wolf published 2024","url":"https://peterjhaine.github.io/files/nonabelian_basechange_etale_homotopy-published.pdf","local":"work/henselian_review/HHW_published.pdf","place":"Definition1.9 p7; Corollary2.31 p23; Corollary2.34 p24","read":"Exact stated hypotheses and printed proofs read in PDF text and supplied TeX; p24 visually checked; dependency theorems in Giraud/Gabber not directly reread","role":"key proper comparison and torsion coefficient class"},
 {"source":"Hall–Rydh arXiv:1606.08517v2, 3 April2023","url":"https://arxiv.org/pdf/1606.08517v2","local":"work/henselian_review/Hall_Rydh_v2.pdf","place":"Proposition5.4 and Definition5.5 pp18–19; antecedent Propositions5.2–5.3 p18","read":"These statements and their printed arguments read from extracted original-PDF text; title page confirms the exact version; ancillary to this batch","role":"finite-clopen criterion"}
]
for x in receipts:
 p=W/x["local"]
 x["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
 x["checked_by"]=worker;x["checked_at_utc"]=stamp
for tag,place,read in [
 ("0F41","Theorem38.33.8","Statement and beginning of proof read; full Nagata proof not reopened"),
 ("0A0B","Lemma59.91.1","Statement and full printed argument read"),
 ("0A0C","Lemma59.91.2","Statement and full printed argument read"),
 ("0A02","Lemma15.12.1","Statement and full henselization construction/universal-property argument read"),
 ("0AGU","Lemma15.12.2","Statement and printed argument read"),
 ("0AGV","Lemma15.12.4","Statement and full printed Noetherianity argument read"),
 ("03SA","Lemma59.73.2","Statement and full printed constructible-colimit argument read"),
 ("04FX","Lemma59.46.3","Statement and full printed stalk argument read"),
 ("00KQ","Proposition10.60.9","Statement and printed dimension argument read"),
 ("0BBZ","Lemma10.60.12","Statement and full printed height argument read"),
 ("00KV","Lemma10.60.11","Statement and full printed principal-ideal argument read")]:
 receipts.append({"source":"Stacks Project","url":"https://stacks.math.columbia.edu/tag/"+tag,"place":place,"read":read,"checked_by":worker,"checked_at_utc":stamp})
out={"recorded_at_utc":stamp,"worker":worker,"sources":receipts,
 "input_proof_region_sha256":"1ef7947a6b7119bc14ee3d6c488124dea6804dde96b8fb05ba92350ee1e1984f",
 "input_proper_comparison_region_sha256":"79e947837b626985bb173eb68ecaf9d3a2b0d6d43dc924725c96dd79b4860673",
 "prepared_v1_proper_comparison_region_sha256":"82078c525f9ecebe8b340e122757c51aa58759b7b7a96c23d2fe1fd10b6be2ca",
 "entry_rows":len(entries),"variant_rows":len(bindings),
 "recommended_proved":sum(e["recommended_mathematical_status"]=="proved" for e in entries),
 "recommended_known_cited":sum(e["recommended_mathematical_status"]=="known, cited" for e in entries),
 "inventory_edited":False,"human_review":False,"proof_assistant_check":False}
(D/"HENSELIAN_A_SOURCE_RECEIPTS.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:out[k] for k in ["entry_rows","variant_rows","recommended_proved","recommended_known_cited","inventory_edited"]},indent=2))
