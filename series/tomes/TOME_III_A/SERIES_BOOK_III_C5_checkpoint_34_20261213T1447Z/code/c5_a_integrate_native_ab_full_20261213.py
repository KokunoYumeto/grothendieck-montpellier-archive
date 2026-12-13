from pathlib import Path
from datetime import datetime, timezone
import csv, io, json, hashlib, shutil, difflib, collections

A = Path(__file__).resolve().parents[1]
D = A / 'records/C5_root/native_ab_full_integration_20261213'
P = A / 'records/C5_workers/native_ab_independent_20261213/ab_latex_conversion_20261213'
Q = A / 'records/C5_workers/native_ab_credit_recovery_distinct_20261213'
R = A / 'records/C5_root/native_ab_independent_acceptance_20261213'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
sha = lambda b: hashlib.sha256(b).hexdigest()
required = {
    P/'01p_native_ab_full_conversion_v3.tex': 'e7e8b07815c5935c4bf5e1bf3fb5c19d70cdff55498236621ca25faacaf181f9',
    R/'ROOT_ACCEPTANCE.json': '19d3eaaa4d4fc8f7b0a985200c7372a48d89a47c2e77a83cb619e9213e8759d4',
    R/'ROOT_CONVERSION_ACCEPTANCE_v3.json': 'e10031a74a95762e368f32904191bc8c3c4c67d0ec45eb9726f284b3fbfce3cd',
    R/'CHECK_EVENTS_ACCEPTED_8COL_v2.tsv': 'd97789988638e478d7768930ebcb7a201602d0a1a8d7a0652bf419c5ca26556e',
    Q/'PROVENANCE_SIX_DISTINCT_CHECKED_9COL.tsv': 'bda0420bfd64b5c18e82fcbd50e0067e98b852378113ac0edc3efd5f7a8c5d59',
    Q/'LITERATURE_SIX_APPEND_DISTINCT_CHECKED_9COL.tsv': 'fd69e7f29fb853ded100c7879995ddd4ee9959efb3c4e9b980072f351b8fdf4a',
    Q/'CREDIT_REVIEW_FINAL.json': '6b6ea7e24da4931bfb1c24b00dda261fef3632021b231a9b53bddf172dc33ff2',
    R/'C5ALochakSchneps1997.PROPOSED.bib': 'db891f8b0effbed0e7be1fb1889ead23ae67ed2c1c34a8779bb87dfb62a13d27',
}
bases = {
    'INVENTORY.tsv': '0ed4e4322892e768a90a94884e657dd3aada52130e5cb61a1124cdfea011feab',
    'CHECK_EVENTS.tsv': '49de24e3cb2ced318c55b586183acce41fa85405aac4b6c32120b00988e9dca9',
    'PROVENANCE.tsv': 'b2f6b767b08b8f7c1bd23090b9cb85eafbed7d74d89ef06ec2d7666cc5daaad9',
    'LITERATURE.tsv': 'd813562903d781edfc3ea217df665e42c4480dbeea0122c19aeda865b92db6ad',
    'TOME_BODY.tex': '83fef26f6558d25fd1f5aa8cfbc5c6c6ee185052cac974385923ed2ebe7a24e2',
    'TOME_references.bib': 'ba33f97a556060a4f33b9714f87e811205fb3cb36063369792f07d401a8dac08',
    'REPORT.md': '154aea1f16f1346099105e2ae8b9505f0db3428ec6adaff89e0b0eac50baf540',
    'NEW_FINDINGS.md': '08a4ceb053256137663f430218651661efba7181c75452d9affd56e67108a982',
}
for p, h in required.items():
    assert sha(p.read_bytes()) == h, str(p)
for name, h in bases.items():
    assert sha((A/name).read_bytes()) == h, name
assert not D.exists(), 'An integration record already exists; do not overwrite.'
D.mkdir(parents=True)
(D/'before').mkdir()
(D/'staged').mkdir()

def parse(p):
    with p.open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        fields = reader.fieldnames
        rows = list(reader)
    assert all(None not in row and all(v is not None for v in row.values()) for row in rows)
    return fields, rows

