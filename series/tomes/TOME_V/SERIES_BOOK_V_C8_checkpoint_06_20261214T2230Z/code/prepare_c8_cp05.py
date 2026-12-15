"""One-time CP05 preparation; no mathematical status is inferred here."""
from pathlib import Path
from datetime import datetime, timezone
import csv, collections, hashlib, json, re, shutil

B = Path('/workspace/scratch/296bc080f52a')
R = B / 'work/TOME_V'
W = R / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'

def table(name):
    with (R / (name + '.tsv')).open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

assert sha(R / 'series.sty') == '32664a88b59f8bbed2f388375e92d3e15a4b09396887b1142ffc160d5998e726'
assert sha(R / 'tools/tome_done.py') == 'b1f213ef76e52bced1cb51b20fac8b9eb04167f75a23d8a7742c5c538ce734ad'
build = json.loads((R / 'records/build/BUILD_RESULT.json').read_text())
assert build['completed_utc'] == '2026-12-14T21:15:19.468459+00:00'
for stem, result in build['editions'].items():
    assert sha(R / (stem + '.pdf')) == result['sha256']
    assert not any(result[k] for k in ['overfull_above_2pt', 'missing_characters', 'undefined', 'multiply_defined', 'rerun_required', 'line_overflow_count'])

retained = []
names = ['q4_c8_fourth_independent_addendum.md', 'abelian_lift_equivalence_statement.md', 'abelian_lift_equivalence_reproof.md', 'abelian_lift_equivalence_reproof.freeze.json', 'projector_density_statement.md', 'projector_density_working.md', 'projector_density_reproof.md', 'projector_density_reproof.freeze.json']
for name in names:
    src = B / 'agent_work' / name
    if not src.exists():
        continue
    data = src.read_bytes()
    assert len(data) > 100
    target = name.replace('q4_c8_', 'c8_q4_', 1) if name.startswith('q4_c8_') else 'c8_' + name
    dst = W / target
    dst.write_bytes(data)
    retained.append(dict(source='agent_work/' + name, saved=str(dst.relative_to(R)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), scope='Current worker bytes preserved. Any unfinished file remains unfinished; no whole-file root reading or new mathematical disposition is inferred. A supplied freeze is recorded at its actual worker scope.'))
removed = []
for name in ['c8_q4_fourth_snapshot_cp04.md', 'c8_q4_third_comparison_snapshot_cp04.md', 'c8_one_place_frobenius_snapshot_cp04.md']:
    p = W / name
    if p.exists():
        removed.append(dict(path=str(p.relative_to(R)), bytes=p.stat().st_size, sha256=sha(p), recovery='Unchanged CP04 ZIP, same path under TOME_V. The current complete frozen proof/comparison replaces this unfinished duplicate.'))
        p.unlink()
(W / 'c8_cp05_work_retention.json').write_text(json.dumps(dict(utc=now, retained=retained, omitted_superseded_unfinished_copies=removed), indent=2) + '\n')

pages = [7,22,656,657,658,659,660,661,851,1582,1590,1597,1598]
his_pages = [659,1598]
(W / 'c8_current_build_review.json').write_text(json.dumps(dict(
    utc=now, credit=who, build=build, previous_review_checkpoint='SERIES_BOOK_V_C8_checkpoint_04',
    actual_root_native_public_pages=pages, actual_root_native_source_edition_pages=his_pages,
    native_review='Root actually viewed all15 listed rendered pages. The six pages containing the complete one-place statement/proof, updated plan/findings, all five new bibliography entries and the separated sample are legible without clipping. The two source-edition samples agree. No whole-volume visual review is claimed.',
    coordinate_binding_utc='2026-12-14T21:16:02.033128+00:00',
    completion_checker='Unchanged full-input invocation completed21:16UTC; actual last line not complete:31problems. Its zero process exit does not mean completion. The publication-only bibliography/checker conflict remains.',
    render_retention='Temporary renders outside the tome, omitted from the ZIP.'), ensure_ascii=False, indent=2) + '\n')
