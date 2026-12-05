#!/usr/bin/env python3
"""Register the verified current bibliography, retaining exact TeX locators."""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fields(block):
    result = {}
    for m in re.finditer(r"\b([a-z]+)\s*=\s*\{", block):
        pos = m.end()
        depth = 1
        end = pos
        while end < len(block) and depth:
            if block[end] == "{" and (end == 0 or block[end-1] != "\\"):
                depth += 1
            elif block[end] == "}" and (end == 0 or block[end-1] != "\\"):
                depth -= 1
            end += 1
        result[m.group(1)] = re.sub(r"\s+", " ", block[pos:end-1]).strip()
    return result


def main():
    bib = (ROOT / "TOME_references.bib").read_text()
    starts = list(re.finditer(r"@\w+\{([^,]+),", bib))
    fetched = json.loads((ROOT / "records/EXTERNAL_FETCHES.json").read_text())
    identities = json.loads((ROOT / "records/CARTIER_OPENED_IDENTITIES.json").read_text())
    chapter1 = json.loads((ROOT / "records/CHAPTER_01_OPENED_IDENTITIES.json").read_text())
    extra = json.loads((ROOT / "records/CHAPTER01_EXTRA_SOURCE_CHECKS.json").read_text())
    attribution = []
    for manifest in ("fetches.json", "exp_bound_fetches.json"):
        path = ROOT.parent / "external_sources/presentation_attribution" / manifest
        if path.exists():
            for receipt in json.loads(path.read_text()):
                attribution.append({**receipt, "path": receipt.get("path", receipt.get("file", "")),
                                    "opening_scope_record": "records/CHAPTER01_PRESENTATION_ATTRIBUTION.md",
                                    "receipt_manifest": str(path.relative_to(ROOT.parent))})
    attribution_files = {x["path"]: x for x in attribution}
    local = identities["local_source_identities"]
    special = {"TomeAEGAIV1": "source/latex_sources/EGA_FR/source/ega0/ega0-21.tex",
               "TomeASGA3VIIA": "source/latex_sources/SGA3_EN/03_SGA3_EN_COMPLETE_READER.tex",
               "TomeAKatz1970": "source/library/Katz1970/Katz1970.txt"}
    chapter1_paths = {
        "TomeAPDRoby1963": "external_sources/pd_chapter/Roby1963.pdf",
        "TomeAPDRoby1968": "external_sources/pd_chapter/Roby1968.pdf",
        "TomeAPDKmail2025": "external_sources/pd_chapter/KmailKozakMiller2025v2.pdf",
        "TomeAPDCLF2025": "external_sources/pd_chapter/PD_formalization2025.pdf",
        "TomeAPDCLF2026": "external_sources/pd_chapter/PD_formalization2026.pdf",
        "TomeAEGAIV4": "source/latex_sources/EGA_FR/source/ega4/ega4-16-fr.tex",
        "TomeAGrothCrystals1968": "external_sources/pd_chapter/GrothCrystals1968.pdf",
        "TomeALiu2025AR": "external_sources/Chapter01_Liu2025Author.pdf",
        "TomeAFiorot2007Arxiv": "external_sources/Chapter01_FiorotArxiv2007.pdf",
        "TomeAStacksAdicCompletion": "external_sources/Chapter01_Stacks05GG.html",
        "TomeAStacksPDDetector": "external_sources/Stacks07LJ2026.html",
        "TomeAStacksPDPresentation": "external_sources/presentation_attribution/Stacks07HC.html",
        "TomeAStacksDiagonalImmersion": "external_sources/presentation_attribution/Stacks01KJ.html",
        "TomeAGrothBT1974": "external_sources/presentation_attribution/Grothendieck1974French.pdf",
    }
    chapter1_files = {x["path"]: x for x in chapter1["files"]}
    extra_files = {x["path"]: x for x in extra["source_file_snapshots"]}
    # These are actually opened web sources, not missing bibliographic checks.
    # A rendered/cached opening supplies no raw-file hash.
    web_only = {"TomeABerthelotOgus1978", "TomeAHua2026PD"}
    purpose = {
        "EGAIV1": "Finite differential bases over the Frobenius coefficient ring",
        "Katz1970": "Relative Cartier isomorphism and coordinate normalization",
        "SGA3VIIA": "Group-scheme Verschiebung and the restricted Lie p-operation",
        "Raynaud1982": "Classical quotient pairing and characteristic-two theta line",
        "MehtaSrinivas1987": "Geometric antecedent of the exact-form duality",
        "SerreMexico1958": "Cartier's transpose theorem with its original credit",
        "Oda1969": "Full de Rham Frobenius/Verschiebung kernels over perfect fields",
        "NayakSastry2019": "Ordered-residue normalization and proper/finite trace transitivity",
        "Sastry2004": "Normalized smooth duality and trace under arbitrary base change",
        "Tong2010": "Published alternation adjective corrected in characteristic two",
        "StacksCartier": "Trace on the de Rham complex for relative Frobenius",
        "StacksFiniteDuality": "Finite Hom counit and complete-intersection Tate map",
        "StacksIntersection": "Flatness of finite relative complete intersections",
        "StacksRelativeDuality": "Existence and perfection of proper smooth duality",
        "StacksHodge": "Relative curve Hodge modules and base change",
        "StacksTopDifferential": "Vanishing of the top relative Hodge differential",
        "StacksDeRhamDuality": "Perfect relative de Rham cup pairing",
        "StacksRiemannRoch": "Degree calculation and degree-one divisor obstruction",
        "StacksSmoothPoints": "Separable points and étale local sections",
        "StacksAmpleSections": "Affineness of complements of sections in a curve family",
        "PDStacksBasics": "PD axioms, torsion-free uniqueness, zero-product conditions and canonical powers on pA",
        "PDStacksFree": "Free divided-power polynomial algebra on arbitrary sets of variables",
        "PDStacksPOperation": "Existence and uniqueness from one prime operation over arbitrary p-local rings",
        "PDStacksQuotient": "The intersection criterion for descent of a PD ideal through an ordinary quotient",
        "PDStacksEnvelope": "Existence and universal property of a divided-power envelope",
        "StacksPDDetector": "Characteristic-two correction of the finite detector; later Dieudonne application excluded",
        "PDRoby1963": "Polynomial laws, arbitrary modules and scalar extension, direct sums and p-typical digit coefficients",
        "PDRoby1968": "Arbitrary-module construction of the free divided-power algebra",
        "PDKmail2025": "Exact arXiv-v2 Beck modules and ordinary differentials; three version-specific corrections",
        "PDCLF2025": "Published PD gluing and quotient infrastructure; source formalization claims only, no current Lean execution",
        "PDCLF2026": "Polynomial laws and universal PD algebra; distinction between established mathematics and unfinished formal proofs",
        "Hua2026PD": "Own research-archive finite coefficient rings and translated normal forms; no external independent-verification credit",
        "EGAIV4": "Two scalar actions, principal-parts differential operators, iterativity and rational transport; required supplied LaTeX editions",
        "BerthelotOgus1978": "Smooth arbitrary-module stratifications and rational integrable-connection equivalence",
        "GrothCrystals1968": "Appendix arbitrary-module stratification and integrable-connection equivalence",
        "StacksPrincipalParts": "Finite-order differential operators for arbitrary rings and modules",
        "StacksAdicCompletion": "Adic recovery for arbitrary rings/modules and a finitely generated ideal",
        "Liu2025AR": "Uniform bounded-shift AR category, Serre quotient and geometric formalization with precise stratification category",
        "Fiorot2007Arxiv": "Ordinary pro-coherent stratifications and bounded Q0-localized differential complexes over smooth finite-type C-schemes",
        "StacksPDPresentation": "Classical PD-envelope generator/linear-relation presentation; PE-1 module formulation and PE-3 powered annihilator specialization; PE-2 explicit prime-power reformulation is distinguished",
        "StacksDiagonalImmersion": "The relative diagonal is an immersion without separatedness; supports the sheaf-neighbourhood setup, not the cartesian pro-module comparison theorem",
        "GrothBT1974": "Classical pointwise terminating exponential/logarithm, the weaker weighted logarithm-only condition, and the characteristic-two truncated-Witt counterexample; not a citation for the full optimal exact-weight cutoff theorem",
    }
    rows = []
    source_records = []
    first_chapter_keys = set(re.findall(r"@\w+\{([^,]+),", (ROOT / "records/CHAPTER_01_REFERENCES.bib").read_text()))
    for i, m in enumerate(starts):
        key = m.group(1)
        f = fields(bib[m.end():starts[i+1].start() if i+1 < len(starts) else len(bib)])
        url = f.get("url", "")
        found = next((x for x in fetched if x.get("url") == url or
                      x.get("key") == key.removeprefix("TomeA")), {})
        sourcepath = special.get(key, found.get("local_path", ""))
        identity = next((x for x in local if x["path"] == sourcepath or
                         sourcepath.endswith(x["path"])), {}) if sourcepath else {}
        is_chapter1 = key in first_chapter_keys
        verification = "verified: opened and matched; see CARTIER_SOURCE_CHECKS.md and EXTERNAL_CT9_ATTRIBUTION.md"
        opened_records = []
        # A supplied-text path must carry that text's own hash, not the hash
        # of an independently fetched PDF found under the same bibliographic key.
        sha256 = (identity.get("sha256", "") if key in special
                  else found.get("sha256", identity.get("sha256", "")))
        if is_chapter1:
            verification = ("verified at the exact recorded scope: see CHAPTER_01_SOURCE_CHECKS.md, "
                            "CHAPTER_01_OPENED_IDENTITIES.json and CHAPTER01_EXTRA_SOURCE_CHECKS.json; "
                            "registration adds no new source-opening or whole-work proof check")
            sourcepath = chapter1_paths.get(key, "")
            identity = chapter1_files.get(sourcepath, extra_files.get(sourcepath, attribution_files.get(sourcepath, {})))
            sha256 = identity.get("sha256", "")
            if identity:
                opened_records.append(identity)
            if key == "TomeAEGAIV4":
                # The supplied LaTeX is the required primary edition. Preserve
                # both language identities and the separately disclosed earlier
                # PDF deviation; never silently substitute the fetched scan.
                opened_records.extend(chapter1_files[p] for p in [
                    "source/latex_sources/EGA_EN/tex/ega4/ega4-16.tex",
                    "external_sources/pd_chapter/EGAIV4.pdf"] if p in chapter1_files)
                verification += "; primary registered path is supplied French LaTeX; English match and earlier scan deviation are separately retained"
            if key == "TomeAStacksPDDetector":
                # The raw public formula was fetched and checked by the source
                # referee; retain that recorded receipt, not a new text hash.
                source_receipt = next((x for x in fetched if x.get("url") == url), {})
                if source_receipt:
                    sourcepath = source_receipt.get("local_path", sourcepath)
                    sha256 = source_receipt.get("sha256", "")
                    opened_records.append(source_receipt)
                else:
                    sourcepath = ""
            matching_web = [x for x in chapter1["web_openings"] if x.get("url", "").split("#")[0] == url.split("#")[0]]
            if key == "TomeAHua2026PD":
                matching_web = [x for x in chapter1["web_openings"] if x.get("source", "").startswith("Hexagon2611.00125v3")]
            opened_records.extend(matching_web)
            if key in web_only:
                sourcepath = ""
                sha256 = ""
                verification += "; primary cached/web source opened; raw bytes unavailable, so no file hash is claimed"
            elif not sha256:
                verification += "; web opening recorded without a raw-byte hash"
            if key == "TomeAFiorot2007Arxiv":
                verification += "; internal locators are the opened 2007 arXiv v1; 2011 publisher metadata alone was checked"
            if key in {"TomeAStacksPDPresentation", "TomeAStacksDiagonalImmersion", "TomeAGrothBT1974"}:
                verification += "; exact additional statement comparison and receipt: CHAPTER01_PRESENTATION_ATTRIBUTION.md; original source bytes checked against its retained SHA256"
                if key == "TomeAGrothBT1974":
                    verification += "; original French title and IV.1.2 pp68-69 / IV.1.3 Example3 pp70-71 visually opened; English translation locators retained separately"
                    translation = attribution_files.get("external_sources/presentation_attribution/Grothendieck1974PetersonEnglish.pdf")
                    if translation:
                        opened_records.append({**translation, "scope": "Supporting translation: Definitions4.1.6-9 p31, Example4.1.12 p32; not French pagination"})
            if key == "TomeAGrothCrystals1968":
                receipt = attribution_files.get("external_sources/presentation_attribution/Grothendieck1968.pdf")
                if receipt:
                    opened_records.append({**receipt, "scope": "Additional source opening: Sections6.2-6.3 pp345-348; see presentation attribution for the category and coefficient limits"})
            if key == "TomeAPDRoby1963":
                opened_records.append({"path": sourcepath, "sha256": sha256,
                                       "scope": "Additional opening: IV.1 pp265-267 coefficient formula, IV.4 pp270-271 every-endomorphism converse; Appendix I pp343-344 assumes a characteristic-p field",
                                       "record": "records/CHAPTER01_REMAINING_SOURCE_STATEMENTS.md"})
            if key == "TomeAHua2026PD":
                if f.get("author"):
                    raise ValueError("Own-archive citation must not gain a human-name author: " + key)
                verification += "; own archive, not external independent verification; neutral key retained under D008"
        if sha256 and sourcepath:
            disk_path = Path(sourcepath)
            if not disk_path.is_absolute():
                disk_path = ROOT.parent / disk_path
            if disk_path.is_file() and hashlib.sha256(disk_path.read_bytes()).hexdigest() != sha256:
                raise ValueError("Opened-source byte identity changed: " + sourcepath)
        if "Verified" not in f.get("note", ""):
            verification = "unverified; not permitted as a relied-upon source"
        rows.append(dict(identifier=key, authors=f.get("author", ""),
                         title=f.get("title", ""), date=f.get("year", ""),
                         locator=f.get("note", ""), used_at="Chapter 1" if is_chapter1 else "Chapter 12",
                         purpose=purpose.get(key.removeprefix("TomeA"), "Exact purpose requires a statement-specific registration"),
                         verification=verification, source_path=sourcepath,
                         url=url, sha256=sha256))
        source_records.append(dict(identifier=key, used_at=rows[-1]["used_at"],
                                   bibliographic_locator=f.get("note", ""),
                                   registered_source_path=sourcepath, registered_sha256=sha256,
                                   opening_scope_records=opened_records,
                                   source_record_files=(["records/CHAPTER_01_OPENED_IDENTITIES.json", "records/CHAPTER01_EXTRA_SOURCE_CHECKS.json", "records/CHAPTER01_PRESENTATION_ATTRIBUTION.md", "records/CHAPTER01_REMAINING_SOURCE_STATEMENTS.md"] if is_chapter1 else ["records/CARTIER_OPENED_IDENTITIES.json", "records/EXTERNAL_FETCHES.json"])))
    columns = ["identifier", "authors", "title", "date", "locator", "used_at",
               "purpose", "verification", "source_path", "url", "sha256"]
    with (ROOT / "LITERATURE.tsv").open("w", newline="") as stream:
        w = csv.DictWriter(stream, fieldnames=columns, delimiter="\t")
        w.writeheader(); w.writerows(rows)
    (ROOT / "records/LITERATURE_SOURCE_IDENTITIES.json").write_text(json.dumps({
        "scope": "Exact existing source-opening receipts; no new opening or proof check inferred by registration",
        "entries": source_records,
        "workflow_corrections": chapter1.get("workflow_corrections", []),
    }, ensure_ascii=False, indent=2) + "\n")
    print(f"Registered {len(rows)} works; no new source-opening claim was inferred.")


if __name__ == "__main__":
    main()
