"""Prepare the seventh chapter for the shared build, when explicitly run by root.

This file is prepared separately from execution.  It adds only the approved
source annotations, front matter, chapter input and bibliography.  It never
changes the inventory or an admission verdict.  Usage:
  python code/prepare_profinite_master.py EXPECTED_CHAPTER_SHA256
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict
import csv
import io
import hashlib
import json
import os
import re
import shutil
import sys
import fitz

csv.field_size_limit(10 ** 9)

R = Path(__file__).resolve().parents[1]
W = R.parent / "work_analysis/profinite_chapter"
C = R / "chapters/07_profinite.tex"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def clean(text):
    return "".join(line for line in text.splitlines(keepends=True)
                   if not line.lstrip().startswith(r"\resultid{"))


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def atomic_write(path, text):
    temporary = path.with_name(path.name + ".profinite-tmp")
    temporary.write_text(text)
    os.replace(temporary, path)


def main():
    assert len(sys.argv) == 2, "Pass the explicitly reviewed chapter SHA256."
    expected = sys.argv[1]
    assert sha(C) == expected, "The chapter changed after the requested freeze."
    receipt = R / "records/PROFINITE_MASTER_ASSEMBLY.json"
    assert not receipt.exists(), "Master-assembly receipts are immutable."
    assert (R / "records/CONVOLUTION_ADMISSION_RECEIPT.json").is_file()
    history = W / "pre_chapter7_build"
    assert not history.exists(), "Preserve the original approved build snapshot."
    candidate_path = W / "CHAPTER_CANDIDATE_RECEIPT.json"
    candidate = json.loads(candidate_path.read_text())
    assert candidate["chapter_sha256"] == expected
    assert candidate["formal_count"] == 26 and candidate["candidate_row_count"] == 90
    for name, expected_hash in candidate["files"].items():
        assert sha(W / name) == expected_hash, name
    chapter_old = C.read_text()
    mathematical_hash = digest(clean(chapter_old))
    assert mathematical_hash == candidate["chapter_mathematical_sha256"]
    assert r"\resultid{" not in chapter_old
    formal = json.loads((W / "CHAPTER_PRINTED_STATEMENTS.json").read_text())
    labels = {item["label"] for item in formal}
    assert len(labels) == 26
    library = rows(W / "CHAPTER_LIBRARY_LINK_CANDIDATES.tsv")
    integration = rows(W / "CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv")
    library_by_label = defaultdict(list)
    integration_by_label = defaultdict(list)
    for item in library:
        assert item["label"] in labels
        assert item["url"].startswith("https://kokunoyumeto.github.io/results-library/")
        part = (item["url"].replace("#", r"\#"), item["library_number"])
        if part not in library_by_label[item["label"]]:
            library_by_label[item["label"]].append(part)
    for item in integration:
        source_id = item["integration_id"]
        assert not any(character in source_id for character in "{}\r\n")
        for label in item["printed_labels"].split(";"):
            assert label in labels
            if source_id not in integration_by_label[label]:
                integration_by_label[label].append(source_id)
    chapter_new = chapter_old
    annotations = []
    for item in formal:
        label = item["label"]
        additions = []
        if integration_by_label[label]:
            additions.append(r"\resultid{" + "; ".join(
                r"AI-integrated Stacks \path{" + source_id + "}"
                for source_id in integration_by_label[label]) + "}")
        if library_by_label[label]:
            additions.append(r"\resultid{" + "; ".join(
                r"\href{" + url + "}{results library " + number + "}"
                for url, number in library_by_label[label]) + "}")
        if additions:
            marker = r"\label{" + label + "}"
            assert chapter_new.count(marker) == 1, label
            start = chapter_new.index(marker)
            line_end = chapter_new.index("\n", start)
            chapter_new = (chapter_new[:line_end + 1] + "\n".join(additions) + "\n"
                           + chapter_new[line_end + 1:])
            annotations.append({"label": label, "lines": additions,
                                "library_links": len(library_by_label[label]),
                                "integration_links": len(integration_by_label[label])})
    assert clean(chapter_new) == clean(chapter_old)
    assert sum(item["library_links"] for item in annotations) == candidate["library_links"]
    assert sum(item["integration_links"] for item in annotations) == candidate["integration_label_links"]

    master = R / "TOME.tex"
    master_old = master.read_text()
    assert r"\input{chapters/07_profinite}" not in master_old
    assert master_old.count(r"\input{chapters/06_convolution}") == 1
    paragraph = r"""