counts = {n:len(table(n)) for n in ['INVENTORY','CHECK_EVENTS','PROVENANCE_ACCESS','PROVENANCE','LIBRARY_LINKS','VERDICTS','SOURCE_FINDINGS','LITERATURE']}
inv = table('INVENTORY')
counts.update(blank_status=sum(not r['status'].strip() for r in inv), current_statements=sum(r['row_id'].startswith('BV-CURRENT-') for r in inv), bib_entries=len(re.findall(r'@\w+\s*\{',(R/'TOME_references.bib').read_text())))
tiers = collections.Counter(r['tier'] for r in table('PROVENANCE_ACCESS'))
statefile = W / 'c8_current_state.json'
s = json.loads(statefile.read_text())
s.update(utc=now, counts=counts, build_completed_utc=build['completed_utc'], build_editions=build['editions'], checkpoint_prepared='SERIES_BOOK_V_C8_checkpoint_05', q4='Current source-exposed publication includes the complete common-curve stable-frame comparison. All four frozen statement-first attempts remain incomplete. The fourth unexposed addendum is active; no main proved promotion.', active_work=['Q4 fourth independent framed birth/death addendum','Full primary abelian-lift equivalence audit and root explicit two-curve construction','Complete weighted-density projector reconstruction'])
statefile.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
p=R/'TOME_PLAN.md';old=p.read_text();historical=old[old.index('# Current C3 placement'):]
head=f'''# Current C8 state — checkpoint 05

As of {now}, chapter4 contains nine complete C8 results covering eighteen original E/A statements. The latest is Proposition4.21, pp.620–625: absolute crystalline Frobenius does not preserve the Hodge line of a non-CM elliptic curve at any unramified good place of residue characteristic p>2. The proof includes every residue degree and both ordinary and supersingular reduction, with all duality, algebraization, base-extension and kernel maps. Its complete primary-assisted reconstruction and post-freeze original comparison are retained. Current totals are5609 inventory rows,4615 blank mathematical statuses,458 current statements,2003 check events and108 source findings. The bibliography has329 publication-only entries.

The matching editions have1603/1604pages; their final build completed21:15:19UTC. All final machine checks pass their thresholds. Root viewed all15 pages specified in c8_current_build_review.json, including the complete new proof and five new bibliography entries. The unchanged completion checker still reports31problems.

Q4's current source-exposed publication includes the checked stable-frame bridge, with successive normal-block shears, actual filling disks, the sphere/null-homotopy, inverse matrix paths and fixed cap collars. Stable semantic labels replace its staging labels. Four independent statement-first attempts retain their incomplete freezes; the fourth unexposed addendum continues the exact birth/death transfer. No whole-Q4 status is changed; the residual group U(M) remains.

The full cited abelian-lift equivalence is undergoing its own statement-first audit, with a separate explicit root two-curve construction and an independently pending arithmetic check. The arbitrary-projector weighted-density assertion is being reconstructed separately. Neither unfinished source assessment is assigned a verdict by this checkpoint.

Review02 completed21:04:35UTC with movement and streak0; the next is due22:00UTC. Access tiers are(a)33,(b)0,(c)0,(d)425, plus one historical refuted quotation outside the classification. The21:03:51UTC exact telegram query returned no C8 folder. C7 messages001/002 remain incorporated. Historical plans follow unchanged.

'''
p.write_text(head+historical)
with (R/'REPORT.md').open('a') as f:
    f.write('\n\n## C8 checkpoint05 build — '+now+'\n\nThe new matching full editions have1603/1604pages. Both final logs have zero missing glyphs, unresolved references, duplicate labels, rerun warnings or overfull boxes above2pt; each has four inherited notices below1pt. Complete PDF line measurements flag no line above4pt. Root actually viewed the15 physical pages recorded in c8_current_build_review.json, including the complete six-page one-place proof and all new bibliography entries. The full-input unchanged completion checker reports31problems. No full-volume visual review is claimed.\n')
capacity=shutil.disk_usage(B)
memory={l.split(':')[0]:l.split(':',1)[1].strip() for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith(('MemTotal:','MemAvailable:'))}
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Checkpoint05 preparation — '+now+'\n\nThe complete one-place Frobenius result and source-exposed Q4 stable-frame check are integrated at their actual scopes. The new matching1603/1604-page build and15-page visual review are complete. Review02 records qualifying movement, streak0, next22:00UTC. Current independent and source-audit work is retained without promoting its unfinished conclusions. Work continues.\n\n')
    f.write('Capacity before streaming checkpoint: '+json.dumps(dict(free_bytes=capacity.free,**memory))+'. Packaging is excluded from mathematical movement.\n')
