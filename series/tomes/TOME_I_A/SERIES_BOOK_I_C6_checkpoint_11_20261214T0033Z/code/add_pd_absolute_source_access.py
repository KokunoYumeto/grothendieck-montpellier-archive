#!/usr/bin/env python3
"""Record actual source places for the absolute PD/topos review only."""
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

target = Path('SERIES_BOOK_I/TOME_I_A/records/SOURCE_ACCESS.tsv')
with target.open() as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields, rows = reader.fieldnames, list(reader)
existing = {r['source_key'] for r in rows}
now = datetime.now(timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'


def add(key, authors, title, locator, place, scope, caveat, local_bytes=None, access='read locally'):
    if key in existing:
        return
    path = local_bytes or (place if not place.startswith('https:') else None)
    sha = hashlib.sha256(Path(path).read_bytes()).hexdigest() if path else ''
    rows.append(dict(zip(fields, [key, authors, title, locator, access, place, sha,
                                 scope, caveat, who, now])))


add('Barr1974-correct-toposes', 'Michael Barr', 'Toposes without points',
    'Theorem 4.1 and complete Section 4 through Corollary 4.7, pp. 275–278; preceding geometric-morphism paragraph p. 275',
    'https://www.math.mcgill.ca/barr/papers/top.no.pt.pdf',
    'Complete printed Section 4 argument read; all four page images inspected; web refs turn200763540view0, turn537038989view0',
    'Earlier paper lemmas and external lattice-theory source not independently rechecked; downloaded copy outside deliverable',
    'work/source_cache/barr-toposes-without-points.pdf', 'read primary author-hosted PDF text and images')
add('Barr1974-attached-wrong-work', 'Michael Barr', 'Coalgebras Over a Commutative Ring',
    'Opening title and publication data, lines 1–32',
    'inputs/TOME_I_A/library/Barr1974_/Barr1974_.txt',
    'Title-level identity check only; this is J. Algebra 32 (1974), 600–610',
    'Wrong work for the Toposes without points citation; no coalgebra mathematics checked',
    access='title and metadata inspected; wrong requested work')
add('Mao2024-PD-comparison', 'Zhouhang Mao', 'Revisiting derived crystalline cohomology',
    'Definition 3.53 and Example 3.54 p. 706; complete Section 3.5 pp. 714–718, Proposition 3.98',
    'https://smf.emath.fr/system/files/filepdf/Mao.pdf',
    'Complete named section with its printed proofs; pages 706 and 718 visually inspected; refs turn537038989view1, turn463636210view0, turn200763540view1',
    'Earlier animation theory not independently verified wholesale; ordinary graded theorem distinct from whole animated-envelope comparison',
    'work/source_cache/mao-derived-crystalline.pdf', 'read primary publisher PDF text and selected images')
add('Quillen1968-quasiregular', 'Daniel Quillen', 'Homology of commutative rings',
    'Definition 8.4 pp. 8.1–8.2; Theorem 10.3 pp. 10.1–10.2; scan pages 51, 52, 66, 67',
    'https://math.mit.edu/~hrm/manuscripts/quillen-commutative-algebra.pdf',
    'All four original scanned pages visually inspected, including complete Theorem 10.3 proof',
    'Proposition 8.13 from broader inherited locator not inspected; no full-course claim',
    'work/source_cache/quillen-commutative-algebra.pdf', 'read primary scanned PDF images')
add('AvilesZapata2018-Boolean-principles', 'Antonio Avilés; José M. Zapata',
    'Boolean-valued models as a foundation for locally L0-convex analysis and conditional set theory',
    'Section 1, lines 201–308; Theorems 1.1–1.4; title/author lines 135–157',
    'inputs/TOME_I_A/library/arXiv_1709.07185/1709.07185.tex',
    'Complete Section 1 read, including transfer, maximum, mixing and extensional-function statements',
    'Principle proofs are not printed there; foundational books not read; no unsupported new version-date verification')
add('SGA4V-flat-pullback', 'Artin; Grothendieck; Verdier', 'SGA 4, Exposé V',
    'Proposition 1.7 and Corollary 1.7.1, lines 629–693; Proposition 8.2.7 and Lemma 8.2.8, lines 4237–4289',
    'inputs/TOME_I_A/latex_sources/SGA4_FR/current/05/05.tex',
    'Both the point-based printed proof and the general continuation actually read',
    'Supplied French transcription; no new printed-facsimile collation; earlier numbered dependencies not all reread')
add('Stacks-enough-flat-sheaves', 'Stacks Project Authors', 'The Stacks Project',
    '03EW, pinned Lemma 18.28.8; sites-modules.tex lines 4421–4457',
    'inputs/TOME_I_A/stacks/sites-modules.tex', 'Complete statement and printed proof', 'Pinned user-supplied source')
add('Stacks-flat-inverse-image', 'Stacks Project Authors', 'The Stacks Project',
    '05VD, pinned Lemma 18.39.1; sites-modules.tex lines 7211–7323',
    'inputs/TOME_I_A/stacks/sites-modules.tex', 'Complete statement and printed proof', 'Pinned user-supplied source')
add('Stacks-Lazard-PD', 'Stacks Project Authors', 'The Stacks Project',
    '058G, pinned Theorem 10.81.4; algebra.tex lines 19675–19742',
    'inputs/TOME_I_A/stacks/algebra.tex', 'Complete statement and printed proof', 'Earlier flat factorization lemma not newly read in full')
add('Stacks-envelope-absolute-input', 'Stacks Project Authors', 'The Stacks Project',
    '07H8–07H9, pinned Lemma/Definition 60.2.1–2; crystalline.tex lines 53–117',
    'inputs/TOME_I_A/stacks/crystalline.tex', 'Complete envelope statement and printed proof plus definition',
    'General representability lemma cited there not independently rechecked')
add('Stacks-PD-identities-online', 'Stacks Project Authors', 'The Stacks Project',
    '07GL and 07GM, Definition 23.2.1 and Lemma 23.2.2',
    'https://stacks.math.columbia.edu/tag/07GL',
    'Definition and entire printed lemma/proof at https://stacks.math.columbia.edu/tag/07GM; refs turn604116105view2–3',
    'Current primary web; divided-power-algebra chapter absent from attached subset; no local raw-byte hash',
    access='read primary website')
add('Stacks-PD-polynomial-online', 'Stacks Project Authors', 'The Stacks Project',
    '07H4 initial divided-monomial basis; 07H5 statement/proof; 07H6 remark, Section 23.5 lines 18–55',
    'https://stacks.math.columbia.edu/tag/07H4',
    'Basis definition and complete displayed 07H5/07H6 text; refs turn853478251view0, turn604116105view0–1',
    'The last multiplicativity verification in 07H5 is explicitly omitted by the source; it follows directly from PD multiplication; current web rather than absent attached chapter',
    access='read primary website')
add('IllusieII-PD-question', 'Luc Illusie', 'Complexe cotangent et déformations II',
    'VIII, Question 2.2.4.2, printed p. 285, corrected French lines 29845–29865',
    'inputs/reference/latex_sources/illusie-cotangent-complex-editions/tex/volume-II-francais-corrige.tex',
    'Historical question, displayed canonical comparison and following Koszul-case comment',
    'Supplied AI-produced corrected transcription; no new original-print collation; entire surrounding theorem not checked')

with target.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
print(f'Recorded {len(rows)} actual source places, with title-only and partial scopes explicit')