def encode(fields, rows):
    buf = io.StringIO(newline='')
    wr = csv.DictWriter(buf, fieldnames=fields, delimiter='\t', lineterminator='\n')
    wr.writeheader(); wr.writerows(rows)
    return buf.getvalue().encode()

payload = {}
deltas = []
checkfields, events = parse(R/'CHECK_EVENTS_ACCEPTED_8COL_v2.tsv')
cf, checks = parse(A/'CHECK_EVENTS.tsv')
assert cf == checkfields and len(events) == 2
assert not {e['check_id'] for e in events} & {e['check_id'] for e in checks}
payload['CHECK_EVENTS.tsv'] = encode(cf, checks + events)
invfields, inv = parse(A/'INVENTORY.tsv')
old_status = collections.Counter(r['status'] for r in inv)
native_ids = ['A-5cee110b37c2888c6009', 'A-4741469a156d39be8fca']
for native_id, event in zip(native_ids, events):
    hits = [r for r in inv if r['row_id'] == native_id]
    assert len(hits) == 1
    row = hits[0]
    old = dict(row)
    assert row['status'] == 'proved' and row['printed_label'] == 'thm:aq-protwo-exact-native-image'
    structured = json.loads(row['checks'])
    assert event['check_id'] not in {x.get('check_id') for x in structured['this_run']}
    structured['this_run'].append(event)
    row['checks'] = json.dumps(structured, ensure_ascii=False, separators=(',', ':'))
    row['place'] += ' Complete alternative proof: chapters/01p_native_ab_full_conversion.tex, anchors nabmix:proof-group-arithmetic and nabmix:proof-post-pentagon.'
    row['formal_or_ai_check'] += ' A later complete independent re-proof by the distinct actual actor /root/native_ab_independent was frozen at 2026-12-13T03:36:27Z and accepted by root at 2026-12-13T04:07:04.702455+00:00. Its full conversion V3 was accepted at 2026-12-13T04:48:32.670232+00:00. The new event covers this native clause only; one actual actor supplies the two native events, with no extra independent credit for the combined affine clause.'
    row['credited_to'] += ' Complete alternative mixed-valuation proof: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / actual actor /root/native_ab_independent; original mathematical freeze 13 December 2026, 03:36:27 UTC.'
    row['processing_state'] += ' The complete alternative proof and its six separately checked human-source credits are now integrated; pagination awaits the next accepted build.'
    row['publication_boundary'] += ' The later independent procedure proves the two native assertions completely, while the initial partial procedure remains recorded as partial. The mixed and ordinary generator families are not identified. This addition does not claim a new theorem, a new catalogue notice, full relative vanishing, or chapter admission.'
    for k in invfields:
        if old[k] != row[k]: deltas.append({'file':'INVENTORY.tsv','row_id':native_id,'field':k,'before':old[k],'after':row[k]})
    for k in ['source_statement','source_classification_as_received','inherited_check_count','statement','status']:
        assert old[k] == row[k], (native_id,k)
assert collections.Counter(r['status'] for r in inv) == old_status
payload['INVENTORY.tsv'] = encode(invfields, inv)

pf, prov = parse(A/'PROVENANCE.tsv')
qf, additions = parse(Q/'PROVENANCE_SIX_DISTINCT_CHECKED_9COL.tsv')
assert pf == qf and len(additions) == 6
assert [r['role'] for r in additions] == ['uses']*5 + ['idea']
assert all(r['checked_by'] and r['checked_at'] for r in additions)
payload['PROVENANCE.tsv'] = encode(pf, prov+additions)

lf, lit = parse(A/'LITERATURE.tsv')
af, append_lit = parse(Q/'LITERATURE_SIX_APPEND_DISTINCT_CHECKED_9COL.tsv')
assert lf == af and len(append_lit) == 6
lookup = {r['identifier']:r for r in lit}
assert len(lookup) == len(lit)
for add in append_lit:
    key = add['identifier']
    if key not in lookup:
        assert key == 'C5ALochakSchneps1997'
        lit.append(dict(add)); lookup[key] = lit[-1]
        continue
    row = lookup[key]
    for k in ['authors','title','date','url']: assert row[k] == add[k], (key,k)
    for k in ['where_used','how_used','verification','locator']:
        old = row[k]
        row[k] = old + ' | ' + add[k]
        deltas.append({'file':'LITERATURE.tsv','identifier':key,'field':k,'before':old,'after':row[k]})
