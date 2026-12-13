#!/usr/bin/env python3
"""Build a documentary scope report from six complete supplied index excerpts."""
from pathlib import Path
import datetime
import hashlib
import json
import re

ROOT = Path("/workspace/scratch/5bf771930fc0/memory_recovery_20261206_1233/TOME_II_B")
OUT = ROOT / "records/source_audits/ch04_six_scope_20261206"
records = json.loads((OUT / "SIX_SOURCE_RECORDS_EXACT.json").read_text())
receipt = json.loads((OUT / "EXTRACTION_RECEIPT.json").read_text())

ASSESSMENTS = {
"IDX-00953": {
    "exact_scope": "An arbitrary unital ring, a finite complete orthogonal idempotent family, the displayed corner-sum grading, degree addition, and a converse for a 'compatible' grading.",
    "source_limits": [
        "The supplied statement does not define 'compatible' in its converse. A precise compatibility definition in a new theorem must be identified as a formulation of that clause, not quoted as supplied original words.",
        "No Lefschetz operator, hard-Lefschetz hypothesis or universal normalized representation is required by the supplied forward assertion.",
        "The idempotents are orthogonal; the source does not require each to be central in the whole ring.",
        "No fixed index range 0,...,2n is stated in this particular mathematical field."
    ],
    "faults_to_preserve": [
        "status_on_pages reports an uncertain displayed degree sign.",
        "prior_present_status retains a possible nu-minus-nu-prime reading as a scan alarm, not an adopted emendation.",
        "current_source_checks K16-01#10 explicitly contrasts modern degree addition with an erroneous difference retained in the transcription."
    ],
    "coverage_boundary": "A theorem assuming a prescribed corner grading does not by itself print the forward construction and compatible converse requested by this source statement."
},
"IDX-00963": {
    "exact_scope": "For an inverse w_i to L^(n-i):M^i -> M^(2n-i), the first inverse composite has source support pi_i; the reverse composite has target support pi_(2n-i). The written first-composite condition on pi_(2n-i) is false, with a length-two counterexample.",
    "source_limits": [
        "The supplied mathematical field does not separately spell out the coefficient ring, the integer range, or all permitted off-target actions of a global w_i.",
        "The inherited computation does specify Q^2 and the exact equality (Lambda L - 1) pi_2 = -pi_2, with hard-Lefschetz hypotheses satisfied.",
        "The referenced original C03 certificate and computations.md are not supplied at the cited DOSSIER path; their claimed past computation is historical source metadata, not a rerun in this audit."
    ],
    "faults_to_preserve": [
        "The his_statement field preserves the wrong formula (w_i L^(n-i)-1)pi_(2n-i)=0.",
        "status_on_pages calls it false and reports that a second pass confirmed the projector in the ink.",
        "The corrected and literal formulas are explicitly kept separate by fate and prior_present_status."
    ],
    "coverage_boundary": "Positive supported inverse-product identities alone do not place the negative wrong-support example. A counterexample to omitted two-cutoff factors is a different clause."
},
"IDX-00965": {
    "exact_scope": "Dualization of a finite Lefschetz module, reversal of cohomological degrees and raising/lowering conventions, passage to an oppositely multiplied algebra with a compatible reversed grading, and order reversal by transpose.",
    "source_limits": [
        "The statement does not specify the coefficient ring, finite projectivity/reflexivity hypotheses, or an exact formula for the dual grading.",
        "The phrase 'exchanges the raising/lowering conventions' is not an explicit list of operator identities.",
        "The source fate explicitly disclaims any additional theorem about arbitrary ungraded anti-isomorphisms.",
        "A precise finite-dimensional field formulation, or a finite-projective ring formulation, would require its hypotheses to be stated openly rather than inserted into the source quotation."
    ],
    "faults_to_preserve": [
        "status_on_pages says the formulary states the result without a full proof.",
        "Associated source check K16-01#8 concerns the separate normalized-string multiplication table, an excessive bound 2n-i and ordinary exterior contraction. Preserve this contextual fault without relabeling it as a refutation of formal transpose.",
        "Associated check K16-01#12 excludes an unrestricted ungraded uniqueness claim."
    ],
    "coverage_boundary": "An adjoint identity for complementary degree projectors covers a narrower assertion than this full dual/opposite compatibility clause."
},
"IDX-00966": {
    "exact_scope": "A Lefschetz algebra with the specified complete grading and a nonzero primitive degree-zero block; nonvanishing of extreme corners, end-degree projectors and the top-string idempotent L^n Lambda^n is linked.",
    "source_limits": [
        "The original supplied statement explicitly assumes a nonzero primitive degree-zero block. A stronger theorem detecting whether that block vanishes must be described as a separately precise formulation or extension.",
        "The his_statement field displays E^(2n) != 0 and L^n Lambda^n != 0, while the statement uses 'extreme corners' and 'end degree projectors' without enumerating a full equivalence chain.",
        "The coefficient ring and full abstract Lefschetz-algebra definition are not reproduced in this field.",
        "The supplied fate and comparison identify the normalized representation and its top endpoint idempotent; ordinary contraction must not silently replace normalized lowering."
    ],
    "faults_to_preserve": [
        "The source states that this is a block-presence test, not a hard-Lefschetz criterion for an arbitrary degree-two element.",
        "The available contextual source check again retains the normalized-string versus ordinary exterior and excessive-index-bound distinction."
    ],
    "coverage_boundary": "An explicit longest-string model identity is relevant but is narrower than the source's generally packaged assertion about its specified graded Lefschetz algebra."
},
"IDX-00967": {
    "exact_scope": "The Q-algebra Q[x,y]/(x^4,y^2-xy,x^2y-x^3), with degree-two generators, is six-dimensional; x is Lefschetz, y^3=x^3 != 0, and y:H^2 -> H^4 has rank one instead of two.",
    "source_limits": [
        "Poincare duality is not a hypothesis of the supplied statement.",
        "The supplied inherited computation explicitly says 'Lefschetz but not Poincare, matching the explicit source scope'; prior_present_status explicitly excludes a Poincare-algebra counterexample.",
        "The stated coefficient field is Q; no arbitrary-characteristic assertion is supplied.",
        "The excerpt has 3809 characters and its supplied field list closes completely. It must not be assigned a generic 4000-character clipping residual.",
        "The cited original DOSSIER JSON and scans are absent from this bounded supply, so this is a complete supplied audit-record witness, not a new verification of manuscript ink."
    ],
    "faults_to_preserve": [
        "The source records withdrawal of an attempted criterion that a nonzero top power alone implies hard Lefschetz.",
        "Its own metadata expressly keeps the degenerate multiplication pairing separate from Poincare duality."
    ],
    "coverage_boundary": "A corrected example may establish the supplied non-Poincare Lefschetz counterexample. It does not answer a different assertion restricted to Poincare algebras."
},
"IDX-00968": {
    "exact_scope": "On the hard-Lefschetz Zariski-open locus of degree-two endomorphisms of a fixed finite graded vector space, normalized lowering and projection formulas are rational in the entries of L, with complementary-determinant denominators and Lambda(lambda L)=lambda^(-1)Lambda(L) for nonzero lambda.",
    "source_limits": [
        "The fixed grading and the full collection of complementary hard-Lefschetz isomorphisms are explicit; nonzero top power alone is not the stated locus.",
        "No coefficient-field characteristic is specified in this field.",
        "The exact exponents of determinant factors and a minimal common denominator are not specified.",
        "Degree projectors for the fixed grading may be constant; the source's rational-dependence wording does not assert that they vary nontrivially.",
        "The supplied fate disclaims an everywhere-regular integral formula, and prior_present_status disclaims a uniform denominator over an unspecified integral base."
    ],
    "faults_to_preserve": [
        "No finite experiment is claimed as a proof in the inherited computation field.",
        "The current mathematical field is complete, but literature_verification is cut off at the 4000-character boundary."
    ],
    "coverage_boundary": "A theorem must retain rational dependence, the prescribed Lefschetz open locus, determinant denominators and inverse scaling. A single fixed-operator normalization identity is narrower."
}
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(path, data):
    if path.exists() and path.read_bytes() != data:
        raise RuntimeError("Refusing to overwrite: " + str(path))
    if not path.exists():
        with path.open("xb") as stream:
            stream.write(data)
    assert path.read_bytes() == data

def complete_source_checks(fragment):
    match = re.search(r'"current_source_checks"\s*:\s*\[', fragment)
    if not match:
        return {"complete_objects": [], "partial_object": None}
    dec = json.JSONDecoder()
    pos = match.end()
    values = []
    partial = None
    while pos < len(fragment):
        while pos < len(fragment) and (fragment[pos].isspace() or fragment[pos] == ","):
            pos += 1
        if pos == len(fragment) or fragment[pos] == "]":
            break
        begin = pos
        try:
            value, pos = dec.raw_decode(fragment, pos)
            values.append({"decoded_char_start": begin, "decoded_char_end_exclusive": pos, "value": value})
        except json.JSONDecodeError:
            tail = fragment[begin:]
            fields = {}
            for key in ["entry_id","item_id","verdict","reason","loc","kind","statement","his_words","check"]:
                found = re.search(r'"' + re.escape(key) + r'"\s*:\s*', tail)
                if not found:
                    continue
                try:
                    value, end = dec.raw_decode(tail, found.end())
                    fields[key] = value
                except json.JSONDecodeError:
                    pass
            partial = {"decoded_char_start": begin, "complete_scalar_fields_only": fields, "raw_tail": tail,
                       "enclosing_object_complete": False}
            break
    return {"complete_objects": values, "partial_object": partial}

enhanced = []
for record in records:
    enhanced.append({"unit":record["unit"],"index":record["index"],"claim":record["claim"],
                     "assessment": ASSESSMENTS[record["index"]],
                     "available_source_checks": complete_source_checks(record["row"]["text"])})
save(OUT / "SOURCE_SCOPE_ASSESSMENTS_V1.json",
     (json.dumps(enhanced,ensure_ascii=False,indent=2)+"\n").encode())
p = []
p += ["# Six Chapter 4 source scopes: supplied-witness audit",
      "",
      "Documentary audit only. This record does not claim a new independent proof or a production/master placement. No root new-proof file was read. The exact index fields, including faults and truncation, control the scope reported here.",
      "",
      "## Inputs and boundaries",
      "",
      "- Supplied file: /workspace/scratch/5bf771930fc0/source/index/ENTRIES_TOME.tsv.",
      "- Whole-file SHA256: " + receipt["source"]["sha256"] + ".",
      "- All six mathematical statement fields are complete. Five enclosing record excerpts end at exactly 4,000 Unicode characters in later metadata; the six-dimensional example has 3,809 characters and a completely parsed supplied field list.",
      "- These are supplied modern audit/index records. Their his_statement snippets and reports of earlier scan checks are not complete original manuscript transcriptions or new scan verification.",
      "- The named DOSSIER JSON and its continuation are absent at both tested expected paths. Exact claim-ID searches find only this TSV. No filenames matching DOSSIER_MOTIFS, cotes15_16, cote16 or SA07 were supplied under source/source_updates. The update ZIP has 194 members and no matching original DOSSIER member names.",
      "- No scans were downloaded or OCRed. No EGA, SGA or FGA material was opened.",
      "- A generic DOSSIER metadata search briefly displayed unrelated LIBRARY_UNITS rows, including lines 131 and 1518, with truncation. Those contents were not used; the search was immediately narrowed to the exact six claim identifiers. No claim is made to have read the truncated unrelated output completely.",
      "",
      "## Complete supplied records and clipping",
      "",
      "| Unit | Index | Claim | TSV line | Raw byte interval [start,end) | Characters | Boundary |",
      "|---|---|---|---:|---|---:|---|"]
for r in records:
    tail = r["incomplete_tail_field"]
    boundary = "complete supplied field list" if tail is None else "later metadata clipped"
    p.append(f"| {r['unit']} | {r['index']} | {r['claim']} | {r['source_physical_lines_inclusive'][0]} | {r['source_byte_interval_zero_based_half_open']} | {r['decoded_text_characters']} | {boundary} |")
p += ["", "All byte offsets are zero-based, half-open offsets in the original UTF-8 TSV. The extracted raw-record files preserve those exact source bytes. The decoded text and complete mathematical statement are also saved separately with SHA256 identities in SIX_SOURCE_RECORDS_EXACT.json.",
      "", "## Per-record statement, scope and faults", ""]
for r,e in zip(records,enhanced):
    f = r["complete_prefix_fields"]
    a = e["assessment"]
    p += [f"### {r['unit']} / {r['index']} / {r['claim']}", "",
          "**Complete supplied mathematical statement:**", "",
          "> " + f["statement"], "",
          "**Supplied short manuscript wording:** " + f["his_statement"] + ".",
          "",
          "**Supplied original locator:** " + r["original_locator_as_supplied"] + ". The original file is absent, so the unit and accuracy of its numerical suffix cannot be independently checked from that file.",
          "",
          "**Source page metadata:** cote " + ", ".join(f["cote"]) + "; scans " + ", ".join(f["scans"]) + "; source physical-line strings " + ", ".join(f["lines"]) + ". These are recorded locators, not newly read scans.",
          "",
          "**Statement scope:** " + a["exact_scope"], "",
          "**Limits requiring preservation:**", ""]
    p += ["- " + x for x in a["source_limits"]]
    p += ["", "**Faults and qualifications in the supplied witness:**", ""]
    p += ["- " + x for x in a["faults_to_preserve"]]
    p += ["", "**Historical source status:**", "",
          "- status_on_pages: " + f["status_on_pages"],
          "- prior_present_status: " + f.get("prior_present_status","[not supplied as a complete field]"),
          "- present_status: " + f.get("present_status","[not supplied as a complete field]"),
          "",
          "**Comparison boundary:** " + a["coverage_boundary"],
          "",
          "**Decoded witness SHA256:** " + r["decoded_text_sha256"] + ".", ""]
    if r["incomplete_tail_field"] is not None:
        p += ["The incomplete metadata tail begins at decoded character " + str(r["incomplete_tail_field"]["char_start"]) + ". Its exact bytes are retained; missing closing fields are not supplied or reconstructed.", ""]
p += ["## Cleanup layers still distinct", "",
      "The six source-index witnesses contain fate, present_status, prior_present_status and prior_computation. Those fields have been preserved and read. They are historical source-audit layers; they are not automatically identical to the separate TOME cleanup fields statement_before_cleanup or a current master statement.",
      "",
      "At this report version, the working TOME symlink still has no restored target, and no known master-witness/reconciliation filename was found in the surviving workspace. The exact cleaned/before-cleanup TOME comparison is therefore pending the restored metadata locator. This version does not claim that comparison complete and does not infer a missing original tail from a narrower cleaned statement.",
      "",
      "## Search and reproducibility records", "",
      "ch04_six_scope_extract_20261206.py records exact target-row extraction, source/record hashes, UTF-8 byte intervals, field-completion checks, the bounded identifier searches and the supplied archive-name inspection. ch04_six_scope_report_20261206.py records these manual scope assessments and extracts only complete objects/scalars from partially supplied source-check arrays.",
      "",
      "The historical source claims about earlier literature searches and computations remain historical claims. No such computation, literature verification or proof admission was rerun by this documentary audit. All master, production and source files remain unchanged.", ""]
report = "\n".join(p).encode("utf-8")
save(OUT / "SOURCE_SCOPE_REPORT_V1.md", report)
meta = {
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "report": {"path":str(OUT/"SOURCE_SCOPE_REPORT_V1.md"),"bytes":len(report),"sha256":sha(report)},
    "scope_assessments_sha256":sha((OUT/"SOURCE_SCOPE_ASSESSMENTS_V1.json").read_bytes()),
    "source_statement_fields_read_in_full":6,
    "full_supplied_text_fields_read_in_full":6,
    "enclosing_excerpts_at_4000_characters":5,
    "complete_supplied_3809_character_record":"IDX-00967",
    "cleanup_comparison_complete":False,
    "new_proof_events":0,"master_mutations":0,"production_mutations":0,
    "prior_authoring_error":"An initial JavaScript authoring cell had unescaped Markdown backticks in a raw template literal; it failed syntax parsing before any file write. This program is the corrected first physical version."
}
save(OUT/"SOURCE_SCOPE_REPORT_V1_RECEIPT.json",(json.dumps(meta,ensure_ascii=False,indent=2)+"\n").encode())
print(json.dumps(meta,ensure_ascii=False))
