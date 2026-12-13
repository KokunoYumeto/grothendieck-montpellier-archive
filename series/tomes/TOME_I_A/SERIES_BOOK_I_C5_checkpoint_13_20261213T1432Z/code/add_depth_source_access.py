#!/usr/bin/env python3
"""Append only the precise depth human-source passages actually read."""
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

target = Path('SERIES_BOOK_I/TOME_I_A/records/SOURCE_ACCESS.tsv')
with target.open() as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields, rows = reader.fieldnames, list(reader)
existing = {row['source_key'] for row in rows}
now = datetime.now(timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'


def add(key, authors, title, locator, path, scope, caveat,
        access='read supplied local text', hash_path=None):
    if key in existing:
        return
    local = hash_path or (path if not path.startswith('https:') else None)
    sha = hashlib.sha256(Path(local).read_bytes()).hexdigest() if local else ''
    rows.append(dict(zip(fields, [key, authors, title, locator, access, path, sha,
                                 scope, caveat, who, now])))
    existing.add(key)


add('Eyral2000-depth', 'Christophe Eyral',
    'Profondeur homotopique et conjecture de Grothendieck',
    'Conventions pp.824–825; Proposition 1.7 and Lemma 1.8 pp.826–827; Proposition 1.9 p.827; Definition 2.1, Proposition 2.2 and Theorem 2.4 p.828; Theorem 3.11 p.831; complete first proof Section 4 pp.831–834; local extracted text lines 1–370 and 423–705',
    'https://numdam.org/item/ASENS_2000_4_33_6_823_0.pdf',
    'Definitions, good/very-good polyhedral basis arguments, analytic application, full Theorem 2.4 proof Sections 4.1 and 4.2 read; full n>=1 and second-countable scope retained',
    'Primary publication text layer; no new page-image collation; cited Hardt triangulation and Blakers–Massey sources not recursively re-proved; Section 5 also encountered but not used for an additional proof claim',
    access='read primary publication PDF text', hash_path='work/depth_sources/Eyral2000.pdf')
add('SGA2-XIII-depth-annotation', 'Alexander Grothendieck; annotated-edition editors',
    'Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux, SGA 2',
    'XIII Section 6, Definition 1 and following endpoint, Conjecture A and editorial note; lines 5120–5222, especially 5161, 5167 and 5182; cited printed p.155 note 23',
    'inputs/reference/latex_sources/SGA2_FR_arXiv_math0511279/smf_doc-math_4_01.tex',
    'Local homotopy conventions, actual monomorphism wording, and explicit Hamm–Le Example 3.1.3/Theorem 3.1.4 attribution read',
    'Supplied annotated French source; no new original-1968-print collation; this is not direct access to Hamm–Le full chapter; no algebraic cofiniteness passage adjudicated')
add('Petersen2022-depth-comparison', 'Dan Petersen',
    'A remark on singular cohomology and sheaf cohomology',
    'Supplied arXiv:2102.06927, main6.tex lines 124–237; Theorem 1.2 and Sections 2–3',
    'inputs/TOME_I_A/library/arXiv_2102.06927/main6.tex',
    'Cohomological local connectedness definition, exact theorem, hypersheaf construction and complete printed natural-comparison proof read',
    'Supplied author source; preceding external hypercover theorem and model-category foundations not recursively audited; no blanket assertion for non-locally-connected spaces')
hatcher = 'inputs/TOME_I_A/library/C2_Hatcher2002/C2_Hatcher2002.txt'
add('Hatcher-UCT-depth', 'Allen Hatcher', 'Algebraic Topology',
    'Theorem 3.2 and preceding free-chain derivation/Lemma 3.1, following finite Ext computation; supplied text lines 11232–11750, printed pp.191–196',
    hatcher, 'Complete UCT derivation, statement, printed homological-algebra proof and finite Ext calculation read',
    'Supplied text extraction; no new page-image collation; uses finite generation separately, not as an unstated hypothesis of UCT itself')
add('Hatcher-Hurewicz-depth', 'Allen Hatcher', 'Algebraic Topology',
    'Theorem 4.32, printed pp.366–367, supplied text lines 24650–24783',
    hatcher, 'Exact theorem and complete printed proof read; successive first-nonzero-degree use checked',
    'Source proof invokes prior cellular approximation and boundary results; those earlier dependencies not all newly read')
add('Hatcher-projective-plane-depth', 'Allen Hatcher', 'Algebraic Topology',
    'Example 2.42; supplied text lines 8480–8518',
    hatcher, 'Full cellular boundary calculation and integral homology of real projective space read, specialized to RP2',
    'Text extraction; classical triangulation identification separately supplied by Balagopalan slides')
add('Hatcher-suspension-depth', 'Allen Hatcher', 'Algebraic Topology',
    'Theorem 1.20 and printed proof, lines 2584–2775; Section 2.2 Mayer–Vietoris construction, printed pp.149–150, lines 8863–8913',
    hatcher, 'van Kampen statement and printed proof plus short exact chain construction and reduced Mayer–Vietoris sequence read; two-cone suspension application checked',
    'Earlier loop-factorization Lemma 1.15 and chain subdivision Proposition 2.21 remain cited inputs; no claim of a fresh entire-chapter audit')
milnor = 'https://djvu.online/file/kCFrJq27uCPRi'
mcaveat = 'Original-book content via third-party indexed text reader; no stable binary obtained or page-image collation; not a whole-book verification'
add('Milnor-link-connectivity-depth', 'John Milnor', 'Singular Points of Complex Hypersurfaces',
    'Theorem 5.2 statement p.45 and complete printed proof pp.51–52; indexed text around lines 1326–1344 and 1535–1561',
    milnor, 'Exact link-connectivity statement and complete local printed proof read',
    mcaveat + '; preceding Morse-theoretic lemmas remain inputs',
    access='read original-book indexed text')
add('Milnor-Wang-link-homology-depth', 'John Milnor', 'Singular Points of Complex Hypersurfaces',
    'Lemma 8.4 and proof of Theorem 8.5, pp.67–68; indexed text around lines 1992–2040',
    milnor, 'Wang-sequence proof and integral Alexander/Poincare duality identification of the monodromy cokernel read',
    mcaveat + '; use is the cokernel calculation, not an unrestricted sphere-recognition assertion',
    access='read original-book indexed text')
add('Milnor-Pham-integral-monodromy-depth', 'John Milnor; Frédéric Pham',
    'Singular Points of Complex Hypersurfaces, Brieskorn–Pham calculation',
    'Theorem 9.1 statement p.71 and complete proof pp.72–75; Lemma 9.2 pp.73–74; integral join-homology formula p.74 and monodromy action pp.74–75; indexed text around lines 2081–2094 and 2131–2238',
    milnor, 'All printed join deformation and monodromy calculation read; integer tensor-product lattice explicitly located before complex eigenvalue computation',
    mcaveat + '; general join-homology theorem cited there not independently read; exact h^3=-1 consequence checked algebraically',
    access='read original-book indexed text')
add('Balagopalan2018-depth-facets', 'S. Balagopalan',
    'Small triangulations of projective spaces',
    '18 June 2018 lecture slides, especially slides 3 and 6',
    'https://www.maths.tcd.ie/~hmigca-18/slides/SoniaCGA.pdf',
    'Primary PDF text read; exact ten facets on six vertices and classical projective-plane identification inspected',
    'No new page-image inspection; distinct 2014 work cited in inherited integration metadata not directly read; no novelty or minimality proof claimed',
    access='read primary lecture PDF text')

with target.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
print(f'Recorded {len(rows)} scoped source-access events; depth original-chapter and edition limits retained')
