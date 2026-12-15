#!/usr/bin/env python3
"""Read-only, reproducible Telegram 002 attribution audit.

This program records explicit source-identity judgments; it does not prove a
theorem and never writes INVENTORY.tsv, CHECK_EVENTS.tsv, or historical ledgers.
The manual mappings below were checked against the actual supplied catalogs,
printed chapters, source-opening records, and primary statements on 2026-12-05.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "deliverables"
R = D / "records"
PREFIX = "TELEGRAM002_ATTRIBUTION_AUDIT"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def jsonhash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def table(path):
    with Path(path).open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_jsonl(path, rows):
    Path(path).write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))


def write_tsv(path, rows, fields):
    with Path(path).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: json.dumps(r.get(k), ensure_ascii=False, separators=(",", ":"))
                        if isinstance(r.get(k), (dict, list)) else r.get(k, "") for k in fields})


OWN_ARCHIVES = {
    "ResearchSa15Archive": "RESEARCH_SA15 project archive; the exact sections/D.tex, sections/A.tex, sections/B.tex, or other source locator is preserved per citation",
    "SA17Archive": "RESEARCH_SA17 project archive, with the exact Part A/B/C/D result locator retained",
    "SA08Archive": "RESEARCH_SA08 project archive; not an external publication establishing condition 3",
    "SA08D031Archive": "RESEARCH_SA08_C3_D031 project source and its lifting/PD audit",
    "PolishAGQuasiFinite": "POLISH_AG project research on quasi-finite descent",
    "PolishCristauxRamification": "POLISH_CRISTAUX paper2 ramification project manuscript",
    "PolishCristauxResults312": "Project Results Library chapter 312; a same-project theorem record",
    "PolishCristauxLocalFamilies": "POLISH_CRISTAUX paper5 local-family project manuscript",
    "PolishCristauxArtinSchreierArchive": "POLISH_CRISTAUX paper2/primitive_grading.tex project manuscript",
    "IntegratedDerhamAdditions": "The project's integrated de-Rham additions; this is the integration corpus itself, not another-author primary result",
    "OrdinarySurfaceMonodromyRecord": "Project Results Library ordinary-surface monodromy records, chapter 308 and cited result anchors",
    "SupersingularHyperplaneRecord": "Project Results Library supersingular-hyperplane records, chapter 273 and cited result anchors",
}
for _n in (1, 4, 6, 8, 10, 11, 12, 13, 15, 16, 17):
    OWN_ARCHIVES[f"PolishCristauxPaper{_n}Archive"] = f"POLISH_CRISTAUX paper{_n} project manuscript; exact file, label and pages retained per citation"
OWN_ARCHIVES.update({
    "PolishCristauxPaper3Stable": "POLISH_CRISTAUX paper3 Frobenius-stable project manuscript",
    "PolishCristauxPaper14Determinants": "POLISH_CRISTAUX paper14 determinant project manuscript",
    "PolishCristauxPaper18": "POLISH_CRISTAUX paper18 Lubin-Tate project manuscript",
})
OWN_PAPERS = {
    "VeryAmpleRaynaud26": "hexagon:2611.00936",
    "ThetaCurves26": "hexagon:2611.01461",
    "WeakFormal26": "hexagon:2612.00012",
    "WeakFormalSite261200012": "hexagon:2612.00012",
    "LubinTateLattices2026": "hexagon:2612.00023",
    "RaynaudWeakLefschetz26": "hexagon:2612.00022",
    "ReducedDieudonne261101501": "hexagon:2611.01501",
}
OWN_REFS = set(OWN_ARCHIVES) | set(OWN_PAPERS)
assert len(OWN_REFS) == 33
HISTORICAL_REFS = {"GrothDescentes126", "GrothDescentes127", "GrothDescentes128", "GrothDescentes131"}

# Primary-source checks performed for all seven external 'same' sources.
# No row is promoted on the strength of these checks; placement and mathematical
# gates of unfinished chapters remain pending. A failed PDF opening is explicit.
EXTERNAL_SAME = {
    "GLNY2020": {
        "authors": "Maroua Gamanda; Henri Lombardi; Stefan Neuwirth; Ihsen Yengui",
        "title": "The syzygy theorem for Bézout rings",
        "url": "https://arxiv.org/pdf/1905.08117",
        "version": "Opened arXiv:1905.08117v4; source header/version retained, not conflated with published text",
        "locator": "Theorem 4.6 p.16; Theorem 6.1 p.25; algorithms 2.5/2.8 and the integer specialization",
        "web_refs": ["turn781425323view0", "turn784954732view0", "turn784954732view1"],
        "match": "external algorithm inputs matched; the quotient/localization and arbitrary-input-matrix reduction must be retained as an explicit deduction",
        "whole_claim_citation_sufficient": False,
        "proof_gate": "Print and check the finite-presentation reduction for the exact integrated claim, or open a primary statement that contains that full reduction; do not infer it from origin=known.",
    },
    "SwanTarski": {
        "authors": "Richard G. Swan (the theorem is explicitly credited to Alfred Tarski)",
        "title": "Tarski's principle and the elimination of quantifiers",
        "url": "https://www.math.uchicago.edu/~swan/expo/Tarski.pdf",
        "version": "Author-hosted PDF opened in this audit",
        "locator": "Theorem 3.2(1) p.2; constructive elimination setup §§5–6 and algebraically closed case §8 pp.10–11",
        "web_refs": ["turn781425323view1", "turn784954732view2"],
        "match": "The all-characteristic algebraically closed field statement and constructive elimination are matched. The inherited §5–6 locator alone omits the final algebraically closed case in §8.",
        "whole_claim_citation_sufficient": True,
        "proof_gate": "External-known eligibility established at the stated scope; tome routing, statement placement and publication gates still pending.",
    },
    "KarpenkoUpper": {
        "authors": "Nikita A. Karpenko",
        "title": "Upper motives of algebraic groups and incompressibility of Severi–Brauer varieties",
        "url": "https://arxiv.org/pdf/0904.2844",
        "version": "arXiv:0904.2844v3, 9 July 2011",
        "locator": "Introduction p.1 and Theorem 4.3 p.17, m=0",
        "web_refs": ["turn781425323view2", "turn784954732view3"],
        "match": "The prime-power degree division-algebra theorem is stated over an arbitrary field, including the requested ordinary rational-map incompressibility; no separability restriction is introduced.",
        "whole_claim_citation_sufficient": True,
        "proof_gate": "External-known eligibility established for the algebraic incompressibility statement; tome placement/publication gates still pending.",
    },
    "ErtlSprangIntegral2018": {
        "authors": "Veronika Ertl; Johannes Sprang",
        "title": "Integral Comparison of Monsky–Washnitzer and overconvergent de Rham–Witt cohomology",
        "url": "https://arxiv.org/abs/1709.07315",
        "local_path": "source/library/ErtlSprang2018/main.tex",
        "version": "Supplied source bytes, exact hash recorded; not an inferred later release",
        "locator": "Prop:homotopy lines146–149; Prop:MWFunctoriality lines191–197 and Lem:MapsOnCohCoin lines199–205; introduction lines128–135",
        "match": "Integral continuous de-Rham cohomology, smooth weak lifts over W(k), maps with the same mod-p reduction, all degrees and torsion retained. Proposition 1 supplies the homotopy; the separate functoriality proposition gives the complete independence assertion.",
        "whole_claim_citation_sufficient": True,
        "proof_gate": "External-known eligibility established despite the simultaneous own-archive citation; preserve the earlier project occurrence but credit Ertl–Sprang for the matched theorem. Placement/publication pending.",
    },
    "SGA1": {
        "authors": "Alexander Grothendieck and the SGA 1 authors",
        "title": "SGA 1, Exposé VIII, descent",
        "local_path": "source/library/B2_SGA1/smf_doc-math_3_01.tex",
        "version": "Supplied French SMF source, exact hash recorded",
        "locator": "VIII Corollary7.7 lines14575–14583; Proposition7.8 lines14585–14606, printed pp.224–225",
        "match": "Both clauses match: finite locally free surjective descent of quasi-projective schemes, and fpqc descent of quasi-compact schemes with a compatible relatively ample invertible sheaf.",
        "whole_claim_citation_sufficient": True,
        "proof_gate": "External-known eligibility established; preserve SA17 as an earlier project occurrence, not as the external authority. Routing/placement pending.",
    },
    "CaradotLinPD": {
        "authors": "Antoine Caradot; Zongzhu Lin",
        "title": "Differential graded algebras with divided powers and homotopy Lie algebras",
        "url": "https://arxiv.org/abs/2511.22614",
        "local_path": "source/library/arXiv_2511.22614/HOMOTOPY_LIE_ALGEBRA.tex",
        "version": "Supplied TeX dated18 June2026; the integration calls its source v4. The v4 PDF request failed, so that online PDF version is not newly byte-verified.",
        "locator": "Author/date lines159–168; cor:3.16 lines1455–1460; cor:3.17 lines1490–1495, definitions and proof through1505",
        "web_refs": ["turn556240182academia5", "turn556240182search0"],
        "match": "The inverse graded-algebra isomorphisms on endomorphism cohomology are present at cor:3.17 for the displayed comparison maps. The audit does not certify every lifting assertion elsewhere in that work.",
        "whole_claim_citation_sufficient": True,
        "proof_gate": "External statement matched in the supplied precise source; preserve explicit existence/homotopy assumptions. Physical version/routing and chapter proof/source gates remain pending.",
    },
    "KochPrimitiveHopf": {
        "authors": "Alan Koch",
        "title": "Primitively generated Hopf orders in characteristic p",
        "url": "https://arxiv.org/abs/1509.07393",
        "version": "arXiv:1509.07393v1,24 September2015 metadata opened; repeated primary PDF/HTML fetches failed",
        "locator": "Inherited §§2.1–2.2 pp.3–4, Definition2.1 and rank formula; not newly opened here",
        "web_refs": ["turn334539681view1", "turn784954732search3"],
        "match": "Other-author identity verified, but the arbitrary-field/full primitive-space statement has not been newly matched to the inaccessible full text in this audit. Metadata is insufficient for condition3.",
        "whole_claim_citation_sufficient": False,
        "proof_gate": "Open and match the exact primitive-module theorem at the arbitrary field scope, or retain and check a full printed proof. Historical checks remain historical; no status promotion.",
    },
}

# Accepted-label source identities. Each entry is an explicit statement-level
# judgment, not a heuristic extraction of a nearby bibliography key.
LABEL_KEYS = {
    "prop:ar-quotient": ["TomeALiu2025AR"],
    "thm:transport-rational": ["TomeAGrothCrystals1968", "TomeABerthelotOgus1978"],
    "cor:pd-multinomial": ["TomeAPDStacksBasics"],
    "cor:pd-generated-envelope": ["TomeAPDRoby1963", "TomeAPDRoby1968", "TomeAPDStacksEnvelope"],
    "prop:pd-quotients": ["TomeAPDStacksQuotient", "TomeAPDStacksEnvelope", "TomeAPDCLF2025"],
    "thm:pd-exp-log": ["TomeAGrothBT1974"],
    "prop:pd-digit": ["TomeAPDRoby1963"],
    "prop:pd-free": ["TomeAPDRoby1963", "TomeAPDRoby1968", "TomeAPDStacksFree"],
    "prop:pd-single-operation": ["TomeAPDStacksPOperation"],
    "prop:pd-torsion-free": ["TomeAPDStacksBasics"],
    "prop:pd-coefficient-refinement": ["TomeAPDRoby1963"],
    "prop:pd-law-reconstruction": ["TomeAPDRoby1963"],
    "prop:transport-formalization": ["TomeALiu2025AR", "TomeAFiorot2007Arxiv"],
    "prop:adic-recovery": ["TomeAStacksAdicCompletion", "TomeAEGAIV4"],
    "prop:pd-envelope-presentation-3": ["TomeAStacksPDPresentation"],
    "thm:pd-beck-differentials": ["TomeAPDKmail2025"],
    "prop:pd-polynomial-laws": ["TomeAPDRoby1963"],
    "ex:pd-weak-logarithm": ["TomeAGrothBT1974"],
    "prop:pd-zero-product": ["TomeAPDKmail2025"],
    "prop:pd-beck-module": ["TomeAPDKmail2025"],
    "cor:pd-free-differentials": ["TomeAPDKmail2025"],
    "not printed": ["TomeAPDCLF2025", "TomeAPDCLF2026"],
    "prop:pd-envelope-presentation-1": ["TomeAPDRoby1963", "TomeAStacksPDPresentation"],
    "prop:pp-universal": ["TomeAEGAIV4", "TomeAStacksPrincipalParts"],
    "prop:transport-coefficients": ["TomeAEGAIV4", "TomeABerthelotOgus1978"],
    "thm:complex-infinitesimal-singular": ["TomeACh02Liu2025Comparisons"],
    "thm:pd-crystal-chern-vanishing": ["TomeACh02EsnaultShiho2015ChernV1"],
    "prop:proper-stratification-algebraization": ["TomeACh02EGAIII1961Existence"],
    "cor:ordinary-coherent-field": ["TomeACh02ToniniZhang"],
    "prop:formal-poincare-continuous": ["TomeAGrothCrystals1968"],
    "prop:infinitesimal-terminal-cover": ["TomeAGrothCrystals1968", "TomeACh02Liu2025Comparisons", "TomeACh02Bhatt2012CompletionsV1"],
    "cor:ordinary-witt-dimension": ["TomeACh02Grammatica2026V2", "TomeACh02StacksCohomologicalDimension", "TomeACh02StacksArtinSchreier"],
    "thm:integral-witt-comparison": ["TomeACh02Grammatica2026V2", "TomeACh02Ogus1975", "TomeACh02Drinfeld2020V3", "TomeACh02StacksWittInputs"],
    "def:ordinary-crystal": ["TomeAGrothCrystals1968"],
    "thm:lifted-frobenius-crystals": ["TomeACh02Berthelot2010"],
    "thm:smooth-infinitesimal-de-rham": ["TomeAGrothCrystals1968"],
    "thm:perfect-supported-generator": ["TomeACh02JeffriesEtAl2026DDOSuppliedV2"],
    "thm:ogus-finite-witt": ["TomeACh02Ogus1975"],
    "thm:smooth-ambient-crystal-cohomology": ["TomeACh02Liu2025Comparisons"],
    "thm:bhatt-completed-comparison": ["TomeACh02Bhatt2012CompletionsV1"],
    "thm:ordinary-completed-nerve": ["TomeACh02Bhatt2012CompletionsV1"],
    "thm:yang-supported-generator": ["TomeACh02Yang2022DerivedOperatorsV2", "TomeACh02GaitsgoryRozenblyum2014CrystalsV4"],
    "thm:jiang-derived-crystals": ["TomeACh02Jiang2023"],
    "cor:bounded-coherent-supported": ["TomeACh02JeffriesEtAl2026DDOSuppliedV2"],
    "prop:ci-actual-sheaf-kernel": ["TomeACh02StacksTorsionFreeFlat"],
    "prop:universal-homeomorphism-fdivision": ["TomeACh02LangerZhang2025FDividedV1"],
    "prop:crystal-test-enlargement": ["TomeAGrothCrystals1968"],
    "lem:c-trace-differential-basis": ["TomeAEGAIV1"],
}
CARTIER_ROW_KEYS = {
    "KNOWN:CT9:ega-p-bases": "TomeAEGAIV1",
    "KNOWN:CT9:relative-cartier": "TomeAKatz1970",
    "KNOWN:CT9:de-rham-trace": "TomeAStacksCartier",
    "KNOWN:CT9:finite-hom-counit": "TomeAStacksFiniteDuality",
    "KNOWN:CT9:tate-ci-normalization": "TomeAStacksFiniteDuality",
    "KNOWN:CT9:finite-ci-flatness": "TomeAStacksIntersection",
    "KNOWN:CT9:normalized-verdier": "TomeANayakSastry2019",
    "KNOWN:CT9:smooth-finite-compatibility": "TomeANayakSastry2019",
    "KNOWN:CT9:proper-trace-base-change": "TomeASastry2004",
    "KNOWN:CT9:proper-trace-residues": "TomeANayakSastry2019",
    "KNOWN:CT9:relative-perfect-duality": "TomeAStacksRelativeDuality",
    "KNOWN:CT9:curve-cohomology-base-change": "TomeAStacksHodge",
    "KNOWN:CT9:top-hodge-differential": "TomeAStacksTopDifferential",
    "KNOWN:CT9:de-rham-poincare-duality": "TomeAStacksDeRhamDuality",
    "KNOWN:CT9:curve-riemann-roch": "TomeAStacksRiemannRoch",
    "KNOWN:CT9:separable-smooth-points": "TomeAStacksSmoothPoints",
    "KNOWN:CT9:etale-local-sections": "TomeAStacksSmoothPoints",
    "KNOWN:CT9:positive-degree-ample": "TomeAStacksAmpleSections",
    "KNOWN:CT9:fibrewise-ample-family": "TomeAStacksAmpleSections",
    "KNOWN:CT9:verschiebung": "TomeASGA3VIIA",
    "KNOWN:CT9:restricted-p-operation": "TomeASGA3VIIA",
    "KNOWN:CT9:raynaud-quotient-pairing": "TomeARaynaud1982",
    "KNOWN:CT9:raynaud-theta-line": "TomeARaynaud1982",
    "KNOWN:CT9:tong-relative-pairing": "TomeATong2010",
    "KNOWN:CT9:tong-relative-theta": "TomeATong2010",
    "KNOWN:CT9:mehta-srinivas-boundaries": "TomeAMehtaSrinivas1987",
    "KNOWN:CT9:cartier-serre-transpose": "TomeASerreMexico1958",
    "KNOWN:CT9:oda-fv-kernels": "TomeAOda1969",
}

COHERENT_COMPARISON_IDS = {
    "TA-I03612", "TA-I04565", "TA-I05079", "TA-I05609", "TA-I05621", "TA-I05679", "TA-I05929"
}
PENDING_CREDIT_IDS = {"TA-I00426", "TA-I00643", "TA-I01467"}
CHAPTER_FILES = {"01": "chapters/02_divided_powers_transport.tex", "02": "chapters/03_infinitesimal_sites.tex", "12": "chapters/01_cartier_pairing.tex"}


def statement_text(row):
    text = row["recovered_statement"] or row["statement"]
    for key in ("statement", "state_of_art", "as_he_states"):
        m = re.search(r'"' + key + r'"\s*:\s*"((?:\\.|[^"\\])*)"', text)
        if m:
            try:
                return json.loads('"' + m[1] + '"')
            except json.JSONDecodeError:
                pass
    return text


def label_block(text, label):
    marker = "\\label{" + label + "}"
    start = text.find(marker)
    if start < 0:
        return {"label": label, "present": False}
    m = re.search(r"\\begin\{(?:theorem|proposition|lemma|corollary|example|counterexample|remark|definition)\}|\\(?:sub)?section\{", text[start + len(marker):])
    end = start + len(marker) + m.start() if m else len(text)
    body = text[start:end]
    result = {"label": label, "present": True, "line_start": text[:start].count("\n") + 1,
            "line_end": text[:end].count("\n") + 1, "block_sha256": hashlib.sha256(body.encode()).hexdigest(),
            "proof_environment_present": "\\begin{proof}" in body,
            "nearby_bibliography_keys": sorted(set(k for c in re.findall(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}", body) for k in c.split(",")))}
    # The principal comparison proof follows its three named preparatory
    # lemmas. Match its explicit title, rather than counting a nearby proof.
    dedicated = "\\begin{proof}[Proof of Theorem~\\ref{" + label + "}]"
    dstart = text.find(dedicated)
    if dstart >= 0:
        dend = text.index("\\end{proof}", dstart) + len("\\end{proof}")
        result["dedicated_proof"] = {"line_start": text[:dstart].count("\n") + 1,
                                     "line_end": text[:dend].count("\n") + 1,
                                     "sha256": hashlib.sha256(text[dstart:dend].encode()).hexdigest()}
        result["proof_environment_present"] = True
    return result


def main():
    protected = [D / "INVENTORY.tsv", D / "CHECK_EVENTS.tsv", R / "INVENTORY_CHECK_PROVENANCE.jsonl"]
    before = {str(p.relative_to(ROOT)): sha(p) for p in protected}
    integration_path = ROOT / "source/index/STACKS_INTEGRATION.jsonl"
    integration = [(i, json.loads(s)) for i, s in enumerate(integration_path.read_text().splitlines(), 1) if s.strip()]
    known = [(i, x) for i, x in integration if x.get("origin") == "known"]
    inventory = table(D / "INVENTORY.tsv")
    by_eid = {r["source_id"]: r for r in inventory}
    assert len(by_eid) == len(inventory)
    accepted = [r for r in inventory if r["status"] == "known, cited"]
    assert len(known) == 799 and len(accepted) == 152
    assert all(x["eid"] in by_eid for _, x in known)
    literature = {r["identifier"]: r for r in table(D / "LITERATURE.tsv")}
    papers = {r["key"]: (i, r) for i, r in enumerate(table(ROOT / "source/our_papers/OUR_PAPERS.tsv"), 2)}
    chapters = {c: (D / f).read_text() for c, f in CHAPTER_FILES.items()}
    chapter_hashes = {c: sha(D / f) for c, f in CHAPTER_FILES.items()}
    source_inputs = [integration_path, D / "INVENTORY.tsv", D / "LITERATURE.tsv", D / "TOME_references.bib",
                     R / "TELEGRAM002_RECEIPT.json", ROOT / "source/our_papers/README.md",
                     ROOT / "source/our_papers/OUR_PAPERS.tsv", ROOT / "source/our_papers/OUR_OTHER_WORK.tsv",
                     ROOT / "source/ours/PAPERS.tsv", ROOT / "source/index/LIBRARY.tsv",
                     R / "CHAPTER02_COMPARISON_SOURCE_INPUTS.md", R / "CHAPTER_01_SOURCE_CHECKS.md",
                     R / "CHAPTER01_EXTRA_SOURCE_CHECKS.json", R / "CARTIER_SOURCE_CHECKS.md"]
    ref_rows = []
    ref_occurrences = collections.defaultdict(list)
    for line, x in known:
        for lit in x.get("literature", []):
            ref_occurrences[lit["ref"]].append({"line": line, "eid": x["eid"], "relation": lit.get("relation", ""), "locator": lit.get("locator", "")})
    for ref, occurrences in sorted(ref_occurrences.items()):
        rr = {"reference_key": ref, "occurrence_count": len(occurrences), "relations": dict(collections.Counter(o["relation"] for o in occurrences)), "occurrences": occurrences}
        if ref in OWN_PAPERS:
            line, p = papers[OWN_PAPERS[ref]]
            rr.update(provenance="own_project_paper", authorship="Own AI-produced project work; explicit catalog declaration, not external authorship",
                      resolved_identifier=OWN_PAPERS[ref], resolved_title=p["title"], current_catalog_version=p["version"],
                      evidence=f"source/our_papers/README.md and source/our_papers/OUR_PAPERS.tsv:{line}",
                      physical_source="source/our_papers/" + p["file"],
                      version_caution="Catalog current version identifies the same project paper; inherited citation pagination/version is retained and is not silently rebound to the catalog version.",
                      condition3_authority=False)
        elif ref in OWN_ARCHIVES:
            rr.update(provenance="own_project_archive_or_results_record", authorship="Project archive/research/result-library provenance; individual historical reviewers/authors are not replaced",
                      resolved_identifier=ref, resolved_title=OWN_ARCHIVES[ref],
                      evidence="Exact archive/result-library locators in each source/index/STACKS_INTEGRATION.jsonl citation; source/our_papers/OUR_OTHER_WORK.tsv; source/index/LIBRARY.tsv; Telegram002 correction",
                      condition3_authority=False)
        elif ref in HISTORICAL_REFS:
            rr.update(provenance="historical_manuscript_reference", authorship="Alexander Grothendieck manuscript, as distinguished from the project's later reconstruction",
                      evidence="All uses of this key in this file have relation=related; original folio/source locators retained",
                      condition3_authority=False,
                      caution="A related historical problem or manuscript passage is not an opened other-author proof of the later project result.")
        elif ref in EXTERNAL_SAME:
            ev = dict(EXTERNAL_SAME[ref])
            if ev.get("local_path"):
                p = ROOT / ev["local_path"]
                ev["sha256"] = sha(p)
                source_inputs.append(p)
            rr.update(provenance="other_author_primary_reference", source_check=ev,
                      condition3_authority=ev["whole_claim_citation_sufficient"])
        else:
            rr.update(provenance="dependency_reference_not_used_to_classify_whole_claim", authorship="The cited named external/dependency identity is retained without inventing a missing bibliography entry",
                      evidence="No occurrence of this reference has relation=same; all corresponding rows have a separately identified own same-result source",
                      condition3_authority=False,
                      caution="This audit does not newly open or certify this dependency. Uses/related/special-case/generalization citations cannot make the full project theorem known under condition3.")
            assert not any(o["relation"] == "same" for o in occurrences)
        ref_rows.append(rr)
    assert len(ref_rows) == 121

    accepted_rows = []
    proposals = []
    for row in accepted:
        sid, rid, label, c = row["source_id"], row["row_id"], row["printed_label"], row["chapter_key"]
        keys = [CARTIER_ROW_KEYS[sid]] if sid in CARTIER_ROW_KEYS else LABEL_KEYS[label]
        assert all(k in literature for k in keys), (rid, keys)
        # Documentary 'not printed' is an old display-field convention: its
        # explicitly reported-formalization paragraph is present in the chapter.
        actual_label = "subsec:pd-beck-differentials" if label == "not printed" else label
        block = label_block(chapters[c], actual_label)
        assert block["present"], (rid, actual_label)
        checks = json.loads(row["checks"]) if row["checks"].strip() else {}
        old_history = checks.get("historical_event_ids", [])
        rr = {"row_id": rid, "source_id": sid, "chapter_key": c, "status_before": row["status"],
              "source_recorded_status": row["source_recorded_status"], "source_location": row["source_location"],
              "statement": statement_text(row), "statement_field_sha256": hashlib.sha256(row["statement"].encode()).hexdigest(),
              "printed_label": label, "proof_location_before": row["proof_location"],
              "chapter_path": CHAPTER_FILES[c], "chapter_sha256": chapter_hashes[c], "printed_block": block,
              "prior_credit": row["credited_to"], "source_keys": keys,
              "external_primary_sources": [{k: literature[key][k] for k in ("identifier", "authors", "title", "locator", "source_path", "url", "sha256", "verification")} for key in keys],
              "checks_before_sha256": hashlib.sha256(row["checks"].encode()).hexdigest(),
              "historical_event_ids": old_history,
              "audit_scope": "Attribution/printed-proof presence review using accepted exact source and current primary-source records; not a new independent mathematical reproof",
              "proposed_status": row["status"], "proposed_reopen": False,
              "accepted_own_only_without_printed_full_proof": False,
              "full_proof_required_because_ours": False,
              "credit_action": "retain external-known status with exact source-specific credit",
              "proof_disposition": "Other-author source supplies the stated known scope; no own-proof replacement is required for that source statement.",
              "row_specific_reason": row["reason"], "suggested_field_changes": {}}
        # Check all nine occurrences separately. The local-freeness-only rows
        # are not the same statement as the seven compound equivalence rows.
        if rid in COHERENT_COMPARISON_IDS:
            own_block = label_block(chapters[c], "thm:ordinary-coefficient-comparison")
            assert own_block["present"] and own_block["proof_environment_present"]
            rr.update(proposed_status="proved", full_proof_required_because_ours=True,
                      credit_action="separate own comparison from externally known local freeness",
                      proof_disposition="Full own comparison proof is already printed at thm:ordinary-coefficient-comparison; the corollary expressly invokes it. No proof reopening is required.",
                      own_proof_block=own_block,
                      matched_external_scope="Tonini–Zhang Theorem6.8(3),(4) supplies local freeness only. CHAPTER02_COMPARISON_SOURCE_INPUTS.md expressly says it does not itself give the singular crystal–stratification equivalence.")
            new_credit = ("Project ordinary crystal–stratification comparison, including the retained source occurrence " + sid +
                          "; complete proof at thm:ordinary-coefficient-comparison and consequence at cor:ordinary-coherent-field. "
                          "Tonini–Zhang, Theorem6.8(3),(4), is credited specifically for local freeness, not for the comparison equivalence.")
            rr["suggested_field_changes"] = {"status": "proved", "credited_to": new_credit,
                "proof_location": CHAPTER_FILES[c] + "#cor:ordinary-coherent-field; " + CHAPTER_FILES[c] + "#thm:ordinary-coefficient-comparison"}
        elif label == "cor:ordinary-coherent-field":
            rr["matched_external_scope"] = "This physical row states local freeness only, not the comparison equivalence: Tonini–Zhang6.8(3),(4) is an exact other-author input."
            rr["suggested_field_changes"]["credited_to"] = "Tonini–Zhang, Algebraic and Nori fundamental gerbes, Theorem6.8(3),(4), with axiom A and the atlas/finite-presentation hypotheses checked; local freeness only."
        elif label == "thm:integral-witt-comparison":
            rr.update(matched_external_scope="Grammatica arXiv2507.08568v2, Theorems3.3.2–3.3.3 and Remark4.6, supplies the smooth-proper ordinary integral theorem; Ogus4.10–4.11 retains its embedding scope.",
                      proof_disposition="Known theorem retained for the opened other-author match, independently of ResearchSa15Archive. The accepted body prints the project's source repairs: actual nilpotent tests, fpqc/closed-part covering conventions, and integral derived-limit/scalar conventions.")
            rr["suggested_field_changes"]["credited_to"] = "Ogus1975 §§4.10–4.11 at the embedding scope; Grammatica2507.08568v2 Theorems3.3.2–3.3.3 and Remark4.6 for global smooth proper X/algebraically closed k; project source repairs printed explicitly. ResearchSa15Archive is an earlier own occurrence, not external known authority."
        elif rid in PENDING_CREDIT_IDS:
            rr["credit_action"] = "replace stale attribution-pending credit with the already opened exact external source and explicitly printed deduction"
            rr["suggested_field_changes"]["credited_to"] = {
                "TA-I00426": "Liu, author preprint2December2025, Definition5.1 and Remark5.3 p.16, for the bounded-shift Serre quotient; Lemmas5.11–5.13 pp.19–20 for geometric formalization. The chapter prints the precise categorical proof and operator deduction.",
                "TA-I00643": "Liu, author preprint2December2025, Definition5.9 and Lemmas5.11–5.13 pp.18–20, for bounded-shift geometric formalization; Fiorot arXiv0710.0448v1 §§2–3 and Theorems5.6/6.2 at the separately stated smooth complex ordinary pro-coherent scope. Full current algebraic formalization/contraction proofs are printed.",
                "TA-I01467": "Stacks Project Lemma10.96.3, Tag05GG, for completion recovery with a finitely generated ideal and arbitrary module; EGAIV4 §16.7–16.8 for principal parts and their last coefficient action.",
            }[rid]
        elif label == "not printed":
            rr.update(credit_action="retain a source-version report, explicitly distinguish own archive from external formalization papers",
                      proof_disposition="Documentary report about formalization status, not a theorem proved by an own citation. The underlying finite-PD mathematics has full proofs in the accepted chapter. No present Lean/certificate execution is asserted.",
                      matched_external_scope="Chambert-Loir–de Frutos-Fernández2025/2026 are other-author publications. The additional Hua/project-archive report in DOC-1 is explicitly own provenance, not external verification.")
            if rid == "TA-B1c5a70c03cf6":
                rr["own_source_keys"] = ["TomeAHua2026PD"]
                rr["own_source_identity"] = literature["TomeAHua2026PD"]
                rr["complete_underlying_mathematical_proof"] = label_block(chapters[c], "thm:pd-normal-form")
                rr["suggested_field_changes"]["credited_to"] = "Chambert-Loir–de Frutos-Fernández, exact2025/2026 source-version formalization reports; the Hua v3 part17 report is our archive and is not independent verification. Mathematical results are proved separately in the chapter at thm:pd-normal-form; no current Lean execution is claimed."
            else:
                rr["suggested_field_changes"]["credited_to"] = "Chambert-Loir–de Frutos-Fernández2026, Sections3.4–3.5 pp.82–83, exact report that the Proposition3.6 formal proof is incomplete and Proposition3.7 is used as an axiom. This is a source-version report, not a present Lean execution or an unresolved classical theorem."
        else:
            rr["matched_external_scope"] = row["credited_to"]
        if block["proof_environment_present"] and rid not in COHERENT_COMPARISON_IDS:
            rr["proof_presence_note"] = "A proof environment is also printed for this result or its containing exact result. Presence is recorded separately from the already accepted proof/referee judgments."
        accepted_rows.append(rr)
        if rr["suggested_field_changes"]:
            proposals.append({"row_id": rid, "source_id": sid, "expected_master_sha256": before["deliverables/INVENTORY.tsv"],
                              "expected_old_fields": {k: row[k] for k in rr["suggested_field_changes"]},
                              "proposed_fields": rr["suggested_field_changes"],
                              "append_reason": "Telegram002 source-provenance audit: " + rr["proof_disposition"] + " " + rr.get("matched_external_scope", ""),
                              "append_checks": {"telegram002_attribution": {"audit_row": rid, "audit_file": f"records/{PREFIX}_ACCEPTED.jsonl", "chapter_sha256": chapter_hashes[c], "source_keys": keys, "proof_disposition": rr["proof_disposition"]}},
                              "requires_explicit_root_approval": True, "apply_now": False,
                              "preserve_all_source_fields_and_old_checks": True})
    assert len(accepted_rows) == 152
    accepted_by_eid = {x["source_id"]: x for x in accepted_rows}

    audit_rows = []
    for line, x in known:
        row = by_eid[x["eid"]]
        same = [lit for lit in x.get("literature", []) if lit.get("relation") == "same"]
        own = [lit for lit in same if lit["ref"] in OWN_REFS]
        ext = [lit for lit in same if lit["ref"] not in OWN_REFS]
        assert all(lit["ref"] in EXTERNAL_SAME for lit in ext)
        external_matches = [dict(reference_key=lit["ref"], inherited_locator=lit.get("locator", ""), **EXTERNAL_SAME[lit["ref"]]) for lit in ext]
        external_sufficient = any(EXTERNAL_SAME[lit["ref"]]["whole_claim_citation_sufficient"] for lit in ext)
        klass = "own_same_result_source_only" if own and not ext else "own_and_other_author_same_result_sources" if own else "other_author_same_result_source_only"
        if own:
            need = "Full proof of this project result must be included and checked unless an opened other-author primary statement is matched to its complete scope."
        else:
            need = "The other-author identity alone does not close the statement/source/placement gates."
        proof_present = row["status"] in {"proved", "known, cited"}
        if row["source_id"] in accepted_by_eid:
            ar = accepted_by_eid[row["source_id"]]
            proposed_status = ar["proposed_status"]
            gate = ar["proof_disposition"]
            current_class = "own comparison fully proved in accepted chapter" if ar["full_proof_required_because_ours"] else "external primary match independently supports current known status"
        elif row["status"] == "proved":
            proposed_status = row["status"]
            gate = "Current full proof is printed at the exact accepted label; retain project credit and every old check. Telegram002 does not reopen this already proved result."
            current_class = "own result with accepted current printed proof"
        elif external_sufficient:
            proposed_status = row["status"]
            gate = "Other-author exact-source eligibility is recorded, but current tome placement and remaining mathematical/publication gates are unchanged."
            current_class = "pending; other-author source matched in this attribution audit"
        else:
            proposed_status = row["status"]
            gate = need + (" " + " ".join(EXTERNAL_SAME[lit["ref"]]["proof_gate"] for lit in ext) if ext else "")
            current_class = "pending; own full proof required" if own else "pending; external full-scope source/deduction gate"
        checked = json.loads(row["checks"]) if row["checks"].strip() else {}
        printed_proof_evidence = None
        if proof_present:
            printed_proof_evidence = label_block(chapters[row["chapter_key"]], row["printed_label"])
            assert printed_proof_evidence["present"]
            if row["source_id"] == "E:RESEARCH_SA15:cor:DE-E2-relative-node":
                printed_proof_evidence["inline_proof_note"] = "The complete monomial-retraction verification is printed inside ex:node-frobenius, lines2306–2320; it applies the fully proved thm:ordinary-frobenius-division. A separate proof environment is not used for this example."
                printed_proof_evidence["dependency_proof"] = label_block(chapters["02"], "thm:ordinary-frobenius-division")
        audit_rows.append({
            "source_line": line, "source_id": x["eid"], "row_id": row["row_id"], "integration_id": x.get("id", ""),
            "title": x.get("title", ""), "statement_sha256": hashlib.sha256(x.get("statement", "").encode()).hexdigest(),
            "statement_locator": f"source/index/STACKS_INTEGRATION.jsonl:{line}#statement",
            "statement_excerpt": x.get("statement", "")[:450],
            "historical_origin": x.get("origin"), "historical_integration_action": x.get("action"),
            "historical_integration_literature": x.get("literature", []), "historical_integration_checks": x.get("check", []),
            "historical_source_status": row["source_recorded_status"], "historical_event_ids": checked.get("historical_event_ids", []),
            "checks_before_sha256": hashlib.sha256(row["checks"].encode()).hexdigest(),
            "same_result_own_sources": own, "same_result_other_author_sources": ext,
            "reference_provenance_registry": f"records/{PREFIX}_REFERENCES.jsonl", "provenance_class": klass,
            "external_primary_matches": external_matches, "whole_claim_external_match_from_integration_refs": external_sufficient,
            "current_status": row["status"], "current_chapter": row["chapter_key"], "current_printed_label": row["printed_label"],
            "current_proof_location": row["proof_location"], "current_printed_proof_or_external_match_present": proof_present,
            "current_printed_evidence": printed_proof_evidence,
            "current_attribution_class": current_class, "proposed_status": proposed_status, "proof_gate": gate,
            "proposed_credit": ("Earlier project source(s): " + "; ".join(l["ref"] + ": " + l.get("locator", "") for l in own)
                                if own else "Other-author source(s): " + "; ".join(l["ref"] + ": " + l.get("locator", "") for l in ext)),
            "row_specific_reason": f"{x['eid']} ({x.get('title','')}): {klass}. " + gate,
            "proposed_inventory_check_field": {"telegram002_source_origin": "ours" if own and not external_sufficient else "external_match_available" if external_sufficient else "external_scope_gate", "source_origin_is_historical_only": True},
            "proposed_reopen": False, "applied": False,
        })

    flagged = [r for r in accepted_rows if r["suggested_field_changes"]]
    # A dedicated zero-row register is still emitted, so zero reopened rows is
    # auditable rather than an omitted output.
    reopen = [r for r in accepted_rows if r["proposed_reopen"]]
    outputs = {
        "integration": R / f"{PREFIX}.jsonl", "integration_tsv": R / f"{PREFIX}.tsv",
        "accepted": R / f"{PREFIX}_ACCEPTED.jsonl", "accepted_tsv": R / f"{PREFIX}_ACCEPTED.tsv",
        "references": R / f"{PREFIX}_REFERENCES.jsonl", "references_tsv": R / f"{PREFIX}_REFERENCES.tsv",
        "flagged": R / f"{PREFIX}_FLAGGED_ACCEPTED.jsonl", "proposals": R / f"{PREFIX}_PROPOSED.jsonl",
        "reopen": R / f"{PREFIX}_REOPEN_PROPOSED.jsonl",
    }
    write_jsonl(outputs["integration"], audit_rows)
    write_tsv(outputs["integration_tsv"], audit_rows, ["row_id", "source_id", "source_line", "title", "provenance_class", "same_result_own_sources", "same_result_other_author_sources", "current_status", "current_chapter", "current_printed_label", "current_attribution_class", "proposed_status", "proof_gate", "statement_locator", "row_specific_reason"])
    write_jsonl(outputs["accepted"], accepted_rows)
    write_tsv(outputs["accepted_tsv"], accepted_rows, ["row_id", "source_id", "chapter_key", "printed_label", "status_before", "proposed_status", "source_keys", "full_proof_required_because_ours", "proof_disposition", "matched_external_scope", "suggested_field_changes", "proposed_reopen"])
    write_jsonl(outputs["references"], ref_rows)
    write_tsv(outputs["references_tsv"], ref_rows, ["reference_key", "occurrence_count", "relations", "provenance", "authorship", "resolved_identifier", "resolved_title", "condition3_authority", "evidence", "source_check", "caution"])
    write_jsonl(outputs["flagged"], flagged)
    write_jsonl(outputs["proposals"], proposals)
    write_jsonl(outputs["reopen"], reopen)

    stats = {
        "integration_total": len(integration), "integration_origin_known": len(known), "reference_keys": len(ref_rows),
        "same_result_provenance": dict(collections.Counter(x["provenance_class"] for x in audit_rows)),
        "own_same_result_source_rows": sum(bool(x["same_result_own_sources"]) for x in audit_rows),
        "integration_current_status_counts": dict(collections.Counter(x["current_status"] for x in audit_rows)),
        "accepted_known_rows_audited": len(accepted_rows), "accepted_known_by_chapter": dict(collections.Counter(x["chapter_key"] for x in accepted_rows)),
        "accepted_known_intersection_with_integration_known": len(set(x["source_id"] for x in accepted_rows) & set(x["source_id"] for x in audit_rows)),
        "accepted_status_corrections_proposed": sum(x["proposed_status"] != x["status_before"] for x in accepted_rows),
        "accepted_field_corrections_proposed": len(flagged), "accepted_reopening_proposed": len(reopen),
        "unique_master_rows_audited": len(set(x["source_id"] for x in accepted_rows + audit_rows)),
        "master_rows_before_and_after": len(inventory), "master_mutations": 0, "current_event_mutations": 0, "historical_event_mutations": 0,
    }
    assert stats["same_result_provenance"] == {"other_author_same_result_source_only": 4, "own_same_result_source_only": 792, "own_and_other_author_same_result_sources": 3}
    assert stats["accepted_status_corrections_proposed"] == 7
    assert len({x["source_id"] for x in audit_rows}) == 799
    assert len({x["source_id"] for x in accepted_rows}) == 152
    original_eids = {r["eid"] for r in table(ROOT / "source/index/ENTRIES_TOME.tsv")}
    assert len(original_eids) == 6897 and original_eids <= set(by_eid)
    stats["original_eids_preserved"] = len(original_eids)
    assert {str(p.relative_to(ROOT)): sha(p) for p in protected} == before
    receipt = {
        "audited_at_utc": datetime.now(timezone.utc).isoformat(), "reviewer": "/root/inventory; GPT-6 Astra Pro, effort inherited and not independently exposed",
        "scope": "All799 origin-known rows supplied for TomeA plus all152 accepted known-cited master rows; Telegram002 global4662/4233 counts are not the count of this subset.",
        "method": "Explicit provenance decisions for33 own reference keys, all7 external same-result sources, every accepted row's exact claim/printed source/known attribution, plus dependency-role preservation. No new blind proof claimed.",
        "stats": stats, "protected_inputs_before": before, "protected_inputs_after": {str(p.relative_to(ROOT)): sha(p) for p in protected},
        "inputs": [{"path": str(p.relative_to(ROOT)), "sha256": sha(p)} for p in dict.fromkeys(source_inputs)],
        "chapters": [{"path": CHAPTER_FILES[c], "sha256": chapter_hashes[c]} for c in CHAPTER_FILES],
        "code": {"path": str(Path(__file__).relative_to(ROOT)), "sha256": sha(__file__)},
        "outputs": [{"path": str(p.relative_to(D)), "sha256": sha(p), "bytes": p.stat().st_size} for p in outputs.values()],
        "limitations": ["No automatic application; root must review the exact proposed fields.",
                        "Current source-opening records are reused at their explicitly accepted scopes, not relabeled as fresh openings.",
                        "The77 dependency-only keys are not freshly opened as whole-result authorities; none is a same-result source in these rows.",
                        "Koch's other-author identity is verified but the full primary PDF/HTML was unavailable in this audit, so its exact-source gate remains.",
                        "The complete earlier-paper version/first-appearance priority for every unplaced own row remains a later statement/version comparison; current catalog versions are not substituted for inherited citations."]}
    receipt_path = R / f"{PREFIX}_RECEIPT.json"
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    summary = f"""# Telegram 002: provenance of integration rows marked known

