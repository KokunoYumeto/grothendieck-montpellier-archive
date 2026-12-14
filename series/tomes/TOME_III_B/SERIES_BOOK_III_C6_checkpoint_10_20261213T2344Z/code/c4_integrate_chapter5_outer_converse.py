"""Integrate the fully checked Chapter 5 ending, preserving the earlier work.

An explicit root acceptance binds every proposed table and the complete text.
This does not admit the chapter or decide the open question.
"""
from pathlib import Path
from datetime import datetime, timezone
import collections
import csv
import hashlib
import io
import json
import re
import shutil

B = Path(__file__).resolve().parents[1]
R = B / 'records/C4_root/chapter5_outer_converse'
W = B / 'records/C4_workers/chapter5_sources_post_admission_preparation/ending_review'
OUT = B / 'records/C4_root/chapter5_outer_integration'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
LABELS = ['prop-charp-faithful-not-large', 'q-charp-outer-converse']
csv.field_size_limit(10**9)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)


def table(fields, rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main():
    assert not OUT.exists(), 'This integration is one-time only.'
    acceptance_path = R / 'ROOT_FINAL_ENDING_ACCEPTANCE.json'
    acceptance = json.loads(acceptance_path.read_text())
    assert acceptance['accepted_for_integration'] is True
    assert acceptance['new_independent_proof_credit'] == 0
    assert acceptance['converse_resolved'] is False
    for name, digest in acceptance['accepted_files'].items():
        assert sha(B / name) == digest, name
    now = datetime.now(timezone.utc).isoformat()
    oldfreeze_path = B / 'records/C4_root/chapter5_build_freeze/BUILD_SOURCE_FREEZE_01.json'
    oldfreeze = json.loads(oldfreeze_path.read_text())
    for name, digest in oldfreeze['source_hashes'].items():
        assert sha(B / name) == digest, name
    assert len(oldfreeze['source_hashes']) == 29
    old = (B / 'chapters/03_charp.tex').read_text()
    ending = (R / 'PROPOSED_FINAL_ENDING.tex').read_text()
    assert sha(R / 'PROPOSED_FINAL_ENDING.tex') == '131cb9c412b84489185f47249d657fa965e02e73adf17ca639d9204af1919a9f'
    methods_before = 'spaces, Kummer theory, and the Weil bound for curves.'
    methods_after = 'spaces, Kummer theory, the Weil bound for curves, and cyclotomic prime selection.'
    assert old.count(methods_before) == 1
    new = old.replace(methods_before, methods_after).rstrip() + '\n\n' + ending
    rx = re.compile(r'\\begin\{(maintheorem|theorem|proposition|lemma|corollary|example|remark|definition|question)\}(?:\[[^\]]*\])?.*?\\end\{\1\}', re.S)
    previous_environments = [m.group() for m in rx.finditer(old)]
    current_environments = [m.group() for m in rx.finditer(new)]
    assert len(previous_environments) == 30
    assert current_environments[:30] == previous_environments
    assert len(current_environments) == 32
    previous_proofs = re.findall(r'\\begin\{proof\}.*?\\end\{proof\}', old, re.S)
    current_proofs = re.findall(r'\\begin\{proof\}.*?\\end\{proof\}', new, re.S)
    assert len(previous_proofs) == 27 and current_proofs[:27] == previous_proofs
    assert len(current_proofs) == 28
    new_statements = {re.search(r'\\label\{([^}]+)\}', x).group(1): x for x in current_environments[30:]}
    assert list(new_statements) == LABELS
    planned = {'chapters/03_charp.tex': new}
    bib = (B / 'TOME_references.bib').read_text()
    assert 'SaidiTamagawaBirational2017' not in bib
    planned['TOME_references.bib'] = bib.rstrip() + '\n\n' + (W / 'PROPOSED_BIBLIOGRAPHY_ADDITION.bib').read_text()
    front = (B / 'TOME.tex').read_text()
    marker = '\\item[Arithmetic cycle classes and geometric degree.]'
    assert front.count(marker) == 1
    front_addition = r'''\item[Faithful outer action beyond Jacobian largeness.]
Sa\"idi--Tamagawa's prime-set construction
\citep[Remarks~3.4.4]{SaidiTamagawaBirational2017} supplies the
existence underlying Proposition~\ref{prop-charp-faithful-not-large},
p.~\pageref{prop-charp-faithful-not-large}. An elementary construction
and the Tate determinant argument give one prime set whose outer
actions are faithful while every nonzero auxiliary Jacobian, over
every finite extension of the constant field, fails the largeness
condition. Question~\ref{q-charp-outer-converse},
p.~\pageref{q-charp-outer-converse}, still asks whether faithful
outer action forces the exceptional set to be empty.
'''
    planned['TOME.tex'] = front.replace(marker, front_addition + marker)
    counts, normalizations = {}, []

    def append(target, proposal, key=None):
        fields, oldrows = read(B / target)
        newfields, added = read(W / proposal)
        assert fields == newfields, target
        if key:
            assert len({r[key] for r in added}) == len(added), target
            assert not ({r[key] for r in oldrows} & {r[key] for r in added}), target
        planned[target] = table(fields, oldrows + added)
        counts[target] = {'before': len(oldrows), 'added': len(added), 'after': len(oldrows) + len(added)}
        return fields, oldrows, added

    fields, prior_inv, added_inv = append('INVENTORY.tsv', 'PROPOSED_INVENTORY_APPEND.tsv', 'row_id')
    assert len(prior_inv) == 1704 and len(added_inv) == 2
    assert [r['printed_label'] for r in added_inv] == LABELS
    assert [r['status'] for r in added_inv] == ['proved', 'open']
    for row in added_inv:
        assert row['statement'] == new_statements[row['printed_label']]
        prior_proposal = dict(row)
        if row['printed_label'] == LABELS[0]:
            assert not row['source_statement']
            row['source_statement'] = row['statement']
            row['source_classification_as_received'] = 'Current authored compound proposition; the source_statement field contains its first current formulation, not a claimed verbatim human source.'
            row['reason'] = 'The complete elementary prime selection and determinant argument give one uniform set for all positive-dimensional abelian varieties over all finite extensions. This proves a specific limitation of the support-theorem route. Human prime-set existence is already stronger in density; the geometric consequence is an assembly, with no novelty or exceptional-set claim.'
        else:
            row['source_classification_as_received'] = 'Current exact reformulation of the inherited unnumbered AI version-3 question; source_statement is this current formulation. Earlier version scope is retained separately, not represented as a verbatim quotation.'
            row['reason'] = r'The inherited question was missing from the occurrence inventory. Its all-prime hypothesis is equivalent to a trivial arithmetic centre. The printed context proves the finite-constant comparison and known implications, but no implication from \(Z(\Pi_C^\Sigma)=1\) to \(E_C=\varnothing\) has been established.'
        row['origin'] += '; current writing by ' + WHO + ', SERIES_BOOK_III_C4'
        row['formal_or_ai_check'] += ' Root read the complete two written derivations and final ending, the nonwriter comparisons and exact primary-source scopes, and replayed the worker controls identically; twenty common cases agree with the separate exact factorization method. No independent or blind follow-up credit.'
        check = json.loads(row['checks'])
        for entry in check:
            entry['original_proposal_type'] = entry['type']
            entry['type'] = 'targeted proof check'
        check.append({'event_id': 'C4-CH5-OUTER-ROOT-INTEGRATION-' + row['printed_label'],
            'type': 'targeted proof check', 'record': 'records/C4_root/chapter5_outer_converse/ROOT_FINAL_ENDING_ACCEPTANCE.json'})
        row['checks'] = json.dumps(check, ensure_ascii=False)
        assert all(row[x].strip() for x in fields)
        assert row['human_expert_review'] == 'none recorded'
        assert row['inherited_check_count'] == '0'
        row['processing_state'] += ' Integrated by root at ' + now + '; final two-edition and chapter admission gates pending.'
        normalizations.append({'table': 'INVENTORY.tsv', 'row_id': row['row_id'], 'before': prior_proposal, 'after': dict(row), 'scope': 'Only new proposed rows normalized; immutable proposals and all historical rows preserved.'})
    planned['INVENTORY.tsv'] = table(fields, prior_inv + added_inv)
    pf, prior_prov, added_prov = append('PROVENANCE.tsv', 'PROPOSED_PROVENANCE_APPEND.tsv')
    assert len(added_prov) == 2
    mf, mirror = read(B / 'records/PROVENANCE.tsv')
    assert mf == pf + ['label', 'tier']
    for row, label in zip(added_prov, LABELS):
        assert label in row['statement']
        row['statement'] = ('Proposition 5.31' if label == LABELS[0] else 'Question 5.32') + ' [' + label + ']'
        row['new_and_whose'] += ' Current writing: ' + WHO + ', SERIES_BOOK_III_C4. No human review recorded.'
        assert all(row[x].strip() for x in pf)
        row['checked_by'] += '; root complete proof, source and control comparison at the explicitly recorded prior exposure'
        row['checked_at'] += '; integrated ' + now
        mirror.append(dict(row, label=label, tier='d'))
    planned['PROVENANCE.tsv'] = table(pf, prior_prov + added_prov)
    planned['records/PROVENANCE.tsv'] = table(mf, mirror)
    tf, tiers = read(B / 'records/PROVENANCE_TIERS.tsv')
    assert len(tiers) == 1041 and not ({r['label'] for r in tiers} & set(LABELS))
    tiers.extend({'label': label, 'tier': 'd'} for label in LABELS)
    planned['records/PROVENANCE_TIERS.tsv'] = table(tf, tiers)
    append('METHOD_PROVENANCE.tsv', 'PROPOSED_METHOD_PROVENANCE_APPEND.tsv', 'method_id')
    append('LITERATURE.tsv', 'PROPOSED_LITERATURE_APPEND.tsv')
    append('records/LITERATURE.tsv', 'PROPOSED_LITERATURE_APPEND.tsv')
    ef, oldevents, added_events = append('CHECK_EVENTS.tsv', 'PROPOSED_CHECK_EVENTS_APPEND.tsv', 'event_id')
    for event in added_events:
        assert WHO in event['who']
        prior_proposal = dict(event)
        event['who'] += '; SERIES_BOOK_III_C4; TOME_III_B'
        event['outcome'] = 'Original review kind: ' + event['type'] + '. ' + event['outcome']
        event['type'] = 'targeted proof check'
        normalizations.append({'table': 'CHECK_EVENTS.tsv', 'event_id': event['event_id'], 'before': prior_proposal, 'after': dict(event), 'reason': 'Add required run/tome identity and map the specific source-aware check to the existing central event vocabulary, without changing its exposure or credit.'})
    for label in LABELS:
        added_events.append({'event_id': 'C4-CH5-OUTER-ROOT-INTEGRATION-' + label,
            'statement_id': label, 'date': now,
            'who': WHO + '; SERIES_BOOK_III_C4; TOME_III_B / root',
            'type': 'targeted proof check',
            'outcome': ('Complete elementary construction, determinant transfer over every finite extension and outer-action consequence accepted after full nonwriter and human-source comparison; no density, novelty or independent-proof claim.' if label == LABELS[0] else 'Complete all-prime version comparison, centre and Sylow equivalence, finite-constant invariance, support chain and sufficient degree-bound argument accepted. The inherited question is now separately registered open; its missing geometric implication remains unproved.'),
            'record': 'records/C4_root/chapter5_outer_converse/ROOT_FINAL_ENDING_ACCEPTANCE.json; records/C4_root/chapter5_outer_converse/ROOT_CONTROL_COMPARISON.json; records/C4_root/chapter5_outer_integration/INTEGRATION.json'})
    assert len({e['event_id'] for e in oldevents+added_events if e['event_id']}) == len([e for e in oldevents+added_events if e['event_id']])
    planned['CHECK_EVENTS.tsv'] = table(ef, oldevents + added_events)
    counts['CHECK_EVENTS.tsv']['added'] += 2
    counts['CHECK_EVENTS.tsv']['after'] += 2
    append('FINDING_IMPACTS.tsv', 'PROPOSED_FINDING_IMPACTS_APPEND.tsv', 'finding_id')

    notes = {
        'NEW_FINDINGS.md': r'''## Chapter 5: the outer-action converse and a uniform limit of largeness

Proposition `prop-charp-faithful-not-large` gives one infinite, coinfinite prime set \(\Sigma\), excluding the characteristic, for which both included and complementary Tate representations are faithful for every positive-dimensional abelian variety over every finite extension of the initial finite field. Thus every proper hyperbolic curve has faithful pro-\(\Sigma\) outer action although \(\Sigma\) is not large for its Jacobian, or for any nonzero auxiliary Jacobian after a finite extension. The prime-set existence is already a stronger density-zero result of Saïdi–Tamagawa (2017), Remarks 3.4.4, pp. 22–23. The printed elementary weaker construction extends their Remarks 3.4.2 method; the geometric consequence is a tier-(d) assembly, with no priority claim.

Question `q-charp-outer-converse` registers the previously unnumbered inherited question. It remains open. The exact equivalent condition is \(Z(\Pi_C^\Sigma)=1\), and it is invariant under finite constants. A counterexample would have \(F_C=\bar k\) and fail Jacobian largeness. The proof does not construct exceptional points or derive a degree bound from faithfulness. This separates a support-theorem route from the remaining question; it does not count as a strict reduction to a smaller gate.

The two new environments are integrated after full source-aware comparison. The previous thirty statements and twenty-seven proofs remain byte-identical. New independent-proof credit is zero. The bounded computations and their three inconclusive prime searches are fully scoped in `records/C4_root/chapter5_outer_converse/ROOT_CONTROL_COMPARISON.json`.
''',
        'DECISIVE_STEPS.md': r'''## Chapter 5 outer-action comparison

The decisive existence argument chooses, for each prime \(\ell\) and \(n\geq2\), a prime divisor \(r_{\ell,n}\ne\ell\) of \(\Phi_{\ell^n}(q)\). The explicit valuation calculation makes this divisor exist; its multiplicative order is exactly \(\ell^n\). Splitting even and odd exponents gives two disjoint faithful cyclotomic families. This is an elementary proof of weaker existence than Saïdi–Tamagawa (2017), Remarks 3.4.4; Remarks 3.4.2 is the close elementary predecessor. Restriction to finite constants, the identity \(\det T_rA=\chi_r^{\dim A}\) for \(r\ne p\), and torsion-freeness of \(\widehat{\mathbb Z}\) give the uniform abelian-variety consequence. No descent of \(A\) to the original field is needed.

The centre comparison uses the centre-free geometric kernel: every inner arithmetic action has a unique corrected centralizing lift, and the abelian arithmetic quotient makes that lift central. Closed subgroups of \(\widehat{\mathbb Z}\) are stable under the coordinate idempotents, so whole faithfulness is equivalent to faithfulness on every Sylow subgroup. Nonzero kernels survive finite constant restriction. A collision implies \(F_C=\bar k\), but no nontrivial arithmetic central element has been deduced from it.

Root and worker bounded order calculations overlap in twenty exact cases and agree. The worker also checks finite CRT subgroups, nontrivial kernels of finite products, and a centre-free finite group whose abelianization misses an outer automorphism. The latter has a section normalizer of order fifteen, fails the geometric normalizer condition, and is neither a curve realization nor a faithful \(G_k\)-action. It cannot refute the open question. Complete exposure and reading scopes are bound by the integration acceptance; these comparisons add no blind or independent proof.
''',
        'NOTATION.md': r'''## Chapter 5 ending

In the prime-selection proof, \(A_{\ell,n}=\Phi_{\ell^n}(q)\) is an integer, not an abelian variety. The latter is denoted \(A\), with dimension \(g_A\). The selected divisor is \(r_{\ell,n}\), and \(S_1\) is the odd-exponent subset of the complement of \(\Sigma\). In the open converse, \(H=\ker\rho_C^\Sigma\), \(\Delta=\Delta_C^\Sigma\), and \(\Pi=\Pi_C^\Sigma\); the comparison gives \(H\simeq Z(\Pi)\). All determinant identities in this argument are used only at primes different from the characteristic.
''',
        'REPORT.md': '''## Chapter 5 ending integrated

Two checked environments supplement the existing chapter: the uniform faithful-but-not-large proposition and an explicit open question recording the inherited outer-action converse. Saïdi–Tamagawa's stronger prime-set precedent is credited first. Inventory: 1706; printed labels: 1043; four open paper questions, with 148 open Tome-B occurrences overall. The chapter has 32 numbered environments and 28 proof bodies. Earlier 30 statements and 27 proofs are unchanged. New tiers are both (d); no new independent proof and no solution of the converse are claimed. Rebuild both editions from the new common freeze, review the changed pages and exact transfers, then complete Chapter 5 admission. Whole-tome gates remain open.
''',
        'TOME_PLAN.md': '''## Current Chapter 5 ending and next gate

The uniform prime-set proposition and inherited outer-action converse are now fully printed and separately inventoried. The proposition is proved as an assembly from the stated human inputs; the converse remains open with its exact missing geometric implication. This is one mathematical integration, not a second count of the earlier manuscript-notice placement. Finish the common-source two-edition rebuild and visual/navigation checks, then admit Chapter 5 once and advance to Chapter 6. Tome A remains unopened; whole-tome referee, two complete readings, full actual PDF review and remaining inventory work are still pending.
''',
    }
    for name, body in notes.items():
        planned[name] = (B / name).read_text().rstrip() + '\n\n' + body
    process = ('\n\n### ' + now + ' — Checked Chapter 5 ending integrated\n\n'
        'The complete elementary prime-set construction and uniform geometric consequence, together with the previously unnumbered open outer-action converse and its exact missing step, are integrated as two new environments. Human precedent is credited before the assembly. Earlier 30 statements and 27 proof bodies remain unchanged. Root and worker were source-aware; no new independent proof is counted. This is one section integration (b), with explicit disposition (a), not a solved open question or strict smaller gate (d). Exact receipt: records/C4_root/chapter5_outer_integration/INTEGRATION.json. Both-edition rebuild and chapter admission remain pending.\n')
    for name in ['HOW_THE_RUN_WORKED.md', 'records/HOW_THE_RUN_WORKED.md']:
        planned[name] = (B / name).read_text().rstrip() + process
    planned['../PROGRESS_LEDGER.md'] = (B.parent / 'PROGRESS_LEDGER.md').read_text().rstrip() + process

    closed = {'proved', 'known, cited', 'false as stated, with the counterexample and the corrected statement'}
    openrows = [r for r in prior_inv + added_inv if 'reserved for Tome A' not in r['status'] and r['status'] not in closed]
    assert len(openrows) == 148
    tier_counts = dict(collections.Counter(r['tier'] for r in tiers))
    assert tier_counts == {'a': 33, 'b': 2, 'd': 1008}, tier_counts
    disk = shutil.disk_usage(B)
    resource = {'recorded_utc': datetime.now(timezone.utc).isoformat(), 'identity': WHO,
        'disk_total': disk.total, 'disk_used': disk.used, 'disk_free': disk.free,
        'meminfo': Path('/proc/meminfo').read_text(), 'dev_shm_free': shutil.disk_usage('/dev/shm').free,
        'scope': 'Measured before the whole-volume two-edition build.'}
    planned['../PROGRESS_LEDGER.md'] += ('\nPrebuild resources at ' + resource['recorded_utc'] + ': disk free ' + str(disk.free) + ' bytes; /dev/shm free ' + str(resource['dev_shm_free']) + ' bytes. Complete measurement: TOME_III_B/records/C4_root/chapter5_outer_integration/PREBUILD_RESOURCES.json.\n')
    OUT.mkdir(parents=True)
    before = {}
    for name in planned:
        target = (B / name).resolve()
        before[name] = sha(target)
        rel = 'PROGRESS_LEDGER.md' if name.startswith('../') else name
        backup = OUT / 'before' / rel
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(target.read_bytes())
    for name, body in planned.items():
        (B / name).write_text(body)
    receipt = {'identity': WHO, 'recorded_utc': now, 'acceptance_sha256': sha(acceptance_path),
        'final_ending_sha256': sha(R / 'PROPOSED_FINAL_ENDING.tex'),
        'chapter_sha256': sha(B / 'chapters/03_charp.tex'), 'counts': counts,
        'previous_numbered_environments_preserved_exactly': 30,
        'previous_proof_bodies_preserved_exactly': 27, 'current_environments': 32, 'current_proofs': 28,
        'new_labels': LABELS, 'new_row_ids': [r['row_id'] for r in added_inv],
        'all_1704_previous_inventory_rows_unchanged': True, 'inventory_rows': 1706,
        'open_tome_b_occurrences': 148, 'new_tiers': {label: 'd' for label in LABELS},
        'whole_tome_tiers': tier_counts, 'new_independent_proof_credit': 0,
        'converse_resolved': False, 'strictly_smaller_main_gate_claimed': False,
        'progress_classification': 'One integrated checked mathematical ending(b), including the explicit inventory disposition(a). Not a second count of earlier notice placement; the open converse is not solved.',
        'chapter_admitted': False, 'whole_tome_complete': False, 'new_proposal_normalizations': normalizations,
        'before': before, 'after': {name: sha(B / name) for name in planned}}
    (OUT / 'INTEGRATION.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    assert read(B / 'INVENTORY.tsv')[1][:1704] == prior_inv
    current_hashes = {name: sha(B / name) for name in oldfreeze['source_hashes']}
    assert {name for name in current_hashes if current_hashes[name] != oldfreeze['source_hashes'][name]} == {'TOME.tex', 'TOME_references.bib', 'chapters/03_charp.tex'}
    freeze_path = B / 'records/C4_root/chapter5_build_freeze/BUILD_SOURCE_FREEZE_02.json'
    assert not freeze_path.exists()
    freeze = {'at_utc': datetime.now(timezone.utc).isoformat(), 'identity': WHO, 'chapter': 5,
        'source_count': len(current_hashes), 'source_hashes': current_hashes,
        'scope': 'Checked prime-set proposition, explicit open converse, human source credits and front matter; earlier 30 statements and 27 proof bodies retained. Root authorizes isolated two-edition attempt2 builds.',
        'source_count_expected': 29, 'integration_receipt_sha256': sha(OUT / 'INTEGRATION.json')}
    freeze_path.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
    resource['freeze_sha256'] = sha(freeze_path)
    (OUT / 'PREBUILD_RESOURCES.json').write_text(json.dumps(resource, indent=2) + '\n')
    print(json.dumps({'integration_sha256': sha(OUT / 'INTEGRATION.json'),
        'freeze': str(freeze_path.relative_to(B)), 'freeze_sha256': sha(freeze_path),
        'chapter_sha256': sha(B / 'chapters/03_charp.tex'), 'inventory_rows': 1706,
        'open_tome_b_occurrences': len(openrows), 'disk_free': disk.free}, indent=2))


if __name__ == '__main__':
    main()