Chapter~\ref{ch:profinite} treats Grothendieck's product-one systems and elementary-operation questions in cote~85. Nielsen's generation and inner-kernel results, as presented by Satoh, and Gasch\"utz lifting with Roquette's proof, as presented by Lubotzky, supply the discrete and profinite maps. Roman'kov's theorem and Haran--Jarden--Pop's coset argument give the continuum indices. Jones, McCullough, Mason and Tamagawa provide the exact operation-group, tetrahedral, level-three and center-free comparisons. The earlier AI-produced operations paper, contributed by Floris Alderliefste, retains its finite witness and tetrahedral-image credit. The chapter prints both explicit tetrahedral proofs and the corrected universal targets.
"""
    marker = r"\section*{Authorship and checking}"
    assert master_old.count(marker) == 1
    master_new = master_old.replace(marker, paragraph + "\n" + marker, 1)
    findings = r"""
\item Theorem~\ref{thm:prof-index}, with its completion on page~\pageref{thm:prof-index:proof}, gives both continuum indices and the explicit matrix group of order \(256\) with two generating pairs separated by the elementary invariant. The full profinite automorphism action joins those pairs through the proved lifting map.
\item Theorem~\ref{thm:prof-A4}, with proofs on pages~\pageref{thm:prof-A4:proof} and~\pageref{thm:prof-A4:second-proof}, determines the complete tetrahedral images through the common quotient, the augmentation module and the explicit affine conjugation. The second proof uses the Fourier map and the stabilizer of the commutator orbit.
\item Propositions~\ref{prop:prof-relation}, \ref{prop:prof-six} and~\ref{prop:prof-presentation}, with proofs on pages~\pageref{prop:prof-relation:proof}, \pageref{prop:prof-six:proof} and~\pageref{prop:prof-presentation:proof}, give the nontrivial universal kernel words, the exact three commuting pairs, and the corrected targets \(\mathcal P\twoheadrightarrow N\) and \(\mathcal P\rtimes S_3\twoheadrightarrow E\). The bare power image has index \(6\), detected by reduction modulo \(2\).
"""
    marker = r"\end{itemize}" + "\n" + r"\tableofcontents"
    assert master_new.count(marker) == 1
    master_new = master_new.replace(marker, findings + marker, 1)
    master_new = master_new.replace(r"\input{chapters/06_convolution}",
                                    r"\input{chapters/06_convolution}" + "\n"
                                    + r"\input{chapters/07_profinite}", 1)
    bib = R / "TOME_references.bib"
    bib_old = bib.read_text()
    addition = (W / "CHAPTER_REFERENCES.bib").read_text()
    keys = re.findall(r"@\w+\{([^,]+),", addition)
    assert len(keys) == len(set(keys)) == 11
    assert not set(keys).intersection(re.findall(r"@\w+\{([^,]+),", bib_old))
    assert addition.count("Verified:") == 11
    bib_new = bib_old.rstrip() + "\n\n" + addition
    his = R / "HIS_PASSAGES.tsv"
    his_old = his.read_bytes()
    assert his_old.endswith(b"\n")
    old_his = rows(his)
    new_his = rows(W / "CHAPTER_HIS_PASSAGE_CANDIDATES.tsv")
    assert len(new_his) == 2
    assert not {row["id"] for row in old_his}.intersection(row["id"] for row in new_his)
    assert all(r"\hispassage{" + row["id"] + "}" in chapter_new for row in new_his)
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=list(old_his[0]), delimiter="\t", lineterminator="\n")
    writer.writerows(new_his)
    his_new = his_old + output.getvalue().encode()
    alias_path = R / "records/CONVOLUTION_LIBRARY_ALIAS_CORRECTION.json"
    alias = json.loads(alias_path.read_text())
    assert alias["applied"] is True and alias["links_added"] == 23
    assert sha(R / "chapters/06_convolution.tex") == alias["chapter_after_sha256"]
    prior_admission = json.loads((R / "records/CONVOLUTION_ADMISSION_RECEIPT.json").read_text())
    old_visual = json.loads((R / "records/build/VISUAL_REVIEW.json").read_text())
    image_records = {}
    for stem in ("TOME", "TOME_WITH_HIS_TEXT"):
        assert sha(R / (stem + ".pdf")) == old_visual["pdfs"][stem]["sha256"]
        assert sha(R / (stem + ".pdf")) != prior_admission["pdfs"][stem]["pdf_sha256"], "Chapter6 annotation rebuild has not been bound."
        document = fitz.open(R / (stem + ".pdf"))
        assert old_visual["pdfs"][stem]["inspected_pdf_pages"] == list(range(1, len(document) + 1))
        pages = []
        for number, page in enumerate(document, 1):
            pix = page.get_pixmap(matrix=fitz.Matrix(1.3, 1.3), alpha=False)
            pages.append({"physical_page": number, "pixel_sha256": hashlib.sha256(pix.samples).hexdigest(),
                          "width": pix.width, "height": pix.height, "channels": pix.n})
        image_records[stem] = {"pdf_sha256": sha(R / (stem + ".pdf")), "pages": pages}
        document.close()

    # All content and prior-evidence assertions precede shared text mutations.
    history.mkdir()
    for stem in ("TOME", "TOME_WITH_HIS_TEXT"):
        for extension in ("pdf", "log", "aux", "bbl"):
            path = R / (stem + "." + extension)
            if path.exists():
                shutil.copyfile(path, history / path.name)
    for path in (R / "records/build").glob("*.json"):
        shutil.copyfile(path, history / path.name)
    for path in (C, master, bib, his, R / "LITERATURE.tsv"):
        if path.exists():
            shutil.copyfile(path, history / path.name)
    (history / "APPROVED_PAGE_PIXELS.json").write_text(json.dumps({
        "at": datetime.now(timezone.utc).isoformat(), "render_scale": 1.3,
        "previous_visual_review_sha256": sha(history / "VISUAL_REVIEW.json"),
        "scope": "Pixel hashes bind the previously inspected six-chapter PDFs. This computation does not claim another visual read.",
        "pdfs": image_records}, indent=2) + "\n")
    literature = R / "LITERATURE.tsv"
    literature_old = literature.read_text() if literature.exists() else None
    try:
        atomic_write(C, chapter_new)
        atomic_write(master, master_new)
        atomic_write(bib, bib_new)
        his.write_bytes(his_new)
        support = R / "code/record_support.py"
        prefix = support.read_text().split("\nmetadata={}", 1)[0]
        exec(compile(prefix, str(support), "exec"), {"__file__": str(support)})
        record = {
            "at": datetime.now(timezone.utc).isoformat(),
            "who": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root",
            "chapter_before_sha256": expected, "chapter_sha256": sha(C),
            "mathematical_text_sha256": mathematical_hash,
            "annotation_identity": "Removing complete resultid lines reproduces the reviewed chapter byte for byte.",
            "annotations": annotations,
            "master_before_sha256": digest(master_old), "master_after_sha256": sha(master),
            "bibliography_before_sha256": digest(bib_old), "bibliography_after_sha256": sha(bib),
            "new_bibliography_keys": keys,
            "his_passages_added": new_his, "his_before_sha256": hashlib.sha256(his_old).hexdigest(),
            "his_after_sha256": sha(his), "prior_alias_correction_sha256": sha(alias_path),
            "candidate_receipt_before_annotation_sha256": sha(candidate_path),
            "approved_previous_page_hashes": str((history / "APPROVED_PAGE_PIXELS.json").relative_to(R.parent)),
            "status": "Seventh chapter assembled for the shared build. Mathematical, source, context, row and final PDF admission are separately required.",
            "inventory_mutated": False}
        atomic_write(receipt, json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    except Exception:
        atomic_write(C, chapter_old)
        atomic_write(master, master_old)
        atomic_write(bib, bib_old)
        his.write_bytes(his_old)
        if literature_old is not None:
            atomic_write(literature, literature_old)
        raise
    print(json.dumps({key: value for key, value in record.items() if key != "annotations"}, indent=2))


if __name__ == "__main__":
    main()
