#!/usr/bin/env python3
"""Root reader's individually authored bridge-source records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def add(name,rows):
 with (R/name).open() as f:z=list(csv.reader(f,delimiter='\t'))
 keys={r[0] for r in rows}
 with (R/name).open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(z[0]);w.writerows([r for r in z[1:] if r[0] not in keys]+rows)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['TheStacksProjectAuthors.(2026).Derived categories:foundations,injective resolutions and derived functors.Versioned88ff78.',
 '§§13.11–12 pp38–41; Lemmas13.18.3–9 pp64–68; §§13.20–22 pp71–75; Definition13.31.1/Lemmas13.31.2–9 pp97–100.',
 'sec:derived-functors-bridge','https://stacks.math.columbia.edu/download/derived.pdf; complete pp38–41,64–68,71–75,97–100 read. Compiled14July2026; SHA3d6c5169149c3a8556cab5bbfc5ce27ca34607fb1d5da49456277f4410ddcae3.'],
['TheStacksProjectAuthors.(2026).Ext groups,Section13.27,tags06XP–06XV.',
 'Definition13.27.1; Lemmas13.27.2 and13.27.5–6; Yoneda extension comparison and long exact sequences,pp87–90.',
 'sec:derived-functors-bridge','https://stacks.math.columbia.edu/tag/06XP and derived.pdf pp87–90; full proof ranges read, including the continuation of Lemma13.27.5.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['arXiv2612.00265v1','2026-11-30','Preprint; primary abstract inspected',
 'Exclude new analytic-ring and HKR theorems from reliance in the elementary derived-functor bridge; separate advanced framework',
 'sec:derived-functors-bridge','Primary arXiv title,authors,date and142page scope checked. No proof reading claimed and no new HKR/analytic-ring theorem used.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['ROOT:derived:resolutions-and-examples','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','used and rechecked in this run',
 'Raw119/198–200,216–220 reread both languages; truncated217–218 recovered separately. Ext extension presentations,Baer addition,derived tensor and connecting map computed. Four-term double complex has total matrix[[1,-1],[0,1]] and d2 isomorphism. Self-injective dual-numbers unbounded acyclic complex is not contractible. Full used Stacks proofs read; previously stated Grothendieck spectral sequence cross-referenced instead of repeated.']
])
with (R/'IDEAS_ROOT.tsv').open() as f:z=list(csv.reader(f,delimiter='\t'))
for row in z[1:]:
 if row[0]=='W-R30':row[1]='119/198–200,216–220'
with (R/'IDEAS_ROOT.tsv').open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Derived-functor bridge,4December2026\nRaw119/198–200,216–220 read both languages;217–218 recovered after truncated combined output. Stacks derived.pdf129pages,versioned88ff78 July14,2026; pp38–41,64–68,71–75,87–90,97–100 fully read,not wholevolume. Section52_homological_algebra.tex read to avoid repeating the composite-functor theorem. Worked Ext/Tor and two-row d2 computations are independent calculations; unbounded injective counterexample checked via the Frobenius coefficient pairing.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,derived functors\nQueries:site:stacks.math.columbia.edu Grothendieck spectral sequence derived functors composition13.22; site:stacks.math.columbia.edu Ext groups Yoneda extensions13.27; derived functors localization derived categories2026November preprint(recency45). Official Stacks13.21,13.22,13.27 proofs read with adjacent foundations in downloadedchapter. Ben-Bassat–Hekking–Kelly2612.00265v1 postedNov30 considered at primaryabstract and excluded from reliance: advanced analytic-ring/HKR framework is outside this explicit resolution bridge.\n')
print('Bridge records saved.')
