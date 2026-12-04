#!/usr/bin/env python3
"""Root reader's descent source and proof records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(name):
 with (R/name).open() as f:return list(csv.reader(f,delimiter='\t'))
def write(name,rows):
 with (R/name).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows)
def add(name,rows):
 z=read(name);keys={r[0] for r in rows}
 write(name,[z[0]]+[r for r in z[1:] if r[0] not in keys]+rows)
z=read('LITERATURE_ROOT.tsv')
for r in z[1:]:
 if r[0]=='The Stacks Project Authors. (2026). Tags023F and07QS.':
  r[0]='The Stacks Project Authors. (2026). Descent for modules,Section35.3,Tag023F.'
  r[1]='Definition35.3.1; Lemmas35.3.2–8 andProposition35.3.9: cocycle, equalizer, augmented Amitsur complex and faithful-flat effectivity.'
  r[2]='sec:descent-bridge'
  r[3]='https://stacks.math.columbia.edu/tag/023F; full section read and reread. Downloaded descent.pdf SHA28e718bac216bb7c4584e9edb1d25d6420ee19a6cd536742c58599242ff8cad4; not claiming the whole chapter was read.'
write('LITERATURE_ROOT.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Perry, A. (2010). Faithfully flat descent for projectivity of modules.',
 'Lemmas7.1–7.2,Theorem7.4, Lemmas9.2–9.5 andTheorem9.6,pp18–21; additional tensor-product criterion pp15–18.',
 'sec:descent-bridge','https://arxiv.org/pdf/1011.0038v1; full pp15–22 read; SHA c49d6f70191b38e93a3755a3ae5ee3295b0032897478bd5f989aad2770682190. Earlier Lazard/Kaplansky inputs named; no whole22page reading claim.'],
['Shaul, L. (2026). Formalization in Lean of faithfully flat descent of projectivity.',
 'TheoremsI–II; Sections1–8, especially7.1–7.2,8.1–8.2 and final proj_faithfully_flat declaration pp18–21.',
 'sec:descent-bridge','https://arxiv.org/pdf/2603.04376; all21pages read,SHAcb45549fc2d6f6cd1bd39a8f1ff49fb80aa8be3d05016f65e01d8b66ea471693. Primary basechange.lean commit80ff3db downloaded,SHAf3bb2dd4c5532117be6177a0900a4722267a6f3b9d33c6486289abf0e11fdec4; main statement, countable-lifting declaration, recursion start and final splitting read, not whole135532byte codebase. No local compiler check.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['Shaul2026; arXiv2603.04376v1','2026-03-04','Formalization reported in preprint with public Lean4 source; selected code inspected',
 'Include as2026 formalization of classical projectivity descent, with proof mechanism and exact absence of finite-generation hypotheses',
 'sec:descent-bridge','All21pages read; independent classical proof pp15–22Perry read. Main Lean theorem at80ff3db matches commutative-ring statement. Selected declarations and proof passages checked; no local rebuild or exhaustive dependency audit claimed.'],
['Openmaths2026:Faithfully flat descent','2026-10','AI-authored expository webpage; source search result inspected',
 'Exclude as a new mathematical result and as proof authority; use original Stacks and Perry sources',
 'sec:descent-bridge','Search result identifies GPT6.1Sol/Ultra,October2026 and classical scope. No new theorem claimed or relied upon.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['ROOT:descent:module-and-semilinear','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','used and rechecked in this run',
 'Paired archive pages reread; programme range narrowed to119/199–200,219 after checking actual scan text. Full Stacks35.3 proof reread. Equalizer orientation, split-cover mechanism, Amitsur differential, swap invariants and A barB=B verified; scalar i cocycle gives real line(1+i)R.'],
['Shaul2026:TheoremI:Perry2010:Theorem9.6','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'Full21page formalization paper plus complete classical used proof pp15–22 read. Countable colimit injectivity uses stabilization, inverse-limit lifts use ML of kernel Hom, countable enlargement does not assume individual summands descend. Transfinite quotient projectivity and splitting checked. Public main statement and selected source passages inspected at80ff3db; reported Lean verification not rerun.']
])
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R32':r[1]='119/199–200,219'
write('IDEAS_ROOT.tsv',z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Descent bridge,4December2026\nRaw119/200201219222 paired reread and programme allocation corrected to199200219; neighboring analytical material allocated elsewhere. Stacks023F complete section reread at primary source, prior complete reading retained. Perry1011.0038v1 pp15–22 fully read; Shaul2603.04376v1 all21pages read. Public main Lean file at80ff3db inspected in selected exact declarations and recursion/splitting portions; main file grep found no sorry/admit/axiom declarations, but this is not a dependency audit or compilation. Paper explicitly reports successful Lean4/Mathlib compilation and credits ClaudeOpus4.5/4.6 assistance. A comment describes finite new indices while formal declaration uses a Set; the book follows the correct countable construction. Asgharzadeh2609.24577v3 all16pages separately read for the next excellence bridge; not yet registered there.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,descent\nQueries:faithfully flat descent modules fpqc November2026arxiv(recency45); site:arxiv.org/abs descent2026November faithfully flat(recency45); site:arxiv.org/abs/2603.04376Shaul formalization projectivity. Primary Stacks023F reopened. Included Shaul2026 formalization after complete paper and selected code reading; Perry primary original proof consulted. OpenmathsOct2026AI exposition excluded as secondary/reexpository. Asgharzadeh2609.24577v3 located and full16page source read, allocated to excellence bridge. No proof reliance on search mirrors.\n')
print('Descent records saved.')