note=r'''# SERIES_BOOK_V_C8 — checkpoint 05

Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8.

## Messages and current result

C7 messages001/002 remain incorporated. The exact C8-folder query at21:03:51UTC returned no matching folder; no numbered C8 message was observed. Work continues after this checkpoint. Review02 completed21:04:35UTC with mathematical movement and a zero no-movement streak; the next review is due22:00UTC.

**BV-E-003520 / BV-A-004114**, current **BV-CURRENT-0458**, worklist **U01175**, results library **400.21**, is now Proposition4.21, pp.620–625. For every non-CM elliptic curve over every number field, absolute crystalline Frobenius fails to preserve the Hodge line at every unramified good place with residue characteristic (p>2). The full proof includes (p=3), every residue degree, and ordinary and supersingular reduction. Its explicit kernel map also proves the rank-one-projector consequence.

The proof lifts the actual special-fiber (q)-Frobenius through every nilpotent divided-power thickening. It gives the covariant-to-contravariant crystal map and inverse, both annihilator operations, proper-model completion map and inverse, and the endomorphism base-extension map and inverse. Non-CM forces the resulting endomorphism to be ([m]). Degree and absolute semilinearity give

[
m^2=p^f,qquad prod_{i=0}^{f-1}sigma^i(a)=m,qquad
operatorname{ord}_p(a)=rac12,
]

contradicting the integer value group. The full original proof and expanded E/A records were compared after the worker froze its complete29556-byte reconstruction at20:41:56UTC, SHA256 `ade0a8d3f5a236f6ee1ad90b47d5f9c6dd228171d9c4f54716d393270b6ee903`. It is publication-assisted; the primary proof exposures and subsequent duality expansion are disclosed. Root read the complete derivation, publication, original context and comparison, and inspected the named primary pages. **No error was found in this original proposition.** No new source finding is registered since checkpoint04.

## Q4 and work in progress

The current complete source-exposed publication now includes the full common-incidence stable-frame argument: successive square-zero normal-block shears with their inverse transitions, two actual filling disks and their sphere, the null-homotopy supplied by (pi_2M=0), a radial-gauge frame, the matrix contraction, and a homotopy fixed on retained cap collars. Disk domains stop at the actual equal-index cuts; the specified cone-sheet maps carry the frames onward. Root read the whole insertion and comparison and integrated it in the working publication. Its labels now have stable semantic prefixes.

The fourth statement-first reconstruction froze incomplete at20:33:45UTC,38904bytes,SHA256 `ab82f964e2f671c28640125f126637b33f829f20e7798e0861acc5c7dd57c597`. Its exact remaining step is the full framed birth/death transfer. A separate still-unexposed addendum continues that step; the earlier four freezes are unchanged. **No whole-Q4 proved disposition is added.** The residual (U(M)=e(ker T)) remains. The completed source-exposed comparison cannot retroactively count as an independent proof.

Two further complete assessments are active: the literal arbitrary-dimensional equivalence in Panny–Robert–Sferlazza Theorem3.4, and BV-E-003544's arbitrary-projector weighted-density bound. The first has a separate statement-first derivation and a root explicit two-curve construction; the latter retains its exact uncompleted source checks. Current worker mathematics is preserved, explicitly without a new verdict. A primary full five-dimensional framed merger calculation, including every closed incidence component and the common critical collars, would still help the Q4 comparison. Work does not await that material.

## Census and checks

There are5609 inventory rows,4615 blank statuses,458 current statements,2003 check events,459 access rows,813 provenance rows,321 results-library links,285 worklist verdicts,108 source findings and368 literature records. The bibliography has329 publication-only entries. C8 totals are nine complete results, eighteen original E/A decisions and seven source findings. The current access tiers are **(a)33,(b)0,(c)0,(d)425**, plus one retained historical refuted quotation outside those tiers. There are no tier-(c) entries or searches, and no tier-(c) statement in an accessible human source. Human provenance is the cited human literature; AI sources and present derivations retain separate credit.

The matching build completed21:15:19UTC. The public edition has1603pages and the source-passage edition1604. Both have zero missing characters, unresolved references, duplicate labels, rerun warnings and overflows above2pt; the whole-PDF line measurement has no excess above4pt. Root actually viewed15 specified pages, including all six pages of the new result, the updated plan/findings, all five new bibliography entries and two source-edition samples. No whole-volume visual review is claimed.

Public PDF SHA256: `68d273d2f1edf12a4c935f23d8133e16713e8a9cc343c9ba237c063a10a634c7`.

Source-passage PDF SHA256: `5dceb4b58b9a5779a4a401498fffd310b6e39a37464d93edf24dc90a2308013f`.

The unchanged completion checker still reports **not complete:31problems**, including the remaining worklist and inventory obligations. Its required verified/unverified bibliography words conflict with the publication-only bibliography instruction; neither the checker nor the bibliography was altered to conceal that conflict. The tome remains incomplete and active.

The ZIP keeps all current TeX, both matching PDFs and logs, complete and unfinished mathematical work, programs and outputs, reading notes, registers and reviews. It omits input scans/archives, renders, runtime caches, build auxiliaries and duplicate PDFs. Superseded unfinished checkpoint04 copies are recoverable there; their complete current replacements are retained here. The external copy of this note adds the verified ZIP size and SHA256.
'''
outdir=B/'deliverables/checkpoint_05';outdir.mkdir(parents=True,exist_ok=True)
name='SERIES_BOOK_V_C8_checkpoint_05_out.md'
assert not (outdir/name).exists()
(R/name).write_text(note)
(outdir/name).write_text(note)
print(json.dumps(dict(utc=now,counts=counts,tiers=dict(tiers),retained=retained,capacity_free_bytes=capacity.free),indent=2))
