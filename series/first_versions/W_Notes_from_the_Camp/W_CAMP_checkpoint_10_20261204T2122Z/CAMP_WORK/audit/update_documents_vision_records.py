"""Append manually authored records after raw-page and primary-source reading.
Executed once on 2026-12-04; not idempotent.
"""
import csv
from pathlib import Path

r = Path(__file__).resolve().parents[1]
def add(name, rows):
    with (r / "records" / name).open("a", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)

add("SOURCES_READ_DOCUMENTS.tsv", [[
    "sec:vision",
    "Cote157-1 scans138,136; cote83 scans077,079,129,005,198,204,202,196,222,220,208,210. All fourteen leaves reread in full French beside English before writing; differently line-broken older English on196,202,204 also read completely. Only nonpersonal mathematical-purpose content used.",
    "Friedman2024Metaphors Introduction pp1–3, complete Section1.1 pp4–10 and complete Sections3–4 pp21–25; primary PDF read. Earlier proved constructions cross-referred in sec:groups, sec:sheaves, sec:homological-algebra and sec:graph-embeddings."
]])
add("LITERATURE_READ_DOCUMENTS.tsv", [[
    "Friedman, M. (2024). On metaphors of mathematics: Between Blumenberg’s nonconceptuality and Grothendieck’s waves. Synthese, 203, 149. https://doi.org/10.1007/s11229-024-04558-3",
    "Introduction pp1–3 distinguishes mathematical knowledge from its guiding images; Section1.1 pp4–10 develops the interpretive use of metaphor; Sections3–4 pp21–25 discuss Grothendieck and conceptual change. Used only as a published interpretation, balanced against the supplied foundation-building leaves.",
    "sec:vision",
    "https://link.springer.com/content/pdf/10.1007/s11229-024-04558-3.pdf; exact portions read in full from primary publication. Cache WEB_SOURCES_DOCUMENTS/Friedman2024Metaphors.pdf outside deliverable; SHA256 78e4de9e3d361bdfa53283c040e0abc6eb01edfe7ffafa0ac8d5522c72133d52."
]])
field = r / "records/FIELD_READ_DOCUMENTS.tsv"
with field.open(newline="") as f:
    rows = list(csv.reader(f, delimiter="\t"))
for row in rows[1:]:
    if row[0].startswith("On metaphors of mathematics:"):
        row[:] = [
            row[0], "2024-04-30", "published after refereeing; relevant complete interpretive sections read",
            "in book as philosophical interpretation",
            "sec:vision",
            "Primary PDF Introduction pp1–3, complete Section1.1 pp4–10 and Sections3–4 pp21–25 read. No full-paper reading is claimed for Sections1.2–2. No mathematical theorem or empirical psychology inferred; source emphasis on open-ended exploration compared with the separate foundation-building motive on raw83/208,210."
        ]
with field.open("w", newline="") as f:
    csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)

