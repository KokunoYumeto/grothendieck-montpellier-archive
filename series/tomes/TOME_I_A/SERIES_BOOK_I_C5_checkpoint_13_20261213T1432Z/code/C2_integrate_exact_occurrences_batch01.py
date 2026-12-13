"""One-time exact application of five self-contained already printed scopes."""
from pathlib import Path
import csv, datetime, hashlib, json, shutil

R = Path(__file__).resolve().parents[1]
REC = R / 'records/C2_INTEGRATION'
P = R.parent / 'records/C2/EXACT_OCCURRENCE_AUDIT_01/batch01'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; integrate_tome_a'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read(p):
    with p.open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        return reader.fieldnames, list(reader)

def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

proposal = json.loads((P / 'BINDING_PROPOSALS_BATCH01.json').read_text())
items = proposal['items']
assert len(items) == 5
seal = json.loads((P / 'READ_ONLY_SEAL_BATCH01.json').read_text())
for x in seal['files']:
    assert (P / x['path']).stat().st_size == x['bytes']
    assert sha(P / x['path']) == x['sha256']
ids = {b['row_id'] for b in items}
index = {}
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open() as f:
    for row in csv.DictReader(f, delimiter='\t'):
        if row['eid'] in ids:
            index[row['eid']] = row
assert set(index) == ids
_, inv_rows = read(R / 'INVENTORY.tsv')
inv = {r['row_id']: r for r in inv_rows}
_, unit_rows = read(REC / 'PRINTED_UNITS.tsv')
units = {u['label']: u for u in unit_rows}
_, old_ad = read(R / 'records/ADJUDICATIONS.tsv')
ad_fields, current_ad = read(REC / 'C2_ADJUDICATIONS.tsv')
ad = {x['row_id']: x for x in old_ad + current_ad}
_, old_human = read(R / 'records/HUMAN_ENTRY_CENSUS.tsv')
human_fields, current_human = read(REC / 'C2_HUMAN_ENTRY_CENSUS.tsv')
human = {x['row_id']: x for x in old_human + current_human}
assert not (ids & set(ad))
for b in items:
    rid = b['row_id']; ev = b['printed_evidence']; unit = units[b['proposed_label']]
    assert index[rid] == b['original_index_record']
    assert inv[rid] == b['candidate_inventory_before']
    assert hashlib.sha256(index[rid]['text'].encode()).hexdigest() == b['original_text_sha256']
    assert sha(R / b['chapter']) == ev['chapter_sha256']
    lo, hi = ev['proof_line_range']
    proof = ''.join((R / b['chapter']).read_text().splitlines(True)[lo-1:hi]).strip()
    assert hashlib.sha256(proof.encode()).hexdigest() == ev['printed_proof_sha256']
    assert unit['statement'] == b['statement']
    assert b['partner_row_id'] in json.loads(unit['row_ids'])
    assert ad[b['partner_row_id']]['credited_to'] == b['credited_to_proposed']
holds = json.loads((P / 'CONTEXT_HOLDS_BATCH01.json').read_text())['items']
assert len(holds) == 12
assert all(not inv[h['row_id']]['status'] and h['row_id'] not in ad for h in holds)

