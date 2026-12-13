#!/usr/bin/env python3
"""Read-only source mapping for the current Chapter 2 draft; no admissions."""
import csv, hashlib, json, re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / 'TOME_II_B' / 'records'
LIBPATH = BASE / 'source/index/LIBRARY.tsv'
INDEXPATH = BASE / 'source/index/ENTRIES_TOME.tsv'
UNITPATH = BASE / 'source/index/LIBRARY_UNITS.jsonl'
CHAPTER = BASE / 'TOME_II_B/chapters/02_cycle_equivalence.tex'
lib = {r['eid']: dict(r, library_file_line=str(n)) for n, r in enumerate(csv.DictReader(LIBPATH.open(), delimiter='\t'), 2)}
idx = {r['eid']: (f'IDX-{n:05d}', str(n+1)) for n, r in enumerate(csv.DictReader(INDEXPATH.open(), delimiter='\t'), 1)}
units = {r['id']: (n, r) for n, line in enumerate(UNITPATH.open(), 1) for r in [json.loads(line)]}
chapter = CHAPTER.read_text()
P = 'E:VOL_III_A_MOTIVES_papers:'
V = 'E:VOL_III_A_MOTIVES:'
D = 'E:DOSSIER_MOTIFS:'
R = 'E:RESEARCH_SA06:'