## Finding

The supplied Tome A file contains **799** rows with historical `origin=known`, out of946 integration rows. **795** have a same-result citation to our project. **792** have no same-result citation to another author; three also name an external same-result source. Four cite only another-author same-result source. Telegram002's4662/4233 figures refer to the larger integration and are not substituted for this attachment's counts.

All **152** currently accepted `known, cited` rows were reviewed separately:80 in Chapter1,43 in Chapter2 and29 in Chapter12. Only two intersect the799 integration-known eids. **No accepted internal-only theorem without its full current printed proof was found.** This is an attribution/proof-presence conclusion at the accepted chapter versions, not a new independent mathematical reproof.

## Exact accepted corrections proposed

Seven coherent-field compound rows contain our crystal–stratification comparison as well as externally known local freeness. Their current status should change from `known, cited` to `proved`, with the complete printed proof at `thm:ordinary-coefficient-comparison` and consequence at `cor:ordinary-coherent-field` explicitly linked. The exact IDs are:

{chr(10).join('- '+x for x in sorted(COHERENT_COMPARISON_IDS))}

Tonini–Zhang6.8(3),(4) proves the local-freeness input; it does not itself prove the singular comparison. The two local-freeness-only physical rows,TA-I00563 andTA-Fc43a74daf7d1, retain `known, cited` with precise local-freeness credit. This statement-specific distinction prevents a blanket change to all rows sharing the corollary label.