who = "GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting"
checks = [
    ("W:VISION:directed-roles", "independent finite-model calculation", "For R={(a,b),(b,c)}, b is both target and source, so an edge orientation does not imply a globally fixed source-target partition. Explicitly editorial model of raw157-1/138."),
    ("W:VISION:weighted-affinity", "independent computation", "Weights0.9,0.6,0.2 at thresholds0.8,0.5,0.1 give component counts2,1,1 and first Betti ranks0,0,1. Distance1-w fails0.8≤0.1+0.4. No weights or threshold attributed to manuscript; graph versus filled triangle distinguished."),
    ("W:VISION:cycle", "independent incidence computation", "Raw157-1/136 specifies12 outer and12 inner neighboring positions. Explicit two-edge-per-outer cyclic incidence is connected degree2 with24 vertices24 edges, hence C24 and integral H1 rank1. No flow or metric inferred."),
    ("W:VISION:derivation-tensor", "independent example calculation and earlier-result cross-check", "For char0 dual numbers, D1=0 and Dε=a+bε with Dε²=2aε forcea=0; Db are all derivations and infinitesimal scaling directions. Characteristic2 caveat explicit. The tensor equation Dm-m(D⊗1+1⊗D)=0 is exactly the product rule and connects to the already explained Jordan argument."),
    ("W:VISION:sheaf-foundation", "independent example and universal-property calculation", "On two-point discrete X, the presheaf M on nonempty opens and0 on empty has associated sheaf M² on X, unit diagonal; a map to any sheaf extends uniquely by two component maps. Two universal constructions are uniquely isomorphic by comparison-map uniqueness. Exactness and derived uses are cross-references, not restated unproved results."),
    ("W:VISION:source-boundaries", "used and rechecked in this run", "All14 raw leaves reread; cancelled83/077,079,129 not treated as settled theories; attractor has no dynamical definition; explicit June1985 separated from June1983 recollection and yearless25March. No private correspondence content or private names included. Older English136 selected line6 matches current French at the passage level."),
    ("FRIEDMAN2024:interpretation", "targeted primary reading", "Read Introduction pp1–3, Section1.1 pp4–10, Sections3–4 pp21–25 in full. Published interpretation supports limited discussion of metaphor and concept formation. No assertion that all mathematical concepts are formally ambiguous is adopted; no full reading of intervening sections claimed.")
]
add("CHECK_EVENTS_READ_DOCUMENTS.tsv", [[i,"2026-12-04",who,t,o] for i,t,o in checks])
add("SEARCH_DOCUMENTS.tsv", [[
    "2026-12-04", "RD66;RD67;RD68", "completion of already recorded arXiv and web current-search decisions",
    "Primary reading of selected DOI10.1007/s11229-024-04558-3 after the recorded arXiv/web queries",
    "Friedman2024 is a refereed interpretive study; relevant sections read. The2026 project announcement and information-network proposal supply no result about the supplied diagrams.",
    "Include limited contextual interpretation in sec:vision; other considered works remain explicitly excluded. No new graph-theoretic or dynamical theorem or open conjecture inferred."
]])
with (r/"READING/83.md").open("a") as f:
    f.write("\n## Writing verification, 4 December 2026\n\nThe fourteen-leaf combined vision range was reread before section100, including all older-English continuations despite line shifts. The section treats the cancelled diagrams as trials, distinguishes formal dynamical data from metaphor, and works out the multiplication-tensor and sheafification examples as editorial examples. The current section title is Concept formation, diagrams and mathematical language; there are no optical constructions in the supplied leaves. No passage from cote83 is selected. Friedman2024 is included only after reading Introduction, complete Section1.1 and complete Sections3–4, with no claim to have read the intervening sections.\n")
with (r/"READING/157-1.md").open("a") as f:
    f.write("\n## Writing verification and selected passage, 4 December 2026\n\nScans138 and136 were reread completely beside English before section100. The weighted example retains weights0.9,0.6,0.2 and thresholds0.8,0.5,0.1; the flower calculation is explicitly the underlying24-cycle, with no dynamics inferred. The sole selected passage is scan136 line6, a nonpersonal methodological paragraph. Although STATUS marks the English older, both complete selected lines were compared: the revised relative pronoun and accent notation correspond and there is no line-boundary shift. The paragraph is used as testimony about concept formation, not as evidence that intuition replaces proof.\n")
with (r/"OPEN_DECISIONS.md").open("a") as f:
    f.write("\n### Vision title and philosophical source scope (4 December 2026)\n\nThe raw philosophical leaves do not construct optical geometry. Use sec:vision title Concept formation, diagrams and mathematical language. The examples of a weighted relation, a24-cycle, an invariant multiplication tensor and a two-point sheafification are explicitly editorial models or earlier constructions, not newly attributed manuscript formulas. Friedman2024 is a refereed interpretation used from its fully read Introduction, Section1.1 and Sections3–4; no reliance on unread intermediate sections or mathematical theorem is claimed. No private correspondence passage is selected; the single selected methodological paragraph157-1/136 line6 was checked against its older English.\n")
print("Vision records appended; selected-source standing resolved.")
