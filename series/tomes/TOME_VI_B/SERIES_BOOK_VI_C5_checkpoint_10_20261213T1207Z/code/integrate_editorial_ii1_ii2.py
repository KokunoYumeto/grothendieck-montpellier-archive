#!/usr/bin/env python3
"""Admit two fully checked original editorial answers into the routine registry."""
from pathlib import Path
import csv
import hashlib
import json
import re
import shutil
from datetime import datetime, timezone

B = Path(__file__).resolve().parents[1]
P = Path('/tmp/SERIES_BOOK_VI/recovery_after_outage/editorial_galois')
NOW = datetime.now(timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
DEST = B / 'records/editorial_ii1_ii2'
DEST.mkdir(parents=True, exist_ok=True)

def read(name):
    with (B / name).open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        rows = list(r)
        return r.fieldnames, rows

def write(name, fields, rows):
    with (B / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

data = [
    dict(n=1, eid='E:DER_EDITORS_ANSWERS:II.1', row_id='B-00233',
         file='editorial_comma_fprime.tex', label='reg:editorial-comma-fprime',
         title='The value of the base functor in the comma category',
         scope=r'The indexed correction is precisely \(g(x^{\prime})\) to \(f^{\prime}(x^{\prime})\). For every triangle \(f^{\prime}=f\alpha\), the complete comma category, including objects, morphisms, identities and composition, uses \(f^{\prime}\). No cofinality hypothesis is required.',
         loci='Chapter II, manuscript pp. 2--3; printed p. 2; physical PDF p. 4.',
         checked='Root checked the entire direct categorical proof and every typing equation after reading the full candidate. This is a distinct targeted review, not a blind reconstruction. The exact correction is explicit in the human edition.'),
    dict(n=2, eid='E:DER_EDITORS_ANSWERS:II.2', row_id='B-00239',
         file='editorial_presheaf_limit_family.tex', label='reg:editorial-presheaf-limit-family',
         title='The compatible family in the presheaf limit',
         scope=r'For every small-category functor \(\alpha:C^{\prime}\to C\) and presheaf \(F:C^{\mathrm{op}}\to\mathrm{Set}\), nonempty connected \(x\downarrow\alpha\), with arrows \(x\to\alpha(x^{\prime})\), gives the stated restriction bijection. The proof covers injectivity, choice independence, compatibility, restriction and the empty category. The constructed family satisfies \(\xi\in\lim F\); the covariant extension with the same commas is false.',
         loci='Chapter II, manuscript p. 1 (variance), pp. 5--6 (complete proof); printed pp. 1, 3--4; physical PDF pp. 3, 5--6.',
         checked='Root checked the entire proof and the two-object covariant counterexample after reading the full candidate. This is a distinct targeted review, not a blind reconstruction. Root also checked that the reversed verbal comma arrow on the first printed page cannot be used with this presheaf criterion.')
]

fi, inventory = read('INVENTORY.tsv')
fr, registry = read('RESULTS_REGISTRY.tsv')
fp, provenance = read('PROVENANCE.tsv')
fc, events = read('CHECK_EVENTS.tsv')
ff, flags = read('READING_FLAGS.tsv')
assert len(fp) == 9
assert all(d['eid'] not in {r['instance'] for r in registry} for d in data), 'Already admitted'
before = {r['row_id']: dict(r) for r in inventory}
read_record = ('Root read the full local primary statement and proof passages on printed pp. 1--4, '
               'then visually inspected locally rendered physical PDF pages 3, 4 and 6 on 2026-12-10. '
               'Primary PDF SHA256 1b4020301695b671d9132cc6da4e7e359d8af4af215b46eb85e7bcc1ae8cb140. '
               'No autograph inspection or full-work reading is asserted. Supplied transcription and inherited AI answer remain separate from human provenance.')
receipts = []
for d in data:
    src = P / ('editorial_ii' + str(d['n']))
    dst = DEST / ('editorial_ii' + str(d['n']))
    shutil.copytree(src, dst, dirs_exist_ok=True)
    tex = (src / d['file']).read_text()
    statement, proof = tex.split('\\begin{proof}', 1)
    statement = '\n'.join(s for s in statement.splitlines() if not s.startswith('%')).strip()
    proof = proof.replace('\\end{proof}', '', 1).strip()
    locator = str((dst / d['file']).relative_to(B))
    check = d['checked'] + ' ' + read_record
    matches = [r for r in inventory if r['source_id'] == d['eid']]
    assert len(matches) == 1 and not matches[0]['status']
    row = matches[0]
    row.update(statement=statement, place='Verification registry; ' + locator,
               printed_label='not separately numbered; ' + d['label'], status='known, cited',
               checks=check, credited_to='Grothendieck; Künzer; Malgoire; Maltsiniotis; AI lineage recorded separately',
               reason=d['scope'], processing_state='exact original scope admitted; full routine proof retained in registry',
               source_title=d['title'], printed_components=d['label'])
    registry.append(dict(instance=d['eid'], statement=statement, method=d['title'],
                         printed_components=d['label'], proof=proof, quantifier_check=d['scope'],
                         check=check, locator=locator, origin='known',
                         origin_scope='Known human editorial correction with an explicit routine proof. Source access tier (a) at this exact scope; no separate numbered statement or novelty claim.',
                         statement_faithfulness=d['scope'], formal_or_ai_check=d['checked'] + ' No formal certificate.',
                         human_expert_review='none recorded',
                         human_provenance='Grothendieck; Künzer; Malgoire; Maltsiniotis; GrothendieckDerivateursIIEdition; ' + d['loci'],
                         ai_credit='Inherited answer in the supplied index. Current complete proof by GPT-6 Astra (OpenAI), ChatGPT Pro mode, editorial_galois; distinct full root review recorded at ' + NOW,
                         results_library_number='No number assigned in the supplied library index',
                         results_library_url='No link assigned in the supplied library index'))
    provenance.append(dict(statement=d['eid'] + ' [' + d['label'] + ']', role='uses',
                           names='Grothendieck;Künzer;Malgoire;Maltsiniotis',
                           sources='GrothendieckDerivateursIIEdition', locators=d['loci'],
                           new_and_whose='No new result claimed. Explicit verification by GPT-6 Astra (OpenAI), ChatGPT Pro mode, editorial_galois; distinct root review by the same model. ' + d['scope'],
                           read=read_record, checked_by=WHO, checked_at=NOW))
    events.append(dict(statement_id=d['label'], date=NOW, who=WHO,
                       type='full exact-scope proof and primary-source review; registry admission',
                       outcome='PASS; known, cited. ' + check + ' ' + d['scope'],
                       original_statement_id=d['eid']))
    receipts.append(dict(original_id=d['eid'], row_id=d['row_id'], proof=locator,
                         sha256=sha(src / d['file']), status='known, cited', numbered=False,
                         entire_original_scope_checked=True, blind=False))

flags.extend([
 dict(cote='157-1 / Chapter II', page_file='Der-ChII-234.pdf; manuscript p. 1; printed p. 1; physical p. 3',
      line='Proposition: verbal description of the comma objects',
      transcription_has=r'\(u:\alpha(x^{\prime})\to x\)', likely_reading=r'\(u:x\to\alpha(x^{\prime})\)',
      why=r'The human edition explicitly calls the coefficients contravariant, and its full proof on manuscript p. 6 uses \(x\to\alpha(x^{\prime})\). The first-page arrow is inconsistent with that proof. A presheaf on \([1]\) with \(F(1)=\{0,1\}\), \(F(0)=\{*\}\), and \(\alpha\) selecting \(0\), refutes the criterion if the displayed reversed commas are used. This flag concerns the inspected edition; no unviewed autograph is blamed.',
      how_sure='certain for the mathematical convention and inspected edition; autograph not inspected'),
 dict(cote='157-1 / Chapter II', page_file='157-1_scan145.tex; Der-ChII-234.pdf manuscript p. 3, printed p. 2',
      line='source of the third arrow in the comma triple', transcription_has=r'\(g(x^{\prime})\)',
      likely_reading=r'\(f^{\prime}(x^{\prime})\)',
      why='The human edition supplies this correction explicitly; root visually verified physical PDF page 4 and checked the complete comma-category definition.',
      how_sure='certain for the cited human correction'),
 dict(cote='157-1 / Chapter II', page_file='157-1_scan148.tex; Der-ChII-234.pdf manuscript p. 6, printed p. 4',
      line='relation between the compatible family and the limit', transcription_has=r'\(\xi\simeq\lim F\)',
      likely_reading=r'\(\xi\in\lim F\)',
      why='The human edition supplies membership explicitly; root visually verified physical PDF page 6 and checked the whole compatible-family construction.',
      how_sure='certain for the cited human correction')
])

changed = [r['row_id'] for r in inventory if r != before[r['row_id']]]
assert set(changed) == {d['row_id'] for d in data}
for name, fields, rows in [('INVENTORY.tsv',fi,inventory),('RESULTS_REGISTRY.tsv',fr,registry),
                          ('PROVENANCE.tsv',fp,provenance),('CHECK_EVENTS.tsv',fc,events),
                          ('READING_FLAGS.tsv',ff,flags)]:
    write(name, fields, rows)
bib = B / 'TOME_references.bib'
if not re.search(r'@\w+\s*\{GrothendieckDerivateursIIEdition\s*,', bib.read_text()):
    with bib.open('a') as f:
        f.write('\n' + (P/'editorial_ii1/references.bib').read_text() + '\n')

review = r'''# Root review: two exact editorial answers

Both original answers are now admitted as known, cited routine results. Their full statements and proofs are retained in the verification registry; no extra printed theorem number is introduced.

For II.1, we checked the entire comma category of the induced slice functor. The source of \(u\) is \(f'(x')=f(\alpha(x'))\); object and arrow equations, identities and composition all agree. The edition explicitly gives the same letter correction.

For II.2, we checked the inverse to restriction, independence along zigzags, compatibility as the base object varies, restriction back to the given family, injectivity using nonemptiness, and the empty base case. All coefficients are contravariant. The covariant diagram \(\{0,1\}\to\{*\}\) on \([1]\), restricted to its terminal object, is a fully checked counterexample to dropping that variance condition.

The first printed page reverses the arrow in its verbal description of the comma objects. The later proof and diagram use \(x\to\alpha(x')\), which is the required convention. This concerns the inspected edition, not an unseen autograph. The reverse-arrow reading itself fails for the presheaf \(F(1)=\{0,1\}\), \(F(0)=\{*\}\), restricted to the initial object of \([1]\): the reversed commas are terminal, but restriction from the two-element limit is not injective.

The root read the primary text at all stated local loci and actually viewed the rendered physical pages 3, 4 and 6. The downloaded PDF has 65 pages and SHA256 1b4020301695b671d9132cc6da4e7e359d8af4af215b46eb85e7bcc1ae8cb140. The edition is dated 8 July 2001. No autograph reading, full-book reading, formal verification or human expert review is claimed.

This is a distinct targeted review after reading the candidate proofs, not a blind reconstruction. The two new original-row decisions are genuine movement after formal review 05. Restoration of the ten earlier decisions and the 137-statement manuscript is not counted again. The hourly no-movement streak is left untouched until the next formal review.
'''
(DEST/'ROOT_REVIEW.md').write_text(review + '\nChecked at ' + NOW + ' by ' + WHO + '.\n')
receipt = dict(checked_at=NOW, checked_by=WHO, entries=receipts, changed_original_rows=changed,
               original_decisions=sum(r['source']=='index' and bool(r['status']) and not r['status'].startswith('open') for r in inventory),
               original_open=sum(r['source']=='index' and r['status'].startswith('open') for r in inventory),
               registry_count=len(registry), numbered_statement_change=0,
               qualifying_new_movement=True, whole_tome_complete=False)
(DEST/'ADMISSION_RECEIPT.json').write_text(json.dumps(receipt, indent=2, ensure_ascii=False)+'\n')
for name, text in [
 ('PROGRESS_LEDGER.md', '\n## Two new editorial decisions — '+NOW+'\n\nExact original answers II.1 and II.2 are known, cited, with complete routine proofs and primary-source review. These are new decisions after review 05; the earlier 137-statement reconstruction is not counted again. The routine registry now has 16 entries. No extra printed number is added. The formal review streak is unchanged until review 06.\n'),
 ('NEW_FINDINGS.md', '\n## Chapter II editorial verification — '+NOW+'\n\nThe exact answers II.1 and II.2 have complete routine proofs in the verification registry. We confirm the human edition’s functor-letter correction and limit-membership correction, together with the essential contravariance of the coefficients. The first-page comma arrow conflicts with the later proof; the discrepancy is recorded in READING_FLAGS.tsv without a claim about an unseen autograph.\n')]:
    with (B/name).open('a') as f: f.write(text)
print(json.dumps(receipt, indent=2, ensure_ascii=False))
