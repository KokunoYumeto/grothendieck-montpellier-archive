"""Repair the two title glyph failures actually observed in edition attempt 5."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import shutil

B = Path(__file__).resolve().parents[1]
D = B / 'records/C4_root/chapter1_bibliography_glyph_repairs'
D.mkdir(parents=True, exist_ok=True)
P = B / 'TOME_references.bib'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

assert sha(P) == 'ef8eb40dd09d705bfaff872599c4391378107aba1e1417eb7c85eba7dc1259c0'
assert not (D / 'REPAIRS.json').exists()
before = P.read_text()
changes = [
    dict(key='TangWickelgren', old=r'{\(\mathbb P^1-\{0,1,\infty\}\)}',
         new=r'{$\mathbb P^1-\{0,1,\infty\}$}',
         event='C4-CH1-TYPO-TANG-MATH',
         finding=r'Attempt 5 still lowercases $P$ under the protected parenthesis math syntax, producing an incorrect glyph. Use the already successful protected dollar-math syntax; no title wording or mathematics changes.'),
    dict(key='c3-LMFDBGaussian2026', old=r'Elliptic curves over \(\mathbb Q\): records',
         new=r'Elliptic curves over {$\mathbb Q$}: records',
         event='C4-CH1-TYPO-LMFDB-MATH',
         finding=r'Attempt 5 lowercases $Q$ in the LMFDB title and produces an incorrect glyph. Protect the complete dollar-math expression; no source reading or mathematical checking credit.'),
]
after = before
for c in changes:
    assert after.count(c['old']) == 1, c['key']
    after = after.replace(c['old'], c['new'], 1)
shutil.copyfile(P, D / 'TOME_references_before.bib')
P.write_text(after)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
record = dict(at_utc=now, scope='Two bibliography title math-delimiter/protection repairs only. All other source fields and chapter bodies remain unchanged.',
              before_sha256=sha(D / 'TOME_references_before.bib'), after_sha256=sha(P), changes=changes,
              evidence=[dict(path=str(p.relative_to(B)), sha256=sha(p)) for p in [
                  B / 'records/C4_chapter1_build/public_attempt5_delta/images/PUBLIC_page_1359_wickelgren_detail.png',
                  B / 'records/C4_chapter1_build/public_attempt5_delta/images/PUBLIC_page_1355_lmfdb_detail.png']],
              parent_builds=[dict(path=str(p.relative_to(B)),sha256=sha(p)) for p in [
                  B / 'records/C4_chapter1_build/TOME_attempt5_BUILD.json',
                  B / 'records/C4_chapter1_build/TOME_WITH_HIS_TEXT_attempt5_BUILD.json']],
              status='Source repair applied. New builds, exact delta audit and actual affected-page/crop review required before closure.')
(D / 'REPAIRS.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
events = B / 'TYPESETTING_EVENTS.tsv'
shutil.copyfile(events,D / 'TYPESETTING_EVENTS_before.tsv')
with events.open(newline='') as f:
    reader=csv.DictReader(f,delimiter='\t'); fields=reader.fieldnames; rows=list(reader)
for c in changes:
    assert not any(r['event_id']==c['event'] for r in rows)
    rows.append(dict(event_id=c['event'],statement_id='chapter1-typesetting',date=now,
        who='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_III_C4, TOME_III_B / root',
        type='targeted typesetting repair',outcome=c['finding']+' Source repair applied; rebuilt output review pending.',
        record=str((D/'REPAIRS.json').relative_to(B))))
with events.open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,delimiter='\t');writer.writeheader();writer.writerows(rows)
print(json.dumps(dict(bibliography_sha256=sha(P),receipt=str(D/'REPAIRS.json'),receipt_sha256=sha(D/'REPAIRS.json')),indent=2))