# Semantic matches below were read individually. A related source is never
# silently promoted to an exact standalone theorem match.
specs = [
('prop:albanese-correspondence-ideal','ideal and both endpoints','',
 [R+'E.3a',D+'C-SA06-22',D+'C-SA06-23',D+'C-SA06-24',D+'C-SA06-25',D+'C-SA06-26',D+'C-SA06-27',D+'C-SA06-28',D+'C-SA06-29'],
 'No exact standalone Library entry in the supplied catalogue. The retained E.3a and atomic manuscript records contain the ideal/endpoints. Library435.1 has a different, stronger parameter-independence conclusion and is not substituted.',
 'Manuscript14/024–030; inherited b_cycle_equivalence.tex56–115; current statement and proof.',
 'Do not print an invented n.j; retain sourceplace and exact indexed provenance.'),
('prop:albanese-rectangle','divisibility and square-zero/tau product','',
 [R+'E.3a',D+'C-SA06-31',D+'C-SA06-37',D+'C-SA06-38'],
 'No exact standalone Library entry. Library435.9 is about products in the rational-equivalence Chow group over finite-field closures and specified complex rectangles; it is not the quotient square-zero proposition.',
 'Manuscript14/030,034,126,128; inherited b_cycle_equivalence.tex117–176.',
 'Do not conflate zero in the Albanese quotient with zero in CH.'),
('prop:albanese-parameter-multiplier','multiplier and tau invariance','',
 [R+'E.3a',D+'C-SA06-33',D+'C-SA06-34',D+'C-SA06-35',D+'C-SA06-36'],
 'No exact standalone Library entry for the fixed Alb(T) multiplier assertion. Ordinary abelian parametrization is known; Library437.3 contains that known parameter clause over C but does not state this fixed-multiplier theorem.',
 'Manuscript14/031–034; inherited b_cycle_equivalence.tex243–286.',
 'Cite Milne/ACMV where used; do not identify this with435.1.'),
('known:regular-representative-dimension','known miniversal cycle and dimension criterion','',
 ['E:reference:AchterCasalainaMartinVial2023','E:reference:ACMV2023'],
 'Known literature result, not a result-library theorem. Exact primary source: ACMV2023 Lemma4.7 pp104–106, Corollary4.8 p106, Proposition5.3 p110.',
 'records/CH02_CLASSICAL_SOURCES.tsv; records/CH02_PRIMARY_INPUT_FOLLOWUP.md.',
 'Use BCE-ACMVRegular2023 citation; no invented result-library number.'),
('ex:integral-point-division','rational correspondence need not act on integral points','',
 [D+'C-SA06-43'],
 'No exact standalone Library entry. The indexed torsion test is the same group obstruction: a nonzero2-torsion point prevents an additive half of the identity.',
 'Manuscript14/036; MPL_14_002-044_notes.md A23; inherited b_cycle_equivalence.tex290–304.',
 'Source-specific simple example; no n.j exists in the supplied catalogue.'),
('lem:bloch-kills-albanese-ideal','Bloch torsion map kills the parameter ideal',P+'thm-albanese-torsion',
 [P+'thm-albanese-torsion',R+'E.3e'],
 'Exact first clause of the surviving theorem435.2: invertible ell; integral N intersect ell-primary Chow torsion; Q_ell/Z_ell target.',
 'LIBRARY_UNITS.jsonl:2421; canonical albanese_parameters main theorem and specialization proof.',
 'Only this clause is mapped; stronger parameter and Suslin statements remain separate.'),
('thm:integral-albanese-cylinder','integral cylinder vanishing',P+'thm-albanese-torsion',
 [P+'thm-albanese-torsion',R+'E.3b',R+'E.3e'],
 'Exact second clause of435.2 with actual integral u_Z=0 and ell invertible. Historical characteristic-zero Abel–Jacobi route and uniform specialization route are separately retained in the present proof.',
 'LIBRARY_UNITS.jsonl:2421; canonical albanese_parameters main theorem; source E.3b/E.3e.',
 'No rationalized-premise extension; no characteristic-primary cohomology claim.'),
('ex:rationalized-albanese-cylinder','finite-field rationalized-premise counterexample','',
 [R+'E.3f'],
 'Exact mechanism of retained E.3f and the unindexed canonical example ex-albanese-rationalized-premise. The present elliptic equation uses +x rather than source -x; both are smooth elliptic curves over F5 and supply the same torsion-point argument.',
 'canonical albanese_parameters.tex365–366; source E.3f; current proof explicitly checks its own points.',
 'This example has no standalone LIBRARY.tsv entry;435.2 is the theorem it qualifies, not its own number.'),
('prop:morphic-albanese-detection','morphic quotient and rational-cylinder test',V+'prop-morphic-family-test',
 [V+'prop-morphic-family-test',R+'E.3t'],
 'Exact full-morphic family-test clause of401.4, including nontorsion detection. Its chain through Walker and ordinary targets is also printed nearby.',
 'LIBRARY_UNITS.jsonl:2037, full statement and proof; Walker2007 exact primary receipts.',
 'Do not replace full morphic target by finite-dimensional Walker target.'),
('eq:morphic-walker-ordinary','three successive surjections',V+'prop-morphic-family-test',
 [V+'prop-morphic-family-test',R+'E.3t'],
 'Exact chain in401.4; only the last arrow J_W to J_a is asserted to be an isogeny.',
 'LIBRARY_UNITS.jsonl:2037; Walker2007 Corollary5.9/Remark5.10 p932.',
 'The first morphic target need not be a finite-dimensional abelian variety.'),
('lem:elliptic-countable-periods','abstract countable-period lemma',V+'thm-morphic-abel-counterexample',
 [V+'thm-morphic-abel-counterexample',V+'prop-morphic-family-test'],
 'Extracted subargument from the proof of401.1 and the countability argument in401.4; no exact separately numbered Library lemma. The current abstract statement isolates its hypotheses.',
 'LIBRARY_UNITS.jsonl:2034 proof opening;2037 proof second paragraph.',
 'Print as an extracted argument from401.1, not as identity of whole theorem statements.'),
('thm:albanese-sixfold-family','existence and all-but-countably-many nontorsion points',V+'thm-morphic-abel-counterexample',
 [V+'thm-morphic-abel-counterexample',R+'E.3u'],
 'The present existential theorem is a consequence of the stronger library401.1 statement. The current proof uses Friedlander existence; the library fixes degree14, coefficients, a specified transcendental point and every embedding.',
 'LIBRARY_UNITS.jsonl:2034; current theorem and full independent sixfold receipts.',
 'The effective degree14 and prescribed-point clauses are not discharged by this existential placement.'),
('eq:lawson-elliptic-contraction','injective elliptic Lawson cylinder',V+'lem-morphic-elliptic-cylinder',
 [V+'lem-morphic-elliptic-cylinder'],
 'Same cap-product identity and injectivity mechanism as401.5. Current argument applies to the existential gamma; the source statement fixes the effective quadric family.',
 'LIBRARY_UNITS.jsonl:2038, proof; Walker2007 Theorem6.2 proof.',
 'Mechanism-level match; effective source data remain separately pending.'),
('ex:albanese-numerical-factor','algebraic times numerical may survive',V+'thm-morphic-abel-counterexample',
 [R+'E.3u',D+'C-SA06-32',D+'MP-SA06-14'],
 'Direct consequence of the sixfold construction401.1: alpha=p_E^*([a]-[0]), beta=p_Y^*gamma. It answers the exact14/030 numerical-factor question. No independent numbered Library corollary exists.',
 'LIBRARY_UNITS.jsonl:2034 and2038; inherited b_cycle_equivalence.tex887–900; current proof.',
 'Mark the link as a consequence; do not pretend401.1 is titled numerical-factor theorem.'),
]

