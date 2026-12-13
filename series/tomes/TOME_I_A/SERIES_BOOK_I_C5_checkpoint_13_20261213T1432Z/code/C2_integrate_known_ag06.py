"""Integrate the six fully reviewed known analytic statements of BASIC06."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
Q = R.parent / 'records/C2/KNOWN_AG_BASIC_06'
SIGN = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode'
WHO = SIGN + '; TOME_I_A; /root/integrate_tome_a'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
csv.field_size_limit(10000000)

def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
    return h.hexdigest()

def j(p): return json.loads(p.read_text())
def dump(p, value): p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
def read(p):
    with p.open(newline='') as f:
        d = csv.DictReader(f, delimiter='\t'); return d.fieldnames, list(d)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

state = j(C/'CURRENT_STATE.json')
assert (state['printed_occurrences'], state['printed_units']) == (457, 296)
assert not (C/'UNIT_MANIFEST_KNOWN_AG06.json').exists()
assert sha(Q/'AUTHOR_PACKET_SEAL.json') == 'ffa6b2e9e78534704c3e5438fd914f815a6bac5a2bd7a7ebb3f78acf9336f353'
for item in j(Q/'AUTHOR_PACKET_SEAL.json')['files']:
    p = Q/item['path']; assert p.stat().st_size == item['bytes'] and sha(p) == item['sha256']
root = j(Q/'ROOT_DISTINCT_REVIEW.receipt.json')
assert root['decision'].startswith('PASS six')
assert sha(Q/root['review_file']) == root['review_sha256'] == 'e43a066464e338fe0cb217e740e3f48b085bfafa243713ee989b18ec9023243f'
own = C/'KNOWN_AG06_A_DISTINCT/DISTINCT_REVIEW.md'
assert sha(own) == '6b397245cc1d7c993f3cbeef1fcb2fd16a65fefd27ac11db8c5fee87ac72b9e3'
own_receipt = j(C/'KNOWN_AG06_A_DISTINCT/DISTINCT_REVIEW.receipt.json')
assert own_receipt['decision'].startswith('PASS six')
assert sha(C/'KNOWN_AG06_A_DISTINCT/DISTINCT_REVIEW_MATH_MODE.md') == '66c77539c37d0916985c78e859db6a88215b69a465cc92d23a33330e0319e1c3'
rows = j(Q/'ADMISSION_PROPOSAL.json')['proposals']; assert len(rows) == 6
ids = {x['row_id'] for x in rows}
assert ids == {x['row_id'] for x in root['six_original_descriptive_rows_compared_exactly']}
source = Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
assert sha(source) == '855e0ecf54c8f6d4793f16a4085c8a1b66794f94d0258ccdaf0a57ca5e60c6b6'
wanted = {x['source_id']: x for x in rows}; found = {}
with source.open() as stream:
    for n, line in enumerate(stream, 1):
        value = json.loads(line)
        if value.get('id') in wanted:
            x = wanted[value['id']]
            h = hashlib.sha256(value['statement'].encode()).hexdigest()
            assert h == x['original_statement_sha256_utf8'] and n == x['source_line']
            found[x['row_id']] = {'source_line': n, 'original_statement_sha256': h}
assert set(found) == ids
_, inventory = read(R/'INVENTORY.tsv'); im = {x['row_id']: x for x in inventory}
assert all(not im[r]['status'] and im[r]['printed_label'] == 'not printed' for r in ids)
af, ad = read(C/'C2_ADJUDICATIONS.tsv'); hf, human = read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not ids & {x['row_id'] for x in ad}

fragment = (Q/'PRINTABLE_FRAGMENT.tex').read_text()
fragment = '\n'.join(x for x in fragment.splitlines() if not x.startswith('%')) + '\n'
fragment = fragment.replace('{GAGA}', '{C2AGBasic02GAGA}')
pattern = re.compile(r'\\begin\{(proposition|lemma|definition|theorem|remark)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
blocks = {m[3]: m[4].strip() for m in pattern.finditer(fragment)}
assert set(blocks) == {x['fragment_label'] for x in rows}
chapter = 'chapters/03_known_analytic_geometry.tex'
old_chapter = (R/chapter).read_text()
anchor = '\\begin{definition}[Analytification of an arbitrary module]'
assert old_chapter.count(anchor) == 1
new_chapter = old_chapter.replace('\\subsection{Analytic modules and analytification}', '\\subsection{Analytic modules}')
new_chapter = new_chapter.replace(anchor, fragment + '\n\\subsection{Analytification of modules}\n\n' + anchor)
assert all(len(re.findall(r'\\label\{'+re.escape(x['fragment_label'])+r'\}', new_chapter)) == 1 for x in rows)

bibitems = {
'CartanAnalyticAlgebras1954': r'''\bibitem{CartanAnalyticAlgebras1954}
H.~Cartan, \emph{Th\'eorie des alg\`ebres analytiques},
S\'eminaire Henri Cartan \textbf{6} (1953--1954), Expos\'e VII, 1--23.
\S3, Proposition~8, p.~7-10; \S4, condition (AN) and Proposition~9,
pp.~7-11--7-12.
\url{https://www.numdam.org/item/SHC_1953-1954__6__A7_0/}.''',
'CartanAnalyticGerms1954': r'''\bibitem{CartanAnalyticGerms1954}
H.~Cartan, \emph{Structure des germes de sous-ensembles analytiques,
rev\^etements ramifi\'es}, S\'eminaire Henri Cartan \textbf{6}
(1953--1954), Expos\'e VIII, 1--18.
\S1, Theorem~1 and corollary, pp.~8-4--8-5;
\S3, pp.~8-8--8-10; \S4, Proposition~9, pp.~8-17--8-18.
\url{https://www.numdam.org/item/SHC_1953-1954__6__A8_0/}.''',
'CartanAnalyticQuotient1954': r'''\bibitem{CartanAnalyticQuotient1954}
H.~Cartan, \emph{Quotient d'une vari\'et\'e analytique par un groupe
discret d'automorphismes}, S\'eminaire Henri Cartan \textbf{6}
(1953--1954), Expos\'e XII, 1--13.
\S1, conditions (I),(II) and Theorem~1, pp.~12-1--12-2.
\url{https://www.numdam.org/item/SHC_1953-1954__6__A12_0/}.''',
'SerreAutomorphes1954': r'''\bibitem{SerreAutomorphes1954}
J.-P.~Serre, \emph{Fonctions automorphes}, S\'eminaire Henri Cartan
\textbf{6} (1953--1954), Expos\'e XX, 1--23.
\S I, nos.~1--6, Theorem~1, pp.~20-1--20-7.
\url{https://www.numdam.org/item/SHC_1953-1954__6__A20_0/}.''',
'BlanchardCartanAutomorphy1954': r'''\bibitem{BlanchardCartanAutomorphy1954}
A.~Blanchard and H.~Cartan, \emph{G\'en\'eralit\'es sur les fonctions
automorphes; cas d'un domaine born\'e}, S\'eminaire Henri Cartan
\textbf{6} (1953--1954), Expos\'e I, 1--16.
No.~1, scalar factors of automorphy, pp.~1-1--1-2.
\url{https://www.numdam.org/item/SHC_1953-1954__6__A1_0/}.'''}
old_bib = (R/'TOME_BIBLIOGRAPHY.tex').read_text()
assert '\\bibitem{C2AGBasic02GAGA}' in old_bib
assert all('\\bibitem{'+key+'}' not in old_bib for key in bibitems)
new_bib = old_bib.replace('\\end{thebibliography}', '\n\n'.join(bibitems.values())+'\n\\end{thebibliography}')

before = C/'KNOWN_AG06_BEFORE'; assert not before.exists(); before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (before/name).write_bytes((C/name).read_bytes())
dump(before/'AFFECTED_INVENTORY_ROWS.json', {rid: im[rid] for rid in sorted(ids)})
for rel, old, new in [(chapter, old_chapter, new_chapter), ('TOME_BIBLIOGRAPHY.tex', old_bib, new_bib)]:
    (R/rel).write_text(new)
    (C/('KNOWN_AG06_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
dump(C/'KNOWN_AG06_BIBITEMS.json', bibitems)
extra = j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json'); manifest=[]; bindings=[]
full_sources = {
'GAGA': 'Jean-Pierre Serre, Géométrie algébrique et géométrie analytique, Annales de l’Institut Fourier 6 (1956), 1–42, DOI 10.5802/aif.59',
'CartanAnalyticAlgebras1954': 'Henri Cartan, Théorie des algèbres analytiques, Séminaire Henri Cartan 6 (1953–1954), Exposé VII, 1–23',
'CartanAnalyticGerms1954': 'Henri Cartan, Structure des germes de sous-ensembles analytiques, revêtements ramifiés, Séminaire Henri Cartan 6 (1953–1954), Exposé VIII, 1–18',
'CartanAnalyticQuotient1954': 'Henri Cartan, Quotient d’une variété analytique par un groupe discret d’automorphismes, Séminaire Henri Cartan 6 (1953–1954), Exposé XII, 1–13',
'SerreAutomorphes1954': 'Jean-Pierre Serre, Fonctions automorphes, Séminaire Henri Cartan 6 (1953–1954), Exposé XX, 1–23',
'BlanchardCartanAutomorphy1954': 'A. Blanchard and Henri Cartan, Généralités sur les fonctions automorphes; cas d’un domaine borné, Séminaire Henri Cartan 6 (1953–1954), Exposé I, 1–16',
'Stacks': 'The Stacks Project Authors, The Stacks Project, https://stacks.math.columbia.edu'}
evidence = 'records/C2_INTEGRATION/KNOWN_AG06_A_DISTINCT/DISTINCT_REVIEW_MATH_MODE.md; ../records/C2/KNOWN_AG_BASIC_06/ROOT_DISTINCT_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_06/INDIVIDUAL_SCOPE_REVIEW.md'
for x in rows:
    rid=x['row_id']; label=x['fragment_label']; statement=blocks[label]
    loc='; '.join(z['ref']+': '+z['locator'] for z in x['primary_locators'])
    full='; '.join(dict.fromkeys(full_sources[z['ref']] for z in x['primary_locators']))
    key='C2KnownAG06_'+x['source_id'].replace('-','_'); assert key not in extra['sources']
    component={'tier':'a','full_source':full,'locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root/fresh_substack_04tu, /root, /root/integrate_tome_a','actual_scope_read':x['individual_scope'],'access_boundary':'Exact bounded primary readings in the three named reviews. A read 34 text pages and 12 original images. No historical proof/check bodies used, no whole-volume source-reading claim.'}
    extra['sources'][key]=component
    credit='Kiyoshi Oka; Henri Cartan; Jean-Pierre Serre' if 'oka-cartan' in rid else ('Jean-Pierre Serre; Henri Cartan; A. Blanchard' if 'examples' in rid else 'Jean-Pierre Serre; Henri Cartan')
    if 'simple-point' in rid: credit += '; The Stacks Project Authors (definition)'
    cluster='C2 known AG06:'+rid
    ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':x['individual_scope'],'proof_record':chapter,'comparison_record':evidence,'credited_to':credit+'. Known human result, stated and cited in full under Condition 3; no novelty or independent reproof.','human_source_placement':'Tier(a): '+loc,'remaining_admission_work':'Complete exact known scope admitted; new exact-pair build and visual gates pending.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_AG06:'+rid,'proof_sha256':sha(R/chapter),'comparison_sha256':sha(own)})
    human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Complete exact known human statement; author and two distinct source reviews passed.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'All clauses compared with the original and directly read human sources; no priority claim.','evidence':evidence,'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_AG_BASIC_06/ROOT_DISTINCT_REVIEW.md','printed_label':label})
    manifest.append([label,Path(chapter).name,[cluster],[rid]])
    bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'source':found[rid],'scope':x['individual_scope'],'new_row':False,'known_long_proof_reprinted':False})
write(C/'C2_ADJUDICATIONS.tsv',af,ad); write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human)
dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra); dump(C/'UNIT_MANIFEST_KNOWN_AG06.json',manifest)
labels=[x['fragment_label'] for x in rows]
events=[]
for actor,date,ev,scope in [
('/root/fresh_substack_04tu',j(Q/'AUTHOR_PACKET_SEAL.json')['sealed_at_utc'],'../records/C2/KNOWN_AG_BASIC_06/INDIVIDUAL_SCOPE_REVIEW.md; ../records/C2/KNOWN_AG_BASIC_06/AUTHOR_PACKET_SEAL.json','Author source-aware review completed and recorded by this seal time; six scopes, 36 clauses.'),
('/root',root['actual_at_utc'],'../records/C2/KNOWN_AG_BASIC_06/ROOT_DISTINCT_REVIEW.md','Distinct root source-aware reading and original-scope comparison.'),
('/root/integrate_tome_a',own_receipt['receipt_finalized_at_utc'],'records/C2_INTEGRATION/KNOWN_AG06_A_DISTINCT/DISTINCT_REVIEW.md; records/C2_INTEGRATION/KNOWN_AG06_A_DISTINCT/DISTINCT_REVIEW.receipt.json','Distinct A reading: 34 complete text pages, 12 original-page images and full official definition; failed truncated return excluded and reread.')]:
    events.append({'statement_id':labels[0],'date':date,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS six exact known human scopes, all 36 clauses','scope':scope+' No new independent reproof or novelty claim.','evidence':ev,'independence':'Source-aware Condition 3 review; one actual review with six scopes.','linked_statement_ids':';'.join(labels)})
write(C/'KNOWN_AG06_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_AG06_EXACT_BINDINGS.json',{'at_utc':NOW,'who':WHO,'before':[457,296],'expected_after':[463,302],'new_inventory_rows':0,'new_occurrences':6,'new_units':6,'new_actual_review_events':3,'bindings':bindings,'all_original_statement_hashes_verified':True,'historical_proof_fields_read':False,'new_findings':False,'pdf_gate':'Pending new exact source pair; old 457 PDF review does not transfer.','bibliography_reused':['C2AGBasic02GAGA','Stacks'],'bibliography_added':list(bibitems),'documentary_corrections_without_movement':['GAGA printed p.6 subscript in the proof paragraph; Proposition1 unchanged.','Original CartanVIII section7 locator corrected to actual section4; source and sealed packet preserved.']})
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
    (C/('KNOWN_AG06_'+name+'.diff')).write_text(''.join(difflib.unified_diff((before/name).read_text().splitlines(True),(C/name).read_text().splitlines(True),fromfile=name+' before',tofile=name+' after')))
print(json.dumps({'at_utc':NOW,'expected_after':[463,302],'actual_batch_review_events':3,'chapter':chapter,'build_status':'pending'}))
