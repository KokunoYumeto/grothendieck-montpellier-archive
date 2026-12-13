#!/usr/bin/env python3
"""Retain reviewed authored sources and update current factual status, preserving history."""
import hashlib
import json
from pathlib import Path
import shutil
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
REC = ROOT / 'records/CH04_POINTED_CURRENT_STATUS_AND_REAL_MODEL_PUBLIC_REVIEW_V1_20261207'
CANDIDATE = ROOT.parent / 'offline_exact_20261207/real_model_fresh_reproof/external_public_candidate'


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(path):
    h = hashlib.sha256()
    n = 0
    with path.open('rb') as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
            n += len(chunk)
    return {'bytes': n, 'sha256': h.hexdigest()}


def write_json(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write('\n')


def main():
    assert not REC.exists()
    application_path = ROOT / 'records/CH04_POINTED_FIBRATION_MASTER_APPLICATION_V1_20261207/ACTUAL_APPLICATION_RECEIPT_V1.json'
    readback_path = application_path.parent / 'actual_postapplication_readback/POSTAPPLICATION_EXACT_READBACK_V1.json'
    checker_path = ROOT / 'records/CH04_POINTED_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
    application = json.loads(application_path.read_text())
    readback = json.loads(readback_path.read_text())
    checker = json.loads(checker_path.read_text())
    assert application['status'] == 'APPLIED'
    assert readback['status'] == 'PASS_EXACT_POSTAPPLICATION_READBACK'
    assert checker['exit_code'] == 0 and checker['last_stdout_line'] == 'complete'
    assert checker['all_protected_files_unchanged']
    for row in application['actual_replacements']:
        assert fp(ROOT / row['path']) == row['after']
    freeze_path = CANDIDATE / 'PACKET_FREEZE.json'
    assert fp(freeze_path)['sha256'] == '5dfdcd17e5126d44d9f4f47fdc868352e65e128bdc6bebd02355cb62a2526d9b'
    freeze = json.loads(freeze_path.read_text())
    assert len(freeze['files']) == 12
    for name, identity in freeze['files'].items():
        assert Path(name).parts[0] != 'build' and '..' not in Path(name).parts
        assert fp(CANDIDATE / name) == identity
    started = now()
    REC.mkdir()
    dst = REC / 'reviewed_external_public_candidate_v1'
    dst.mkdir()
    for name in [*freeze['files'], 'PACKET_FREEZE.json']:
        source = CANDIDATE / name
        target = dst / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        assert fp(target) == fp(source)
    review = {
        'actual_written_utc': now(),
        'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; root TOME_II_B',
        'actual_read_scope': 'Root read every one of the 460 public TeX lines in three untruncated windows; all six bibliography entries; complete PROVENANCE.md, SOURCE_LEDGER.json, VALIDATION.json, BUILD_ATTEMPTS.json and final census.',
        'mathematical_disposition': 'Accept the public mathematical synthesis at exact statement/proof scope, subject to the separate integration, bibliography reconciliation, actual dual build, visual review and master publication gates.',
        'root_first_derivation_and_independent_packets': 'Already retained with full exposure chronology in CH04_REAL_MODEL_AND_LOW_RANK_ROOT_ACCEPTANCE_V1_20261207; this later public review is source-exposed and is not a new independent reproof.',
        'checked_content': [
            'All three real representation types, prescribed alternating pairing, quaternionic even-multiplicity obstruction, explicit positive real models, complementary stable Lagrangians and the phase-sensitive intrinsic exchange.',
            'All nonsupersingular geometric isotypic summands via Tate1966 Theorem2 and Milne2008 II.1; no ordinarity restriction and no unprinted source theorem used as a premise.',
            'A fixed cycle module and genuine real paths; connected polarizing-component convexity is explicitly an inference from Kashiwara-Kawai Proposition1.2.2 with a common centered filtration.',
            'Both quaternionic rank-one reductions, including zero coordinates and arbitrary real parameter; the rank-two example generates all144 real matrix-basis elements and has the displayed strictly positive scalar shift.',
            'Exact selected-axis and optional ambient-Hodge hypotheses; no new Tate scope and no claim that a degree-one-model obstruction refutes the Hodge-standard signs.'
        ],
        'required_editorial_followup': 'Add a concise mechanism paragraph before each of the CM-centre and rank-two proofs in a new separately preserved integration version. Retain the frozen V1 literally.',
        'validation_scope': 'Worker static checks were read, not rerun or relabelled as root executions. Both failed worker build attempts remain explicit; neither is final-byte syntax acceptance.',
        'candidate_freeze': fp(freeze_path),
        'candidate_tex': fp(CANDIDATE / 'common_markings_and_rank_one.tex'),
        'candidate_bibliography': fp(CANDIDATE / 'common_markings_references.bib'),
        'authored_files_retained': 13,
        'excluded_runtime_cache': 'build/**; no third-party Tectonic cache, format, font or dependency copied.',
        'canonical_public_text_installed': False,
        'canonical_real_model_master_rows_changed': False,
        'chapter4_admitted': False,
    }
    write_json(REC / 'ROOT_PUBLIC_CANDIDATE_REVIEW_V1.json', review)
    stamp = now()
    current = f'''## Current pointed publication and common-model proof state — {stamp}

We have now printed and accepted IDX-07309 (results library500.14), including the product-hypersurface proof and the repaired finite-extension alternative preserving a fibration with a section. Its separately printed extension lemma retains the explicit primitive conjugate-sum coefficient and norm descent. The preceding prime-to cover, slope and prescribed-zeta results remain accepted. All original statements, inherited checks and distinct proof methods are preserved. Chapters1–3 retain their recorded admissions; Chapter4 is the sole active forward chapter and is not admitted.

The accepted fifth pointed dual build completed at01:41:34.532711 UTC. The main and reader PDFs have552 and557 physical pages. There are eight/nine horizontal overflows respectively, all at most1.93858pt, with none above2pt; both have zero vertical overflows, missing characters and unresolved references. Both auxiliary files stabilized after two full passes. Root actually viewed39 selected main pages on ten contact sheets; the separate worker viewed41 selected reader pages on eleven sheets. The combined actual acceptance records these distinct inspectors and exact PDF identities. This is selected-page visual review.

The five-master pointed publication completed at02:17:56.844951 UTC. A separate streamed postapplication verifier passed29,552 exact checks at02:17:57.540109 UTC, preserving all8,436 original source identifiers and order, untouched raw records and histories, and the protected new-findings files. Current totals are9,784 inventory rows,18,933 check events,237 literature rows and153 backlinks. The unchanged supplied checker returned complete at02:23:45.504868 UTC, with every protected master, PDF and auxiliary file unchanged. This establishes mechanical acceptance only; the tome remains INCOMPLETE.

For IDX-07607 and IDX-07599, both independent proof packets and root mathematical acceptance are now retained. They establish the exact even-quaternionic-multiplicity criterion for a prescribed polarized real model, both quaternionic rank-one realifications, the separate rank-two common-model obstruction, and fixed-module convexity with its common-filtration hypothesis. The nonsupersingular geometric scope is supplied by the explicitly checked Tate1966 and Milne2008 centre argument, rather than an ordinarity restriction. Root has read the complete public candidate and bibliography; its separate integration, full builds and metadata publication remain pending.

Actual review37 at02:16:33.368950 UTC recorded these required mathematical gate reductions and a zero consecutive nonmovement count. The next nominal review is03:15 UTC. The complete arbitrary-later-boundary quaternionic theorem was already accepted at18:17:55 UTC on the preceding execution date; older entries describing that gate as pending are historical. Compilation, metadata, source retention and checkpoint packaging are not counted as mathematical movement.

The latest actual telegram-folder listing contains001–004 and no later message. Checkpoint27 is not yet a verified or durably saved ZIP. Its rejected full-size count and the later bounded solid-measurement attempt remain preserved with their actual limitations. The next packaging approach is a separately reviewed immutable-base structural representation of the old CP24 stream; no unmeasured size saving, unexecuted reconstruction, or future save is claimed.

'''
    names = ['REPORT.md', 'TOME_PLAN.md', 'DECISIVE_STEPS.md', 'OPEN_DECISIONS.md', 'records/HOW_THE_RUN_WORKED.md', 'TOME_II_B_checkpoint_27_out.md']
    old_dir = REC / 'documentation_before'
    old_dir.mkdir()
    before = {}
    for name in names:
        before[name] = fp(ROOT / name)
        target = old_dir / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    report = ROOT / 'REPORT.md'
    old = report.read_text()
    assert old.splitlines()[0] == 'INCOMPLETE'
    report.write_text('INCOMPLETE\n\n' + current + old[len('INCOMPLETE\n'):].lstrip('\n'))
    plan = ROOT / 'TOME_PLAN.md'
    old = plan.read_text()
    head, tail = old.split('\n', 1)
    plan.write_text(head + '\n\n' + current + tail.lstrip('\n'))
    decisive = f'''\n\n## Actual pointed publication and common-model gates — {stamp}

We retain the full product-hypersurface and section-preserving restriction-of-scalars proofs for results500.14. Their decisive finite-extension step uses a fixed parent at each cut, positive sieve density, high-degree fiber density tending to one, and the explicit nonzero primitive conjugate-sum pushforward coefficient before norm descent. The final printed corollary and extension lemma have exact statement bindings; the postapplication verifier passed29,552 checks. The unchanged checker subsequently passed, without mathematical admission of the whole chapter.

The new common-model gate is the parity of the quaternionic multiplicity, proved from the antilinear square equation and realized with an explicit positive compatible complex structure when even. The rank-one phase changes preserve the factor projectors; the rank-two example has144 generated real basis elements. Root's independent exact-arithmetic controls passed505 assertions, including sign, odd-multiplicity and complex-subalgebra adverse cases. These finite controls support the separate general proofs and do not replace them. The connected polarizing-component argument uses the exact Kashiwara–Kawai common-filtration hypothesis. The CM-centre completion uses Tate1966 Theorem2(a),(d3)↔(d5) and Milne2008 II§1 pp76–78. Full public integration of these latter results remains pending.
'''
    with (ROOT / 'DECISIVE_STEPS.md').open('a') as f:
        f.write(decisive)
    decision = f'''\n\n## Actual evidence and immutable historical representations — {stamp}

We keep the actually published pointed metadata distinct from the newly accepted common-model mathematics awaiting publication. The unchanged checker result complete is mechanical; REPORT remains INCOMPLETE and Chapter4 is unadmitted. The frozen external public candidate is retained literally, including failed standalone build receipts, while reproducible third-party runtime caches remain outside the authored deliverables.

For the next checkpoint, a new structural representation of a historical stream may use only authenticated immutable providers, exact COPY/LITERAL recipes and the original TAR skeleton. It must reconstruct every original byte and the required original compressed stream under full independent and cold verification. No conditional size forecast or metadata-only control authorizes a saved checkpoint; all failed measurements and their unexplained exits remain separately preserved.
'''
    with (ROOT / 'OPEN_DECISIONS.md').open('a') as f:
        f.write(decision)
    how = f'''\n\n## Completed pointed publication and source-exposed model synthesis — {stamp}

We completed the pointed metadata transaction only after the actual fifth dual build, exact printed-statement readback and separate main/reader visual inspections. The first large-table staging attempt ended with signal9 for an unestablished reason. Its untouched history was retained. A revised streaming implementation then passed its bounded controls, actual staging, root review of every proposed row/event, actual five-file replacement and independent postpublication readback. The latter passed29,552 assertions under an inherited128MiB address-space ceiling. The supplied checker was then run unchanged and returned complete with all protected bytes unchanged.

The real-model and rank-one worker froze two statement-only derivations before the recorded exposure transition. Root separately read the full proofs and actual primary locators. The later public candidate is explicitly source-exposed, retaining all representation types, the complementary-Lagrangian method, the fixed-cycle-module convexity inference and the original nonsupersingular scope. Root's complete public-text review is recorded separately from mathematical first proofs and from the actual configured build that remains to be done. No failed worker build is represented as final-byte acceptance.
'''
    with (ROOT / 'records/HOW_THE_RUN_WORKED.md').open('a') as f:
        f.write(how)
    outgoing = f'''# TOME II B — checkpoint27 outgoing message

Prepared at{stamp}. This describes the current content for the next checkpoint; no archive freeze, complete archive verification or durable save is implied by preparation. The tome remains INCOMPLETE. Chapters1–3 retain their recorded admissions; Chapter4 remains the sole active forward chapter and is not admitted.

We have taken in telegrams001–004. Telegram004's witness corrections and source supplements IDX-05510,05531,05532 are integrated. The latest actual direct folder listing contains no later message.

Since checkpoint26 we have completed and printed IDX-07291/07292 (results465.39/.40), the three Telegram004 supplements and the surface results IDX-07912/07310/07311/07309 (results500.12/.13/.15/.14). The last of these includes both the product-hypersurface construction and a repaired section-preserving finite-extension route. The accepted current PDFs have552/557 physical pages; both pass the required log limits and their separately recorded selected-page visual reviews.

The surface-sieve corrections preserve the exact finite Taylor-space and local-rank formulas, both medium-rate counterexamples and the degree-one endpoint counterexample to the cited quantitative bounds. The qualitative smooth-prefix theorem is proved in full. The finite-extension repair for the pointed test family uses a Weil restriction times P1, section-preserving cuts, the explicit positive primitive conjugate-sum coefficient and norm descent. The stronger unused prescribed-normal-jet variant remains unadmitted.

Current inventory:9,784 rows, including all8,436 original identities in order;18,933 check events;237 literature rows;153 backlinks. The exact pointed postapplication verifier passed29,552 assertions. The unchanged supplied checker returned complete at02:23:45 UTC with all protected masters, PDFs and auxiliaries unchanged. These are mechanical gates; the tome remains mathematically INCOMPLETE.

The exact common-real-model criterion and the two rank-one reductions for IDX-07607/07599 now have completed independent proof packets and root acceptance. Their full nonsupersingular scope uses the checked Tate/Milne centre argument. The rank-two obstruction and fixed-module convexity inference are also proved. The complete public candidate has been read and retained; its installation, full dual build and master publication are still pending. The arbitrary-later-boundary quaternionic theorem was already accepted at18:17:55 UTC and is not an open mathematical gate.

Actual review37 recorded mathematical movement and a zero consecutive nonmovement count; the next nominal review is03:15 UTC. The next work is the common-model publication and the remaining Chapter4 statement-level gates in the plan. Helpful additional source material remains an exact source/page for historical CAN50, the missing Question1–2 continuation at cote071, or a decisive proof/counterexample for the recorded very-general surface-index and universal-zero-cycle gates. These requests do not suspend work.

Checkpoint27 remains unsaved while its complete historical representation is being reduced and verified. Exact rejected-size measurements and partial failed attempts are preserved, with no inferred success or cause. The final archive must contain the complete current deliverables and retained history through an independently verified representation.
'''
    (ROOT / 'TOME_II_B_checkpoint_27_out.md').write_text(outgoing)
    assert (ROOT / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
    write_json(REC / 'ACTUAL_RETENTION_AND_DOCUMENTATION_RECEIPT_V1.json', {
        'actual_started_utc': started, 'actual_completed_utc': now(),
        'candidate_census': fp(freeze_path), 'authored_candidate_files_retained': 13,
        'root_public_review': fp(REC / 'ROOT_PUBLIC_CANDIDATE_REVIEW_V1.json'),
        'documentation_before': before,
        'documentation_after': {name: fp(ROOT / name) for name in names},
        'exact_before_images_retained': True,
        'actual_pointed_publication': fp(application_path), 'actual_exact_readback': fp(readback_path),
        'actual_unchanged_checker': fp(checker_path),
        'new_public_installation': False, 'new_master_mutation': False,
        'chapter4_admitted': False, 'checkpoint27_saved': False,
    })
    print(json.dumps({'status': 'RETAINED_AND_CURRENT_DOCUMENTATION_UPDATED', 'record': str(REC), 'actual_completed_utc': now(), 'checkpoint27_saved': False}))


if __name__ == '__main__':
    main()