review = REC / 'EXACT_OCCURRENCE_BATCH01_A_DISTINCT_REVIEW.md'
review.write_text(f'''# Distinct integration review of five exact occurrence bindings

Author: {WHO}.
Finalized: {NOW}.

## Actual read and identity boundary

I read the complete source-aware batch review and all five complete original indexed assertions, individual hypotheses, proof scopes and physical locators. I separately read every one of the twelve hold reasons. All sixteen sealed payloads were verified by byte size and SHA-256. Each of the five original index records was compared field for field against the actual original index, and every currently blank candidate row agrees with its isolated before-image. All current printed chapter hashes and the exact complete proof substrings match the sealed packet. The proof-substring hashes deliberately exclude the terminal line separator, following AUTHOR_BUILD_BATCH01.py; a first line-range hash attempt included that separator, failed, and was corrected without changing any source.

I actually read the complete printed relative-comparison proof at diagram lines 734–792, the complete product-total proof at 1031–1036, and the complete bounded essential-image proof at 1176–1242. I also read the cone/Hom conventions at 100–115 and product-total convention at 190–217. I read PD auxiliaries lines 1–25 and 144–401, including the entire Boolean-name lemma and its proof and the complete flat-divided-powers proposition, then absolute-PD lines 76–174 including the full lifted-adjunction proof and full flatness preservation/reflection proof. This is a bounded current source-aware reading, not a new reading of the entire diagram or PD paper or of the cited human primary works. Root's complete distinct review and receipt were also read.

## Mathematical decisions

1. **Relative comparison.** The exact, fully faithful functor and enough-injectives hypotheses are internal to the original assertion. For a bounded-below injective representative I, the comparison cone of Phi(I) into a target injective representative is bounded below, exact, and termwise Ext-acyclic from each Phi(M). The short exact sequences of cycles propagate Ext-acyclicity upward from the zero lower tail. Hom from each Phi(E^p) is consequently exact. The upper bound on E and lower bound on the cone give finite diagonals, so the total cone is acyclic. The chain of actual Hom comparisons gives the canonical map, with no unbounded claim.

2. **Bounded essential image.** Finite Postnikov induction reduces to lifting the connecting map by derived full faithfulness. The printed cone has differential (d_A a minus delta(c), d_C c). Its explicit section into Cone(A to E) has second component delta(c), hence gives the positive prescribed connecting map. The image triangle is the required truncation triangle. The proof uses finite cohomological amplitude, not an unproved infinite limit argument.

3. **Unbounded product totalization.** The horizontal cochain degree is nonnegative, so degrees above a finite cutoff form a subcomplex. Each quotient total compares by a finite filtration, while its transition maps are degreewise surjective. The product total is their inverse limit and is represented by Cone(1 minus shift)[-1]. Exact products of abelian groups preserve the levelwise quasi-isomorphism. The internal degree stays arbitrary; the claim is not extended to products in arbitrary sheaf categories.

4. **Both divided-power occurrences.** The coefficient ring is commutative, as fixed in the chapter and the divided-power convention. The preliminary B=A/I notation imposes no restriction on B because A=B and I=0 is permitted. Ordinary flat modules are filtered colimits of finite free modules; the finitary weight-n divided-power construction and finite-free PD monomial basis preserve flatness. The complete Boolean-name proof includes set-sized representatives, maps, exactness, and the flatness quantifier on every Boolean part. Conservative exact inverse image preserves tensor/divided powers and reflects the kernel vanishing needed for flatness. Degree zero is B itself. There is no enough-points, Noetherian, finite-presentation, regularity, or ambient-envelope-flatness hypothesis. The two exact source locators remain distinct occurrences of this one printed proposition.

## Admission limits and preservation

PASS for these five exact occurrences, attached to four existing mathematical units. No theorem or proof is rewritten or duplicated. All five original rows already exist; no source identifier is invented. Partner mathematical credits and prior human-source access boundaries are retained literally, with an explicit identity-based provenance transfer. The new current records are source-aware use and rechecking, not statement-blind reconstruction or a new human-source read.

The twelve individually documented historical-context holds remain unchanged. Their missing goodness, condition(I), total-category directions, actions, signs and named comparisons are not supplied by silently substituting a later source. No mathematical verdict or admission is made for them. The separate twenty-one permanent source exclusions are administrative and not part of this mathematical batch.

This metadata application creates five represented occurrences and zero mathematical units. Exact manuscript and PDF bytes and the already observed 416-pair visual receipt remain unchanged. Whole-volume completion and full provenance are not asserted.
''')
binding = REC / 'EXACT_OCCURRENCE_BATCH01_EXACT_BINDINGS.json'
binding.write_text(json.dumps({'at':NOW, 'who':WHO, 'items':items, 'new_occurrences':5,
                              'new_units':0, 'holds_preserved':[h['row_id'] for h in holds],
                              'root_review':'../records/C2/EXACT_OCCURRENCE_AUDIT_01/ROOT_DISTINCT_REVIEW_BATCH01.md',
                              'distinct_review_sha256':sha(review)}, ensure_ascii=False, indent=2)+'\n')
backup = REC / 'EXACT_OCCURRENCE_BATCH01_BEFORE'
backup.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_OCCURRENCE_ALIASES.json']:
    shutil.copy2(REC / name, backup / name)
shutil.copy2(R / 'INVENTORY.tsv', backup / 'INVENTORY.tsv')
before = {'TOME.pdf':sha(R/'TOME.pdf'),'TOME_WITH_HIS_TEXT.pdf':sha(R/'TOME_WITH_HIS_TEXT.pdf')}
for b in items:
    before[b['chapter']] = sha(R / b['chapter'])
