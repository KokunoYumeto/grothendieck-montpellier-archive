"""Apply six independently reviewed known EGA scopes, without changing input records."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re
R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
Q = R.parent / 'records/C2/KNOWN_AG_BASIC_05'
SIGN = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO = SIGN + '; TOME_I_A; /root/integrate_tome_a'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
csv.field_size_limit(10000000)
def j(p): return json.loads(p.read_text())
def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for x in iter(lambda: f.read(1024*1024), b''): h.update(x)
    return h.hexdigest()
def dump(p, x): p.write_text(json.dumps(x, ensure_ascii=False, indent=2) + '\n')
def read(p):
    with p.open(newline='') as f:
        d = csv.DictReader(f, delimiter='\t'); return d.fieldnames, list(d)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
state = j(C/'CURRENT_STATE.json')
assert (state['printed_occurrences'], state['printed_units']) == (451, 290)
assert not (C/'UNIT_MANIFEST_KNOWN_AG05.json').exists()
gate = j(C/'KNOWN_AG05_ROOT_GATE.json')
assert gate['status'] == 'PASS'
assert sha(R.parent/gate['review_path']) == gate['sha256']
own = C/'KNOWN_AG05_A_DISTINCT_REVIEW.md'
assert sha(own) == '53945f8c404ab3f9585e61a14b6287a0df69ba85fe71406bfb8f4cd48b16494f'
for x in j(Q/'PACKET_SEAL.json')['files']:
    p = Q/x['name']; assert p.stat().st_size == x['bytes'] and sha(p) == x['sha256']
rows = j(Q/'ADMISSION_PROPOSAL.json')['rows']; assert len(rows) == 6
assert sorted(gate['approved_ids']) == sorted(x['row_id'] for x in rows)
source = Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
assert sha(source) == '855e0ecf54c8f6d4793f16a4085c8a1b66794f94d0258ccdaf0a57ca5e60c6b6'
wanted = {x['source_id']: x for x in rows}; found = {}
for n, line in enumerate(source.open(), 1):
    o = json.loads(line)
    if o.get('id') in wanted:
        x = wanted[o['id']]; h = hashlib.sha256(o['statement'].encode()).hexdigest()
        assert h == x['original_statement_sha256']
        found[x['row_id']] = {'source_line': n, 'statement_sha256': h}
assert len(found) == 6
_, inv = read(R/'INVENTORY.tsv'); im = {x['row_id']: x for x in inv}
assert all(not im[x['row_id']]['status'] and im[x['row_id']]['printed_label'] == 'not printed' for x in rows)
af, ad = read(C/'C2_ADJUDICATIONS.tsv'); hf, human = read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not set(found) & {x['row_id'] for x in ad}
text = (Q/'EGA_CONDITION3_FRAGMENT.tex').read_text()
pat = re.compile(r'\\begin\{(proposition|definition)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
blocks = {m[3]: m.group(0) for m in pat.finditer(text)}
assert set(blocks) == {x['label'] for x in rows}
keys = {'c2ag05EGAI':'C2AGBasic02EGAI', 'c2ag05EGAIVthree':'EGAIVthree'}
for label in blocks:
    for old, new in keys.items(): blocks[label] = blocks[label].replace('{'+old+'}', '{'+new+'}')
staged = {}
def stage(rel, new): staged[rel] = ((R/rel).read_text(), new)
algebra = 'chapters/07_known_local_algebra.tex'
geo = 'chapters/03_known_geometry.tex'
graded = 'known-ag-ega-graded-conventions'
stage(algebra, (R/algebra).read_text() + '\n\\subsection{Graded modules and homogeneous maps}\n\n' + blocks[graded] + '\n')
order = ['known-ag-ega-diagonal-identities','known-ag-ega-open-along-definition','known-ag-ega-open-along-properties','known-ag-ega-open-fibre-closure','known-ag-ega-open-reduced-flat']
intro = ('\n\\subsection{Diagonals and pointwise universal openness}\n\n'
         'The following statements apply to schemes without a separatedness assumption. '
         'For a scheme $X$, $|X|$ denotes its underlying space. '
         'Fibre-product identifications are canonical.\n\n')
stage(geo, (R/geo).read_text() + intro + '\n\n'.join(blocks[x] for x in order) + '\n')
bib = (R/'TOME_BIBLIOGRAPHY.tex').read_text()
assert '{C2AGBasic02EGAI}' in bib and '{EGAIVthree}' in bib
sourcebib = (Q/'EGA_BIBLIOGRAPHY_PROPOSAL.tex').read_text()
bm = list(re.finditer(r'\\bibitem\{([^}]+)\}', sourcebib))
add = []
for i, m in enumerate(bm):
    if m[1] in ['c2ag05EGAII','c2ag05EGAIVtwo']:
        s = sourcebib[m.start():bm[i+1].start() if i+1<len(bm) else sourcebib.index('\\end{thebibliography}')]
        s = s.replace('A.~Grothendieck,', "A.~Grothendieck, with J.~Dieudonn\\'e,")
        assert '{'+m[1]+'}' not in bib
        add.append(s.strip())
assert len(add) == 2
old = 'and Proposition~5.1.6.'
assert bib.count(old) == 1
bib = bib.replace(old, 'Proposition~5.1.6, and 5.3.1.2--5.3.15.')
stage('TOME_BIBLIOGRAPHY.tex', bib.replace('\\end{thebibliography}', '\n\n'.join(add)+'\n\\end{thebibliography}'))
chapter = {x['label']: (algebra if x['label']==graded else geo) for x in rows}
for label, rel in chapter.items(): assert len([m for m in pat.finditer(staged[rel][1]) if m[3]==label]) == 1
before = C/'KNOWN_AG05_BEFORE'; assert not before.exists(); before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (before/name).write_bytes((C/name).read_bytes())
dump(before/'AFFECTED_INVENTORY_ROWS.json', {x:im[x] for x in found})
for rel, (old, new) in staged.items():
    (R/rel).write_text(new)
    (C/('KNOWN_AG05_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
extra = j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json'); manifest=[]; bindings=[]
credit = 'Alexander Grothendieck, with Jean Dieudonné, Éléments de géométrie algébrique'
full = {
    'II':'Éléments de géométrie algébrique II: Étude globale élémentaire de quelques classes de morphismes, Publications Mathématiques de l’IHÉS8(1961),5–222, DOI10.1007/BF02699291',
    'I':'Éléments de géométrie algébrique I: Le langage des schémas, Publications Mathématiques de l’IHÉS4(1960),5–228, DOI10.1007/BF02684778',
    'IV3':'Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, troisième partie, Publications Mathématiques de l’IHÉS28(1966),5–255, DOI10.1007/BF02684343',
    'IV2':'Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, seconde partie, Publications Mathématiques de l’IHÉS24(1965),5–231, DOI10.1007/BF02684322'}
for x in rows:
    rid=x['row_id'];label=x['label'];rel=chapter[label]
    statement=next(m[4].strip() for m in pat.finditer((R/rel).read_text()) if m[3]==label)
    key='C2KnownAG05_'+label.replace('-','_');assert key not in extra['sources']
    edition='II' if label==graded else 'I' if label=='known-ag-ega-diagonal-identities' else 'IV3'
    sourcebibfull=credit+'; '+full[edition]
    if label=='known-ag-ega-open-reduced-flat': sourcebibfull+='; '+full['IV2']
    component={'tier':'a','full_source':sourcebibfull,'locator':x['locator'],'actual_reader':SIGN+'; TOME_I_A; /root/fresh_substack_04tu, /root and /root/integrate_tome_a','actual_scope_read':x['qualification'],'access_boundary':'Bounded published primary pages and five images actually read by A, as recorded in KNOWN_AG05_A_DISTINCT_REVIEW.md; no whole-volume or recursive dependency claim; no historical proof fields read.'}
    extra['sources'][key]=component
    evidence='records/C2_INTEGRATION/KNOWN_AG05_A_DISTINCT_REVIEW.md; ../'+gate['review_path']+'; ../records/C2/KNOWN_AG_BASIC_05/INDIVIDUAL_SCOPE.md'
    cluster='C2 known AG05:'+rid
    ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':x['qualification'],'proof_record':rel,'comparison_record':evidence,'credited_to':credit+'. Known human result, cited at its exact scope; no novelty or independent reproof.','human_source_placement':'Tier(a): '+x['locator'],'remaining_admission_work':'Exact known scope admitted; new exact-pair build and visual gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_AG05:'+rid,'proof_sha256':sha(R/rel),'comparison_sha256':sha(own)})
    human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Complete exact known human statement, separately read and cited.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:x['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact primary publication and original statement individually compared; no priority claim.','evidence':evidence,'original_reader':component['actual_reader'],'root_approval_record':'../'+gate['review_path'],'printed_label':label})
    manifest.append([label,Path(rel).name,[cluster],[rid]])
    bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'source':found[rid],'qualification':x['qualification'],'known_long_proof_reprinted':False})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human)
dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra);dump(C/'UNIT_MANIFEST_KNOWN_AG05.json',manifest)
labels=[x['label'] for x in rows]
events=[]
for actor,date,evidence,scope in [('/root/fresh_substack_04tu','2026-12-11T11:37:19.986281+00:00','../records/C2/KNOWN_AG_BASIC_05/SOURCE_AWARE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_05/SOURCE_ACCESS.jsonl','Author review recorded at this time, bounded primary reading completed by the actually observed 11:33:40 UTC clock; six complete scopes.'),('/root',gate['at'],'../'+gate['review_path'],'Distinct root primary-source comparison, six complete scopes.'),('/root/integrate_tome_a','2026-12-11T11:42:22+00:00','records/C2_INTEGRATION/KNOWN_AG05_A_DISTINCT_REVIEW.md','Distinct A primary-source comparison, six complete scopes; exact thirteen text pages and five rendered page images read.')]:
    events.append({'statement_id':labels[0],'date':date,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS six exact known human scopes','scope':scope+' IV2 locator correction explicitly preserved; no historical proof fields read.','evidence':evidence,'independence':'Source-aware Condition3 comparison; no independent reproof.','linked_statement_ids':';'.join(labels)})
write(C/'KNOWN_AG05_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_AG05_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[451,290],'expected_after':[457,296],'new_inventory_rows':0,'new_occurrences':6,'new_units':6,'new_actual_review_events':3,'bindings':bindings,'all_original_statement_hashes_verified':True,'historical_proof_fields_read':False,'new_findings':False,'pdf_gate':'pending exact new pair','bibliography_reused':['C2AGBasic02EGAI','EGAIVthree'],'bibliography_added':['c2ag05EGAII','c2ag05EGAIVtwo']})
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C/('KNOWN_AG05_'+name+'.diff')).write_text(''.join(difflib.unified_diff((before/name).read_text().splitlines(True),(C/name).read_text().splitlines(True),fromfile=name+' before',tofile=name+' after')))
print(json.dumps({'at':NOW,'expected_after':[457,296],'new_review_events':3,'changed_sources':list(staged)}))
