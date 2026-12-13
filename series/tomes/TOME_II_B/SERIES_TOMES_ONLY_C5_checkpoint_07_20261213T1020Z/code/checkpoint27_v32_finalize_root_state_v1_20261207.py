"""Retain the future centred proposal, finish documentation, and bind final inputs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import shutil
import stat

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE/'TOME_II_B'
PACKET = BASE/'offline_exact_20261207/centred_surface_parameter_complete_reproof/postcheckpoint_source_integration_v1'
REC = ROOT/'records/CHECKPOINT27_V32_FINAL_INPUTS_PREPARATION_V1_20261207'
REVIEW = ROOT/'records/CHECKPOINT27_V32_ROOT_SOURCE_REVIEW_AND_RETENTION_V1_20261207/ROOT_SOURCE_REVIEW_AND_RETENTION_V1.json'
CHECKER = ROOT/'records/CH04_COMMON_MARKINGS_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
STATE = ROOT/'records/CHECKPOINT27_V32_ROOT_FINAL_STATE_20261207.json'
APPROVAL = ROOT/'records/CHECKPOINT27_V32_ROOT_SOURCE_APPROVAL_20261207.json'
DOCS = ['REPORT.md', 'TOME_PLAN.md', 'TOME_II_B_checkpoint_27_out.md',
        'PACKAGE_CONTENTS.md', 'records/HOW_THE_RUN_WORKED.md']


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(path, root=ROOT):
    assert path.is_file() and not path.is_symlink()
    digest = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
            size += len(block)
    return {'path': path.relative_to(root).as_posix(), 'bytes': size,
            'sha256': digest.hexdigest(), 'mode': stat.S_IMODE(path.stat().st_mode)}


def basic(path):
    value = fp(path, path.parent)
    return {key: value[key] for key in ('bytes', 'sha256', 'mode')}


def write(path, value):
    with path.open('x') as output:
        json.dump(value, output, ensure_ascii=False, indent=2)
        output.write('\n')
        output.flush()
        os.fsync(output.fileno())


def main():
    started = now()
    assert not REC.exists() and not STATE.exists() and not APPROVAL.exists()
    assert not (ROOT/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V32_20261207.json').exists()
    assert not (ROOT/'CHECKPOINT_27_README').exists()
    assert basic(REVIEW)['sha256'] == '4a6f5a9fb2556fcf03c2e38788a1848cc806ba47071b9aa8337fb5982e6458e7'
    source_review = json.loads(REVIEW.read_bytes())
    assert len(source_review['reviewed_sources']) == 7
    for row in source_review['reviewed_sources']:
        assert fp(ROOT/row['path']) == row
    assert basic(CHECKER)['sha256'] == 'fa8b974b10fd0db8750e33e2d7b8c4c2a78ca78a0ec47bb3e7eff14d41f6ff15'
    checker = json.loads(CHECKER.read_bytes())
    protected = checker['protected_files_before_and_after']
    assert len(protected) == 11
    for name, row in protected.items():
        assert basic(ROOT/name) == row
    review39 = json.loads((ROOT/'records/PROGRESS_REVIEW_39.json').read_bytes())
    assert review39['rows_read'] == 9786 and review39['consecutive_no_movement'] == 0
    assert review39['next_nominal_review_utc'] == '2026-12-07T05:15:00Z'
    assert basic(PACKET/'PACKET_FREEZE.json')['sha256'] == '555350243298cda6362827a4f504cb229c9cd9e801dd0c4a7bf70f4877dcffbb'
    frozen = json.loads((PACKET/'PACKET_FREEZE.json').read_bytes())
    files = sorted(path for path in PACKET.rglob('*') if path.is_file())
    assert len(files) == 19 and all(basic(path)['mode'] == 0o444 for path in files)
    for name, row in frozen['files'].items():
        actual = basic(PACKET/name)
        assert all(actual[key] == row[key] for key in ('bytes', 'sha256'))
    for line in (PACKET/'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        assert basic(PACKET/name)['sha256'] == digest
    candidate = (PACKET/'candidate/chapters/04_axes_centred_surface_markings.tex').read_bytes()
    original = (ROOT/'records/CH04_COMMON_CURRENT_STATUS_AND_CENTRED_PUBLIC_REVIEW_V1_20261207/public_v2/centred_surface_public_fragment.tex').read_bytes()
    backlink = b'\\axescentredsurfacemarkingsresultlink{}\n'
    assert candidate.count(backlink) == 1 and candidate.replace(backlink, b'', 1) == original
    REC.mkdir()
    destination = REC/'centred_future_integration_packet'
    shutil.copytree(PACKET, destination, copy_function=shutil.copy2)
    retained = []
    for path in files:
        target = destination/path.relative_to(PACKET)
        assert basic(target) == basic(path)
        retained.append(fp(target))
    write(REC/'CENTRED_INTEGRATION_RETENTION_V1.json', {
        'actual_retained_utc': now(), 'status': 'SOURCE_ONLY_FUTURE_PROPOSAL_RETAINED_NOT_APPLIED',
        'files': retained,
        'root_read_scope': 'Root read the complete proposal manifest, static check, future master/event/literature plan and all three public patches, and regenerated the exact V2-to-candidate diff. All other packet files are retained and hash-bound for full application review after saving this checkpoint.',
        'mathematical_text_equals_reviewed_v2_except_one_backlink': True,
        'remaining_review_correction': 'At future application, classify the complete statement-only first freeze as independent re-proof where its exact recorded scope warrants that type. The proposal presently calls that event targeted proof check. This retained plan is not an applied event table or final approval.',
        'source_row_or_public_files_changed': False, 'chapter4_admitted': False})
    before = {}
    for name in DOCS:
        before[name] = fp(ROOT/name)
        target = REC/'documentation_before'/name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT/name, target)
        assert basic(target) == basic(ROOT/name)
    stamp = now()
    current = f'''## Latest mathematical review and checkpoint input state — {stamp}

Review39 actually read all9,786 current inventory rows and checked all8,436 original source identities in order at04:15:33.906346 UTC. We record mathematical movement because the complete separate statement-only centred-nef parameter proof, still pending at review38, has now closed its independent-proof gate. Its first freeze already contains the finite algebraic-root comparison on actual rational cycle spaces, all residual cohomology sectors and the primitive projector. The older partial proof retains its recorded comparison limitation. Consecutive reviews without mathematical movement:0; next nominal review05:15 UTC. Chapter4 remains the sole active forward chapter and is not admitted.

The current accepted common-marking publication remains560/565 physical PDF pages with9,786 inventory rows,18,962 check events,241 literature rows and155 complete backlinks. Its independent consumer passed30,795 checks; the unchanged supplied checker returned complete at03:59:26 UTC with all eleven protected byte/hash/mode tuples unchanged. That result remains mechanical only. The centred V2 public candidate and its exact465.16 integration proposal are retained for application after this checkpoint; neither the canonical public section nor IDX-07871 has yet been promoted.

The seven exact new archive sources have been reviewed and installed. We preserve the first unexecuted writer's missing-constant finding, its narrow correction, the failed tiny cold fixture and its separately reviewed repair. The current targeted source controls passed50 producer/writer cases,14 helper cases and57 independent-consumer cases. These are source/metadata and tiny uncompressed fixtures, not production archive or mathematical proof checks. All three contributors have paused their owned writes. The latest actual incoming-folder listing contains messages001–004 and no later message.

The final input snapshot is being prepared for the actual encoding, count, complete six-stream verification and archive-only disk replay. No successful new archive, size fit or durable save is claimed by this pre-execution statement. All earlier ZIPs, failed attempts, raw evidence and source histories remain retained. We have corrected the old package guide to match the current lossless representation and provided a directly readable restoration guide.

'''
    old = (ROOT/'REPORT.md').read_text()
    assert old.splitlines()[0] == 'INCOMPLETE'
    (ROOT/'REPORT.md').write_text('INCOMPLETE\n\n'+current+old[len('INCOMPLETE\n'):].lstrip('\n'))
    for name in ['TOME_PLAN.md', 'TOME_II_B_checkpoint_27_out.md']:
        head, tail = (ROOT/name).read_text().split('\n', 1)
        (ROOT/name).write_text(head+'\n\n'+current+tail.lstrip('\n'))
    guide = '''# Reading and restoring checkpoint 27

We retain the complete logical tome, including both PDFs, all TeX sources, inventory and audit histories, earlier program versions, finite controls, historical renderings and the original embedded historical containers. The tome remains INCOMPLETE. We include no previous checkpoint ZIP and no nested ZIP.

## First use

This checkpoint uses a lossless representation. Some logical files, including current PDFs and large audit tables, are reconstructed from the bundled data. They are not all ordinary directly extractable ZIP members. CHECKPOINT_27_README, the manifest and the seven current bootstrap programs are directly readable before restoration. The restored PACKAGE_CONTENTS.md contains this same guide.

We first extract the ZIP into a new directory, preserving Unix permission modes. From the extracted TOME_II_B directory, we run:

```bash
python3 -B code/checkpoint27_lossless_verify_v32_20261207.py restore-extracted . > ../checkpoint27_restore_receipt.json
```

We keep the receipt outside TOME_II_B because the restoration checks the exact file and directory census. We use a fresh extraction and retain the original ZIP. The restorer checks existing files and refuses conflicting content. After its successful completion, TOME.pdf and TOME_WITH_HIS_TEXT.pdf, the source chapters and the audit tables are ordinary files at their original paths.

## Exact preserved representation

Four physical TAR/XZ streams hold the immutable historical material, the accepted compact CP24 representation, two original CP25 PDF bases, and the fresh text/image/recipe payloads. The restorer validates their complete contents and EOFs. It reconstructs the original CP24 container as an exact logical file, and privately reconstructs the original CP25 transport used for the subsequent immutable recipes. These are two additional complete regenerated streams. Current immutable aliases and COPY/LITERAL recipes retain each logical path, byte count, SHA-256 and mode separately.

PACKAGE_MANIFEST.json records the logical paths, directories, modes, stream descriptors and exact reconstruction dependencies. Original historical containers that are logical files remain present after restoration. Only the three explicitly declared transport-only encodings are removed, and only after complete restored-tree verification. No logical work file is removed by that step.

## Runtime and evidence scope

We use Python with its standard lzma module. Exact reproduction of the original compressed containers is a hard compatibility check against the recorded native Python/liblzma identities and encoder profiles. The production environment uses /usr/bin/python3, Python3.13.5 and liblzma5.8.1. We do not assume arbitrary later encoder versions reproduce those original bytes. An incompatible environment is rejected; it does not authorize changing the preserved hashes or accepting a different container.

Ordinary restoration needs room for the entire expanded logical tree as well as temporary reconstruction. The temporary bound is computed from the manifest, with a minimum compact-phase requirement of498,733,576 bytes including reserve; this is not the total expanded-tree space requirement. Our production archive-only cold replay is a separate bounded file-by-file write, fsync, independent readback and mode check. It does not claim that a simultaneous complete clone or a cache-eviction experiment has been performed.

The restore-extracted command validates the packaged representation and exact restored census. The separate verify command compares the closed ZIP against the original frozen working tree and all three supplied-source trees; those external comparison inputs are not required merely to restore this self-contained archive. Actual production verification and cold-replay receipts are recorded after archive creation and are not represented as members of their own earlier snapshot.

## Reading the work

REPORT.md states the current mathematical status. TOME_PLAN.md and PROGRESS_LEDGER.md identify remaining obligations and actual reviews. INVENTORY.tsv and CHECK_EVENTS.tsv preserve statement bindings, inherited checks and new scoped evidence. The source-only centred-surface proposal retained in the records is pending public integration; its existence does not claim a later build, source-row promotion or Chapter4 admission.

Original supplied source trees and external paper scans are excluded from the delivered logical tree as required; their exact locators, identities and use records remain in the audits. Historical checkpoint archives themselves remain separate durable checkpoints.
'''
    (ROOT/'PACKAGE_CONTENTS.md').write_text(guide)
    with (ROOT/'CHECKPOINT_27_README').open('x') as output:
        output.write(guide)
    with (ROOT/'records/HOW_THE_RUN_WORKED.md').open('a') as output:
        output.write('\n\n## Final source review and restoration instructions — '+stamp+'\n\n'
                     'We retained all113 files from the producer, independent-consumer and actual-census packets, including every failed source/control attempt and its exact successor. Root reviewed every changed function and binding, all three final helper bodies, the independent interface review and actual targeted-control outputs. The seven source files are installed, but their final-state approval and subsequent production executions remain separate records. We also retained the nineteen-file future centred-surface integration proposal without applying it.\n\n'
                     'The old package guide incorrectly described an earlier direct-file layout. We retained its exact beforeimage and updated it for the present four physical and two regenerated streams. An extensionless direct member exposes the existing restore-extracted command before logical reconstruction, without changing any selection policy, source hash or bootstrap exclusion. The restoration/full-verification/cold-replay scopes and exact native-encoder compatibility condition remain distinct.\n')
    for name, row in protected.items():
        assert basic(ROOT/name) == row
    assert (ROOT/'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
    preparation = {
        'actual_started_utc': started, 'actual_completed_utc': now(),
        'status': 'FINAL_CHECKPOINT_INPUTS_READY_NOT_A_PRODUCTION_FREEZE',
        'retained_future_integration_files': len(retained),
        'documentation_before': before, 'documentation_after': {name: fp(ROOT/name) for name in DOCS},
        'direct_restore_guide': fp(ROOT/'CHECKPOINT_27_README'),
        'all_eleven_protected_files_unchanged': True,
        'source_review': fp(REVIEW),
        'actual_worker_pause_acknowledgments': [
            {'worker': 'ch04_s1_plan_reconstruction_v4', 'actual_utc': '2026-12-07T04:15:19.007693+00:00'},
            {'worker': 'ch04_quaternionic_clean_second', 'actual_utc': '2026-12-07T04:16:09.931939+00:00'},
            {'worker': 'ch04_centred_surface_parameter_complete_reproof', 'frozen_packet_utc': '2026-12-07T04:15:57.152143+00:00', 'pause': 'Explicit final handoff acknowledged all owned writes paused'}],
        'chapter4_admitted': False, 'whole_tome_complete': False,
        'archive_or_production_run_not_yet_claimed': True,
    }
    write(REC/'ACTUAL_FINAL_INPUT_PREPARATION_V1.json', preparation)
    pdf_paths = {'TOME.pdf', 'TOME.aux', 'TOME_WITH_HIS_TEXT.pdf', 'TOME_WITH_HIS_TEXT.aux'}
    extra = DOCS + ['CHECKPOINT_27_README', 'PROGRESS_LEDGER.md',
        'records/PROGRESS_REVIEW_39.json', 'records/PROGRESS_STATE_39.tsv',
        'records/TELEGRAM_FOLDER_ACTUAL_LISTING_BEFORE_CP27_V4_20261207.json',
        str(REVIEW.relative_to(ROOT)),
        str((REC/'ACTUAL_FINAL_INPUT_PREPARATION_V1.json').relative_to(ROOT)),
        str((REC/'CENTRED_INTEGRATION_RETENTION_V1.json').relative_to(ROOT)),
        'chapters/04_standard_conjectures.tex', 'chapters/04_axes_common_real_markings.tex',
        'TOME_references.bib', 'tools/resultslinks.sty']
    state = {
        'format': 'tome-cp27-v32-final-state-v1', 'checkpoint': 27, 'authorized_by': 'root',
        'created_utc': now(), 'root_work_complete_for_checkpoint': True,
        'readiness_scope': 'Only final checkpoint input preparation is complete; mathematical and monograph work continues.',
        'current_master_identities': [fp(ROOT/name) for name in sorted(set(protected) - pdf_paths)],
        'current_pdfs': [fp(ROOT/name) for name in sorted(pdf_paths)],
        'final_metadata_identities': [fp(ROOT/name) for name in extra],
        'final_mechanical_check': fp(CHECKER),
        'latest_actual_review': 39, 'next_nominal_review_utc': '2026-12-07T05:15:00Z',
        'consecutive_reviews_without_movement': 0, 'mathematical_status': 'INCOMPLETE; Chapter4 active and unadmitted',
    }
    write(STATE, state)
    approval = {
        'checkpoint': 27, 'reviewer': 'root', 'approved_for_execution': True,
        'actual_approval_utc': now(), 'identity_state_reference': fp(STATE),
        'reviewed_sources': source_review['reviewed_sources'],
        'complete_source_review_reference': fp(REVIEW),
        'final_preparation_reference': fp(REC/'ACTUAL_FINAL_INPUT_PREPARATION_V1.json'),
        'approved_scope': 'One fresh v32 freeze, preparation at the reviewed8MiB/4MiB profiles, exact count/writer, and only after successful prior phases the independent full six-stream verifier and archive-only cold replay. Every actual gate and failure remains separately recorded.',
        'hard_limits_unchanged': {'archive_bytes': 535822336, 'phase_address_space_mib': 192},
        'no_future_success_claim': True, 'chapter4_admitted': False,
    }
    write(APPROVAL, approval)
    print(json.dumps({'actual_completed_utc': now(), 'state': fp(STATE), 'approval': fp(APPROVAL),
                      'preparation': fp(REC/'ACTUAL_FINAL_INPUT_PREPARATION_V1.json'),
                      'protected_files_unchanged': True}, indent=2))


if __name__ == '__main__':
    main()
