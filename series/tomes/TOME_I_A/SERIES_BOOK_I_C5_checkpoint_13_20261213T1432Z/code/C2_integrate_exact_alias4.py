"""Record four individually compared same-location aliases; one-time creation."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import shutil

R = Path(__file__).resolve().parents[1]
REC = R / 'records/C2_INTEGRATION'
PACKET = R.parent / 'records/C2/EXACT_ALIAS_FOUR_01'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; integrate_tome_a'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
SHA = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def read(path):
    with path.open() as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)


def write(path, fields, rows):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


proposal = json.loads((PACKET / 'EXACT_BINDING_PROPOSAL.json').read_text())
items = proposal['items']
assert len(items) == 4
ids = {i['row_id'] for i in items}
partners = {i['partner_source_id'] for i in items}
index = {}
index_path = R.parents[2] / 'completion_input/TOME_I_A/index/ENTRIES_TOME.tsv'
with index_path.open() as stream:
    for row in csv.DictReader(stream, delimiter='\t'):
        if row['eid'] in ids | partners:
            index[row['eid']] = row
assert len(index) == 8
_, unit_rows = read(REC / 'PRINTED_UNITS.tsv')
units = {u['label']: u for u in unit_rows}
_, old_ad = read(R / 'records/ADJUDICATIONS.tsv')
ad_fields, current_ad = read(REC / 'C2_ADJUDICATIONS.tsv')
ad = {x['row_id']: x for x in old_ad + current_ad}
_, old_human = read(R / 'records/HUMAN_ENTRY_CENSUS.tsv')
human_fields, current_human = read(REC / 'C2_HUMAN_ENTRY_CENSUS.tsv')
human = {x['row_id']: x for x in old_human + current_human}
_, inventory = read(R / 'INVENTORY.tsv')
inventory = {x['row_id']: x for x in inventory}
assert not (ids & set(ad))
assert all(i in inventory and not inventory[i]['status'] for i in ids)
bindings = []
for item in items:
    a = index[item['row_id']]
    b = index[item['partner_source_id']]
    assert a['text'] == b['text']
    assert a['statement_at'] == b['statement_at'] == item['source_statement_at']
    assert hashlib.sha256(a['text'].encode()).hexdigest() == item['exact_original_statement_sha256']
    u = units[item['proposed_label']]
    assert item['partner_source_id'] in json.loads(u['row_ids'])
    assert u['statement'] == item['statement']
    bindings.append({**item, 'source_alias_record': a, 'source_partner_record': b,
                     'printed_chapter_sha256': SHA(R / u['chapter']),
                     'printed_statement_sha256': hashlib.sha256(u['statement'].encode()).hexdigest(),
                     'distinct_review_finalized_at': NOW})

review = REC / 'EXACT_ALIAS_FOUR_DISTINCT_REVIEW.md'
review.write_text(f'''# Four exact same-location aliases: distinct current review

Author: {WHO}.
Finalized: {NOW}.

## Identity and read boundary

I read the complete root proposal and scope review, then compared all eight actual original index records. For each pair the entire raw statement bytes and physical statement locator are identical, and the proposed exact statement hash matches the source index. The four currently empty alias rows already exist in the inventory. They are not newly invented occurrences. The printed statements are exactly the proposed statements; the one adic semilocal alias is the specified semilocal branch of the stronger printed theorem.

I separately read the actual printed mathematical passages, including their local definitions and proofs. The pointed-star lemma and proof in chapter 10 were read in full; the diagram chapter from its conventions through the complete coinduction proof was read in full; the localization theorem and slice comparison proofs were read in full; and the uniform-presentation theorem and its full construction, including the semilocal branch, were read in full. This is source-aware reuse and checking. It is not a new statement-blind reconstruction or a fresh reading of every previously cited human primary source. Historical human readers, dates, access limits and actual independent-main evidence remain unchanged.

## Mathematical comparison

1. **Pointed stars.** At the terminal object the comma category has a terminal object; over any other target vertex it is the discrete fibre. Thus the left Kan extension is the displayed evaluation/direct sum, with the indicated structure maps. Over a constant ring it is exact and preserves flat modules. The exact original alias has all and only these clauses.

2. **Coinduction.** The action is defined by the evaluation adjunction; the counit identity forces its unit and composition identities, including repeated vertices. The Hom-bijection, the natural last-vertex signed contraction of the augmented complex, and the embedding into coinduced injectives give the asserted statements. Preservation of underlying and vertex injectives is restricted to (I), and its equivalence with exactness of the left adjoints is restricted to the good case. No goodness or (I) hypothesis was silently added to the first clauses. The noncommutative/cartesian and one-sided conventions were read with the theorem.

3. **Localization.** The mate for a square of slice topoi is the actual map from the candidate fibre product; the internal Yoneda argument tests whether this is an isomorphism. Successive adjacent-edge decompositions give all Segal maps; their reassociation also gives the other one-sided square. The proof takes place internally in an arbitrary topos and assumes no enough-points condition. All three equivalences and two-sided conclusion of the alias are retained.

4. **Semilocal adic presentations.** The general proof first stabilizes compatible generator tuples and relation modules. In the semilocal adic branch, the residue-field/Chinese-remainder argument gives transitivity on generating tuples, invertible matrices lift across the Jacobson ideal, and compatible p-tuples of relations can be selected. This supplies q generators and at most p relations for an ordinary realization. The alias does not assert finite presentation of the canonical inverse limit or separatedness of the ordinary realization. Its nonzero, proper-ideal and complete hypotheses lie inside the printed branch's scope.

## Admission and preservation

PASS for these four exact aliases only. Each attaches to the same existing printed label as its partner, adding four represented occurrences and zero printed units. The other distinct-source candidates are excluded. The original adjudications and all historical executions remain immutable. New current adjudications describe only the exact alias binding; the human-component placements are transferred by verified identity, with their original readers retained and no new primary-reading claim. The two current events record the root's actual source-aware comparison and this distinct comparison, using the prescribed method “used and rechecked in this run”. No new independence, mathematical priority, whole-chapter admission or human review is asserted.

The full original payloads, hashes, locators and printed-source hashes are preserved in EXACT_ALIAS_FOUR_EXACT_BINDINGS.json. No manuscript or PDF bytes are changed by these metadata bindings.
''')
binding_path = REC / 'EXACT_ALIAS_FOUR_EXACT_BINDINGS.json'
binding_path.write_text(json.dumps({'at': NOW, 'who': WHO, 'items': bindings,
                                  'new_occurrences': 4, 'new_units': 0}, ensure_ascii=False, indent=2) + '\n')
backup = REC / 'EXACT_ALIAS_FOUR_BEFORE'
backup.mkdir()
for name in ['C2_ADJUDICATIONS.tsv', 'C2_HUMAN_ENTRY_CENSUS.tsv']:
    shutil.copy2(REC / name, backup / name)
aliases = {'aliases': []}
alias_path = REC / 'C2_OCCURRENCE_ALIASES.json'
if alias_path.exists():
    aliases = json.loads(alias_path.read_text())
    shutil.copy2(alias_path, backup / alias_path.name)
for item in items:
    partner = item['partner_source_id']; rid = item['row_id']; label = item['proposed_label']
    source_ad = ad[partner]
    row = dict(source_ad)
    row.update(row_id=rid, cluster='C2 exact same-location alias: ' + label,
               relation_to_input=item['reason_proposed'] + ' Same full raw statement bytes and same physical locator; no inference from title similarity.',
               proof_record=item['chapter'], comparison_record=str(review.relative_to(R)),
               credited_to=source_ad['credited_to'],
               human_source_placement=source_ad['human_source_placement'] + ' Exact same-location alias transfer verified in EXACT_ALIAS_FOUR_EXACT_BINDINGS.json; no new human reading claimed.',
               remaining_admission_work='This exact occurrence is printed under its existing partner label. Whole-volume gates remain open.',
               who=WHO, printed_label=label, recorded_at=NOW,
               event_id='C2_EXACT_ALIAS_FOUR:' + rid,
               proof_sha256=SHA(R / item['chapter']), comparison_sha256=SHA(review))
    current_ad.append(row)
    h = dict(human[partner])
    h.update(row_id=rid, placement_status='individually placed; exact same-location alias printed',
             evidence=h['evidence'] + '; records/C2_INTEGRATION/EXACT_ALIAS_FOUR_EXACT_BINDINGS.json',
             root_approval_record=h['root_approval_record'] + '; ../records/C2/EXACT_ALIAS_FOUR_01/ROOT_SCOPE_REVIEW.md',
             printed_label=label)
    current_human.append(h)
    aliases['aliases'].append({'row_id': rid, 'partner_row_id': partner,
                              'printed_label': label, 'chapter': item['chapter'],
                              'exact_binding_record': str(binding_path.relative_to(R))})
write(REC / 'C2_ADJUDICATIONS.tsv', ad_fields, current_ad)
write(REC / 'C2_HUMAN_ENTRY_CENSUS.tsv', human_fields, current_human)
alias_path.write_text(json.dumps(aliases, ensure_ascii=False, indent=2) + '\n')
events = []
labels = ';'.join(i['proposed_label'] for i in items)
for date, actor, evidence in [
    (proposal['review_finished_at_utc'], 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; root', '../records/C2/EXACT_ALIAS_FOUR_01/ROOT_SCOPE_REVIEW.md'),
    (NOW, WHO, str(review.relative_to(R))),
]:
    events.append({'statement_id': items[0]['proposed_label'], 'date': date, 'who': actor,
                   'type': 'used and rechecked in this run',
                   'outcome': 'PASS four exact same-location aliases after original-byte/locator comparison and actual printed statement/proof scope reading; zero new mathematical units.',
                   'scope': ';'.join(i['row_id'] for i in items), 'linked_statement_ids': labels,
                   'evidence': evidence + '; records/C2_INTEGRATION/EXACT_ALIAS_FOUR_EXACT_BINDINGS.json',
                   'independence': 'Source-aware exact occurrence comparison only; original independent checks, primary-source readers and dates are retained, not repeated.'})
write(REC / 'EXACT_ALIAS_FOUR_CHECK_EVENTS.tsv', list(events[0]), events)
for path in [review, binding_path, REC / 'EXACT_ALIAS_FOUR_CHECK_EVENTS.tsv']:
    path.chmod(0o444)
print(json.dumps({'at': NOW, 'admitted_aliases': 4, 'new_units': 0,
                  'review_sha256': SHA(review), 'binding_sha256': SHA(binding_path)}))
