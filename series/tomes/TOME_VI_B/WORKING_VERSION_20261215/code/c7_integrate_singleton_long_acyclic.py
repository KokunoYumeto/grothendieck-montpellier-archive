#!/usr/bin/env python3
"""Print both complete singleton-long-arrow methods and exact check scopes."""
import hashlib
import json
import re
from datetime import datetime, timezone
from c7_record_result import B, record_result, read, write

eid = 'E:FINMON:C:singleton-long-acyclic-corners'
draft = B/'work_notes/c7_b906_singleton_long_acyclic_corners_draft.tex'
draft_digest = 'faf17e850c7da52d66373d4e71d426b98595867fd786fd67297d7ca752b717dc'
assert hashlib.sha256(draft.read_bytes()).hexdigest() == draft_digest
raw = next(line for line in (B.parents[1]/'inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl').read_bytes().splitlines(keepends=True)
           if json.loads(line)['id'] == eid)
unit = json.loads(raw)
text = draft.read_text()
tagged = re.compile(r'\\\[((?:(?!\\\]).)*?)\\tag\{(\d+)\}\s*\\\]',re.S)
seen = []
def equation(match):
    n = int(match[2]);seen.append(n)
    return '\\begin{equation}'+match[1]+'\\label{eq:finmon-singleton-long-'+str(n)+'}\n\\end{equation}'
text = tagged.sub(equation,text)
assert seen == list(range(1,24)),seen
text = text.replace(r'\ref{lem:fin-line}(2)',r'\ref{lem:fin-line}CLAUSE_TWO_SPECIALIZATION')
text = re.sub(r'\((\d{1,2})\)',lambda m:r'\eqref{eq:finmon-singleton-long-'+m[1]+'}' if int(m[1]) in seen else m[0],text)
text = text.replace('CLAUSE_TWO_SPECIALIZATION','(2)')
old = (' \\alpha\\smile\\beta=0\n \\quad\\text{for all }\\;\n'
       ' \\alpha\\in H^p(BC;\\mathbb Q),\\\n'
       ' \\beta\\in H^q(BC;\\mathbb Q),\\qquad p,q>0.\n')
new = (' \\begin{gathered}\n \\alpha\\smile\\beta=0,\\\\\n'
       ' \\alpha\\in H^p(BC;\\mathbb Q),\\quad'
       ' \\beta\\in H^q(BC;\\mathbb Q),\\quad p,q>0.\n \\end{gathered}\n')
assert text.count(old)==1
text=text.replace(old,new)
text += r'''
\paragraph{Exact finite controls of the decisive maps.}
The source-exposed program \texttt{c7\_b906\_join\_coordinate\_control.py}
in \texttt{code/} constructs the literal endpoint category with two
\(C_2\) corners and one crossing arrow. It verifies all28 composable
associativity equations and all27 normalized basis-boundary identities
through degree five against the augmented join formula. Exact rational
row reduction gives zero reduced homology in degrees zero through four.
The trivial-corner join is the known interval control, with boundary
\((-1,1)\) and augmentation \((1,1)\). Omitting the second-block sign
makes their composite equal to2.

The same program checks220 rational instances of the exact change of
time in \eqref{eq:finmon-singleton-long-9} and35 interior triangle/suspension
inverse instances. Omitting the denominator in
\eqref{eq:finmon-singleton-long-22} sends the triangle weights
\((1/4,1/2,1/4)\), after the proposed inverse, to
\((3/8,1/2,1/8)\), and is rejected. Setting the two times equal is
also rejected at \(w=1/3,\tau=1/2\), where the actual value is
\(\lambda=1/4\). These finite checks test the stated identities;
the complete augmented contraction, quotient maps, and all-degree
cup conclusion are proved above.
'''
chapter='chapters/finmon_singleton_long_acyclic_corners.tex'
(B/chapter).write_text(text)
chapter_digest=hashlib.sha256((B/chapter).read_bytes()).hexdigest()
label='thm:finmon-singleton-long-acyclic-corners'
checks=('Root derived and saved the complete104-line first proof before reading the other proof or original. '
        'The separate worker saved its complete108-line proof before either exposure. Root fully read that '
        'proof, the complete original row266 including every proof line and metadata field, both full '
        'comparison notes, all527 draft lines, the exact local alias audit and all225 lines of the separate '
        'full-draft review. Both join acyclicity arguments, the exact homotopy time change, every multibar '
        'face, block-weight homeomorphism, finite object filtration, interval collapse and suspension '
        'coordinates were checked. Root then wrote and executed the new definition-based finite join/'
        'coordinate control and read its complete output. Final print edits only replace manual equation '
        'tags/references by common-style labels, wrap the same theorem display on two lines, and append '
        'the exact finite-control scope.')