neumann = lookup['C5ANeumann1977']
old = neumann['title']
neumann['title'] = old.replace('\\\\(', '\\(').replace('\\\\)', '\\)')
if old != neumann['title']:
    deltas.append({'file':'LITERATURE.tsv','identifier':'C5ANeumann1977','field':'title','before':old,'after':neumann['title'],'reason':'Repair only literal doubled LaTeX delimiters; no human title change.'})
payload['LITERATURE.tsv'] = encode(lf, lit)

body = (A/'TOME_BODY.tex').read_text()
anchor = '\\input{chapters/01j_protwo.tex}\n'
assert body.count(anchor) == 1
payload['TOME_BODY.tex'] = body.replace(anchor,anchor+'\\input{chapters/01p_native_ab_full_conversion.tex}\n').encode()
new_source = 'chapters/01p_native_ab_full_conversion.tex'
assert not (A/new_source).exists()
payload[new_source] = (P/'01p_native_ab_full_conversion_v3.tex').read_bytes()

bib = (A/'TOME_references.bib').read_text()
old_note = 'Theorem 3.7, printed p. 244; supplementary comparison, not an input to arithmetic faithfulness'
new_note = 'Theorem 3.7, printed p. 244; rational-base specialization used after surjectivity of the specified arithmetic map in the alternative mixed-valuation proof. It supplies an abstract pro-two presentation, with no marking of the free factors'
assert bib.count(old_note) == 1
bib = bib.replace(old_note, new_note)
identity_changes = {
    'GPT-6 Astra Pro (ChatGPT Pro mode)':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'GPT-6 Astra (ChatGPT Pro mode)':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'Claude Fable 5.2, effort max':'Claude Fable 5.2 (Anthropic) at effort max',
    'Claude Fable 5.2 at effort max':'Claude Fable 5.2 (Anthropic) at effort max',
    'Claude Opus 5.5 at effort max':'Claude Opus 5.5 (Anthropic) at effort max',
}
for old, new in identity_changes.items():
    if old in bib:
        deltas.append({'file':'TOME_references.bib','literal_before':old,'literal_after':new,'occurrences':bib.count(old),'reason':'Known source model/mode identity normalization, without modifying frozen source records.'})
        bib = bib.replace(old,new)
assert 'C5ALochakSchneps1997,' not in bib
bib += '\n' + (R/'C5ALochakSchneps1997.PROPOSED.bib').read_text()
payload['TOME_references.bib'] = bib.encode()

findings_name = 'chapters/00_new_findings.tex'
findings = (A/findings_name).read_text()
anchor = '\\paragraph{The actual pro-two image.}\n'
assert findings.count(anchor) == 1
start = findings.index(anchor)
stop = findings.index('\n\\paragraph{', start+len(anchor))
addition = r'''
An alternative proof using the mixed valuation appears on
p.~\pageref{nabmix:proof-group-arithmetic}; its complete nonlinear
pentagon comparison is on p.~\pageref{nabmix:proof-post-pentagon}.
Its free generator family is kept distinct from the ordinary-filtration
family. Neumann's presentation enters only after the specified
arithmetic homomorphism has been proved surjective.
'''
findings = findings[:stop] + addition + findings[stop:]
old = r'Its coefficient ideal in weight \(2r+1\) is'
new = r'In the integral homogeneous lattice of degree \(2r+1\), for \(r\geq1\), its coefficient ideal is'
assert findings.count(old) == 1
findings = findings.replace(old,new)
payload[findings_name] = findings.encode()

