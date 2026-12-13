#!/usr/bin/env python3
"""Retain pointed proof audits and update the actual postpublication narrative."""
import csv
import hashlib
import json
import pathlib
import shutil
from datetime import datetime, timezone

ROOT = pathlib.Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
WORK = ROOT.parent
REC = ROOT / 'records/CH04_SURFACE_POSTPUBLICATION_STATE_V1_20261207'


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fp(p):
    b = p.read_bytes()
    return {'path': str(p.relative_to(ROOT)), 'bytes': len(b), 'sha256': sha(b)}


def write_new(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def retain(src, dst, item):
    raw = src.read_bytes()
    assert len(raw) == item['bytes'] and sha(raw) == item['sha256']
    assert src.is_file() and not src.is_symlink() and not dst.exists()
    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open('xb') as f:
        f.write(raw)
    shutil.copymode(src, dst)
    assert dst.read_bytes() == raw
    return fp(dst)


def main():
    started = now()
    assert not REC.exists()
    REC.mkdir()
    checker_path = ROOT / 'records/CH04_SURFACE_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
    checker = json.loads(checker_path.read_bytes())
    assert checker['last_stdout_line'] == 'complete' and checker['exit_code'] == 0
    protected = checker['protected_files_before_and_after']
    for path, spec in protected.items():
        raw = (ROOT/path).read_bytes()
        assert len(raw) == spec['bytes'] and sha(raw) == spec['sha256']
    retained = []
    for directory, census_name, size, digest, entries_key, dest_name in [
        ('pointed_fibration_exposed_audit_20261207T002751Z', 'FINAL_AUDIT_CENSUS.json', 3233, '82fcf41f93a6cc422e3bcda6e9e7d4055084c76633cea313dd2a47226d68f85c', 'audit_payloads', 'CH04_POINTED_FIBRATION_EXPOSED_AUDIT_V1_20261207'),
        ('pointed_fibration_extension_gate_20261207T004524Z', 'FINAL_GATE_CENSUS.json', 5694, 'd80203378b2e7be60383ba3e631e68db6e244fb94b083c0df7353ca883be7298', 'new_payloads', 'CH04_POINTED_FIBRATION_EXTENSION_REPAIR_V1_20261207'),
    ]:
        source = WORK / 'offline_exact_20261207' / directory
        dest = ROOT / 'records' / dest_name
        census_raw = (source/census_name).read_bytes()
        assert len(census_raw) == size and sha(census_raw) == digest
        census = json.loads(census_raw)
        entries = census[entries_key] + [{'filename': census_name, 'bytes': size, 'sha256': digest}]
        assert not dest.exists()
        for item in entries:
            name = item['filename']
            assert pathlib.Path(name).name == name
            retained.append(retain(source/name, dest/name, item))
    assert len(retained) == 12
    repair = ROOT/'records/CH04_POINTED_FIBRATION_EXTENSION_REPAIR_V1_20261207/POINTED_EXTENSION_TRANSFER_REPAIR_FULL_V2.md'
    source_gate = ROOT/'records/CH04_POINTED_FIBRATION_EXTENSION_REPAIR_V1_20261207/FIXED_FIELD_GATE_FINDING.md'
    math = {
        'status': 'ROOT_ACCEPTED_PROOF_MECHANISMS_PUBLIC_STAGING_PENDING',
        'actual_root_acceptance_recorded_utc': now(),
        'source_target': {'inventory_row': 'IDX-07309', 'source_id': 'E:VOL_III_A_MOTIVES_papers:cor-brauer-pointed-surface-tests', 'library_number': '500.14'},
        'main_proof': 'The separately frozen statement-only product-hypersurface derivation is accepted at its source-checked and documentary-bound scope. Its reduction uses the independently rebuilt cor:ch04-prescribed-zeta-tate-tests, specialized to B=1,n1=1,N=1,lambda=1,epsilon=1. The inherited zeta proof, which used the old pointed corollary, is not used as that input.',
        'main_mechanism': 'For pointed Z in D(k), a sufficiently high hypersurface in Z times P1 contains {z} times P1 and is smooth on two disjoint strata, including one rational closed fiber. The finite-truncation conjunction proves positive joint density. Serre duality/vanishing, full ample Lefschetz and the proper homotopy sequence give geometric integrality, coherent H1=0 and the full geometric fundamental group. Exact cubic invariants and quadratic fiber genus supply every numerical condition. Degree-n proper pull-push descends divisor Tate over k.',
        'exposed_audit': 'Root fully read the 20007-byte exposed audit and the separate execution-history limitation. Its conditional recommendation about the inherited alternative is expressly qualified by the later fixed-field gap finding retained here.',
        'fixed_field_gap': fp(source_gate),
        'new_repair': fp(repair),
        'repair_review': 'Root fully read the complete V2. The section-preserving sequential cuts in Res_(F/k)X times P1, with earlier cuts fixed before the final degree, supply the strengthened k-family without a general uniform prescribed-jet lemma. The explicit primitive conjugate-sum self coefficient d(2r-1)!a^(r-1)/2^(r-1) is positive; cross terms vanish. Only the k-fixed restriction on Y is represented before base change. Proper pushforward yields Tate(X/F), and the final constant-field norm completes the distinct Jacobian/isogeny alternative.',
        'uniform_fiber_bound_public_refinement': 'The public proof may use the already verified Lang–Weil Theorem1, printed p819: its estimate has constants depending only on projective ambient dimension, variety degree and dimension. A fixed projective embedding and a flat smooth family give fixed fiber dimension and Hilbert degree after shrinking, hence #T_s(F_(Q^j)) <= C Q^((m-1)j) uniformly. Summing C Q^(-j)/j proves zeta_(T_s)(m) tends to1. This is a new root explanatory refinement of the same required bound; the earlier Betti argument remains preserved in its original audit.',
        'lang_weil_primary': {'url': 'https://archive.org/download/sim_american-journal-of-mathematics_1954_76/sim_american-journal-of-mathematics_1954_76.pdf', 'bytes': 160541708, 'sha256': '554f3a88e0d2e1932e08e7801c65c2b4374c3b1c3a333c35fc0c5c6802960f49', 'locator': 'Theorem1 printed819, digitized physical823', 'actual_scope': 'Root previously viewed the rendered original page and now reread its existing embedded text at the 00:54-stage tool call. No OCR was run and no full-paper proof review is asserted; the prose dependence of the constant was clear, while the noisy extracted exponent was not used instead of the earlier image.'},
        'exact_control_scope': {'root': '434 assertions,140 concrete cases,5 adverse controls at00:31:16, before worker-program exposure', 'separate_worker': '14 final substantive symbolic/known-case checks and4 adverse controls; first run16/4 had an overwritten original generated JSON and source, honestly recorded with a transcript and a clearly marked reconstructed source', 'limitation': 'Finite/formal invariant and dependency controls, not proofs of geometric existence or Tate.'},
        'unadmitted_variant': 'The more general positive-dimensional prescribed-normal-jet comparable-degree construction remains unadmitted and is unnecessary for this result.',
        'canonical_target_row_promoted': False,
        'remaining_public_gates': ['complete public TeX candidate', 'exposed public review and exact source/library bindings', 'dual compilation and visual review', 'scoped master application'],
        'authorship': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human verification.'
    }
    write_new(REC/'ROOT_POINTED_PROOF_AND_REPAIR_ACCEPTANCE.json', math)
    counts = {}
    csv.field_size_limit(16*1024*1024)
    for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv']:
        with (ROOT/name).open(newline='') as f:
            rows = list(csv.DictReader(f, delimiter='\t'))
        counts[name] = len(rows)
    assert counts == {'INVENTORY.tsv':9783,'CHECK_EVENTS.tsv':18917,'LITERATURE.tsv':236,'LIBRARY_LINKS.tsv':152}
    stamp = now()
    update = f'''\n\n## Actual surface publication and pointed proof state — {stamp}\n\nWe have printed and accepted the three source results IDX-07912 (500.12), IDX-07310 (500.13) and IDX-07311 (500.15), together with seven separately labelled auxiliary statements. The complete smooth-prefix proof, prescribed-point cover construction, explicit finite Taylor/rank correction, two medium-rate counterexamples, degree-one endpoint counterexample, positive Euler leading term and original-field conjugate-sum descent are retained with their complete proof/exposure histories. Classical SGA2 attribution and its Chapter 2 occurrence remain unchanged; the extra Chapter 4 use is explicit. No Chapter 4 admission follows.\n\nThe accepted second dual build completed at 00:36:47 UTC. The main edition has 541 physical pages and the reader edition 546. The first dual build had four horizontal overflows above 2pt per edition (8.99307,23.56592,14.97127,63.73161pt); the layout-only repair removed all four. Current counts are seven/eight horizontal overflows, none above2pt (maximum1.93858pt), zero vertical overflows, zero missing characters and zero unresolved references in each edition. Both auxiliary files were stable after two full passes. Root actually inspected all nine main contact sheets (50 selected pages); the separate worker inspected all nine reader sheets (52 selected pages), including all new proof pages, former overflow locations and whole-book samples. This is selected-page visual review, not a glyph-level review of every page. Full receipts bind the exact current PDF/auxiliary identities.\n\nThe scoped seven-master transaction completed at 00:52:56 UTC. Exact postapplication readback passed 29,148 preservation checks. The first unchanged mechanical checker reported one issue: seven auxiliary reasons were identical. A separate reason-only correction supplied each row's substantive explanation and preserved all before-images; no statement, status or proof check changed. A subsequent taxonomy alignment put all98 new events in the prompt's vocabulary while preserving their original descriptive types in provenance and the entire18,819-event historical prefix. The unchanged supplied checker then returned complete at00:57:52 UTC. This is a mechanical result only. Current totals are9,783inventory rows,18,917check events,236literature rows and152backlinks; all8,436original index identities and order remain. REPORT remains INCOMPLETE.\n\nFor IDX-07309 (500.14), the separate statement-only product-hypersurface proof is now fully read and accepted at proof-mechanism scope. The root and separate exact controls agree on the Chern, Euler and fiber-genus formulas; their scopes and the worker's first-run retention limitation are disclosed. The inherited section-preserving method had a genuine missing fixed-field implication: the canonical finite-extension bridge did not preserve the stronger test family. The newly written, exposed repair cuts Res_(F/k)X times P1 while preserving a section and then uses an explicit primitive conjugate-sum coefficient and norm. Root has read and accepted the complete repair. The public text is being prepared; IDX-07309 remains unpromoted until its own publication gates. The unneeded stronger prescribed-normal-jet variant remains unadmitted.\n\nReview35 recorded mathematical movement and a zero consecutive nonmovement count; the next nominal hourly review is01:15 UTC. The newly completed pointed proof and repaired alternative are mathematical progress after that review. Compilation, metadata corrections, compression and checkpoint preparation are not counted as mathematical movement. Telegrams001–004 remain the latest ingested messages; the actual current folder listing contains no later message.\n'''
    docs = ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']
    before_docs = []
    for name in docs:
        p = ROOT/name
        raw = p.read_bytes()
        before_docs.append(fp(p))
        dest = REC/'before'/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as f:
            f.write(raw)
        if name == 'REPORT.md':
            assert raw.startswith(b'INCOMPLETE\n')
            p.write_bytes(b'INCOMPLETE\n' + update.encode() + raw[len(b'INCOMPLETE\n'):])
        elif name == 'TOME_II_B_checkpoint_27_out.md':
            out = f'''# TOME II B — checkpoint 27 outgoing message\n\nPrepared at {stamp}. This text describes the frozen content; actual archive verification and durable-save receipts are separate gates. The tome remains INCOMPLETE. Chapters1–3 retain their recorded admissions; Chapter4 is the sole active chapter and is not admitted.\n\nWe have taken in telegrams001–004. Telegram004's required exact witness corrections and the three source supplements IDX-05510,05531,05532 are integrated. The latest direct listing contains no higher-numbered message.\n\nSince checkpoint26, we have completed and printed IDX-07291/07292 (geometric all-ample and real mixed transfer, results465.39/.40), the three Telegram004 supplements, and IDX-07912/07310/07311 (prime-to covers, prescribed slope with no small points, and prescribed initial zeta coefficients, results500.12/.13/.15). All independent derivations, later source exposures, repairs and scoped checks remain recorded separately. The current accepted PDFs have541/546physical pages; both pass the required log limits and selected-page visual checks.\n\nThe surface sieve required precise repairs to the cited Bucur–Kedlaya2012 quantitative claims: the finite Taylor space has size q^(cz), the local rank bound has exponent -D+c-1, two explicit one-point examples contradict the displayed Lemma2.5 medium-degree rate (including the surface range), and the degree-one endpoint of Lemma2.6 has actual probability q^(-2) against a zero displayed bound. The complete qualitative smooth-prefix proof is supplied; these examples do not assert failure of the separate asymptotic theorem. The exact parameters, tests and primary locators are printed and retained.\n\nIDX-07309 (500.14), the stronger fibration-with-section criterion, has a complete separate product-hypersurface proof and an exposed repaired Jacobian alternative. The inherited global route omitted the preservation of the stronger test family across a finite constant extension. The new bridge uses section-preserving cuts of a Weil restriction times P1 and the coefficient d(2r-1)!a^(r-1)/2^(r-1), followed by norm descent. Its proof records are retained; its own public integration is still pending. The broader prescribed-normal-jet variant is not used or admitted.\n\nCurrent inventory:9783rows, including all8436original identities in their original order;18917check events;236literature rows;152backlinks. The last supplied mechanical checker says complete, while this tome remains mathematically INCOMPLETE. The first one-problem check, its individual-reason correction and the event-taxonomy adjustment remain preserved.\n\nThe next work is public integration of500.14 and the remaining Chapter4 statement-level gates listed in TOME_PLAN and OPEN_DECISIONS. Helpful additional source material would be an exact source/page for the unlocated historical CAN50 assertion, the missing Question1–2 continuation at cote071, or a decisive proof/counterexample for the recorded very-general surface-index and universal-zero-cycle gates. These requests do not suspend work.\n'''
            p.write_text(out)
        else:
            with p.open('ab') as f:
                f.write(update.encode())
    for path, spec in protected.items():
        raw = (ROOT/path).read_bytes()
        assert len(raw) == spec['bytes'] and sha(raw) == spec['sha256']
    receipt = {'actual_started_utc': started, 'actual_completed_utc': now(), 'status': 'RETAINED_AND_CURRENT_STATE_UPDATED', 'retained_pointed_files': retained, 'protected_master_pdf_aux_files_unchanged': protected, 'current_counts': counts, 'before_document_identities': before_docs, 'after_document_identities': [fp(ROOT/name) for name in docs], 'pointed_source_row_promoted': False, 'chapter4_admitted': False, 'whole_tome_complete': False, 'next_nominal_review_utc': '2026-12-07T01:15:00Z'}
    write_new(REC/'ACTUAL_RETENTION_AND_DOCUMENT_UPDATE_RECEIPT.json',receipt)
    print(json.dumps({k:v for k,v in receipt.items() if k not in ('retained_pointed_files','before_document_identities','after_document_identities')},indent=2))


if __name__ == '__main__':
    main()