credit=('Original exact assertion and strict-object-bar method: credited AI FINMON archive. Separate '
        'statement-first geometric endpoint proof: GPT-6 Astra Pro (OpenAI), root. Separate statement-first '
        'augmented-chain proof, original comparison, full bar expansion and draft: same model, '
        '/root/minimum25_reproof. Complete527-line draft review with original target closed: same model, '
        '/root/brief_review. Root final full reading, source-exposed finite control and printing. Both first '
        'proofs use the disclosed printed arbitrary-object-partition lemma. SERIES_BOOK_VI_C7; reasoning '
        'effort not exposed; no human expert review or novelty claim.')
records=('work_notes/c7_b906_root_statement_first.md; work_notes/c7_b906_singleton_long_statement_first.md; '
         'work_notes/c7_b906_full_original_and_root_comparison.md; '
         'work_notes/c7_b906_strict_bar_and_alias_supplement.md; '
         'work_notes/c7_b906_singleton_long_acyclic_corners_draft.tex; '
         'work_notes/c7_b906_full_printable_review.md; work_notes/c7_b906_exact_alias_audit.json; '
         'code/c7_b906_join_coordinate_control.py; work_notes/c7_b906_join_coordinate_control.json; '
         'work_notes/c7_b906_root_print_review.json')
stamp=record_result(
    row_id='B-00906',chapter=chapter,label=label,title='A singleton long arrow with rationally acyclic corners',
    environment='theorem',after='chapters/finmon_arbitrary_object_partitions',checks=checks,credit=credit,
    reason='The actual endpoint full category is the categorical join of its corners; its geometric Mayer–Vietoris and augmented-chain contractions both prove rational acyclicity. The explicit endpoint/middle open cover kills every positive rational cup product. A complete second route retains the strict-object multibar and gives an actual rational ring comparison to an unreduced suspension, with every map specified.',
    faithfulness='The complete original scope is retained for arbitrary small three-object linear categories: all forward hom-sets nonempty, singleton long hom-set and rationally acyclic corner classifying spaces. Every pair of positive cohomology degrees is covered; no finiteness, trivial-middle or projective-trivial-module assumption is added.',
    records=records,human_names='Allen Hatcher',human_sources='Hatcher2002',
    human_loci='Theorems3B.5 and3B.6 with full proofs pp274–276 and Corollary3B.7 p276; Section2.2 pp149–150; Section3.2 pp209–210 and Proposition3.10 p210; Proposition0.17 pp15–16.',
    human_reading='Root freshly read the local primary Hatcher text17480–17872, including the complete3B.5/3B.6 proofs and field corollary; the worker subsequently read the same complete excerpt. Earlier recorded full Mayer–Vietoris, relative-cup and contractible-subcomplex proof readings apply. No new full proof of the classical Kunneth theorem is claimed; the actual topology convention and exact uses are stated.',
    source_exposure='Root first proof saved10:14:33.446733UTC, separate worker first proof10:20:54.117932UTC, each before seeing the other proof or the full original. Worker first original exposure10:21:41.785484UTC, then full root comparison. The source bar route was expanded afterward. Root read the full527-line draft and complete original at about10:43–10:44UTC, after both first proofs; brief_review checked all527 lines with original target closed. Root finite control is expressly post-source and ran10:46:56.453618–10:46:56.464447UTC.',
    scope=unit['statement'],original_statement=unit['statement'],
    events=[('root','independent re-proof','Complete104-line geometric join/open-cover derivation saved before other-proof and original exposure, with disclosed arbitrary-partition prerequisite.'),
            ('/root/minimum25_reproof','independent re-proof','Complete108-line augmented-chain/open-cover derivation saved before other-proof and original exposure, using the same disclosed prerequisite.'),
            ('/root/brief_review','targeted proof check','All527 printable lines, both proofs, every multibar and quotient map, and exact specialization fully checked with original B906 closed; no gap found. No computation or build executed.'),
            ('root','targeted proof check',checks),
            ('root','computation or formal certificate','Fresh source-exposed definition program checks28 actual join-category associativity equations,27 integral basis-boundary identities through degree5, exact rational acyclicity through degree4,220 time changes and35 triangle/suspension inverse instances. Trivial-corner interval is the known case; omitted join sign, omitted suspension denominator and equal-time substitution all fail concretely. The finite scope does not replace the universal proofs.')],
    source_tier_basis='Two separately saved complete first proofs, complete original bar method retained, full additional draft review and root finite consistency control; exact maps printed.',
    literature_keys=['FinArchiveTwenty','Hatcher2002'])