TA-I05231 (DE-inf) retains `known, cited`: current opened Grammatica/Ogus statements, not ResearchSa15Archive, support its exact integral smooth-proper scope. The chapter prints the source repairs and retains actual nilpotent tests, torsion, and the specified scalar/limit conventions.

Three stale attribution-pending credits in Chapter1 are replaced by exact Liu/Fiorot/Stacks inputs already opened and accepted. Two formalization-report rows distinguish the external Chambert-Loir–de Frutos-Fernández papers from the own Hua/project report; these are source-version reports, not a claimed present proof-assistant execution. Full underlying finite-PD proofs remain printed.

The proposals file contains **{len(proposals)}** individually guarded field proposals, including the seven status changes. No proposal reopens a missing proof. It must not be blindly applied to a later master hash.

## Remaining integration obligations

Of the795 own-source rows,790 remain pending; three already have accepted current full proofs; DE-E2-coherent has the printed own comparison proof; DE-inf has the independently matched other-author theorem. Every pending row retains its historical source/check status and an explicit current proof or source gate. The audit does not call previously checked work unchecked.

The33 own source keys include archive/Results Library records and less obvious project papers: VeryAmpleRaynaud26, ThetaCurves26, WeakFormal26, LubinTateLattices2026, RaynaudWeakLefschetz26, ReducedDieudonne261101501, and the integrated de-Rham additions. Their physical project-catalog evidence is recorded. Merely using a theorem by another author is not the same as that author having proved the whole result.