stamp = datetime.now(timezone.utc).isoformat()
report = r'''
## Complete alternative proof of the two native pro-two assertions

The complete mixed-valuation proof is integrated in `chapters/01p_native_ab_full_conversion.tex`, immediately after the existing pro-two section. It supplies an alternative proof of the two native assertions represented by `A-5cee110b37c2888c6009` and `A-4741469a156d39be8fca` under the existing printed anchor `thm:aq-protwo-exact-native-image`. All 1241 final source lines were covered by root's complete reading of the original conversion and the exact subsequent diffs. The main proof and the later nonlinear-pentagon comparison have separate proof anchors. No new numbered theorem or native notice was created.

The accepted independent mathematical procedure is the actual actor `/root/native_ab_independent`, frozen at 03:36:27 UTC on 13 December 2026 and accepted by root at 04:07:04.702455 UTC. Exactly two native-scoped events are appended, one for each native assertion; they represent the same actual actor, not two actors. The initial partial independent attempt remains partial, and no extra fresh credit is assigned to the combined affine clause. Conversion and provenance checks add no independent completion.

Six separately checked human-credit rows retain Willwacher's ordinary characteristic-two theorem, Neumann's unmarked abstract presentation, two distinct SGA 1 interfaces, Lochak–Schneps's sphere definitions, and Magnus's noncommutative-series method. Neumann is applied only after actual surjectivity. The two SGA rows remain separate in provenance while their literature scopes append to the same existing literature identity. The 1997 Lochak–Schneps article is a new bibliography entry, distinct from the retained 1994 work. Current bibliography identities are normalized to the known model and mode; frozen historical records remain unchanged. A literal double-backslash delimiter defect in Neumann's literature title is repaired explicitly.

The mixed and ordinary free families remain distinct. This integration establishes neither vanishing of \(B_{\mathrm{rel}}\) nor admission of the whole chapter. The front finding for the depth-one ideal now explicitly retains the integral homogeneous lattice and \(r\geq1\), matching the already stated theorem. Current accepted PDFs remain unchanged until the two new editions pass their build and page reviews.
'''
for name in ['REPORT.md','NEW_FINDINGS.md']:
    payload[name] = ((A/name).read_text() + report + '\nActual source-integration time: '+stamp+'; actor: '+IDENTITY+'.\n').encode()

manifest = []
for name, data in payload.items():
    p=A/name
    old=p.read_bytes() if p.exists() else None
    if old is not None:
        dest=D/'before'/name; dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(old)
    dest=D/'staged'/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
    manifest.append({'path':name,'before_sha256':None if old is None else sha(old),'after_sha256':sha(data),'bytes':len(data)})
    if name.endswith(('.tex','.bib','.md')):
        diff=''.join(difflib.unified_diff('' if old is None else old.decode().splitlines(True),data.decode().splitlines(True),fromfile='before/'+name,tofile='after/'+name))
        out=D/(name.replace('/','__')+'.diff');out.write_text(diff)
(D/'FIELD_DELTAS.json').write_text(json.dumps(deltas,ensure_ascii=False,indent=2)+'\n')
for item in manifest:
    p=A/item['path']
    assert (sha(p.read_bytes()) if p.exists() else None)==item['before_sha256'], item['path']
for item in manifest:
    p=A/item['path'];p.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(D/'staged'/item['path'],p)
for item in manifest:
    assert sha((A/item['path']).read_bytes())==item['after_sha256']
rec={'actual_integrated_at_utc':stamp,'actor':IDENTITY,'status':'APPLIED with all before/after byte guards','bound_inputs':[{'path':str(p.relative_to(A)),'sha256':h} for p,h in required.items()],'files':manifest,'counts':{'inventory':len(inv),'inventory_statuses':dict(old_status),'checks':len(checks)+len(events),'provenance':len(prov)+len(additions),'literature':len(lit),'body_inputs':payload['TOME_BODY.tex'].decode().count('\\input{')},'new_native_notices':0,'new_numbered_statements':0,'new_independent_actors_for_the_two_native_clauses':1,'independent_credit_for_extra_affine_clause':0,'pdf_promotion':False,'canonical_source_line_count':len(payload[new_source].splitlines())}
(D/'INTEGRATION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(D/'INTEGRATION.json'),'sha256':sha((D/'INTEGRATION.json').read_bytes()),'actual_integrated_at_utc':stamp,'counts':rec['counts'],'files':len(manifest)},ensure_ascii=False,indent=2))
