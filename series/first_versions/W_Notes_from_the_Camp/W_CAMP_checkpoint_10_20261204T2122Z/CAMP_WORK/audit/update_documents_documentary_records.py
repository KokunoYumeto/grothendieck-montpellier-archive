"""Records for the authored sec:documents contribution; execute once."""
import csv
from pathlib import Path
r=Path(__file__).resolve().parents[1]
def add(name,rows):
    with (r/"records"/name).open("a",newline="") as f:
        csv.writer(f,delimiter="\t",lineterminator="\n").writerows(rows)
add("SOURCES_READ_DOCUMENTS.tsv",[[
 "sec:documents",
 "RD69:113/005,007,009,011;115/005,007,013, all reread completely French beside English before drafting. RD70:135/004,006,034,037;136/118,120;157-1/108,125,127,129,131;157-3/028,038,328,330,332,334,336,338,340,342,344;158/039,041,043,064,065,066,081,083,085,086;162-1/002–010;134-8/080,082,083,085,087;79/288,290,292,297;83 documentary ranges. All were read completely in PartA by this writer;158/081,083 and83/005,198,204,202,196,222,220,208,210 reread during writing. Decorative135/037 was faithfully rendered and visually inspected in PartA rather than reading numeric vector paths as prose.",
 "No external theorem inferred from documentary titles or numerical logs. Euler and incidence calculation supplied directly with explicit disk/conforming-triangulation hypotheses. Earlier mathematical sections carry their own primary sources; current documentary search decisions are in SEARCH_DOCUMENTS.tsv."
]])
who="GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting"
checks=[
 ("W:DOCUMENTS:mesh","independent conditional computation","For a conforming disk triangulation withV75,F116, Euler givesE190 and3F=2E-Eboundary gives32boundary edges; simple boundary gives43interior vertices. Withh holes, E190+h andboundary32+2h. Raw listing does not verify these topological hypotheses or contain a PDE solution."),
 ("W:DOCUMENTS:machine-record","used and rechecked in this run","All7 computer leaves reread in full. Driver workspace10000; mesh renumbering/drawing/conversion and75nodes116elements identified; data date29June1982, printing16September1982, separate job banners2June1982 distinguished.115/013 code0000 is the queued batch-transfer step, not a numerical accuracy certificate."),
 ("W:DOCUMENTS:programme","used and rechecked in this run","158/081 and083 reread fully; Toulouse31May–1June1991 programme and unfilled form establish advertised dates/topics only. No attendance, theorem or named private person inferred."),
 ("W:DOCUMENTS:documentary-scope","used and rechecked in this run","All assigned RD70 pages previously read by this writer in PartA; source types and metadata summarized without private content. Register titles, cancellation marks, event dates and adjacency do not establish mathematical proofs or a date for another face.135/037 graphic was visually inspected from faithful full-path rendering. No selected passages.")
]
add("CHECK_EVENTS_READ_DOCUMENTS.tsv",[[i,"2026-12-04",who,t,o] for i,t,o in checks])
for c in ["113","115"]:
    with (r/"READING"/(c+".md")).open("a") as f:
        f.write("\n## Writing verification, 4 December 2026\n\nAll supplied computer-output leaves were reread completely in French beside English before the sec:documents contribution. The conditional conforming-disk calculation gives190edges32boundary edges43interior vertices, but the source does not establish those topological assumptions. The transfer-step condition code0000 is distinguished from a solver or error certificate; the1982 data/print/run dates are kept separate. No names or personal identifiers from the logs are published.\n")
print("Documentary contribution records appended.")
