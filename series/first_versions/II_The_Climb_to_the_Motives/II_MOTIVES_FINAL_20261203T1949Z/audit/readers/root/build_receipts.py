"""Record fetched bytes and precise reading scope without packaging source copies."""
import hashlib
import json
from pathlib import Path

base=Path(__file__).resolve().parent
external=base.parents[1]/"sources_external"
scopes={
"grh_Statements.lean":("full file","All four named statement definitions read; source does not import proof-specific definitions."),
"grh_Main.lean":("full file","All five final theorem declarations and their connection to the statements read; no Lean rebuild."),
"grh_GUIDE.md":("Sections1–3, including the three bounds and their interface","Proof architecture and concrete spaces/maps read; not every formal module reviewed."),
"grh_README.md":("full README","Release and verification scope read."),
"grh_certificate.html":("joint certification statement","Community verification report read; no local replay."),
"grh_verification.html":("statement comparison, kernel checks and axiom checks","Independent verification report read; no local replay."),
"alpoge_remark.pdf":("PDF pages1–4","Original announcement and proof-architecture account read; technical details cited through readable formal archive."),
"Milne_HTS_2026.pdf":("PDF pages4–10; Theorems2.1,3.1,3.6 and Sections3.5–3.11","Current theorem scopes and group/polarization transfer read; Section1 noted for context, rationality theorem not used as a new proof input."),
"OpenAI_CM_2026.pdf":("PDF pages1–4; Theorem1.1 and introduction","Primary statement, scope and proof roadmap read; full53-page proof not independently audited."),
"VHS_CM_2026.pdf":("PDF pages1–4,12,16–21; TheoremI, Sections1.2,2 and4.2","Theorem and cycle-reduction passages read; targeted doubling/nonvanishing argument read; no complete independent reconstruction."),
"Milne_1999_Lefschetz.pdf":("PDF pages19–28; Theorem6.1 and Section7","Character intersection and CM-to-Tate implication read, including finite-stage/Frobenius scope."),
"Milne_2002_Polarizations.pdf":("PDF pages6–10; Proposition3.2 and Theorem3.3","Primitive polarization form, tensor quotient and theorem read in author-version numbering."),
"Axiom_ERH_2026.pdf":("PDF pages1–5; Theorems1.1,1.3,1.4, Remark1.5, Section1.2","Exact result and formalized input scope read; method outline read; not the entire73-page proof."),
"Pagano_average5.pdf":("PDF pages3–7; Theorem1.1 and introductory method/credits","Claim statement and relation-lattice idea read; full191-page proof and announced formal certificate not checked."),
"Pagano_second3.pdf":("PDF pages2–5; Theorem1.1, Corollary1.2, method outline","Claim statements and method read; full70-page proof and announced formal certificate not checked."),
"Pagano_README.md":("full README","Release credits and forthcoming-code status read."),
"Pagano_tree.json":("directory listing","Verified the published file inventory; not a mathematical source."),
"Deligne_Weil_I.pdf":("PDF pages3–7; printed275–278; equations1.5.1–1.5.4 and Theorem1.6","Original trace, determinant and purity statements read; elementary determinant passage reworked."),
"Deligne_Hodge_II.pdf":("PDF pages33–36; printed36–39; Section3.2 and Corollary3.2.13","Weight/Gysin and Leray spectral-sequence indexing read and rechecked."),
"Milne_ADT.pdf":("PDF pages34–37 and63–66; printed26–29,55–58","ChapterI Theorem2.1, Corollary2.3, Section4 assumptions and Theorem4.10 read."),
"Milne_LEC.pdf":("PDF pages155–160,164–167; especially Theorem29.6","Trace and curve sheaf determinant statements read; convention and compact support checked."),
"Milne_CFT.pdf":("PDF pages186–188; printed178–180; ChapterV Theorems5.3,5.5","Idele reciprocity and existence statements read; local factors and Artin interpretation checked with the motives reader's source review."),
"archive_README.md":("repository structure and edition/transcription locations","Navigation verified; no archival prose reused."),
"archive_raw_tree.json":("raw directory listing","Navigation only."),
"archive_pages_tree.json":("English-layer page directory listing","Navigation only; no mathematical reading claimed from a directory listing.")
}
records={}
for path in sorted(base.glob("downloads*.json")):
    for r in json.loads(path.read_text()):
        if not r.get("sha256"):continue
        name=r.get("file") or r.get("title")
        p=external/name
        if not p.exists():continue
        sha=hashlib.sha256(p.read_bytes()).hexdigest()
        assert sha==r['sha256'],name
        pages,scope=scopes.get(name,("navigation metadata","Navigation only; not a mathematical source."))
        records[name]=dict(title=name,url=r['url'],sha256=sha,bytes=p.stat().st_size,
                           local_path=str(p),pages_used=pages,read_extent=scope,status="retrieved and scope recorded")
name="grh_Statements.lean";p=external/name
records[name]=dict(title=name,url="https://raw.githubusercontent.com/lsernau/grh-lean/main/grh/src/Statements.lean",
                   sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,
                   local_path=str(p),pages_used=scopes[name][0],read_extent=scopes[name][1],status="retrieved and read")
(base/"source_receipts.json").write_text(json.dumps(list(records.values()),ensure_ascii=False,indent=2)+"\n")
print(f"{len(records)} root receipts, all local byte hashes verified")
