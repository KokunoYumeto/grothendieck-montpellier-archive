from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, hashlib, shutil, collections, difflib

B = Path('SERIES_BOOK_III_C6')
A = B / 'TOME_III_A'
W = A / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
rel = 'chapters/01av_gentle_frames.tex'
label = 'thm:eighth-two-compatibility'
rid = 'A-3821949800be4d92b09e'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def load(name):
    with (A / name).open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)

def save(name, fields, rows):
    with (A / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        w.writeheader()
        w.writerows(rows)

expected = {
    A / rel: '2a56463cd02e3bf72181a5b36db0c76a46f17f7ec55293f13f5e8aaa6ace87e9',
    W / 'C6_gentle_frames_complete_proposal.tex': '15dacf75b938fe22bf68841488a4a96aa573823012c40454f04528bf8a1c7918',
    W / 'C6_gentle_frames_final_proposal.tex': 'e8942abf28215829a4f5abe2d16a5396581491fcc535fab877b7ca287adc4c58',
    W / 'C6_gentle_frames_final_proposal.patch': '54b927aab615db070868f131a1cba443ec3ff9522cac22bfde1b2b25a837a085',
    W / 'C6_gentle_eighth_two_independent_postfreeze_comparison.md': '76c54519c4de966813e0d7f07edc78c83a81aa22af08b7041a917a8f5600ded1',
}
for path, digest in expected.items():
    assert sha(path) == digest, path
assert Path('checkpoints/C6_08/SERIES_BOOK_III_C6_checkpoint_08_manifest.json').exists()

old = (A / rel).read_text()
base = (W / 'C6_gentle_frames_complete_proposal.tex').read_text()
src = (W / 'C6_gentle_frames_final_proposal.tex').read_text()
ops = difflib.SequenceMatcher(None, base.splitlines(True), src.splitlines(True), autojunk=False).get_opcodes()
assert all(tag in {'equal', 'insert'} for tag, *_ in ops)
assert sum(tag == 'insert' for tag, *_ in ops) == 2
oldops = difflib.SequenceMatcher(None, old.splitlines(True), base.splitlines(True), autojunk=False).get_opcodes()
assert all(tag in {'equal', 'insert'} for tag, *_ in oldops)
labels = re.findall(r'\\label\{([^{}]+)\}', src)
assert len(labels) == len(set(labels))
other_labels = set()
for p in (A / 'chapters').glob('*.tex'):
    if p != A / rel:
        other_labels.update(re.findall(r'\\label\{([^{}]+)\}', p.read_text()))
assert not set(labels) & other_labels
statement = next(m.group() for m in re.finditer(r'\\begin\{theorem\}.*?\\end\{theorem\}', src, re.S)
                 if r'\label{' + label + '}' in m.group())

ih, inv = load('INVENTORY.tsv')
by = {r['row_id']: r for r in inv}
raw = {r['row_id']: r['source_statement'] for r in inv}
assert by[rid]['status'] == ''
eh, events = load('CHECK_EVENTS.tsv')
prior = [e for e in events if e.get('check_id', '').startswith('C6-A-GENTLE-EIGHTH-')]
assert len(prior) == 6
assert any(e['type'] == 'independent re-proof' for e in prior)
cid = 'C6-A-GENTLE-EIGHTH-FINAL-COMPARISON'
assert not any(e.get('check_id') == cid for e in events)
event = dict(
    statement_id=label + '; lem:eighth-two-normalized-gentle', date=now,
    who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root and harmonic_formal_fresh',
    type='targeted proof check',
    outcome='PASS: complete native theorem and every distinct complete method integrated',
    scope='After the independent freeze at 22:10:07 UTC, harmonic_formal_fresh read both full indexed proofs 316/332, all 699 baseline lines and the entire 179-line comparison. The unavailable November original was not read. Root had already read all 640 independent and 511 outline-informed proof lines, both programs and prior syntheses, and rerun their controls. At 22:18 UTC root read the complete final 134-line diff and 178-line comparison and rederived every new UT4 identity. The 813-line final synthesis is insertion-only: every byte of the 699-line baseline, hence all 432 canonical lines, remains. Arithmetic kernel matching and direct Theta16 are two whole-theorem methods; finite UT4 centralizer extraction is a distinct alternative subargument, not a third whole-theorem method. Original frame-coordinate scope, both reinterpretation gates, all human-source credits and accepted-component limits remain. No redundant computation or human expert review is claimed.',
    record=rel + '; records/work_in_progress/C6_gentle_frames_final_proposal.patch; records/work_in_progress/C6_gentle_eighth_two_independent_postfreeze_comparison.md',
    check_id=cid,
)
events.append(event)
r = by[rid]
r.update(
    statement=statement, printed_label=label, status='proved',
    place='Chapter 1; ' + rel + '; integrated after CP08 capture, pending scheduled CP09 pagination.',
    credited_to='Received H17/GT_AFTER_H17 AI frame and arithmetic kernel-matching method; named human inputs at the exact cited scopes; current direct Theta16 method and finite UT4 alternative.',
    reason='Every native clause is proved: whole-target continuous character and exact congruence kernel, identity for every gentle multiplier-one frame, and the full-GT exceptional-coordinate consequence.',
    origin='Received AI theorem and method; complete current synthesis with separately frozen whole-target reconstruction and distinct direct congruence proof.',
    statement_faithfulness='The complete literal native theorem and full indexed proof were compared. Its original frame coordinate is retained; source_statement is byte-for-byte unchanged.',
    formal_or_ai_check='Complete source-aware proofs, a separate target-unseen whole-main reconstruction with disclosed accepted components, full root re-derivations, two definition-based program reruns, and final insertion-only comparison. All are AI procedures; no human expert review.',
    human_expert_review='No human expert manuscript review claimed.',
    processing_state='Whole native main theorem integrated immediately after completed checks and capture of the already compiled CP08 state.',
    publication_boundary='No equality of frame and Schreier/Ihara coordinates is asserted on the entire gentle group. The necessary kernel-inclusion and modulo-eight reinterpretation gates remain explicit. The arithmetic field and full Tate-image inputs retain their earlier proof and source scopes.',
)
for target in [r, by['A-66d2d1c73c9fd63f2fd8']]:
    checks = json.loads(target['checks'])
    checks.setdefault('this_run', []).append(event)
    target['checks'] = json.dumps(checks, ensure_ascii=False, separators=(',', ':'))
assert all(r['source_statement'] == raw[r['row_id']] for r in inv)

lh, links = load('LIBRARY_LINKS.tsv')
assert not any(x['eid'] == r['source_id'] for x in links)
links.append(dict(eid=r['source_id'], library_number='152.206', tome='TOME_III_A',
                  label=label, theorem_number='', page=''))
ph, prov = load('PROVENANCE.tsv')
prov.append(dict(
    statement=label, role='Whole native theorem; both whole proofs and distinct centralizer subargument',
    names='Received H17/GT_AFTER_H17 AI authors; Herfort, Ribes, Harbater, Schneps at prior bounded inputs; harmonic_formal_fresh, cubic_tame_fresh, inspect_attachments and root',
    sources='C5AH17RelationIV2026; C5AArithmeticQuotientNov2026; C5AHerfortRibes1985; IVHS2000; earlier canonical Gaussian division-field and Tate-image proofs',
    locators='H17 def:rho; full indexed proofs316/332; exact prior human locators retained in the signed-action and arithmetic component proofs.',
    new_and_whose='Native arithmetic frame-kernel matching is retained once. The outline-informed direct Theta16 proof is retained fully. The separately frozen whole-target reconstruction agrees with both and adds finite UT4 extraction of the integral class-two coordinate. This is not a third whole-theorem method or a new proof of deep accepted inputs.',
    read='Root read every line of both whole reconstructions, both complete programs and exposures, all source-aware syntheses, both complete postfreeze comparisons and the final exact diff. Final proposal preserves all earlier text.',
    checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root and separate same-model workers',
    checked_at=now,
))
th, tiers = load('HUMAN_ACCESS_TIERS.tsv')
tiers.append(dict(statement_id=label, tier='d',
    scope='Current whole deduction from the exactly cited and previously proved signed-frame, arithmetic field and full Tate-image interfaces. One statement-led whole-target reconstruction was frozen before target-proof exposure; it does not independently reprove those accepted deep components. No new human expert review or primary PDF reading.',
    evidence=rel + '; C6-A-GENTLE-EIGHTH-INDEPENDENT/OUTLINE/COMPLETE-ROOT/COMPLETE-CONTROLS/FINAL-COMPARISON', recorded_at=now))

(A / rel).write_text(src)
save('INVENTORY.tsv', ih, inv)
save('CHECK_EVENTS.tsv', eh, events)
save('LIBRARY_LINKS.tsv', lh, links)
save('PROVENANCE.tsv', ph, prov)
save('HUMAN_ACCESS_TIERS.tsv', th, tiers)

note = r'''
## Whole gentle eighth-root compatibility integrated — TIME

Native 152.206 is proved in its original frame-coordinate convention and printed in the gentle-frame section. The continuous character on the entire Gaussian level-four target has exact kernel the congruence subgroup modulo sixteen, and
\[
\nu_2(W_h)=\frac{\rho_2^{\mathrm{fr}}(h)}2\pmod4
\qquad(h\in M_0).
\]
The exceptional eighth-root coordinate of two consequently vanishes on full GT, using the coordinate comparison only on that group. The arithmetic frame-kernel matching proof and the direct \(\Theta_{16}\) proof are both complete. The separate whole-main reconstruction froze before target-proof exposure, with all accepted component and prior-exposure limits recorded. It supplies the additional finite \(\operatorname{UT}_4(\mathbb Z/n)\) extraction of the class-two coefficient for every modulus. The source symmetry argument remains, and this alternative subargument is not counted as a third whole-theorem method. All previous canonical text is retained. The whole gentle Schreier-coordinate reinterpretation still requires its separately printed kernel and modulo-eight conditions.

The six earlier actual checks are reused, with one new final-comparison event. No duplicate control was run and no supporting row was added. The CP08 archive was already captured with its coherent 494-page build and all these proofs as useful WIP; the current source now includes the theorem and awaits the scheduled CP09 build. The complete native source cell is unchanged.
'''.replace('TIME', now)
for p in [B / 'PROGRESS_LEDGER.md', A / 'NEW_FINDINGS.md', A / 'REPORT.md', A / 'OPEN_DECISIONS.md']:
    with p.open('a') as f:
        f.write(note)
with (A / 'DECISIVE_STEPS.md').open('a') as f:
    f.write(r'''

## C6: the full gentle eighth-root comparison and finite class-three extraction

The actual signed frame gives \(w=f\beta\theta(\beta)^{-1}\) centralizing \(y\). If \(w\in F'\) has class-two coordinate \(C^k\), map \(x\) to \(I+E_{12}\) and \(y\) to \(I+E_{23}+E_{34}\) in \(\operatorname{UT}_4(\mathbb Z/n)\). Their commutator is \(I+E_{13}-E_{14}\), whose commutator with the second generator after exponent \(a\) is \(I+aE_{14}\). The image of \(\gamma_3F\) is central, so exact centralization forces \(k=0\pmod n\) for every \(n\), hence \(k=0\) integrally. This obtains \(\rho^2+2e=0\), evenness of \(\rho\), and the complete normal form of \(\beta\), without a theorem describing the entire free-profinite centralizer.

The existing symmetry/coboundary proof remains beside this distinct subargument. Both lead to the same direct four-residue formula modulo sixteen; the alternative whole proof matches the frame coordinate by an actual arithmetic element and uses the normalized kernel. The character is calibrated on the actual entire Tate target and exact eighth-root field. Integral norm-one lifts leave four residues rather than the eight solutions of the coarse norm equation modulo sixteen. Full-GT-only coordinate transport is applied only at the final full-GT step.
''')

old_header = 'Whole gentle eighth-root compatibility stays blank pending final comparison and integration of its completed separate target-unseen proof; its arithmetic matching, direct modulo16 and finite UT4 arguments are checked useful WIP.'
new_header = 'Whole gentle eighth-root compatibility is now proved and integrated after CP08 capture, with its arithmetic matching and direct modulo-sixteen methods and the finite UT4 alternative fully retained. The current source awaits the scheduled CP09 build; the latest validated PDFs remain the coherent 494-page CP08 editions.'
for p in [B / 'README.md', B / 'REPORT.md', A / 'REPORT.md']:
    text = p.read_text()
    assert old_header in text
    text = text.replace(old_header, new_header, 1)
    text = text.replace('253proved,27known/cited,10280blank/unprocessed;513checks,245human-access,337provenance,142links',
                        '254proved,27known/cited,10279blank/unprocessed;514checks,246human-access,338provenance,143links', 1)
    text = text.replace('decided99whole native occurrences', 'decided100whole native occurrences', 1)
    p.write_text(text)
shutil.copy2(__file__, A / 'code/c6_session' / Path(__file__).name)
print(json.dumps(dict(at=now, inventory=len(inv), counts=dict(collections.Counter(r['status'] for r in inv)),
    checks=len(events), links=len(links), provenance=len(prov), tiers=len(tiers), chapter_lines=len(src.splitlines())), indent=2))
