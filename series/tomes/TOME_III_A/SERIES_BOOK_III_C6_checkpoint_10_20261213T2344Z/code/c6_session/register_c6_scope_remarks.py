"""Register two completely checked native scope remarks; never edit chapters.

Default: validate and print the proposed register changes.  --apply writes only
after all validations.  Run from any directory.  The parent authorized this
registration after the preceding exclusive writer released the registers.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import csv
import hashlib
import json
import os
import re

A = Path(__file__).resolve().parents[2]
B = A.parent
NOTE = 'records/work_in_progress/C6_scope_remarks_source_comparison.md'
INTEGRATION = 'records/work_in_progress/C6_scope_remarks_integration.md'
TARGETS = {
    'A-b14e2f1c3149e04808a3': {
        'label': 'rem-aq-odd-cm-internal-factorization',
        'chapter': 'chapters/01aw_joint_odd_cm_image.tex',
        'source_sha': 'dac5bca89676e4c96a83897430636458ea9528b1fd01951ed78d34e901d6b6c6',
        'chapter_sha': '16e788b3e22755120ffabb7d54aea9c17d6b99c158ea2ade4a349a04443717c5',
        'scope': ('The full pro-two relative identification and original X2 restriction kernel '
                  'follow from the existing joint-image, coprime-relative and primary theorems. '
                  'The local coprime application uses ambient group P_D and arithmetic subgroup '
                  '{1}; it assumes no G=P_D H factorization. The complete finite Heisenberg '
                  'counterexample and its failure of invariant extension are retained. The '
                  'existing joint odd CM main theorem is reused, not independently reproved; '
                  'no full relative-coinvariant isomorphism follows from internal factorization.'),
    },
    'A-95cd698090a61f74a11a': {
        'label': 'rem-aq-primary-scope',
        'chapter': 'chapters/01l_joint_primary_residual.tex',
        'source_sha': '67ba6b3e851da961dd56013d0b828cee01ded46a4cb203c50d459262f1dd2c04',
        'chapter_sha': '65033417c9df90393f15138545625448fdc7f417ed684ee8e80f76bed9209f94',
        'scope': ('The primary theorem makes no G=E_r H factorization assertion and does '
                  'not compute X_r for odd r. Its injectivity conclusion is kept separate. '
                  'The complete existing infinite-index construction uses one nonzero '
                  'rational degree-three arithmetic class at each chosen odd prime and the '
                  'explicit nonzero weighted value; no integral leading-lattice theorem is '
                  'assumed or claimed proved.'),
    },
}


def load(name):
    with (A / name).open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)


def save(name, fields, rows):
    path = A / name
    temp = path.with_suffix('.c6_scope_remarks.tmp')
    with temp.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)
    os.replace(temp, path)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    now = datetime.now(timezone.utc).isoformat()
    ih, inv = load('INVENTORY.tsv')
    eh, events = load('CHECK_EVENTS.tsv')
    ph, provenance = load('PROVENANCE.tsv')
    th, tiers = load('HUMAN_ACCESS_TIERS.tsv')
    _, links = load('LIBRARY_LINKS.tsv')
    by_id = {row['row_id']: row for row in inv}
    original_rows = {row['row_id']: dict(row) for row in inv}
    original_sources = {row['row_id']: row['source_statement'] for row in inv}
    assert len(inv) == 10560
    assert collections.Counter(row['status'] for row in inv) == {
        'proved': 262, 'known, cited': 27, '': 10271}
    assert (len(events), len(links), len(provenance), len(tiers)) == (517, 151, 346, 246)
    assert (A / NOTE).is_file() and (A / INTEGRATION).is_file()
    assert all(by_id[rid]['status'] == '' for rid in TARGETS)
    chapter_hashes = {}
    statements = {}
    for rid, target in TARGETS.items():
        row = by_id[rid]
        assert row['source_id'] == target['label']
        assert sha(row['source_statement'].encode()) == target['source_sha']
        data = (A / target['chapter']).read_bytes()
        assert sha(data) == target['chapter_sha']
        chapter_hashes[target['chapter']] = sha(data)
        text = data.decode()
        matches = [match.group() for match in re.finditer(
            r'\\begin\{remark\}.*?\\end\{remark\}', text, re.S)
            if r'\label{' + target['label'] + '}' in match.group()]
        assert len(matches) == 1
        assert text.count(r'\label{' + target['label'] + '}') == 1
        statements[target['label']] = matches[0]
        assert not any(link['eid'] == row['source_id'] for link in links)
        assert not any(tier['statement_id'] in {rid, target['label']} for tier in tiers)

    labels = '; '.join(target['label'] for target in TARGETS.values())
    new_events = [
        dict(statement_id=labels, date=now,
             who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / harmonic_formal_fresh',
             type='targeted proof check',
             outcome='PASS: both complete native remarks and all source-aware deductions',
             scope=('Read both complete immutable native source_statement cells, their available '
                    'standalone source passages and full relevant canonical arguments. Re-derived '
                    'the pro-odd quotient P_D/V_D, the coprime extension with local parameters '
                    '(P_D,P_D,{1},V_D,2), full-G invariance by uniqueness, arithmetic vanishing, '
                    'finite-character separation, the original X2 kernel, and the complete '
                    'Heisenberg obstruction. Compared the whole primary scope remark with '
                    'the full primary theorem and infinite-index proof, including the exact '
                    'degree-three weighted value. Original component files and separate '
                    'indexed proofs for these two labels were unavailable and are not claimed '
                    'read. This is source-aware reuse of existing complete proofs, with no '
                    'independent-procedure, mathematical computation, new human-source reading '
                    'or human expert-review credit.'),
             record=NOTE + '; ' + INTEGRATION,
             check_id='C6-A-SCOPE-REMARKS-SOURCE'),
        dict(statement_id=labels, date=now,
             who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',
             type='used and rechecked in this run',
             outcome='PASS: every native clause covered and both insertion-only patches authorized',
             scope=('Root reported reading the whole source comparison and both minimal patches, '
                    'both complete literal native statements, the full primary theorem/proof '
                    'in 01l at lines 453-547, the precise local hypothesis and complete finite '
                    'transfer/profinite step in 01g at lines 1-150, and the whole remaining '
                    'strictness argument in 01k at lines 276-432. Root rechecked the local '
                    'parameter application, finite-character separation and original quadratic '
                    'restriction kernel, and authorized integration. Existing joint-image and '
                    'primary main proofs are reused at their exact scope, not independently '
                    'reproved. No new computation, primary-paper reading, human review or '
                    'decision of the separate pending relative main target is credited.'),
             record=NOTE + '; ' + INTEGRATION + '; ' + '; '.join(chapter_hashes),
             check_id='C6-A-SCOPE-REMARKS-ROOT'),
    ]
    assert all(not any(old['check_id'] == event['check_id'] for old in events)
               for event in new_events)
    events.extend(new_events)

    for rid, target in TARGETS.items():
        row = by_id[rid]
        label = target['label']
        row.update(
            statement=statements[label], printed_label=label, status='proved',
            place='Chapter 1; ' + target['chapter'] + '; pending scheduled CP09 pagination.',
            credited_to=('Received arithmetic-quotient AI authors for the native remarks; '
                         'original authors and checked inputs of the existing canonical '
                         'joint-image, coprime-relative and primary proofs remain credited. '
                         'Current source-aware deduction: harmonic_formal_fresh; used and '
                         'rechecked by root.'),
            reason='Every clause of the literal native remark is covered by the full printed deduction and retained limitation.',
            origin='Received arithmetic-quotient native remark; source-aware reconstruction and exact reuse of complete canonical proofs.',
            statement_faithfulness='Complete native scope compared; source_statement and received classification unchanged. No catalogue number is supplied or invented.',
            formal_or_ai_check='Two actual source-aware events: actor targeted proof check and root used-and-rechecked review; no independent-procedure or new computation credit.',
            human_expert_review='No human expert manuscript review claimed.',
            processing_state='Whole native remark decided and bound to its original label, with a complete single-print argument.',
            publication_boundary=target['scope'])
        provenance.append(dict(
            statement=label, role='Complete native scope remark and source-aware deduction',
            names='Received arithmetic-quotient AI authors; existing canonical input authors; harmonic_formal_fresh and root',
            sources='Received arithmetic-quotient standalone source; existing canonical joint odd CM, coprime-relative and primary results at their unchanged citations',
            locators=row['source_locator'] + '; ' + target['chapter'] + '; ' + NOTE,
            new_and_whose='Complete source-aware clause binding and explicit deduction from established components. No new independent main proof, mathematical computation or human reading.',
            read=target['scope'] + ' Actual available-source and canonical reading scopes are recorded in C6-A-SCOPE-REMARKS-SOURCE and C6-A-SCOPE-REMARKS-ROOT.',
            checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / harmonic_formal_fresh and root',
            checked_at=now))
        tiers.append(dict(
            statement_id=label, tier='d',
            scope='Current complete deduction from already proved canonical statements, with source-aware comparison. This records no new human-source reading, independent procedure, computation or human expert review.',
            evidence=target['chapter'] + '; C6-A-SCOPE-REMARKS-SOURCE; C6-A-SCOPE-REMARKS-ROOT',
            recorded_at=now))

    alias_rows = []
    for row in inv:
        if row['printed_label'] in statements:
            row['statement'] = statements[row['printed_label']]
            checks = json.loads(row['checks'])
            current = checks.setdefault('this_run', [])
            seen = {event.get('check_id') for event in current}
            current.extend(event for event in new_events if event['check_id'] not in seen)
            row['checks'] = json.dumps(checks, ensure_ascii=False, separators=(',', ':'))
            alias_rows.append(row['row_id'])
    assert all(row['source_statement'] == original_sources[row['row_id']] for row in inv)
    for row in inv:
        assert row['source_classification_as_received'] == original_rows[row['row_id']]['source_classification_as_received']
        if row['row_id'] not in alias_rows:
            assert row == original_rows[row['row_id']]
    counts = collections.Counter(row['status'] for row in inv)
    assert counts == {'proved': 264, 'known, cited': 27, '': 10269}
    assert (len(events), len(links), len(provenance), len(tiers)) == (519, 151, 348, 248)

    oldcounts = '262proved,27known/cited,10271blank/unprocessed;517checks,246human-access,346provenance,151links'
    newcounts = '264proved,27known/cited,10269blank/unprocessed;519checks,248human-access,348provenance,151links'
    report_updates = {}
    for path in [B / 'README.md', B / 'REPORT.md', A / 'REPORT.md']:
        text = path.read_text()
        assert oldcounts in text, str(path)
        report_updates[path] = text.replace(oldcounts, newcounts, 1).replace(
            'decided108whole native occurrences', 'decided110whole native occurrences', 1)
    summary = dict(at=now, applied=args.apply, inventory=len(inv), counts=dict(counts),
                   checks=len(events), links=len(links), provenance=len(provenance),
                   tiers=len(tiers), native_cells_unchanged=True, aliases_updated=alias_rows,
                   new_check_ids=[event['check_id'] for event in new_events],
                   canonical_chapter_hashes=chapter_hashes)
    if args.apply:
        save('INVENTORY.tsv', ih, inv)
        save('CHECK_EVENTS.tsv', eh, events)
        save('PROVENANCE.tsv', ph, provenance)
        save('HUMAN_ACCESS_TIERS.tsv', th, tiers)
        for path, text in report_updates.items():
            path.write_text(text)
        message = ('\n## Two complete native scope remarks integrated — ' + now + '\n\n'
                   'Native A-b14e2f1c3149e04808a3 and A-95cd698090a61f74a11a are proved '
                   'at their original labels. The full pro-two relative deduction and original '
                   'X2 kernel are printed beside the preserved complete Heisenberg limitation; '
                   'the primary theorem scope and precise degree-three strictness input are '
                   'printed immediately after that theorem. Existing joint-image and primary '
                   'main proofs are reused. The two actual events are a source-aware actor '
                   'check and root used/rechecked review. No independent proof procedure, '
                   'new mathematical computation, human-source reading, or expert review is '
                   'credited. Two tier-d deduction records are added; no catalogue link is '
                   'invented. All immutable native cells and all unrelated inventory rows '
                   'remain unchanged. Source awaits CP09; no build was run. Counts: 10560 '
                   'rows, 264 proved, 27 known/cited, 10269 blank; 519 checks, 151 links, '
                   '348 provenance rows, 248 access-tier records.\n')
        for path in [B / 'PROGRESS_LEDGER.md', A / 'PROGRESS_LEDGER.md', A / 'NEW_FINDINGS.md', A / 'REPORT.md']:
            with path.open('a') as stream:
                stream.write(message)
        with (A / INTEGRATION).open('a') as stream:
            stream.write('\n## Executed registration\n\n```json\n' + json.dumps(summary, indent=2) + '\n```\n')
        (A / 'records/work_in_progress/C6_scope_remarks_registration_output.json').write_text(
            json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