rows=[]
for label,subject,entry,eids,scope,locator,limit in specs:
    chain=[]; survivor=entry
    while survivor and lib[survivor]['survivor']:
        if survivor in chain: raise ValueError('cyclic library survivor chain')
        chain.append(survivor); survivor=lib[survivor]['survivor']
    lr=lib.get(survivor,{})
    rows.append(dict(printed_label=label,subject=subject,label_present=str('\\label{'+label+'}' in chapter).lower(),
        source_eids=';'.join(eids),inventory_rows=';'.join(idx[e][0] for e in eids if e in idx),
        library_entry_eid=entry,library_survivor_eid=survivor,library_number=lr.get('library_number',''),
        library_url=lr.get('url',''),library_catalogue_line=lr.get('library_file_line',''),
        matching_scope=scope,opened_source_locator=locator,residual_or_limit=limit,
        status='source mapping only; no master admission or mathematical pass created'))
OUT.mkdir(exist_ok=True)
dest=OUT/'CH02_CURRENT_PRINTED_LIBRARY_MAP.tsv'
with dest.open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
md=['# Current Chapter 2 printed labels and result-library survivors','',
    'This is a source crosswalk, not an admission. Empty library fields mean that no exact standalone entry was found in the supplied catalogue. Related theorem links are explicitly distinguished from identity of statements. All source EIDs and survivor URLs are copied from supplied index data, not invented.','',
    '| Current label | Library link | Exact relationship |','|---|---|---|']
for r in rows:
    link=f"[{r['library_number']}]({r['library_url']})" if r['library_url'] else 'No standalone catalogue entry'
    md.append(f"| `{r['printed_label']}` | {link} | {r['matching_scope']} |")
md+=['','## Suggested insertion syntax','',
     'Use the existing `\\resultlibrary{number}{URL}` macro for exact theorem-clause matches. For extracted lemmas or consequences, add the words “argument extracted from” or “consequence of” before the link. The TSV preserves source EIDs and the limits of each match.','',
     'No new Chapter 2 inventory rows or check events are written by this program.']
(OUT/'CH02_CURRENT_PRINTED_LIBRARY_MAP.md').write_text('\n'.join(md)+'\n')
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'rows':len(rows),
         'with_library_link':sum(bool(r['library_url']) for r in rows),
         'without_standalone_library_entry':sum(not r['library_url'] for r in rows),
         'chapter_sha256_at_mapping':sha(CHAPTER),'library_tsv_sha256':sha(LIBPATH),
         'index_sha256':sha(INDEXPATH),'output_sha256':sha(dest),
         'master_files_edited':False,'chapter_edited':False,
         'admission_status':'No admissions; this crosswalk is for printing accurate inherited links.'}
(OUT/'CH02_CURRENT_PRINTED_LIBRARY_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
