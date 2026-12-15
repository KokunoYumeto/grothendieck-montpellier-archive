from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, hashlib, shutil, collections

B = Path('SERIES_BOOK_III_C6')
A = B / 'TOME_III_A'
W = A / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
label = 'prop:c6hfg-formal'
rid = 'A-af3d2f89240f0ec003ab'
rel = 'chapters/01au_harmonic_formal_obstruction.tex'

def load(name):
    with (A/name).open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)

def save(name, fields, rows):
    with (A/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        w.writeheader(); w.writerows(rows)

frozen = {
    W/'01au_harmonic_formal_obstruction.tex': 'ec052daacceab4da1889270b46bcc8c659007c8f0787a98d34bf6428d92ef283',
    W/'C6_harmonic_formal_comparison.md': '9d4dbf7e94a96af9174a17cc20937870ac7975c485c8f809867bc87b371a015a',
    W/'C6_harmonic_formal_fresh.tex': 'b9daf5afbaee58107462b0cb0d61fac5ac4a209c8a417424b9cd20f957b955bf',
    A/'code/c6_harmonic_formal_fresh_control.py': '409282acc447943514d598b237433797ed13af67b781a5a5df5a9319ccff3105',
    W/'C6_harmonic_formal_obstruction_source_aware.tex': 'a54c0131df642a01cbc94a3cb045e4fe9f6c181f2f2c1fa79b997efaf82cfae4',
}
for p, h in frozen.items():
    assert hashlib.sha256(p.read_bytes()).hexdigest() == h, p

ih, inv = load('INVENTORY.tsv')
row = next(r for r in inv if r['row_id'] == rid)
assert not row['status']
raw = {r['row_id']: r['source_statement'] for r in inv}
src = (W/'01au_harmonic_formal_obstruction.tex').read_text()
assert not (A/rel).exists()
# Same wording, with ordinary proof headings as required by the actual CP07
# LuaLaTeX failure. The frozen mathematical proposal remains unchanged.
src, heading_count = re.subn(r'\\paragraph\{([^{}]*)\}',
                           lambda m: r'\par\medskip\noindent\textbf{' + m[1] + r'}\enspace', src)
assert heading_count > 0
statements = list(re.finditer(r'\\begin\{(proposition|theorem|lemma|corollary)\}.*?\\end\{\1\}', src, re.S))
assert len(statements) == 1
statement = statements[0].group()
assert r'\label{' + label + '}' in statement
assert r'\label{prop:harmonic-formal-residue-gap}' in statement
assert src.count(r'\begin{proof}') == 2
new_labels = re.findall(r'\\label\{([^{}]+)\}', src)
assert len(new_labels) == len(set(new_labels))
existing_labels = set()
for p in (A/'chapters').glob('*.tex'):
    existing_labels.update(re.findall(r'\\label\{([^{}]+)\}', p.read_text()))
assert not existing_labels.intersection(new_labels)
(A/rel).write_text(src)
p = A/'TOME_BODY.tex'; body = p.read_text()
marker = r'\input{chapters/02_relation_IV_outer_reduction.tex}'
assert body.count(marker) == 1
p.write_text(body.replace(marker, r'\input{' + rel + '}\n' + marker, 1))

eh, events = load('CHECK_EVENTS.tsv')
new = []
def event(suffix, actor, kind, scope, record):
    cid = 'C6-A-HARMONIC-FORMAL-' + suffix
    assert not any(e['check_id'] == cid for e in events)
    e = dict(statement_id=label, date=now,
             who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / ' + actor,
             type=kind, outcome='PASS: the entire native formal nonimplication, with two complete integral constructions',
             scope=scope, record=record, check_id=cid)
    events.append(e); new.append(e)

event('SOURCE', 'root', 'targeted proof check',
      'Root read the entire supplied harmonic formal statement/proof before reconstructing the257-line coefficient-idempotent proof, frozen20:41:55.554116UTC. Re-derived the simultaneous arithmetic seed rho_ell=2e2, the four-residue Anderson count, full coefficient patch, all integral Schreier-coordinate vanishing, exact dyadic identities and constant torsion/logarithmic distinction. Source-aware, with no clean target-proof independence claim.',
      'records/work_in_progress/C6_harmonic_formal_obstruction_source_aware.tex')
event('INDEPENDENT', 'harmonic_formal_fresh', 'independent re-proof',
      'The544-line statement-led proof froze20:56:14UTC before the received target proof, root reconstruction or01an formal construction was read. It used the expressly supplied arithmetic joint-image, beta, Anderson and harmonic-character statements as shared inputs. It constructed full coefficient-five tame-Teichmueller data, proved axes/divisibility and every integral coordinate by cyclic Schreier accounting, retained wild-root multiplicities, and exhibited the nontrivial harmonic sign. The parent-supplied initial E_n transcription error was corrected as a statement-only input before freeze and remains disclosed. No independent proof of the shared deep inputs is claimed.',
      'records/work_in_progress/C6_harmonic_formal_fresh.tex; code/c6_harmonic_formal_fresh_control.py; records/work_in_progress/C6_harmonic_formal_fresh_control_output.txt')
event('COMPARISON', 'harmonic_formal_fresh', 'targeted proof check',
      'After the freeze, read the whole root source-aware proof, its control/output, received target statement/proof, the relevant full arithmetic and Fourier arguments in01an and exact cited joint-Kummer/harmonic interfaces. The complete comparison identifies two distinct methods and preserves all hypotheses. The439-line synthesis prints one native proposition with two full harmonic proofs and cites the already printed common Fourier machinery once. No new pre-exposure credit for that comparison or general machinery.',
      'records/work_in_progress/C6_harmonic_formal_comparison.md; records/work_in_progress/01au_harmonic_formal_obstruction.tex')
event('ROOT', 'root', 'targeted proof check',
      'Root read all544fresh-proof lines, all242program lines, all439synthesis lines and the entire comparison by21:04:53UTC; re-derived each step. Checked coefficient versus arithmetic idempotents, Zhat-linearity rather than Lambda-linearity, multiplicativity rather than additivity of Teichmueller lift, full Frobenius-compatible branches, direct Schreier coefficient formula, all n=5^e m root multiplicities and actual norm-one harmonic test. Reused the complete previously printed Fourier proof at its exact label. Integration changes only proof-heading typography; frozen files remain unchanged. No actual GT counterexample is asserted.',
      rel + '; records/work_in_progress/C6_harmonic_formal_comparison.md')
event('CONTROLS', 'root and harmonic_formal_fresh', 'computation or formal certificate',
      'Root wrote/read/ran the source-aware control20:41:46UTC:288CRT cases,15552coordinate cases,864adverse cases and12primes5–43. Root read and reran the separate fresh program20:57:38UTC: full C4 beta equations at five, integral lifts modulo5^8, E1/E2/E4,16CRT projectors/32branch evaluations, axis and divisibility checks,2205definition-based Schreier word cases, and E5=(1,-1,1,-1) while every logarithmic derivative vanishes. Tests reject a nonnorm-one ambient square test, false additivity and the loss of torsion constants. Finite controls supplement the proofs and do not establish GT membership or the infinite completed identities.',
      'code/c6_harmonic_formal_obstruction_controls.py; code/c6_harmonic_formal_obstruction_controls.json; code/c6_harmonic_formal_fresh_control.py; records/work_in_progress/C6_harmonic_formal_fresh_control_output.txt')

row.update(statement=statement, printed_label=label, status='proved',
           place='Chapter1; '+rel+'; '+r'\pageref{'+label+'}; pending scheduled CP08 build.',
           credited_to='Received AI formal-obstruction argument; Anderson arithmetic input as stated by Furusho at the cited primary locator; existing actual Kummer and harmonic theorems; current coefficient-idempotent and separate tame-Teichmueller derivations.',
           reason='The entire unchanged native nonimplication is proved by two complete constructions in the full integral Alexander ring. Each proof makes every premise and the failed harmonic test explicit.',
           origin='Received formal-obstruction theorem with a distinct statement-led full integral method.',
           statement_faithfulness='Literal native statement is printed unchanged in scope. All source_statement bytes are preserved; the countermodels are formal data, not asserted actual GT elements.',
           formal_or_ai_check='One separate same-model statement-led re-proof at explicit shared interfaces, source-aware reconstruction, substantive comparison, complete root check and two definition-control families at the actual recorded scopes.',
           human_expert_review='No human expert manuscript review claimed.',
           processing_state='Whole native occurrence integrated immediately after completed checks; two full methods retained.',
           publication_boundary='Formal integral Alexander nonimplication only; no universal failure or actual GT realization is asserted.')
checks = json.loads(row['checks']); checks.setdefault('this_run', []).extend(new)
row['checks'] = json.dumps(checks, ensure_ascii=False, separators=(',', ':'))
assert all(raw[r['row_id']] == r['source_statement'] for r in inv)
save('INVENTORY.tsv', ih, inv); save('CHECK_EVENTS.tsv', eh, events)
lh, links = load('LIBRARY_LINKS.tsv')
assert not any(r['eid'] == row['source_id'] for r in links)
links.append(dict(eid=row['source_id'], library_number='152.146', tome='TOME_III_A', label=label, theorem_number='', page=''))
save('LIBRARY_LINKS.tsv', lh, links)
th, tiers = load('HUMAN_ACCESS_TIERS.tsv')
tiers.append(dict(statement_id=label, tier='d', scope='New formal constructions from already checked arithmetic/theoretic interfaces. The human arithmetic Anderson theorem is used through Furusho2003, p101, at the prior bounded primary-reading scope; original Anderson proof unread.', evidence=rel+'; CHECK_EVENTS.tsv', recorded_at=now))
save('HUMAN_ACCESS_TIERS.tsv', th, tiers)
ph, prov = load('PROVENANCE.tsv')
prov.append(dict(statement=label, role='Two distinct complete formal-obstruction methods and their source limits',
                 names='Received arithmetic-quotient AI authors; Anderson as stated by Hidekazu Furusho; current root and harmonic_formal_fresh',
                 sources='C5AArithmeticQuotient2026; C5AArithmeticQuotientNov2026; C5AFurusho2003; prior joint-Kummer and harmonic theorems',
                 locators='Native152.146; harmonic_residue_characters.tex statement112–118 and proof119–156; Furusho2003 Section2.3/Remark2.4 p101; canonical lem:c6obs-arithmetic-exponent and eq:c6fresh-Fourier/eq:c6fresh-tame-map.',
                 new_and_whose='Source-aware arithmetic coefficient projection works at every chosen prime>=5. Separate statement-led harmonic Teichmueller collapse at five is a distinct complete method. The already printed general Fourier argument is cited once and receives no new independence claim.',
                 read='Actual source/fresh/comparison/root reading scopes are in the five new CHECK events. Parent E_n transcription correction is disclosed; no human-source erratum is inferred. No additional human primary reading beyond prior recorded Furusho scope.',
                 checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root', checked_at=now))
save('PROVENANCE.tsv', ph, prov)
bh, literature = load('LITERATURE.tsv')
for r in literature:
    if r['identifier'] in {'C5AArithmeticQuotient2026', 'C5AArithmeticQuotientNov2026', 'C5AFurusho2003'}:
        r['where_used'] += ' | '+rel+'; '+label+'.'
        if r['identifier'] == 'C5AFurusho2003':
            r['how_used'] += ' | Arithmetic Anderson monomial only for actual harmonic seeds, at Section2.3 and Remark2.4 p101; the formal operations and their coordinate/logarithmic checks are proved separately.'
        else:
            r['how_used'] += ' | Received formal harmonic coefficient-idempotent obstruction; source-aware method credit, distinct from the current separate Teichmueller construction.'
save('LITERATURE.tsv', bh, literature)

note = '\n## Harmonic formal nonimplication integrated — '+now+'\n\nNative152.146 is proved and printed in01au with both full integral methods. The arithmetic coefficient projection works at each prescribed prime>=5; the distinct fresh tame-Teichmueller construction at five proves the same complete native statement. Every integral Kummer coordinate and logarithmic Anderson derivative vanishes, all dyadic identities hold, and the specified harmonic norm-one square test fails. The nontrivial Anderson constants are retained. The data are formal; no actual GT realization is claimed. Five actual scoped check events added, one native occurrence decided, no auxiliary theorem manufactured. Native source cells remain unchanged. These post-CP07 sources await the scheduled21:52UTC build.\n'
for p in [B/'PROGRESS_LEDGER.md', A/'NEW_FINDINGS.md', A/'REPORT.md']:
    with p.open('a') as f: f.write(note)
with (A/'DECISIVE_STEPS.md').open('a') as f:
    f.write(r'''

## C6: the harmonic formal residue gap

The coefficient projection uses two different idempotents: the actual arithmetic seed has rational-prime coordinate \(2e_2\), while the formal Alexander coefficient is projected by \(e_\ell\). Their product is zero, so every integral Schreier coordinate vanishes, whereas the prime-index Anderson residue still has half-order power \(-1\). Its torsion constant has zero logarithmic derivative; replacing that assertion by \(E_n=1\) is rejected explicitly. The second method uses the multiplicative, nonadditive Teichmüller map on every tame branch at coefficient five. Divisibility by \((X-1)(Y-1)\) is checked on axes and away from them, and the cyclic Schreier formula makes the coordinate vanishing integral. The \(5^e\) multiplicities in the denominator of \(E_{5^em}\) are retained. The finite shadow has \(W=3\), \(W^2=-1\) over \(\mathbb F_5\), and \(E_5=(1,-1,1,-1)\), rejecting the loss of torsion constants. Both full constructions, not just finite shadows, are printed. Neither supplies a GT element.
''')
shutil.copy2(__file__, A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at': now, 'inventory': len(inv), 'counts': dict(collections.Counter(r['status'] for r in inv)), 'checks': len(events), 'links': len(links), 'tiers': len(tiers), 'provenance': len(prov), 'proof_headings_reformatted': heading_count}, indent=2))
