"""Record the reviewed henselian B batch; never edit the global inventory."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json
from henselian_math_prose import format_rows

W=Path("/workspace/scratch/318630248380")
R=W/"SERIES_BOOK_I/TOME_I_A"
D=R/"records"
stamp=datetime.now(timezone.utc).isoformat()
worker="GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/inventory_continue"
review="records/independent/HENSELIAN_COUNTEREXAMPLE_COMPARISON.md"
frozen="records/independent/HENSELIAN_COUNTEREXAMPLE_REPROOF.md"
assert hashlib.sha256((R/frozen).read_bytes()).hexdigest()=="4618ad5ebdb8d67c18752bf057a95961fd3ce0dbc8609967d54bfd0ba2aaf1a7"

labels={
 "theorem-torsion-comparison-counterexample":{
  "status":"proved",
  "scope":"A normal integral qcqs nonseparated non-Noetherian double has a principal effective Cartier divisor and H0 for every sheaf of sets, but H1 fails for every nonzero finite cyclic constant group; pi1(X)=1 and pi1(Z) has a split Zhat quotient.",
  "sources":"Grothendieck cote66 subject21; SGA4 XII6.13 pp123–125; Grothendieck–Dieudonné EGA IV18.5.16(i) p134; Česnavičius MathOverflow149231 (18November2013); Nagata1952 Theorem1 with1955 correction for the first route; Stacks06DI/09ZH/03QO/0A50/04GK; the explicitly checked monomial ring supplies a second route.",
  "basis":"Frozen reconstruction of explicit-ring route and double, before predecessor counterexample proofs; complete source-aware comparison of both routes afterward.",
  "note":"The older indexed theorem lacks the finite-cover assertions. The stronger paper scope proves it and adds the explicitly recorded fundamental-group calculation.",
  "exposure":"Independent of predecessor counterexample proofs; auxiliary statements and formula for B were visible. Not a main-statement-only blind reproof."
 },
 "lemma-nagata-fractions":{
  "status":"known, cited",
  "scope":"There is a normal local Goldman domain with nonunit d=ab and a,b outside it. The older henselian/all-four-fractions-outside variant is proved by the separate henselization extension in the comparison record.",
  "sources":"Nagata, On Krull's Conjecture concerning Valuation Rings (1952), Theorem1 pp29–31, with Corrections (1955), pp209–212; Stacks06DI for the stronger older henselian variant.",
  "basis":"Direct reading of original Nagata theorem and full corrected argument; exact endpoint specialization; source-aware faithful-flat henselization extension.",
  "note":"Do not identify the older henselian/all-four-fractions exclusion with the weaker current paper statement; see comparison section4.",
  "exposure":"Known human theorem and elementary derived specialization; source-aware reading, not a frozen independent proof of Nagata."
 },
 "lemma-normal-overring-two-branches":{
  "status":"proved",
  "scope":"Given a normal local domain R and a,b outside it with ab=d in its maximal ideal, a normal local overring in Frac(R) has two nonmaximal primes separating a and b; the Goldman identity ascends when assumed. No henselianity of R is required.",
  "sources":"Stacks0AY8 normal-base connectedness;035Q normalization;0817(1) finite integral intermediates;01Z0 global sections at inverse limits;04MG zero-dimensional spectra.",
  "basis":"Complete source-aware step check of projective conic, its special fibre, normalization by finite intermediates, connectedness and branch specialization.",
  "note":"The statement and proof blocks are byte-identical in all three compared manuscript versions. The frozen main-B reconstruction did not prove this alternative-route lemma.",
  "exposure":"Printed proof read before this lemma's separate derivation; no claim that the per-step pre-reading requirement has been discharged."
 },
 "proposition-goldman-double":{
  "status":"proved",
  "scope":"The stated strictly henselian local Goldman domain and disconnected closed overlap give an integral qcqs double, Cartier divisor, all-sheaf H0, and H1(Z,Lambda)=sections(T,Lambda)/Lambda for every abelian Lambda, with a split Lambda summand. Normality ascends when assumed on A.",
  "sources":"Stacks09ZH all-sheaf affine henselian H0;03QO strict-local acyclicity;0A50 Mayer–Vietoris; Hall–Rydh1606.08517v2 Proposition5.4/Definition5.5 pp18–19 for the predecessor criterion.",
  "basis":"Frozen equality-locus/gluing reconstruction and all-abelian Mayer–Vietoris computation, then complete source-proof comparison.",
  "note":"All registered variants have the same substantive scope; the coefficient group is arbitrary abelian, not merely torsion.",
  "exposure":"Auxiliary statement read before frozen reconstruction; proof environment read only after freeze."
 },
 "proposition-jacobson-overlap-double":{
  "status":"proved",
  "scope":"For a strictly henselian local ring A with connected nonempty A_h, I A_h contained in its Jacobson radical and disconnected closed overlap, the qcqs double satisfies all-sheaf H0 and the all-abelian H1 formula and split summand. No domain hypothesis.",
  "sources":"Stacks0DYD henselian subpairs;09ZH;03QO;0A50; Hall–Rydh1606.08517v2 Proposition5.4/Definition5.5 pp18–19.",
  "basis":"Frozen proof via the open equality locus and Jacobson closed points, then current finite-clopen-criterion comparison.",
  "note":"Normality, integrality and Cartier conclusions are not imported into this general non-domain statement.",
  "exposure":"Auxiliary statement read before frozen reconstruction; proof environment read only after freeze."
 },
 "proposition-henselian-double-finite-covers":{
  "status":"proved",
  "scope":"For either stated double, pi1(X)=1 and pi1(Z) is the inverse limit of free profinite groups on the unmarked parts of finite clopen partitions of the overlap, with the specified refinement maps and split projections.",
  "sources":"Question: Grothendieck–Dieudonné EGA IV18.5.16(i) p134 and Česnavičius MathOverflow149231 (18November2013). Inputs: Stacks04GK finite étale algebras over henselian local rings;0BLY Lemma95.6.1 effective descent;0BNB/0BNC/0BND Galois category and fundamental-group equivalence; the elementary universal property of finite-rank free profinite groups.",
  "basis":"Frozen finite-set gluing reconstruction, based-point normalization, inverse-system surjectivity and free-generator splitting; current proof then compared in full.",
  "note":"Every projection splits noncanonically. The four registered IDs include two paper hashes rather than an older VOL_III_D_SCHEMES index row.",
  "exposure":"Auxiliary statement read before frozen reconstruction; proof environment read only after freeze."
 },
 "proposition-explicit-normal-goldman-domain":{
  "status":"proved",
  "scope":"For every field k, B=intersection(k+m_ab) is a normal local domain with residue k and fraction field k(x,y), B[1/(xy)]=k(x,y), exactly four primes, the stated quotient/localization DVRs, dimension2, and failure of complete integral closedness.",
  "sources":"Gilmer1966 Lemma3/Theorem1 pp278–279 for the Goldman terminology and Noetherian obstruction; Olberding1710.01774v1 Examples3.10 p13 and4.6 p17 for related pullbacks; HLOT2406.10966v1 Theorem1.2 p2/proof pp15–16 for the connected valuation-set method. None states this exact formula and spectrum.",
  "basis":"Frozen all-weight residue-coherence and endpoint proof, source comparison, and exact independent polynomial controls.",
  "note":"Current/public proof blocks agree. The root-check section has a different valid localization proof; exact block hashes recorded. The formula is credited to the predecessor AI statement.",
  "exposure":"The explicit formula and assertion were supplied before the frozen reconstruction; no predecessor proof had been seen."
 },
 "corollary-dimension-two-goldman-input":{
  "status":"proved",
  "scope":"A normal local two-dimensional Goldman domain with two distinct height-one primes gives, after strict henselization and prime-avoiding h in the maximal ideal, the double counterexample including its finite-cover conclusions.",
  "sources":"Stacks04MG zero-dimensional affine spectra;06DI strict henselization; checked double and finite-cover propositions.",
  "basis":"Source-aware proof of zero-dimensional disconnected overlap and strict-henselization passage; frozen proof already covers the explicit four-prime specialization.",
  "note":"The older statement is explicitly conditional on the input ring and lacks fundamental groups; the current stronger theorem proves it. The separate explicit-ring proposition establishes one such input.",
  "exposure":"The general criterion was checked after reading its predecessor proof; only its explicit-ring specialization was in the freeze."
 }
}

records=[json.loads(s) for s in (W/"work/input_registration_cache/SOURCE_RECORDS.jsonl").read_text().splitlines()]
chosen=[x for x in records if x.get("row_id","").split(":")[-1] in labels]
byid={}
for x in chosen:byid.setdefault(x["row_id"],[]).append(x)
inventory_ids={x["row_id"] for x in csv.DictReader((R/"INVENTORY.tsv").open(),delimiter="\t")}
assert len(chosen)==47 and len(byid)==31 and set(byid)<=inventory_ids

def write(path,rows):
 with path.open("w",newline="") as f:
  q=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t")
  q.writeheader();q.writerows(format_rows(rows))

entries=[]
for rowid,variants in sorted(byid.items()):
 label=rowid.split(":")[-1];v=labels[label];scope=v["scope"]
 if rowid=="E:VOL_III_D_SCHEMES:lemma-nagata-fractions":
  scope="There is a HENSELIAN normal local domain R, nonzero d in its maximal ideal and a,b in Frac(R), with R[1/d]=Frac(R), ab=d, and a,a^-1,b,b^-1 all outside R. The added faithful-flat henselization argument proves this exact stronger scope."
 if rowid=="E:VOL_III_D_SCHEMES:theorem-torsion-comparison-counterexample":
  scope="The older index asserts the normal integral qcqs Cartier-divisor H0 counterexample, H1 failure and split finite cyclic summands, with nonseparatedness and non-Noetherianity; it does not include the later pi1 conclusion."
 entries.append({
  "row_id":rowid,"label":label,"recommended_mathematical_status":v["status"],
  "checked_scope":scope,"proof_basis":v["basis"],
  "source_variant_count":len(variants),
  "source_locators":" ; ".join(p for x in variants for p in x.get("locators",[])),
  "human_sources":v["sources"],
  "credited_to":("Masayoshi Nagata; elementary endpoint specialization in predecessor AI manuscript, and current source-aware henselization extension" if v["status"]=="known, cited" else "Preceding VOL_III_D_SCHEMES AI manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; current reconstruction/check by the named worker; human inputs credited separately"),
  "version_note":v["note"],"exposure_boundary":v["exposure"],
  "independent_record":frozen,"comparison_record":review,
  "admission_state":"not admitted; whole-volume provenance, exact procedural review gates, printed proof and editorial checks pending",
  "checked_by":worker,"checked_at_utc":stamp
 })
write(D/"HENSELIAN_B_ENTRY_CHECKS.tsv",entries)

bindings=[]
for x in chosen:
 label=x["row_id"].split(":")[-1];v=labels[label]
 clean=x.get("library_variant",{}).get("statement","")
 bindings.append({
  "row_id":x["row_id"],"source_kind":x["source_kind"],
  "source_locators":" ; ".join(x.get("locators",[])),
  "input_raw_statement_sha256":x.get("raw_text_sha256",""),
  "cleaned_library_statement_sha256":hashlib.sha256(clean.encode()).hexdigest() if clean else "",
  "checked_statement_relation":v["note"],
  "scope_verdict":v["status"],"exposure_boundary":v["exposure"],
  "proof_verification_boundary":"Only specified current, byte-matched and explicitly diff-checked blocks; older Nagata scope proved in comparison section4. No blanket certification of other proof variants.",
  "review_record":review,"checked_by":worker,"checked_at_utc":stamp
 })
write(D/"HENSELIAN_B_VARIANT_BINDINGS.tsv",bindings)

receipts=[
 {"source":"Grothendieck–Dieudonné EGA IV fourth part1967","url":"https://www.numdam.org/item/PMIHES_1967__32__5_0.pdf","local":"work/henselian_review/EGAIV4_1967.pdf","place":"Proposition18.5.15 and Remark18.5.16(i), printed p134, PDFpage133; Definition18.5.5 and Proposition18.5.4(a) in supplied French text","read":"Original printed p134 visually read, including exact question and preceding short proof; definition and finite-clopen condition read in the supplied French edition. No claim of reading all of section18.5.","role":"finite-cover question"},
 {"source":"Kęstutis Česnavičius, MathOverflow149231,18November2013","url":"https://mathoverflow.net/questions/149231/henselian-couples-and-finite-etale-morphisms","api_url":"https://api.stackexchange.com/2.3/questions/149231?site=mathoverflow&filter=withbody","local":"work/henselian_review/Cesnavicius2013_MO149231_API.json","place":"Original question body and authorship/date metadata","read":"Question read from original StackExchange API body; answers appeared in retrieved page text but are not proof inputs or claimed as independently verified original-answer readings","role":"finite-cover question restated"},
 {"source":"Masayoshi Nagata1952","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26B873ADB5B5E081DD6735B161E34A0E/S0027763000022959a.pdf/on_krulls_conjecture_concerning_valuation_rings.pdf","local":"work/henselian_review/Nagata1952.pdf","place":"Theorem1 and its argument, pp29–31","read":"Original PDF text and original page images read; central proof superseded by1955 correction","role":"key known construction in first route"},
 {"source":"Masayoshi Nagata1955","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3A684A6F79F93EFBE72D607DE61F4AB/S0027763000023436a.pdf/div-class-title-corrections-to-my-paper-on-krull-s-conjecture-concerning-valuation-rings-div.pdf","local":"work/henselian_review/Nagata1955.pdf","place":"Entire correction, pp209–212; LemmasA–B and corrected theorem argument","read":"All four original page images read, alongside extracted text; local printed-sign issues recorded in comparison section9","role":"essential correction of the key known construction"},
 {"source":"Robert W. Gilmer Jr1966","url":"https://msp.org/pjm/1966/19-2/pjm-v19-n2-p10-s.pdf","local":"work/henselian_review/Gilmer1966.pdf","place":"Lemma3 and Theorem1, pp278–279; PDFpages5–6","read":"Statements and entire printed proofs read; the Noetherian clause of Theorem1 cites an earlier theorem, not directly reread here","role":"Goldman-domain condition and related obstruction"},
 {"source":"Bruce Olberding arXiv1710.01774v1,4Oct2017","url":"https://arxiv.org/pdf/1710.01774v1","local":"work/henselian_review/Olberding2017.pdf","place":"Example3.10 p13; Example4.6 p17","read":"Both complete examples in original PDF and supplied TeX; no assertion that their earlier cited valuation theorems were recursively re-proved","role":"nearest inspected pullback examples"},
 {"source":"Heinzer–Loper–Olberding–Toeniskoetter arXiv2406.10966v1,16Jun2024","url":"https://arxiv.org/pdf/2406.10966v1","local":"work/henselian_review/HLOT2024.pdf","place":"Theorem1.2 p2 and proof pp15–16; immediate support in sections3–4","read":"Main statement in original PDF; main proof and sections3–4 route in supplied arXiv TeX. Underlying references cited by that paper not all reopened.","role":"nearest inspected connected-intersection method, not a direct theorem for the explicit ring"}
]
for x in receipts:
 x["sha256"]=hashlib.sha256((W/x["local"]).read_bytes()).hexdigest()
 x["checked_by"]=worker;x["checked_at_utc"]=stamp
for tag,place in [
 ("06DI","Lemma15.46.6"),("0DYD","Lemma15.11.9"),("09ZH","Lemma59.82.6"),
 ("03QO","Lemma59.55.1"),("0A50","Lemma59.50.1"),("04GK","Lemma10.153.7"),
 ("04MG","Lemma10.26.5"),("0AY8","Lemma37.53.6"),("035Q","Lemma29.55.5"),
 ("0817","Lemma28.23.13,especially part1"),("01Z0","Lemma32.4.7"),
 ("0BNB","Lemma58.5.5"),("0BNC","Definition58.6.1"),
 ("0BND","Theorem58.6.2"),("0BLY","Section95.6,Lemma95.6.1")]:
 depth={"0BNC":"Exact definition read; no proof attached to the definition",
        "0BLY":"Statement and printed one-sentence citation proof read; the source omits descent details"}.get(tag,
        "Exact statement and complete printed argument read; antecedent results not recursively all re-proved")
 receipts.append({"source":"Stacks Project","url":"https://stacks.math.columbia.edu/tag/"+tag,"place":place,"read":depth,"checked_by":worker,"checked_at_utc":stamp})

base=W/"inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2"
paths=[base/"papers/henselian/VOL_III_D_SCHEMES_papers_henselian.tex",
 W/"inputs/TOME_I_A/ours/E_IIID_04_HENSEL/src/paper.tex",
 base/"workbench/prepared/henselian/v1/VOL_III_D_SCHEMES_papers_henselian.tex",
 base/"research/stage2/root_checks/GOLDMAN_MANUSCRIPT_SECTION.tex"]
def block(t,label):
 p=t.find("\\label{"+label+"}")
 if p<0:return ""
 s=t.rfind("\\begin{",0,p);e=t.find("\\end{proof}",p)+len("\\end{proof}")
 return t[s:e]
version_proofs=[]
for p in paths:
 t=p.read_text();blocks={}
 for label in labels:
  if label=="theorem-torsion-comparison-counterexample":
   needle="\\begin{proof}[Proof of Theorem~B]";s=t.find(needle)
   b="" if s<0 else t[s:t.find("\\end{proof}",s)+len("\\end{proof}")]
  else:b=block(t,label)
  if b:blocks[label]=hashlib.sha256(b.encode()).hexdigest()
 version_proofs.append({"path":str(p.relative_to(W)),"whole_file_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"checked_blocks_sha256":blocks})
for label in labels:
 if label!="proposition-explicit-normal-goldman-domain":
  assert len({v["checked_blocks_sha256"][label] for v in version_proofs[:3]})==1
assert version_proofs[0]["checked_blocks_sha256"]["proposition-explicit-normal-goldman-domain"]=="ea5e4ba3a73f67c089b78d49beaa94082de508f5621ca79c87def29eed081cdd"
assert version_proofs[3]["checked_blocks_sha256"]["proposition-explicit-normal-goldman-domain"]=="40f87430e56c56ade5e1ca213082ed1d16d4e351b7cf6927579c6ce25bca44ca"
out={"recorded_at_utc":stamp,"worker":worker,"sources":receipts,
 "version_proofs":version_proofs,
 "current_public_entire_counterexample_section_sha256":"b49ab023c2e13c45170c26e21d35a4913067ce165c460d2f7dd15fb3dbe0509d",
 "entry_rows":len(entries),"variant_rows":len(bindings),
 "recommended_proved":sum(v["recommended_mathematical_status"]=="proved" for v in entries),
 "recommended_known_cited":sum(v["recommended_mathematical_status"]=="known, cited" for v in entries),
 "inventory_edited":False,"human_review":False,"proof_assistant_check":False,
 "strict_main_statement_only_blind_check":False,
 "source_aware_only_auxiliary_labels":["lemma-normal-overring-two-branches","corollary-dimension-two-goldman-input"],
 "computation_record":"records/HENSELIAN_B_COMPUTATION.json",
 "literature_search_record":"records/HENSELIAN_B_LITERATURE_SEARCH.json"}
(D/"HENSELIAN_B_SOURCE_RECEIPTS.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:out[k] for k in ["entry_rows","variant_rows","recommended_proved","recommended_known_cited","inventory_edited"]},indent=2))
