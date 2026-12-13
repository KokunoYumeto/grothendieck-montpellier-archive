from pathlib import Path
import json,csv,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
H=Path('/tmp/SERIES_BOOK_VI')
n=B/'records/telegram010'
n.mkdir(exist_ok=True)
now=datetime.now(timezone.utc).isoformat()
t=B/'chapters/after_localization.tex'
s=t.read_text()
a='integration are both part of the question.'
p=r"""
 
\paragraph{Reading a plan in the making.}
On the same sheet Grothendieck lists path categories twice, with
\(\mathrm{HOT}\) in between. Question marks accompany several
entries on models. We can see the problem change as he writes.
A path category first offers arrows to invert. Once we ask what
homotopy type the inversion preserves, we have to ask again
what information those paths carry.

Toën places the renewed writing of 1978, the \emph{Longue Marche}
and then \emph{Pursuing Stacks} in a longer history. Around
1983--84 Grothendieck considered a multivolume
\emph{Réflexions mathématiques}, with \emph{Pursuing Stacks}
alongside Galois theory, polyhedra, motives and duality.
In Toën's account the proposed introduction grew into
\emph{Récoltes et semailles} and absorbed his attention
\cite[70:40--71:19, 71:51--72:18 and 72:43--73:13]{ToenBnF38}.
Toën also recalls the CNRS secondment without teaching in
1984--88 and the departure from the Montpellier region in 1991
\cite[10:45--11:05]{ToenBnF38}.
At the end he reads from a 1985 letter to Jean-Pierre Serre.
The words \emph{«~simplement regarder et écrire en regardant~»}
come here from the automatic French transcript of his reading
\cite[76:02--76:38, especially 76:34--76:36]{ToenBnF38}.
On the plan in Montpellier 157-1, scan~002, we can follow this
movement quite literally from item~V to item~VII.
""".rstrip().replace('\n \n','\n\n')
assert s.count(a)==1 and 'ToenBnF38' not in s
f=B/'TOME_references.bib'
entry=r"""
@misc{ToenBnF38,
 author={To{\"e}n, Bertrand},
 title={Les mille et une pages mathématiques d'Alexandre {Grothendieck}},
 year={2025},
 howpublished={{BnF} and {SMF}, Un texte, une aventure mathématique, 22 January},
 note={Lecture. Times in minutes and seconds, automatic French transcript},
 url={https://www.youtube.com/watch?v=wpRGqHL6A3k},
 keywords={verified}}
"""
assert 'ToenBnF38' not in f.read_text()
q=B/'LITERATURE.tsv'
with q.open(newline='') as h:rows=list(csv.DictReader(h,delimiter='\t'))
row=dict.fromkeys(rows[0],'')
row.update(key='ToenBnF38',access_tier='a',source='TOME_references.bib',reading_record='records/telegram010/READING.md',scope='Secondary account of the manuscripts. 10:45–11:05, 70:40–71:19, 71:51–72:18, 72:43–73:13, 76:02–76:38. Compared with the programme at Montpellier 157-1, scan 002.',authors='Toën, Bertrand')
assert not any(x['key']==row['key'] for x in rows)
with q.open('a',newline='') as h:csv.DictWriter(h,fieldnames=list(row),delimiter='\t',lineterminator='\n').writerow(row)
t.write_text(s.replace(a,a+p))
with f.open('a') as h:h.write(entry)
for path in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with path.open('a') as h:h.write('\n## Telegram 010 — '+now+'\n\nRead the BnF–SMF talk at the supplied time codes in the automatic French transcript. Added the comparison with Montpellier 157-1, scan 002, at the opening of the final section of Chapter 2. See TOME_VI_B/records/telegram010/READING.md for sources, attribution and later use in Tome A. No status change counted.\n')
(n/'record.json').write_text(json.dumps(dict(at=now,source='SERIES_BOOK_VI_in_010.md',source_reading='READING.md',primary_sha256=hashlib.sha256((H/'source_b/his_french/157-1/157-1_scan002.tex').read_bytes()).hexdigest(),movement=False),indent=2))

