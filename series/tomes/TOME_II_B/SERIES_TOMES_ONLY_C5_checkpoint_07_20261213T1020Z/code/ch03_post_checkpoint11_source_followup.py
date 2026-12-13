"""One-time bounded root source/exposure follow-up; no master admission."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R = Path(__file__).resolve().parents[1]
W = R.parent
now = datetime.now(timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def item(p): return {'path': str(p), 'bytes': p.stat().st_size, 'sha256': sha(p)}
def save(name, value):
    p = R / 'records' / name
    assert not p.exists(), p
    p.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
def append(p, s):
    with p.open('a') as f: f.write(s)

save('CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json', {
    'recorded_utc': now, 'actor': '/root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human review',
    'personal_primary_openings': [
      {'source': item(W/'tmp_sources/ch03_varesco2023_similarities.pdf'),
       'scope': 'Complete published PDF pp.11–13 personally read by root: Proposition3.1, Lemmas3.2–3.5 and their proofs.',
       'matched_claim': 'Rational Hodge similarity induces compatible even-Clifford algebra isomorphism and Kuga–Satake isogeny.',
       'comparison': 'Current full-module form-independence theorem assumes two admissible forms on one Hodge structure, without a rational similarity, and concludes only a rational weight-one Hodge isomorphism. It does not assert rational Clifford algebra isomorphism.'},
      {'source': item(W/'tmp_sources/ch03_huybrechts_K3Global.pdf'),
       'scope': 'Complete PDF pp.61–64 personally reopened in two bounded calls: Clifford/Spin definitions, equations1.1–1.4 and2.1, Remarks1.1 and2.1. No claim to entire book.'},
      {'source': item(Path('/tmp/ch03_blind_ks_van_geemen_2006.pdf')),
       'scope': 'Complete PDF pp.16–17 personally read: Sections5.2–5.5 and Lemma5.5 with proof; beginning of5.7 incidentally visible, not used as a new input.'}],
    'bounded_searches': [
      'Kuga Satake change polarization even Clifford Hodge structure isogenous different quadratic forms',
      'Kuga Satake full Clifford algebra two sided Hodge endomorphisms saturation real multiplication',
      '"Kuga–Satake" "forms" "isomorphic" "polarizations"',
      '"Clifford" "saturation" "Kuga"'],
    'search_limit': 'Varesco2023 rational similarities found and credited. No exact external match to the arbitrary-nonsimilar-form full-module statement found in this bounded search. This is not a priority claim. Project search-result titles/snippets were not reclassified as other-author known results.',
    'production_changes': 'Added exact Varesco comparison before the full-form theorem; repaired five macro joins created by the earlier mechanical expansion. Both proof methods and mathematical statements are unchanged.'})

add = R/'records/derivations/ch03_blind_ks_cover_spread_addendum.tex'
assert sha(add) == '8928f981ec040cd585d5fd42dc45389568a01f42a58e3c78a2dd49f5ddd7e9b8'
save('CH03_KS_COVER_SPREAD_ROOT_REVIEW.json', {
    'recorded_utc': now, 'source': item(add),
    'root_read': 'All914lines read in five bounded nontruncated calls:1–180,181–360,361–540,541–720,721–914. Entire companion addendum receipt also read.',
    'result': 'No mathematical contradiction found at the explicit very-general actual-input hypothesis. Both inverse-Lefschetz cover directions, finite stack/coarse cover distinction, determinant descent, fixed odd right-multiplier equivariance, complete-class projectors, proper Hilbert multiplicities, Baire argument, generic SO locus, Picard jumps, and every prescribed target were checked.',
    'new_methods': ['algebraic inverse-Lefschetz degree adjustment for the cover equivalence', 'global algebraic-family proper-Hilbert/Baire specialization'],
    'exposure': 'Root had already read the independent first reconstruction and the existing candidate chapter. Root review is an exposed comparison, not a new strict statement-only reproof. The author preserved its own pre-comparison freezes and began authorized production integration only after the addendum freeze.',
    'primary_attribution': 'New Grothendieck/Fulton/Fulton-Harris source openings in the author receipt belong to that worker; reading its audit does not make them new root scan openings.',
    'masters_changed': False})

audit = R/'records/derivations/ch03_bloch_second_blind_guletskii_case1_audit.md'
assert sha(audit) == 'e8ab6729080561e0488c3f1240656e0891f881441c87797bed8d770e1d96cc95'
save('CH03_GULETSKII_CASE1_ROOT_COMPARISON.json', {
    'recorded_utc': now, 'worker_audit': item(audit),
    'root_original': item(R/'records/derivations/ch03_guletskii_case1_root_reconstruction.md'),
    'read_scope': 'Root read every one of the169audit lines and the final integrity manifest. Root original was written before the worker comparison. Worker disclosed trace-versus-point hint before its own precomparison derivation.',
    'primary_openings': [
      {'source': item(W/'tmp_sources/ch03_guletskii2512_12451v1.pdf'), 'root_scope': 'Complete PDF pp.9–10 and12–18, plus bounded web introduction; not all24pages.'},
      {'source': item(W/'tmp_sources/mumford1969.pdf'), 'root_scope': 'Printed pp.196,200–203 personally read; prior visual check of the inequality glyph remains separately recorded.'},
      {'source': item(W/'tmp_sources/ch03_bloch_second_gorchinskiy_guletskii_1009.1434v2.pdf'), 'root_scope': 'Complete PDF pp.2 and7–10, Theorem7 and proof including(iv)⇒(i); published Theorem3.6p564/proofp565 opening is attributed separately to the worker.'}],
    'mathematical_comparison': 'Both independent source-exposed reconstructions yield the complete-intersection trace-versus-individual-point obstruction. The final quintic version strengthens the root K3 control to q=0 and general type. The finite-projection incidence proof was individually checked: invertible section matrix, bounded curve families of dimension≤2, at leastm+1conditions, m≥2, proper quasi-finite projections.',
    'root_wording_precision': 'The original note remains immutable. Finite rational-equivalence data descends first to a finitely generated extension; a further multisection/specialization-and-norm step is needed before claiming a finite extension. The production proof invokes the verified generic-point criterion directly.',
    'status': 'False general inference from balanced correspondence to low transcendence degree of a selected generic point. Correct consequence concerns the trace. No counterexample underpg=0, no refutation of Bloch, no whole-paper verdict.',
    'production': item(R/'chapters/03_balanced_trace_correction.tex'),
    'controls': 'Symbolic quintic complete intersection; trace degree5m²; H20dimension4 contradicts balanced diagonal. No computational proof claim.',
    'masters_changed': False})

append(R/'records/HOW_THE_RUN_WORKED.md', '\n## '+now+' — full geometric KS comparison and bounded generic-trace correction\n\nRoot read all914lines of the separately frozen KS geometric addendum and its receipt before authorizing production integration. Its two new methods remain separate from the existing local specialization and cover methods. Root also read the169-line Guletskii audit in full and personally opened the generic-point criterion in the author preprint, Theorem7pp7–10. The quintic test and finite-projection incidence argument were checked. The earlier root descent wording is qualified: finite rational-equivalence data initially gives a finitely generated extension. No source-exposed work is described as a new strict main reproof.\n')
append(R/'DECISIVE_STEPS.md', '\n## '+now+' — complete classes and individual generic points\n\nFor the geometric KS proof the decisive specialization step uses equality of the complete projected degree-four class, not merely its action on one source summand. Proper Hilbert components retain the generic-length multiplicities in all special fibers. The flat right-multiplier tensor follows from left/right commutation, not an invariant primitive vector. For the Guletskii Case1 inference, a quintic complete intersection supplies an adversarial test: a constant trace class coexists with an individual generic class of transcendence degree2. Finite projections do not remove this obstruction. The pg=0 conclusion is not refuted by this test.\n')
print(json.dumps({'recorded_utc': now, 'receipts': 3, 'masters_changed': False}))
