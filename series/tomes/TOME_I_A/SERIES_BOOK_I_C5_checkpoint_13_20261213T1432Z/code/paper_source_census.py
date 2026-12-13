#!/usr/bin/env python3
"""Index current paper citation metadata without certifying inherited source claims.

Usage: python code/paper_source_census.py INPUT_TOME OUTPUT_TOME
Only active main paper TeX files and bibliography metadata are read. The output is
an index made in this run, not a copy of the input manuscripts or bibliographies.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


def enclosed(text: str, pos: int, left: str = "{", right: str = "}"):
    assert text[pos] == left
    depth, j = 1, pos + 1
    while j < len(text):
        if text[j] == "\\":
            j += 2
            continue
        if text[j] == left:
            depth += 1
        elif text[j] == right:
            depth -= 1
            if not depth:
                return text[pos + 1:j], j + 1
        j += 1
    raise ValueError(f"Unclosed {left!r} at {pos}")


def bib_entries(path: Path):
    text = re.sub(r"(?m)^\s*%.*$", "", path.read_text())
    entries, pos = {}, 0
    while (m := re.search(r"@([A-Za-z]+)\s*\{", text[pos:])):
        beg = pos + m.end() - 1
        content, pos = enclosed(text, beg)
        kind = m.group(1).lower()
        if kind in {"comment", "preamble", "string"} or "," not in content:
            continue
        key, body = content.split(",", 1)
        fields, at = {}, 0
        while (fm := re.search(r"([\w-]+)\s*=\s*", body[at:])):
            name, value_pos = fm.group(1).lower(), at + fm.end()
            if value_pos == len(body):
                break
            if body[value_pos] == "{":
                value, at = enclosed(body, value_pos)
            elif body[value_pos] == '"':
                end = value_pos + 1
                while end < len(body):
                    if body[end] == "\\":
                        end += 2
                        continue
                    if body[end] == '"':
                        break
                    end += 1
                value, at = body[value_pos + 1:end], end + 1
            else:
                end = body.find(",", value_pos)
                end = len(body) if end < 0 else end
                value, at = body[value_pos:end], end
            fields[name] = re.sub(r"\s+", " ", value.strip())
        fields["kind"] = kind
        fields["source"] = str(path)
        entries[key.strip()] = fields
    return entries


def inspection(paper: str, key: str):
    if paper == "meromorphic":
        return {
            "ega": "Inspected 20.1.3–4 and 21.2.9 in supplied French LaTeX; no facsimile collation",
            "kleiman": "Inspected original article pp. 203–206 online; PDF bytes unavailable locally",
            "le": "Inspected supplied cote 23 mathematical scans 045–047; no original-scan collation",
            "stacks": "Inspected Tags 01WZ, 01X2, 01X3, 02OV, 02OU, 01WR, 01WS and pinned 31.26.1/31.26.3",
        }.get(key, "Not inspected")
    if paper == "cohen":
        return {
            "HuaCote37": "Inspected Hexagon 2611.00125v3 §15, pp. 94–95; formal code not run",
            "BhattAlgebraization": "Inspected supplied Lemmas 4.2 and 4.11, with publisher-index comparison at p. 433; other cited scopes pending",
            "Stacks": "Inspected bounded-presentation ingredients 00O3, 00DV, 00DT, 0AME, 0315, and characteristic-zero ingredients 031J, 031K, 0320, 0321; other Cohen citations pending",
            "Tanimoto1984": "Inspected primary publisher text: p. 164 vocabulary and Proposition 1.2; p. 166 D-finite definition and Theorem 2.1 statement; Theorem 3.2 and complete printed proof pp. 170–171; other scopes pending",
            "EGAIVone": "Inspected supplied French 0_IV 19.3.4 and lemma/proofs, 19.6.1 and 19.6.5.1 statements/proofs, 21.9.3 statement/proof; other scopes pending; no fresh original-print collation",
        }.get(key, "Bibliographic metadata inspected; mathematical place not yet inspected in this run")
    if paper == "networks":
        return {
            "Ferrand2004": "Inspected complete primary author-hosted three-page February 2004 note, all printed proofs; Proposition 3 p. 3 and Noetherian-module paragraph p. 1",
            "Grothendieck42": "Inspected all six supplied French transcriptions, cote 42 scans 002–007 / folios 1–6; no original-scan collation",
            "HuaCote42": "Inspected public 2611.00125v3 §32 printed pp. 154–159 core statements and printed proofs, including arbitrary-base remark; formal code not run; cover title discrepancy recorded",
            "StacksProject": "Inspected 00LC, 0311, 02M3, 0587, 0310, 05BZ, 00EU, 00EW, 0BX1, 0541, 0542; other networks citations pending",
        }.get(key, "Bibliographic metadata inspected; mathematical place not yet inspected in this run")
    if paper == "diagrams":
        return {
            "Illusie1972VI": "Inspected supplied VI 5.4, 5.7(b), 8.1.1–8.1.7, 8.2.1–8.2.7, 8.3.1(iii), 8.4.1–8.4.3, 8.4.6–8.4.8.2 at exact recorded lines; bounded one-sided ordinary/mixed theorems already explicit; corrected French not newly facsimile-collated; earlier dependency trees not wholly verified",
            "SGA4VI": "Inspected supplied complete VI 7.4.1–7.4.3, lines 4583–4755, with printed Proposition 7.4.2 and supporting-lemma proof; no fresh original-scan collation",
            "BhattScholze2015": "Inspected replete definition and Proposition 3.3.6 with complete printed proof in supplied LaTeX, matched to primary author PDF; earlier left-completeness dependency not wholly reverified",
            "LaszloOlsson2008": "Inspected primary publication assumptions 2.1.2/2.1.7, Lemma 2.1.10 and full printed proof, 2.2.1–2.2.3 and full proof, Examples 2.2.4–2.2.6; exact flatness, coefficient and local-vanishing scope retained",
            "Stacks": "Inspected precise printed scopes 015Z, 064B, 070J, 0949, 07KC in supplied source and current primary 079P with full displayed proof; earlier dependencies and inherited additional tags not all newly verified",
        }.get(key, "Bibliographic metadata inspected; mathematical place not yet inspected in this run")
    if paper == "integer_valued":
        return {
            "Hua153": "Root inspected public 2611.00125v3 §35 pp.172–178: Theorem 35.6 states free epimorphism co-operations without scalar-injectivity assumption; no printed proof or formal replay; replaces inherited repository citation; see INTEGER_TENSOR_SOURCE_RECEIPTS.json",
            "Elliott2010": "Root inspected supplied arXiv source and published Theorem 4 pp.54–55 and Proposition 13 p.57; statements have no printed proofs there; no fresh claim for every other cited corollary",
            "Elliott2016Plethories": "Root inspected official arXiv withdrawal notice dated 10 June 2025; v3 PDF could not be opened and Theorem 7.11 was not newly inspected; no theorem used as a proof certificate",
            "Stacks": "Root inspected current 059M with complete displayed proof and 04VN statement (proof omitted); separate scoped receipts do not certify the entire inherited tag list",
        }.get(key, "Bibliographic metadata inspected; mathematical place not yet inspected by /root/sources; separate root scoped receipts may apply")
    if paper == "depth":
        return {
            "Eyral": "Inspected primary publication conventions, local basis results, Definition 2.1/Proposition 2.2/Theorem 2.4 pp.824–828, analytic application and complete first proof Section 4 pp.831–834; exact n>=1 and second-countable scope retained; upstream Hardt/Blakers–Massey proofs not recursively read",
            "SGA": "Inspected supplied annotated French XIII Section 6 lines 5120–5222, Definition 1, actual endpoint wording and Conjecture A/Hamm–Le note; no original-1968 collation; algebraic cofiniteness passages outside this pass",
            "HL": "Full original chapter not accessed; exact Example 3.1.3 and Theorem 3.1.4 attribution inspected through annotated SGA 2 only; no theorem-level scope equivalence or priority certificate claimed",
            "Petersen": "Inspected supplied main6.tex lines 124–237, cohomological local connectedness, Theorem 1.2 and complete printed Sections 2–3 comparison argument; upstream hypercover references remain inputs",
            "Hatcher": "Inspected UCT derivation/Theorem 3.2/finite Ext computation, Theorem 4.32 and printed proof, Example 2.42, Theorem 1.20 and printed proof, and Mayer–Vietoris chain construction at recorded lines; earlier dependency tree not wholly audited",
            "Milnor": "Inspected original-book indexed text: Theorem 5.2 statement p.45/proof pp.51–52; Lemma 8.4 and Theorem 8.5 proof pp.67–68; full Theorem 9.1 and Lemma 9.2/integral join and monodromy proof pp.71–75; no stable binary or fresh page-image collation",
            "Balagopalan": "Inspected primary 2018 lecture PDF text, slides 3 and 6 and exact ten facets; distinct inherited 2014 publication not directly read",
            "Earlier": "Current attached v3 topological mathematics read fully; two attached historical file variants reconciled by full diffs and exact identity of definitions, five statements and four proofs; no public-v4 status or algebraic-remark verdict transferred",
            "Hua": "Attached bibliography uses forbidden old repository citation; parent locating public Hexagon passage; this worker leaves final algebraic remark unadjudicated",
        }.get(key, "Bibliographic metadata inspected; mathematical place not newly inspected in this depth pass")
    if paper == "natural_bundles":
        return {
            "Cliff2017": "Root read arXiv v3 Lemma 5.1.3, Theorem 5.2.1 and Proposition 7.2.5 with printed proofs, exact algebraically closed characteristic-zero convention and Step 2 injectivity distinction; see NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json",
            "KMS1993": "Root read Sections 14.1–14.12 pp.138–143, fixed-order classification and natural-transformation proofs, vector case 14.8; smooth regularity retained; automatic-order original references not reopened",
            "NavarroNavarroTejero2018": "Root read supplied arXiv v1 Theorem 1.6 and Proposition 1.11 with full printed proofs; holomorphic and analytic-family regularity scope retained",
            "Frenkel2001": "Root read Sections 4.2 pp.18–19 and 6.1 pp.26–27, formal-coordinate torsor and associated connection; no whole vertex-algebra audit",
            "KatsyloTimashev2008": "Root read Section 1.1 definitions and manifold scope; finite-order association is a definition there, not arbitrary-scheme recognition",
            "ArchiveNaturalBundles": "Root visually read both original cote 23 scans 040–041 after full supplied transcriptions; fixed-order image question/cancelled recovery; writer identity unconfirmed",
            "EGAIVfour": "Root read original 16.1.2 transition paragraph p.6 visually and 16.3.1–2/16.3.7 pp.14–15 in text; kernel exponent error recorded; remaining citations separately scoped",
            "Stacks": "Root read full displayed statements/proofs at 054L, 0H93, 0H8Z, 0H90, 0245 and 023E, retaining explicit omitted checks/dependency limits; receipt import is not another source reading",
        }.get(key, "Bibliographic metadata inspected; this work's mathematical place not newly opened in the imported natural-bundles receipt set")
    if paper == "henselian":
        return {
            "Grothendieck66": "Inventory worker visually read original cote 66 scan 004, numbered p.3, all subject 21; see HENSELIAN_A_SOURCE_RECEIPTS.json",
            "SGA4": "Inventory worker visually read original XII Proposition 6.5(i) pp.103–104, footnote 6.7 p.111 and Remarks 6.13 pp.123–125; no full Proposition 6.5 proof claim",
            "Pippi2017": "Inventory worker read arXiv v1 Lemmas 7–8, Corollary 1/Theorem 3 and Remark 3 at exact recorded pages, including factorization/global-section arguments and diagram image",
            "HHW2024": "Inventory worker read published Definition 1.9, Corollaries 2.31/2.34 and printed proofs in PDF/TeX; original p.24 visually checked; Gabber/Giraud dependencies not directly reread",
            "HallRydh2023": "Inventory worker read arXiv 1606.08517v2 Propositions 5.2–5.4 and Definition 5.5 pp.18–19 with printed arguments; exact version retained",
            "Nagata1952": "Inventory worker read original Theorem 1 and argument pp.29–31 in text and page images; central argument superseded by the separately inspected 1955 correction",
            "Nagata1955": "Inventory worker read all four original correction pages 209–212, Lemmas A–B and corrected proof; printed-sign issues recorded in separate comparison",
            "Gilmer1966PseudoRadical": "Inventory worker read Lemma 3/Theorem 1 pp.278–279 and entire printed proofs; earlier theorem used for Noetherian clause not directly reread",
            "Olberding2017ValuationTopology": "Inventory worker read complete Examples 3.10/4.6 in original arXiv v1 PDF and supplied TeX; antecedent valuation results not recursively audited",
            "HeinzerLoperOlberdingToeniskoetter2024": "Inventory worker read arXiv v1 Theorem 1.2 and its proof with immediate Sections 3–4 support; related connected-intersection method, not a direct theorem for the supplied explicit ring",
            "Stacks": "Inventory worker recorded 11 A-place and 15 B-place readings, each with exact statement/proof/omission limits in HENSELIAN_A_SOURCE_RECEIPTS.json and HENSELIAN_B_SOURCE_RECEIPTS.json; 0F41 only statement and beginning of proof",
            "Previous": "Separate inventory-worker A/B entry and variant maps record exact current/historical proof comparisons; receipt import does not certify all paper assertions",
        }.get(key, "Bibliographic metadata inspected; mathematical place not read in the imported A/B receipt sets; no blanket source tier")
    if paper == "divided_powers":
        return {
            "Mao2024": "Inspected publisher Definition 3.53 and Example 3.54 p. 706, complete Section 3.5 pp. 714–718 including Proposition 3.98; pages 706/718 visually checked; earlier derived foundations not wholly reverified",
            "Quillen1968P26": "Visually inspected original scan pages 51, 52, 66, 67: Definition 8.4 and Theorem 10.3 with complete printed proof; no inspection of broader Proposition 8.13 locator",
            "Barr1974": "Inspected correct author-hosted Toposes without points, complete Section 4 pp. 275–278 including all page images; attached Barr1974_ is a different coalgebra paper, title checked only",
            "AvilesZapata2018": "Inspected complete supplied Section 1, lines 201–308, including four named Boolean principles; their proofs are not printed there",
            "SGA4II1972": "Inspected supplied V 1.7/1.7.1 and point-free continuation 8.2.7/8.2.8, statements and displayed proofs; no fresh facsimile collation; V 1.3.1 not inspected in this pass",
            "Stacks2026P26": "Inspected supplied 03EW, 05VD, 058G, 07H8–07H9 and current primary web 07GL, 07GM, 07H4–07H6; remaining relative-PD citations not covered by this pass",
        }.get(key, "Bibliographic metadata inspected; mathematical place not yet inspected in this run")
    return "Bibliographic metadata inspected; mathematical place not yet inspected in this run"


def main(inp: Path, out: Path):
    base = inp / "volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers"
    rows, stats = [], []
    citation_re = re.compile(r"\\cite\w*\*?((?:\[[^\]]*\]){0,2})\s*\{([^{}]+)\}", re.S)
    for folder in sorted(p for p in base.iterdir() if p.is_dir()):
        tex = list(folder.glob("VOL_III_D_SCHEMES_papers_*.tex"))
        if len(tex) != 1:
            raise ValueError(f"Expected one current TeX in {folder}, got {len(tex)}")
        path = tex[0]
        text = path.read_text()
        metadata, bibliography_files = {}, []
        for bib in sorted(folder.glob("*.bib")):
            bibliography_files.append(str(bib))
            metadata.update(bib_entries(bib))
        used, locators, cite_lines = Counter(), defaultdict(set), defaultdict(list)
        for match in citation_re.finditer(text):
            for key in match.group(2).split(","):
                key = key.strip()
                used[key] += 1
                note = re.sub(r"\s+", " ", match.group(1).strip())
                if note:
                    locators[key].add(note)
                cite_lines[key].append(text[:match.start()].count("\n") + 1)
        missing = sorted(set(used) - set(metadata))
        if missing:
            raise ValueError(f"Missing active bibliography metadata in {folder.name}: {missing}")
        for key in sorted(used):
            meta = metadata[key]
            author = meta.get("author", meta.get("editor", ""))
            ai = ("OpenMaths" in key or "OpenAI" in key or
                  key in {"Earlier", "Previous", "PaperXVIII", "prior", "formerCorr", "formerLift", "formerProj", "formerTor"})
            source_kind = "AI/project source identified by current manuscript metadata" if ai else "Source identity recorded; human/provenance classification must be checked at use"
            if "Hua" in key or (author and "Hua" in author):
                source_kind = "Michel Hua contribution; cite the public Hexagon version; do not treat AI-assisted exposition as classical antecedent"
            rows.append({
                "paper": folder.name,
                "citation_key": key,
                "authors_inherited": author,
                "title_inherited": meta.get("title", ""),
                "date_inherited": meta.get("year", ""),
                "url_inherited": meta.get("url", ""),
                "doi_inherited": meta.get("doi", ""),
                "eprint_inherited": meta.get("eprint", ""),
                "citation_occurrences": used[key],
                "cited_locators_inherited": " | ".join(sorted(locators[key])),
                "citation_lines": ",".join(map(str, cite_lines[key])),
                "source_kind_current": source_kind,
                "current_inspection_scope": inspection(folder.name, key),
                "access_tier": "Not assigned wholesale to a bibliography work",
                "main_tex": str(path),
                "metadata_file": meta["source"],
            })
        stats.append({
            "paper": folder.name,
            "main_tex": str(path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "active_citation_keys": len(used),
            "key_occurrences": sum(used.values()),
            "bibliography_files": bibliography_files,
            "unresolved_active_citation_keys": missing,
        })
    dest = out / "records"
    dest.mkdir(parents=True, exist_ok=True)
    with (dest / "PAPER_SOURCE_CENSUS.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    result = {"scope": "Current eleven papers: citation metadata, not full mathematical-source reading", "papers": stats, "rows": len(rows)}
    (dest / "PAPER_SOURCE_CENSUS.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"papers": len(stats), "paper_source_pairs": len(rows), "active_key_occurrences": sum(x['key_occurrences'] for x in stats), "unresolved_keys": sum(len(x['unresolved_active_citation_keys']) for x in stats)}))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
