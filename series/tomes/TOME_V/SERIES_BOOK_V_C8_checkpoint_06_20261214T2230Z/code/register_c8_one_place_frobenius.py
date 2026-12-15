"""One-time registration of the complete checked one-place result."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil

B = Path('/workspace/scratch/296bc080f52a')
R = B / 'work/TOME_V'
W = R / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'
label = 'prop:period-one-place-frobenius'
eid = 'E:POLISH_TOPOLOGY_PERIODS:prop:one-place-frobenius'
current = 'BV-CURRENT-0458'
originals = ['BV-E-003520', 'BV-A-004114']
chapter = 'chapters/04_period_comparison.tex'

def read(name):
    with (R / name).open(newline='') as f:
        rd = csv.DictReader(f, delimiter='\t')
        return rd.fieldnames, list(rd)

def write(name, fields, rows):
    with (R / name).open('w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        wr.writeheader()
        wr.writerows(rows)

def add(name, data, key):
    fields, rows = read(name)
    assert not any(x[key] == data[key] for x in rows), (name, data[key])
    rows.append({k: data.get(k, '') for k in fields})
    write(name, fields, rows)

frozen = B / 'agent_work/one_place_frobenius_reproof.md'
assert hashlib.sha256(frozen.read_bytes()).hexdigest() == 'ade0a8d3f5a236f6ee1ad90b47d5f9c6dd228171d9c4f54716d393270b6ee903'
fragment = (B / 'agent_work/one_place_frobenius_section.tex').read_text()
assert '\\label{' + label + '}' in fragment
assert '\\label{proof:period-one-place-frobenius}' in fragment
assert '$' not in fragment and '\\tag{' not in fragment
path = R / chapter
tex = path.read_text()
assert '\\label{' + label + '}' not in tex
anchor = '\\subsection{Ordinary Frobenius and the theta correction}'
if anchor not in tex:
    pos = tex.rfind('\\subsection', 0, tex.index('\\label{prop:ordinary-theta-criterion}'))
else:
    pos = tex.index(anchor)
assert pos > 0
path.write_text(tex[:pos] + fragment + '\n\n' + tex[pos:])
statement = fragment[fragment.index('\\begin{proposition}'):fragment.index('\\end{proposition}') + len('\\end{proposition}')]
for source, dest in [
    ('one_place_frobenius_reproof.md', 'c8_one_place_frobenius_reproof.md'),
    ('one_place_frobenius_reproof.freeze.json', 'c8_one_place_frobenius_reproof.freeze.json'),
    ('one_place_frobenius_postfreeze_comparison.md', 'c8_one_place_frobenius_comparison.md'),
]:
    shutil.copyfile(B / 'agent_work' / source, W / dest)
with (W / 'c8_one_place_frobenius_root_comparison.md').open('a') as f:
    f.write('\n\nThe complete final 137-line worker comparison, all five new bibliography entries, and the exact final source-credit/proof-label additions were read before registration. The entire mathematical body had already been read and checked. Integrated at ' + now + '.\n')

reason = r'The full literal scope is proved: every number field, every unramified good place with \(p>2\), all residue degrees and both ordinary and supersingular fibers. The actual special-fiber \(q\)-Frobenius is lifted through the explicit covariant/dual filtration maps and the proper-model completion bijection. Non-CM and the exact endomorphism base-extension inverse give \([m]\); degree and the absolute semilinear norm force valuation \(1/2\), contradicting the integer value group. The displayed kernel map proves the rank-one-projector consequence.'
fields, events = read('CHECK_EVENTS.tsv')
new = []
for actor, outcome in [
    ('/root', 'Complete original statement, governing context, E/A records, entire frozen reconstruction, all publication mathematics, final comparison and bounded primary pages checked. ' + reason + ' Exact reading and exposure scopes: records/work_in_progress/c8_one_place_frobenius_root_comparison.md.'),
    ('/root/one_place_frobenius', r'Complete publication-assisted reconstruction frozen before original-target proof exposure at 2026-12-14T20:41:56.128851 UTC; 29556 bytes; SHA256 ade0a8d3f5a236f6ee1ad90b47d5f9c6dd228171d9c4f54716d393270b6ee903. The full subsequent source comparison and explicit covariant/contravariant expansion preserve all original hypotheses. Human-primary proof exposure and incidental snippets are recorded. No finite computation, human expert review, or proof-assistant certification is claimed.'),
]:
    event = dict(statement_id=label, date=now, who=who + '; ' + actor, type='targeted proof check', outcome=outcome)
    events.append(event)
    new.append(dict(event, record_at=f'CHECK_EVENTS.tsv:{len(events) + 1}'))
write('CHECK_EVENTS.tsv', fields, events)
checks = json.dumps(new, ensure_ascii=False)
refs = '; '.join(x['record_at'] for x in new)
fields, rows = read('INVENTORY.tsv')
assert not any(r['row_id'] == current for r in rows)
credit = 'William Messing; Pierre Berthelot; Barry Mazur; Alexander Grothendieck with Jean Dieudonné; James S. Milne; Lorenz Panny, Damien Robert and Alessandro Sferlazza; supplied AI statement; ' + who
for row in rows:
    if row['row_id'] in originals:
        assert not row['status']
        row.update(statement=statement, place=chapter, printed_label=label, status='proved', checks=checks, credited_to=credit, reason=reason, assessment_state='assessed', current_statement_ids=current, assessment_note='Full original assertion and all governing hypotheses retained. Original fields preserved. Primary-assisted frozen proof and post-freeze source comparison have separate exposure records.')
row = {k: '' for k in fields}
row.update(row_id=current, source='paper', source_id=label, kind='proposition', statement=statement, place=chapter, printed_label=label, status='proved', checks=checks, credited_to=credit, reason=reason, assessment_state='assessed', source_core_eid=eid, current_statement_ids=current, assessment_note='Complete symbolic proof with actual maps and inverses; no priority claim.')
rows.append(row)
write('INVENTORY.tsv', fields, rows)
locators = 'Original main.tex 866–884, governing context 812–902; expanded E physical record 546; A physical record 71; worklist U01175, B012; results library 400.21. Messing V.1.10 pp.157–158; BM1979 pp.27,32; Mazur–Messing Introduction III; EGAIII.1 pp.156–157; PRS2026 pp.12–13,35–37; Milne2008 pp.33,67–68.'
add('VERDICTS.tsv', dict(unit='U01175', item=eid, statement=statement, verdict='IN_PAPER', paper='TOME_V', label=label, reason='/'.join(originals) + '; ' + reason, source_opened=locators, check=refs), 'unit')
add('PROVENANCE_ACCESS.tsv', dict(statement_id=label, tier='d', origin='Complete elliptic assertion assembled from the cited human crystalline deformation, formal-completion and endomorphism results.', statement_faithfulness=reason, formal_or_ai_check=refs, human_expert_review='None newly recorded.', source_locators=locators, page='Awaiting the next matching build.'), 'statement_id')
add('PROVENANCE.tsv', dict(statement=label, role='uses', names='William Messing; Pierre Berthelot; Barry Mazur; Alexander Grothendieck; Jean Dieudonné; James S. Milne; Lorenz Panny; Damien Robert; Alessandro Sferlazza', sources='PeriodMessingCrystals1972; PeriodBerthelotMessingCrystalline1979; PeriodMazurMessingUniversal1974; PeriodEGAIII1; PeriodPannyRobertSferlazza2026; PeriodMilneAV2008; C3EllipticOriginal2026AI', locators=locators, new_and_whose='Complete exact-map assembly by ' + who + '; no priority claim.', read='records/work_in_progress/c8_one_place_frobenius_root_comparison.md; c8_one_place_frobenius_reproof.md; c8_one_place_frobenius_comparison.md', checked_by=who + '; /root; /root/one_place_frobenius', checked_at=now), 'statement')
add('LIBRARY_LINKS.tsv', dict(eid=eid, library_number='400.21', tome='TOME_V', label=label), 'eid')

entries = (B / 'agent_work/one_place_frobenius_bibliography.bib').read_text()
bib = R / 'TOME_references.bib'
bt = bib.read_text()
for key in re.findall(r'@\w+\{([^,]+),', entries):
    assert '{' + key + ',' not in bt
bib.write_text(bt + '\n' + entries)
sources = [
    ('PeriodMessingCrystals1972', 'William Messing', 'The Crystals Associated to Barsotti–Tate Groups: With Applications to Abelian Schemes', '1972', 'https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/messing72.pdf', 'agent_work/one_place_frobenius_Messing1972.pdf', 'Root native150,151,157,158 and extracted V.1.6/V.1.10 context, V.2.3.6 on170–171. Worker additional actual scopes and pre-freeze proof exposure retained in frozen log. Only the abelian morphism criterion between given lifts is imported.'),
    ('PeriodBerthelotMessingCrystalline1979', 'Pierre Berthelot; William Messing', 'Théorie de Dieudonné cristalline I', '1979', 'https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Berthelot-Messing.pdf', 'primary_review_c8/BerthelotMessing1979.pdf', 'Root native27 and32; Section3(3.1) and Section5.1(b), including Hodge compatibility. Worker broader extracted pages and actual native32 disclosed. Underlying module-crystal duality is used with the explicit annihilator transport.'),
    ('PeriodMazurMessingUniversal1974', 'Barry Mazur; William Messing', 'Universal Extensions and One Dimensional Crystalline Cohomology', '1974', 'https://link.springer.com/content/pdf/bfm:978-3-540-37933-1/1', 'agent_work/one_place_frobenius_MazurMessing1974_front.pdf', 'Root and worker native IntroductionIII, Theorem1. Worker publisher front matterIII–VII. The body of I.4 was not read. The needed filtration restriction is derived by the printed infinitesimal line-bundle-with-connection cocycles.'),
    ('PeriodEGAIII1', 'Alexander Grothendieck, with Jean Dieudonné', 'Éléments de géométrie algébrique III. Étude cohomologique des faisceaux cohérents I', '1961', 'https://www.numdam.org/item/PMIHES_1961__11__5_0.pdf', 'agent_work/one_place_frobenius_EGAIII1.pdf', 'Root and worker native156–157, Theorem5.4.1 and Scholie5.4.2. Exact morphism-completion bijection for the already given proper model, with its inverse and the group-law faithfulness argument.'),
    ('PeriodPannyRobertSferlazza2026', 'Lorenz Panny; Damien Robert; Alessandro Sferlazza', 'Hensel-Lifting Black-Box Algorithms and Fast Trace Computation for Elliptic-Curve Endomorphisms', '2026-09-28', 'https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/lifting_traces.pdf', 'primary_review_c8/LiftingTraces2026.pdf', 'Root native12,13,35,36,37; worker target morphism statement and AppendixB before original-target exposure. Exact use is the contravariant morphism criterion for two given abelian lifts. No arbitrary higher-dimensional essential-surjectivity assertion is imported. A separate statement-only assessment of the complete Theorem3.4 is ongoing without a source verdict.'),
]
for key, authors, title, date, url, local, scope in sources:
    add('LITERATURE.tsv', dict(identifier=key, authors=authors, title=title, date=date, used_for='Complete one-place absolute Frobenius proposition and its exact comparison maps.', reading_scope=who + '; ' + scope + ' No whole-volume verification is claimed.', address=url, local_source_sha256=hashlib.sha256((B / local).read_bytes()).hexdigest()), 'identifier')
fields, literature = read('LITERATURE.tsv')
for row in literature:
    if row['identifier'] == 'PeriodMilneAV2008':
        row['reading_scope'] += '\n\nC8 one-place use: root actually viewed native33,67,68; Theorem7.2 with its full degree proof, Proposition16.1 and complete displayed Corollary16.4 proof. The external Mumford rigidity proof was not read. The needed arbitrary algebraically closed extension inverse is proved directly in the new text. Worker exposures are separately retained.'
write('LITERATURE.tsv', fields, literature)
add('GLOSSARY.tsv', dict(french='Frobenius cristallin absolu à une place', english='absolute crystalline Frobenius at one place', notation=r'\(\varphi=CF_KC^{-1}\)', meaning=r'The transported absolute \(\sigma\)-semilinear crystalline action at an unramified good place. Its residue-degree iterate is the pullback of the actual special-fiber \(q\)-Frobenius.', defined_tome=label, notes=r'The kernel map satisfies \(\ker(\varphi P\varphi^{-1})=\varphi(\ker P)\).'), 'english')

p = R / 'TOME.tex'
t = p.read_text()
anchor = 'p.~\\pageref{prop:ordinary-theta-criterion}.\n\\end{enumerate}'
assert t.count(anchor) == 1
t = t.replace(anchor, r'''p.~\pageref{prop:ordinary-theta-criterion}.
\item At every unramified good place of residue characteristic
\(p>2\), absolute crystalline Frobenius fails to preserve the
Hodge line of a non-CM elliptic curve over any number field.
The full proof includes every residue degree and both reduction types,
with the explicit projector-kernel consequence;
Proposition~\ref{prop:period-one-place-frobenius},
p.~\pageref{prop:period-one-place-frobenius}.
\end{enumerate}''', 1)
p.write_text(t)
p = R / 'NEW_FINDINGS.md'
t = p.read_text().replace('Eight complete source assertions are now printed in the period chapter, through CURRENT0450–0457.', 'Nine complete source assertions are now printed in the period chapter, through CURRENT0450–0458.', 1).replace('Their sixteen original E/A rows have individual proved dispositions', 'Their eighteen original E/A rows have individual proved dispositions', 1)
t += '\n\n## Absolute Frobenius at one good place — ' + now + '\n\n' + reason + '\n\nThe complete checked source assertion is CURRENT0458, through BV-E-003520/BV-A-004114, worklist U01175 and results library400.21. The primary-source-assisted freeze, original comparison and post-freeze duality expansion retain their actual exposure records. No source error was found in this original proposition.\n'
p.write_text(t)
p = R / 'PLAN_OF_TOME.tex'
t = p.read_text().replace('ordinary Frobenius corrections and harmonic Maass primitives', 'ordinary Frobenius corrections, the non-CM absolute Frobenius obstruction at every unramified good place, and harmonic Maass primitives', 1)
p.write_text(t)
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Complete one-place Frobenius proposition integrated — ' + now + '\n\nCURRENT0458 decides BV-E-003520/BV-A-004114, worklist U01175, results library400.21. ' + reason + '\n\nTwo targeted-proof-check events ' + refs + ' preserve the actual primary-assisted and post-freeze scopes. This gives eighteen original decisions and nine complete results in C8. The five new bibliography entries contain publication metadata only; the unchanged completion checker conflict remains.\n')
statefile = W / 'c8_current_state.json'
s = json.loads(statefile.read_text())
s['utc'] = now
for name in ['INVENTORY', 'CHECK_EVENTS', 'PROVENANCE_ACCESS', 'PROVENANCE', 'LIBRARY_LINKS', 'VERDICTS', 'SOURCE_FINDINGS', 'LITERATURE']:
    s['counts'][name] = len(read(name + '.tsv')[1])
s['counts']['blank_status'] = sum(not r['status'].strip() for r in rows)
s['counts']['current_statements'] = sum(r['row_id'].startswith('BV-CURRENT-') for r in rows)
s['counts']['bib_entries'] = len(re.findall(r'@\w+\s*\{', bib.read_text()))
s['original_rows_decided_this_session'] = 18
s['current_results_added_this_session'] = 9
statefile.write_text(json.dumps(s, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(utc=now, current=current, originals=originals, events=refs, counts=s['counts']), indent=2))
