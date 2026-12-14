from pathlib import Path
from datetime import datetime,timezone
import csv
B=Path(__file__).resolve().parents[1]
def fix(f,a,b):
 p=B/f; t=p.read_text();assert t.count(a)==1,a;p.write_text(t.replace(a,b))
fix('chapters/asphericity_tests.tex',r'''was corrected in \cite[\S A.4, p.~370, Construction~C.1 and
Theorem~C.2, pp.~384--389]{AKR1981Action}.''',r'''is false. In \cite[\S A.4, p.~370, and references, p.~389]{AKR1981Action}
the authors refer explicitly to the earlier remark of 1975, their
reference~[1]. The 1976 paper is their reference~[3]. The counterexample
to both assertions is in \cite[Construction~C.1 and Theorem~C.2,
pp.~384--389]{AKR1981Action}.''')
fix('TOME_references.bib','Corrected in Adamek, Koubek and Reiterman 1981, A.4, p.~370.', 'The 1981 counterexample, C.1--2, pp.~384--389, also refutes this assertion. A.4, p.~370, refers to a remark of 1975.')
fix('records/asph23/COMPARISON.md','is explicitly withdrawn by Adámek, Koubek and Reiterman, A.4, p. 370 (1981),','is refuted by the example of Adámek, Koubek and Reiterman. Their A.4, p. 370 (1981), refers to the 1975 remark [1], not directly to the 1976 article [3] (reference list on p. 389);')
with (B/'CHECK_EVENTS.tsv').open('a',newline='') as g:
 csv.writer(g,delimiter='\t',lineterminator='\n').writerow(['par:fixed-point-exactness',datetime.now(timezone.utc).isoformat(),'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B, root','used and rechecked in this run','Read the images of pp. 370 and 389 in 1981. A.4 refers to [1] from 1975, not [3] from 1976. C.2 refutes both assertions. This supersedes any stronger historical wording in earlier records, including the initial worker note.','E:TOTAL_ASPHERICITY:D.18'])

