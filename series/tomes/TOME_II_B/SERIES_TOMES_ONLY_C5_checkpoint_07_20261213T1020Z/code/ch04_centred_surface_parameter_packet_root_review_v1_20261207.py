"""Retain the complete first-freeze independent centred-surface proof.

This records a root mathematical review, not a new independent derivation or
an execution of the worker's finite control. No public text or master is changed.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

R = Path(__file__).resolve().parents[1]
P = R.parent / 'offline_exact_20261207/centred_surface_parameter_complete_reproof'
D = R / 'records/CH04_CENTRED_SURFACE_PARAMETER_COMPLETE_ROOT_REVIEW_V1_20261207'

def fp(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b)
    return {'bytes': path.stat().st_size, 'sha256': h.hexdigest()}

def now():
    return datetime.now(timezone.utc).isoformat()

assert not D.exists()
start = now()
manifest = json.loads((P / 'FROZEN_MANIFEST.json').read_bytes())
assert fp(P / 'FROZEN_MANIFEST.json')['sha256'] == '21128e4b6b45661d37c851573c94914ef34fe7503492e2eca6b08a1f29ed980f'
assert manifest['status'] == 'FROZEN_BEFORE_COMPARISON'
assert manifest['freeze_utc'] == '2026-12-07T03:26:20+00:00'
rows = manifest['files']
assert len(rows) == 4
for row in rows:
    assert fp(P / row['file']) == {k: row[k] for k in ('bytes', 'sha256')}
names = [x['file'] for x in rows] + ['FROZEN_MANIFEST.json', 'SHA256SUMS']
masters = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LITERATURE.tsv', 'LIBRARY_LINKS.tsv',
           'records/INVENTORY_AMENDMENTS.jsonl', 'NEW_FINDINGS.md',
           'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv']
guards = {name: fp(R / name) for name in masters}
(D / 'literal_first_freeze_packet').mkdir(parents=True)
retained = []
for name in names:
    q = D / 'literal_first_freeze_packet' / name
    shutil.copy2(P / name, q)
    assert fp(q) == fp(P / name)
    retained.append({'original': str(P / name), 'retained': str(q.relative_to(R)), **fp(q)})

review = {
    'actual_started_utc': start,
    'actual_root_acceptance_utc': now(),
    'status': 'COMPLETE_STATEMENT_ONLY_CENTRED_NEF_REPROOF_ACCEPTED_FOR_EXACT_GIVEN_PREREQUISITES',
    'model_record': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort inherited and not separately exposed',
    'root_review_exposure': 'Root had already read the inherited proof, public all-ample models, the first independent packet, and the exposed completion. This record is an exposed review, not a root independent re-proof.',
    'worker_first_freeze': manifest,
    'worker_prior_proof_exposure': 'Target and accepted statements A1-A7 only, exactly as fully recorded in the unchanged ledger; no source, root, sibling or classical proof was read before freeze.',
    'root_full_reads': names,
    'root_read_scope': 'Every line of the complete derivation, exact-control source/output, exposure ledger, manifest and checksums was read before this acceptance. Earlier combined display truncation was followed by bounded complete continuation reads.',
    'accepted_mechanisms': [
        'The degree-two Kunneth splitting and the accepted algebraic ambient projection give the unique rational ambient divisor, including all cross-factor H1 terms. Negative definiteness on K_alg alone makes each d_i real algebraic and gives d_i=0 exactly when v_i=0.',
        'The actual quotient by Ann(H^2(H+a)), with a^2=0 and the auxiliary involution, gives A plus the line e=a-H; e kills positive ambient degrees and e^2=-H^2. The trace is the original t^2 normalization. No approximate quotient is substituted.',
        'Every background partial reference evaluation is explicitly positive: H^b(H+a)^(5-b)=(5-b)H^4 a for b=0,1,2. Independent products retain admissibility. No common real degree-one model is assumed.',
        'The full cohomological W_i=K_i intersect v_i-perp, or K_i when v_i=0, occurs in every tensor sector through rational algebraic projectors. No factorwise algebraicity or negativity on all of W_i is assumed.',
        'On a sector with s residual factors and j=m-s active complementary factors, k=2r-2s gives exponent 2j-k=2m-2r and target 2s+4j-k=4m-2r. Negative k gives zero source and zero target; the fully residual middle sector has identity map.',
        'For 0<u<1, (1-u)sum H_j+uN_J+u sum d_j a_j is physically strictly positive on every ambient and every adjoined auxiliary block. The all-weight annihilator theorem and commuting finite invariants give full cohomological injectivity.',
        'Actual rational Lefschetz matrices have determinants in Q[T], nonzero at zero. Every alleged real root is algebraic; one finite number field Q(u_0,d_1,...,d_m), with its designated embedding, suffices for compatible comparison and exclusion of that root. Rational density and an embedding fixing all arbitrary real coefficients are not used.',
        'At zero the product-marking input applies, and at one ordinary cohomological hard Lefschetz for rational ample D gives injectivity on actual cycles; equal complementary actual dimensions give surjectivity. No auxiliary physical endpoint strictness is asserted.',
        'The explicit primitive projector 1-L_u (L_u^(n-2r+2))^(-1) L_u^(n-2r+1) is continuous on the closed interval. Perfect actual trace pairings, orthogonal Lefschetz splitting and nondegeneracy make the signed primitive inertia constant from the accepted product-marking positivity.'
    ],
    'finite_control_scope': 'Worker actual exact exterior control passed with ambient dimensions (1,8,28,8,1) and invariant dimensions (1,8,29,8,1); root read it completely but did not rerun it. It is not a proof of the global theorem or of accepted A4.',
    'first_independent_packet_scope_preserved': 'The earlier worker first freeze left the real-parameter comparison implicit. Its later exposed comparison is not relabelled independent. The present separate first freeze explicitly proves that step from A7.',
    'other_source_conclusions': 'No-supersingular-factor, common-real-model, cube and square sign conclusions are explicitly consequences of accepted A1 under its exact ambient-Hodge premise. Distinct original graph and square methods remain separate obligations; they are not independently reconstructed by this packet.',
    'publication_pending': ['Exact binding of A2-A5/A7 to public prerequisites and stated hypotheses', 'Post-freeze comparison with inherited source', 'Public statement and proof, exact labels and inventory binding', 'Primary citation placement, dual build, visual inspection and master publication'],
    'inventories_or_events_changed': False,
    'public_sources_changed': False,
    'chapter4_admitted': False,
    'retained_files': retained,
    'protected_master_guards': guards,
}
assert all(fp(R / name) == expected for name, expected in guards.items())
review['actual_completed_utc'] = now()
q = D / 'ROOT_MATHEMATICAL_ACCEPTANCE_V1.json'
q.write_text(json.dumps(review, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({'actual_completed_utc': review['actual_completed_utc'], 'retained_files': len(retained), 'receipt': fp(q), 'masters_unchanged': True}))
