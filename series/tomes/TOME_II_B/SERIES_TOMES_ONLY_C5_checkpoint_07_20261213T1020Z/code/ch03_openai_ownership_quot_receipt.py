#!/usr/bin/env python3
"""Pin ownership evidence and the proof-filtered F063 definitions packet."""
from pathlib import Path
import hashlib,json,datetime
BOOK=Path(__file__).resolve().parents[1];ROOT=BOOK.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base='https://raw.githubusercontent.com/openai/math/main/preprints/'
ks='A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/'
bl='Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/'
items=[
 ('repository authorship','tmp_sources/ch03_openai_math_README_20261205.md','https://raw.githubusercontent.com/openai/math/main/README.md','lines 3, 5–12 and 44–46; repository-wide authorship and qualification, not an individual model/check configuration'),
 ('KS title/author/date','tmp_sources/ch03_openai_ks20260910.tex',base+ks+'build/paper.tex','lines 12, 25–27: author OpenAI; 10 September 2026'),
 ('KS pinned PDF','tmp_sources/ch03_openai_ks20260910.pdf',base+ks+'paper.pdf','target/theorem statement scope recorded in CH03_REMAINING_STATEMENTS_ONLY.tsv; no complete target proof audit by inventory'),
 ('Bloch title/author/date','tmp_sources/ch03_openai_bloch20260924.tex',base+bl+'build/paper.tex','lines 17–18, 54–56: author OpenAI; 24 September 2026'),
 ('Bloch pinned PDF','tmp_sources/ch03_openai_bloch20260924.pdf',base+bl+'paper.pdf','first-page authorship and exact statements; formula pages identified by printed pagination'),
 ('F063 determinant setup','tmp_sources/ch03_openai_bloch_derived.tex',base+bl+'build/sections/derived.tex','3–13, 26–43, 245–252, 269–279 copied by definition scope into the authored supplement; adjacent proof exposure disclosed below'),
 ('F063 fixed setup','tmp_sources/ch03_openai_bloch_fixed.tex',base+bl+'build/sections/fixed.tex','11–15, 143–145, 275–281: divisor dimension, length constraint and fixed-product notation'),
 ('F063 output operator','tmp_sources/ch03_openai_bloch_relation.tex',base+bl+'build/sections/relation.tex','10–18, 22–42, 70–96, 101–124, 177–200, 590–598: setup and stated formulas; no derivation included in packet'),
 ('F063 middle definitions','tmp_sources/ch03_openai_bloch_rankone.tex',base+bl+'build/sections/rankone.tex','95–109, 240–245; numeric order setup separately identified at 217–223, no cancellation/evaluation transmitted'),
]
sources=[]
for role,name,url,scope in items:
 p=ROOT/name;sources.append(dict(role=role,path_outside_deliverable=name,sha256=sha(p),bytes=p.stat().st_size,url=url,opened_locator_or_limit=scope))
packet=BOOK/'records/research/CH03_F063_DEFINITIONS_ONLY.md'
receipt=dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 source_ownership='Own-model research-source class under telegram002: the official repository expressly identifies manuscripts as produced by an unnamed internal OpenAI model. The two main TeX files identify OpenAI as author. Neither manuscript is a matched other-author known-result source.',
 exact_model_configuration='Not individually disclosed for these two manuscripts. The repository-wide average/procedure is not an exact per-paper model, reasoning-effort or verification receipt and is not substituted for one.',
 status='Proposed own-source proof obligations, not mathematical admissions. Exact classical inputs cited inside them require their own opened/matched primary receipts.',
 web_retrieval_reference='turn231093491view0, official repository README lines 184–190 and 214–217; raw main-TeX web opens failed, direct original-file retrieval succeeded and is hash-pinned.',
 sources=sources,
 packet=dict(path=str(packet.relative_to(BOOK)),sha256=sha(packet),contains='Definitions, source formulas, variables and coefficient operator only; no simplification, cancellation, length elimination, blowup computation or evaluation of six/twelve.'),
 extractor_exposure='Inventory had previously read the local draft Quot proof prose. During this supplementary extraction it also encountered official relation.tex 1–205 and rankone.tex 225–290, plus derived/fixed setup and adjacent proof passages. No new blind derivation by inventory is claimed. The recipient receives only the filtered definitions packet.',
 mathematical_scope_limit='Finite coefficient arithmetic cannot establish the derived determinant theory, compatible virtual localization, Chow-valued universality, nonzero global diagonal coefficient or Bloch theorem.',
 program_sha256=sha(Path(__file__)),master_mutations=False)
p=BOOK/'records/CH03_OPENAI_OWNERSHIP_AND_F063_RECEIPT.json';p.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(p.relative_to(BOOK)),'receipt_sha256':sha(p),'packet_sha256':sha(packet)},indent=2))