(backup/'UNCHANGED_TEXT_AND_PDF_HASHES.json').write_text(json.dumps(before,indent=2)+'\n')
alias_path = REC / 'C2_OCCURRENCE_ALIASES.json'
aliases = json.loads(alias_path.read_text())
for b in items:
    rid=b['row_id']; partner=b['partner_row_id']; label=b['proposed_label']
    row=dict(ad[partner])
    row.update(row_id=rid, cluster='C2 exact complete abstract occurrence: '+label,
               relation_to_input=b['reason_proposed']+' '+b['full_hypotheses_and_conclusion_review'],
               proof_record=b['chapter'], comparison_record=str(review.relative_to(R)),
               credited_to=ad[partner]['credited_to'],
               human_source_placement=ad[partner]['human_source_placement']+' Exact complete-scope transfer in EXACT_OCCURRENCE_BATCH01_EXACT_BINDINGS.json; historical source readers and access limits retained; no new primary-source reading.',
               remaining_admission_work='This exact occurrence is printed under its existing partner label. Other twelve context-dependent aliases remain on hold; whole-volume gates remain open.',
               who=WHO, printed_label=label, recorded_at=NOW,
               event_id='C2_EXACT_OCCURRENCE_BATCH01:'+rid,
               proof_sha256=sha(R/b['chapter']),comparison_sha256=sha(review))
    current_ad.append(row)
    h=dict(human[partner])
    h.update(row_id=rid,placement_status='individually placed; complete abstract occurrence bound to existing printed unit',
             evidence=h['evidence']+'; records/C2_INTEGRATION/EXACT_OCCURRENCE_BATCH01_EXACT_BINDINGS.json',
             root_approval_record=h['root_approval_record']+'; ../records/C2/EXACT_OCCURRENCE_AUDIT_01/ROOT_DISTINCT_REVIEW_BATCH01.md',
             printed_label=label)
    current_human.append(h)
    aliases['aliases'].append({'row_id':rid,'partner_row_id':partner,'printed_label':label,
                              'chapter':b['chapter'],'exact_binding_record':str(binding.relative_to(R))})
write(REC/'C2_ADJUDICATIONS.tsv',ad_fields,current_ad)
write(REC/'C2_HUMAN_ENTRY_CENSUS.tsv',human_fields,current_human)
alias_path.write_text(json.dumps(aliases,ensure_ascii=False,indent=2)+'\n')
root_receipt=json.loads((P.parent/'ROOT_DISTINCT_REVIEW_BATCH01.receipt.json').read_text())
events=[]
labels=';'.join(dict.fromkeys(b['proposed_label'] for b in items))
for date,actor,evidence in [
    (proposal['review_completed_utc'],'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/fresh_full_boundary','../records/C2/EXACT_OCCURRENCE_AUDIT_01/batch01/SOURCE_AWARE_OCCURRENCE_REVIEW_BATCH01.md'),
    (root_receipt['reviewed_at_utc'],'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root','../records/C2/EXACT_OCCURRENCE_AUDIT_01/ROOT_DISTINCT_REVIEW_BATCH01.md'),
    (NOW,WHO,str(review.relative_to(R)))]:
    events.append({'statement_id':items[0]['proposed_label'],'date':date,'who':actor,
                   'type':'used and rechecked in this run',
                   'outcome':'PASS five exact complete abstract occurrences after original-record and complete printed proof comparison; zero new mathematical units; twelve context holds retained.',
                   'scope':';'.join(b['row_id'] for b in items),'linked_statement_ids':labels,
                   'evidence':evidence+'; records/C2_INTEGRATION/EXACT_OCCURRENCE_BATCH01_EXACT_BINDINGS.json',
                   'independence':'Source-aware exact use and rechecking only; no new independent reconstruction, primary-source reading, novelty or human expert verification.'})
event_path=REC/'EXACT_OCCURRENCE_BATCH01_CHECK_EVENTS.tsv'
write(event_path,list(events[0]),events)
for p in [review,binding,event_path,*backup.iterdir()]:p.chmod(0o444)
print(json.dumps({'at':NOW,'occurrences_added':5,'units_added':0,'actual_events_added':3,
                  'distinct_review_sha256':sha(review),'binding_sha256':sha(binding)},ensure_ascii=False))
