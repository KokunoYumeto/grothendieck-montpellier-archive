"""One-shot integration of the exact B9 hypothesis-scope comparison.

This changes B9 only; it does not readmit the predecessor claims A27/A28/D18.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

b = Path(__file__).resolve().parents[1]
w = Path('/workspace/scratch/09f3b1492ff9/work/localizers_b9')
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
who = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
label = 'prop:existence-recognition-scope'

def tab(p):
    return list(csv.DictReader(p.open(), delimiter='\t'))

def write(p, rows):
    with p.open('w', newline='') as f:
        z = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        z.writeheader()
        z.writerows(rows)

def math(s):
    parts = re.split(r'(?<!\\)\$', s)
    assert len(parts) % 2 == 1
    return ''.join(v if i % 2 == 0 else r'\(' + v + r'\)' for i, v in enumerate(parts))

target = b / 'chapters/existence_scope.tex'
assert not target.exists(), 'This integration has already run.'
s = math((w / 'existence_recognition_scope.tex').read_text())
s = s.replace('in the interval problem.\n\\end{proposition}',
              'in the interval problem. The small-set proviso in cote~105, scan~040,\nand in XIX, Theorem~1.1, is a factorization-existence proviso;\nit does not establish \\(TC=C\\cap W\\).\n\\end{proposition}')
s = s.replace('(edition pp.~16--17); the three', '(edition pp.~16--17), \\cite{GrothendieckDerivateursXIII}; the three')
s = s.replace('Hovey, Lemma~1.1.12, pp.~6--7.', 'Hovey, Lemma~1.1.12, pp.~6--7, \\cite{Hovey1999}.')
s = s.replace('Proposition~1.30, p.~336.', 'Proposition~1.30, p.~336, \\cite{Groth2013}.')
s = s.replace('Both statements\nwere checked against the original manuscript images.',
              'Both statements\nwere checked against the original manuscript images, \\cite{GrothendieckCote105}.')
target.write_text(s)
p = b / 'TOME.tex'
t = p.read_text()
assert r'\input{chapters/recognition_slices}' in t
t = t.replace(r'\input{chapters/recognition_slices}', r'\input{chapters/recognition_slices}' + '\n' + r'\input{chapters/existence_scope}')
p.write_text(t)
m = re.search(r'\\begin\{proposition\}\[([^\]]+)\]\s*\\label\{[^}]+\}(.*?)\\end\{proposition\}', s, re.S)
assert m
title, body = m.group(1), m.group(2).strip()
display = f'Proposition 3.23 ({title}) [{label}]'
reason = ('Closed exactness gives recognition by two explicit retract arguments. Uniform diagram exactness and modelability retain their premises; the previously proved homology counterexample rules out inferring interval recognition. Original cote105 scans032/040 and XIX separate smallness from recognition.')
inv = tab(b / 'INVENTORY.tsv')
row = next(r for r in inv if r['source_id'] == 'E:DER_LOCALIZERS:B9')
row.update(statement=body, place='Chapter 3', printed_label=label, status='proved',
           checks='Distinct-worker root full proof and primary-source review ' + now + '; records/intervals/existence/ROOT_REVIEW.md',
           credited_to='Grothendieck; Cisinski; Hovey; Groth at the cited human loci; current AI hypothesis-scope proof',
           reason=reason, processing_state='decided at literal mathematical scope; whole-chapter admission pending')
new = dict(row)
new.update(row_id='B-PRINTED-INTERVAL-23', source='printed statement', source_id=label,
           kind='proposition', source_title=title)
inv.append(new)
write(b / 'INVENTORY.tsv', inv)
prov = tab(b / 'PROVENANCE.tsv')
for r in tab(w / 'PROVENANCE.tsv'):
    r['statement'] = 'paper' if r['statement'] == 'paper' else display
    r['checked_by'] = who + ', distinct from writer derivator_primary_sources'
    r['checked_at'] = now
    r['new_and_whose'] = r['new_and_whose'].replace('GPT-6 Astra/OpenAI, ChatGPT Pro mode', 'GPT-6 Astra (OpenAI), ChatGPT Pro mode')
    r['read'] += ('; root read the complete proposition/proof, XIII ms27–28 and57–61, XIX stated factorization and recognition conditions, Hovey Lem1.1.12 and proof, Groth Prop1.30 and proof; earlier exact Cisinski readings retained. Root visually inspected both cote105 scans. Original predecessor AI proof files remain unopened.')
    prov.append(r)
write(b / 'PROVENANCE.tsv', prov)
tiers = tab(b / 'SOURCE_TIERS.tsv')
tiers.append(dict(zip(tiers[0], [label, 'd', 'current printed statement only',
    'a: named primary sources at the exact loci',
    'Explicit hypothesis-scope consolidation; no novelty claim and no readmission of predecessor EIDs',
    'records/intervals/existence/SOURCE_READS.tsv'])))
write(b / 'SOURCE_TIERS.tsv', tiers)
ev = tab(b / 'CHECK_EVENTS.tsv')
ev.append(dict(zip(ev[0], [label, now, who, 'distinct-worker targeted proof and source check', reason, 'E:DER_LOCALIZERS:B9'])))
write(b / 'CHECK_EVENTS.tsv', ev)
dest = b / 'records/intervals/existence'
dest.mkdir(parents=True, exist_ok=True)
for p in w.iterdir():
    if p.is_file(): shutil.copy2(p, dest / p.name)
(dest / 'ROOT_REVIEW.md').write_text(f'''# Existence and recognition: distinct-worker review

Completed {now} by {who}, distinct from derivator_primary_sources.

PASS at the literal B9 scope. Root read the full supplied proof and the exact source passages: XIII manuscript27–28 (edition16–17), manuscript57–61 (edition32–34); XIX Theorem1.1 and recognition alternatives (2.4), (2.8); Hovey Lemma1.1.12 and its two-out-of-three proof; Groth Proposition1.30 and its proof. The earlier exact Cisinski5.2.15/6.1.11/9.4.3 readings supply the modelability input. Original cote105 scans032 and040 were viewed by root. The latter is the fortieth page of cote105, not another archive cote. No predecessor AI proof file was opened, and their independent EIDs are unchanged.

The two retract arguments use the additional equality W=TF composed with TC. They do not derive it from factorization. Uniform closed exactness is an assumption at every diagram shape. Under it, the finite-limit argument of Ken Brown applies after the retract identification; ordinary right Kan extension existence is retained. The source's historical Der4/Der5 labels are not identified with modern strongness. The accessible homology example already proved in Chapter3 separates Thomason modelability from interval recognition. The small-generator proviso is now explicit in the printed proposition, so the inventory body matches the whole inherited B9 claim.

This is a targeted proof/source check, not a blind reconstruction or human peer review.
''')
bib = (w / 'references.bib').read_text()
existing = (b / 'TOME_references.bib').read_text()
for entry in re.split(r'(?=@\w+\{)', bib):
    if not entry.strip(): continue
    key = entry.split('{', 1)[1].split(',', 1)[0]
    if '{' + key + ',' not in existing:
        with (b / 'TOME_references.bib').open('a') as f: f.write('\n' + entry.replace('}}\n', '},keywords={verified}}\n'))
        with (b / 'LITERATURE.tsv').open('a') as f: f.write(key + '\ta\tTOME_references.bib\tPROVENANCE.tsv\tExact primary loci recorded in records/intervals/existence\n')
receipt = {'at_utc': now, 'new_index_decisions': ['E:DER_LOCALIZERS:B9'],
           'printed_label': label, 'printed_number': '3.23',
           'chapter_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
           'inherited_predecessor_eids_unchanged': True,
           'total_printed_statements': sum(r['source'] != 'index' and bool(r['status']) and r['printed_label'] != 'not printed' for r in inv),
           'index_decisions': sum(bool(r['status']) for r in inv if r['source'] == 'index')}
(b / 'records/EXISTENCE_SCOPE_INTEGRATION.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
