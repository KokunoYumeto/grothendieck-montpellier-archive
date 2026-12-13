"""Integrate the reviewed conditional KS body, preserving the prior state."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import shutil

R = Path(__file__).resolve().parents[1]
receipt = R / 'records/CH03_KS_ROOT_INTEGRATION.json'
assert not receipt.exists(), 'Do not repeat an already recorded integration.'
history = R / 'records/HISTORY_CH03_BEFORE_KS_INTEGRATION'
history.mkdir()
for name in ['TOME_references.bib', 'chapters/03_chow_relations.tex']:
    dest = history / Path(name).name
    shutil.copy2(R / name, dest)
fragment = R / 'chapters/03_conditional_kuga_satake.tex'
expected = '23afd9c5e8b0f7e13f63aecd5993e95ec70f8440bf11c2c37cad7f3d4d55e0f9'
assert hashlib.sha256(fragment.read_bytes()).hexdigest() == expected
bib = R / 'TOME_references.bib'
old = bib.read_text()
proposal = (R / 'records/CH03_KS_REFERENCES_PROPOSED.bib').read_text()
keys = re.findall(r'@\w+\{([^,]+),', proposal)
assert len(keys) == 9
assert not set(keys).intersection(re.findall(r'@\w+\{([^,]+),', old))
needle = 'Not a full-book proof audit.'
assert old.count(needle) == 1
old = old.replace(needle, 'Also opened Chapter4 Propositions2.5--2.6 and Remarks2.7--2.8, pp.66--68, and Chapter14 Theorem1.1 and Corollary1.3, pp.284--285, at their exact stated scopes. ' + needle)
bib.write_text(old.rstrip() + '\n\n' + proposal.strip() + '\n')
wrapper = R / 'chapters/03_chow_relations.tex'
s = wrapper.read_text()
anchor = '\\input{chapters/03_super_kummer_extension}\n'
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + '\\input{chapters/03_conditional_kuga_satake}\n')
wrapper.write_text(s)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
value = {
    'at_utc': now,
    'actor': '/root; TOME_II_B',
    'model': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
    'chapter3_admitted': False,
    'scope': 'Conditional result at its explicit actual-cycle/cover existence hypothesis; no unconditional Kuga--Satake or Chow-motive splitting claim.',
    'root_read': 'All 1115 lines of the first full fragment (SHA44a2eae9da1226cbb263546e0a1f2ccce28452779dbfedc984563074a420da8b), then the complete added Poincare-square proof and the theta-factor/rational-odd-multiplier corrections.',
    'reading_type': 'Source-exposed targeted review. The strictly statement-only fresh C freeze and its five original gates remain unchanged; later closures are separately attributed.',
    'first_fresh_derivation': 'records/derivations/ch03_fresh_surface_c_first_attempt.md',
    'first_bivariant_derivation': 'records/derivations/ch03_conditional_ks_bivariant_statement_led_before_source.md',
    'crosswalk': 'records/derivations/ch03_conditional_ks_fresh_c_gate_closure.md',
    'root_rerun': 'records/CH03_KS_ROOT_RERUN_CHECKS.json',
    'fragment_sha256': expected,
    'added_bibliographic_keys': keys,
    'wrapper_sha256': hashlib.sha256(wrapper.read_bytes()).hexdigest(),
    'bibliography_sha256': hashlib.sha256(bib.read_bytes()).hexdigest(),
    'remaining_before_chapter_admission': ['Independent full-text final comparison and trace-descent alternative', 'Current layout build and visual review', 'Individual inventory/notation/known-input/idea/backlink and New findings reconciliation', 'Separate global surface theorem and remaining source clauses'],
}
receipt.write_text(json.dumps(value, indent=2) + '\n')
with (R / 'records/HOW_THE_RUN_WORKED.md').open('a') as f:
    f.write('\n## ' + now + ' — Conditional full Kuga--Satake recovery\n\nThe strict statement-only attempt recovered the cover/cycle equivalence, the weight-width mechanism and the specialization strategy, but froze five technical gates. The separate hint-exposed attempt and full source comparison closed those gates without changing either first freeze. The printed proof keeps full rational Clifford spaces, independent operations on the two multiplicity factors, the entire flat class during specialization, and signed spectral-root recovery for arbitrary special quadratic data. The Poincare-square degree adjustment is retained beside the mixed ample-divisor construction. Root read the full body and reran both control programs unchanged. These controls check algebraic formulas, not the analytic geometry. The actual input cycle or cover remains a hypothesis.\n')
with (R / 'DECISIVE_STEPS.md').open('a') as f:
    f.write('\n## Conditional Kuga--Satake recovery and specialization\n\nPrinted labels: conditional:ch03-kuga-satake-recovery and conditional:ch03-kuga-satake-specialization. The decisive steps are the full multiplicity span using independent target-slot maps; descent of the exact rational tensor; specialization of the complete flat class with scheme multiplicities; and recovery for every admissible quadratic form without assuming an algebraic K3 endomorphism. Controls reject equal-factor-only operations, a missing inverse cup matrix, a wrong primitive-projector denominator, an omitted quadratic sign, and an unweighted spectral-root average. Exact chronology and boundaries: records/CH03_KS_ROOT_INTEGRATION.json, the untouched fresh C first freeze, and the later C1--C5 closure.\n')
print(json.dumps(value, indent=2))