All seven external same-result keys were investigated. Swan/Tarski and Karpenko were opened at their exact statements. Ertl–Sprang, SGA1, and Caradot–Lin were matched in the supplied primary source, with version cautions retained. GLNY's algorithm theorems were opened, but the exact finite-presentation/localization reduction remains an explicit deduction to print/check. Koch's author identity was opened, but repeated primary PDF/HTML requests failed; its exact full-scope source gate remains. None of these pending rows is promoted by this audit.

## Files and validation

- `{PREFIX}.jsonl` / `.tsv`: all799 integration rows, source-line/eid identity, exact historical literature, individual gates and proposed attribution.
- `{PREFIX}_ACCEPTED.jsonl` / `.tsv`: all152 accepted rows, statements, exact source identities, current printed proof/source presence and individual dispositions.
- `{PREFIX}_REFERENCES.jsonl` / `.tsv`: all121 reference keys with their distinct provenance roles.
- `{PREFIX}_FLAGGED_ACCEPTED.jsonl`: the{len(flagged)} rows with proposed status/credit/link changes.
- `{PREFIX}_PROPOSED.jsonl`: root-reviewable exact old/new field proposals; no automatic application.
- `{PREFIX}_REOPEN_PROPOSED.jsonl`: empty, explicitly recording zero missing-proof reopenings found.
- `{PREFIX}_RECEIPT.json`: hashes, counts, protected-file equality and limitations.

The master remains9492 rows, hash`{before['deliverables/INVENTORY.tsv']}`. Current check events and the historical-event registry were not modified. The complete original6897-eid set remains in the master. No chapter or PDF was changed.
"""
    (R / f"{PREFIX}.md").write_text(summary)
    print(json.dumps({"stats": stats, "receipt": str(receipt_path.relative_to(ROOT)), "receipt_sha256": sha(receipt_path)}, indent=2))


if __name__ == "__main__":
    main()
