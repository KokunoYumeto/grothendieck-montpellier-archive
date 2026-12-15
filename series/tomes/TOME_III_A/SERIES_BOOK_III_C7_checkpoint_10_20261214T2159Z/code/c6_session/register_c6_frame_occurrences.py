from pathlib import Path
from datetime import datetime, timezone
import csv, json, collections

B = Path('SERIES_BOOK_III_C6')
A = B / 'TOME_III_A'
now = datetime.now(timezone.utc).isoformat()

def load(name):
    with (A / name).open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        return reader.fieldnames, list(reader)

def save(name, fields, rows):
    with (A / name).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)

ih, inv = load('INVENTORY.tsv')
eh, events = load('CHECK_EVENTS.tsv')
lh, links = load('LIBRARY_LINKS.tsv')
mapping = [
    ('A-cc02534035c5465c09ca', '101.106', 'thm:aq-harmonic-integral-marking'),
    ('A-e55cdbfb2719744c9831', '101.119', 'thm:aq-normalized-cubic-word'),
]
assert not any(e['check_id'] == 'C6-A-FRAME-WHOLE-OCCURRENCES' for e in events)
event = dict(
    statement_id='; '.join(x[2] for x in mapping), date=now,
    who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root and inspect_attachments',
    type='targeted proof check',
    outcome='PASS: two whole native occurrences match already printed and separately proved results',
    scope=r'Native101.106 retains the single integral basis, all g in the full-GT subgroup N, every coefficient prime including two, simultaneous opposite conjugation, and the norm-one residue square class. The accepted610-line separate marking proof has exactly this scope, with its previously disclosed modular-normalization input. Native101.119 retains the full signed cubic word on ker(lambda,rho3) and its ordered modular consequence. Root rederived A=f(r,a) from A^{-1}=f(a,r) and the two-cycle identity; rAr^{-1}=f(r,b) in the fixed marking, so f(a,b)=f(r,b)f(r,a)^{-1}. The separate01ag proof obtains the same A and coboundary. Root read both native statements, the complete occurrence-comparison note and356-line assembled note, and the exact printed statement/explicit-consequence passages. Earlier complete proof checks retain their original scope; no new whole-source rereading, computation, independent procedure or human review is claimed. The other three conjunctions and101.33 remain pending their required separate procedure.',
    record='records/work_in_progress/C6_arithmetic_whole_occurrence_comparison.md; chapters/01z_harmonic_integral_marking.tex; chapters/01ae_normalized_cubic_word.tex; chapters/01ag_normalized_cubic_rotation.tex',
    check_id='C6-A-FRAME-WHOLE-OCCURRENCES')
events.append(event)
for rid, number, label in mapping:
    row = next(r for r in inv if r['row_id'] == rid)
    assert not row['status']
    base = next(r for r in inv if r['printed_label'] == label and r['status'] == 'proved')
    for key in ['statement', 'printed_label', 'status', 'place', 'credited_to',
                'formal_or_ai_check', 'human_expert_review', 'publication_boundary']:
        row[key] = base[key]
    row['reason'] = 'Every clause is explicitly printed and covered by the accepted complete source-aware and separate same-model methods at their original interfaces; the modular consequence for101.119 is eq:aq-ncw-cubic-relation immediately after the signed-word proof.'
    row['statement_faithfulness'] = 'Whole literal source_statement compared and left unchanged. Exact full-GT normalized domain; no enlargement to the gentle group. Identical mathematics is linked to its existing theorem and explicit consequence.'
    row['processing_state'] = 'Whole occurrence bound in C6 before scheduled checkpoint06; no new mathematical proof or independent procedure created.'
    own = json.loads(row['checks']) if row['checks'] else {}
    inherited_work = json.loads(base['checks']) if base['checks'] else {}
    current = own.setdefault('this_run', [])
    existing = {e.get('check_id') for e in current}
    for e in inherited_work.get('this_run', []):
        if e.get('check_id') not in existing:
            current.append(e)
            existing.add(e.get('check_id'))
    current.append(event)
    row['checks'] = json.dumps(own, ensure_ascii=False, separators=(',', ':'))
    assert not any(x['eid'] == row['source_id'] for x in links)
    old = next(x for x in links if x['label'] == label)
    link = dict(old)
    link.update(eid=row['source_id'], library_number=number)
    links.append(link)

save('INVENTORY.tsv', ih, inv)
save('CHECK_EVENTS.tsv', eh, events)
save('LIBRARY_LINKS.tsv', lh, links)
with (B / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## Two whole frame occurrences bound — ' + now + '\n\n'
            'Native101.106 and101.119 now bind to their already printed complete integral-marking and signed-cubic results. Their existing separate proofs cover the exact clauses; this occurrence check adds no independent procedure or supporting statement. The whole source cells remain unchanged. Other assembled main conjunctions await their actual separate procedures.\n')
print(json.dumps({'at': now, 'counts': dict(collections.Counter(r['status'] for r in inv)),
                  'checks': len(events), 'links': len(links)}, indent=2))