h,rows=read('LITERATURE.tsv')
for r in rows:
    if r['key']=='Hatcher2002':
        r['reading_record'] += '; C7 B906 root fresh local text17480–17872: complete Theorem3B.5 proof pp274–275, complete Theorem3B.6 proof pp275–276 and field Corollary3B.7 p276, including the CW/product topology explanation. Worker subsequently read the same complete excerpt. Theorem3.15 statement/nearby context only at text13125–13160; no complete3.15 proof reading claimed. Exact map uses in B906 first proofs and full comparison.'
write('LITERATURE.tsv',h,rows)
review=dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),original_id=eid,
            original_record_sha256=hashlib.sha256(raw).hexdigest(),
            original_statement_sha256=hashlib.sha256(unit['statement'].encode()).hexdigest(),
            original_proof_sha256=hashlib.sha256(unit['proof'].encode()).hexdigest(),
            printed_at_utc=stamp,chapter=chapter,draft_sha256=draft_digest,chapter_sha256=chapter_digest,
            root_reading_scope=checks,library_number='',
            alias='E:FINMON_CP2:CP2:A-baseline-singleton-long',
            library_scope='Exact supplied source URL/alias retained. Local numerical field blank; no number invented. The attached audit reports its actual local-search scope and unsuccessful remote lookup.',
            comparison='Complete original assertion and bar route verified; both new endpoint methods and the full original route retained. No original source fault found.')
(B/'work_notes/c7_b906_root_print_review.json').write_text(json.dumps(review,indent=2)+'\n')
(B/'records/c7_singleton_long_acyclic_integration.json').write_text(json.dumps(review,indent=2)+'\n')
with (B/'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## C7 B906: endpoint join and exact suspension coordinates\n\nThe decisive endpoint comparison is the literal categorical-join isomorphism and its augmented chain map with sign(-1)^(r+1). The actual endpoint/middle cover kills every positive cup; its two complete homotopies have the printed point-dependent time change. The independent source method also remains complete, with every multibar direction, finite object-face filtration and suspension quotient. The new source-exposed program code/c7_b906_join_coordinate_control.py constructs the two-C2-corner endpoint category, checks28 associativity and27 basis-boundary equations, and computes exact low-degree rational ranks. The known trivial-corner case is the interval. Omitting the join sign gives augmented boundary composite2. It also checks220 time changes and35 suspension inverses; omitting the suspension denominator changes(1/4,1/2,1/4) to(3/8,1/2,1/8), and identifying equal times fails at w=1/3,tau=1/2. All universal topology and all-degree conclusions remain proved analytically.\n')
with (B/'HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## C7 B906: preserving three complete arguments and their maps\n\nRoot and minimum25_reproof separately saved complete endpoint/open-cover proofs before mutual or original exposure. Their endpoint acyclicity arguments use respectively the geometric join cover and an augmented-chain contraction; both are retained, and the exact change of time relates their cover homotopies. The later original comparison supplied a different full multibar route. The worker expanded every face and quotient map; brief_review read all527 draft lines with the original closed and found no gap. Root read every proof, comparison, audit and review, wrote the exact finite map control, and printed the theorem. The previously printed trivial-middle result is related through the literal face-bar product isomorphism and join quotient. The source catalogue leaves the B906 number blank; the exact URL and alias are retained without a guessed number.\n')
print('Printed source SHA256',chapter_digest)
