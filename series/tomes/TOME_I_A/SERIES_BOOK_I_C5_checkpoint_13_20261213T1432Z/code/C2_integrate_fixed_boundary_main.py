"""One-time source-aware integration of the final three inherited boundary rows.

Run only with the completed, hash-bound review configuration.  No old proof,
adjudication, source-reading date, or independent-phase conclusion is edited.
"""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re, shutil

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
CONFIG = C / 'FIXED_BOUNDARY_MAIN_INTEGRATION_CONFIG.json'
cfg = json.loads(CONFIG.read_text())
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
IDS = ['E:DOSSIER_EGA_SGA:CL-SA12-017', 'E:DOSSIER_EGA_SGA:CL-SA12-018',
       'E:DOSSIER_EGA_SGA:SA12-11']
LABELS = ['c2boundarymain:main', 'c2boundarymain:codimtwo', 'c2boundarymain:compound']
CHAPTER = R / 'chapters/11_fixed_boundary_general.tex'
assert not CHAPTER.exists(), 'Recorded one-time integration; do not replay over the manuscript.'

def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def dump(p, obj): p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def read_rows(p):
    with p.open(newline='') as f:
        rd=csv.DictReader(f, delimiter='\t'); return rd.fieldnames, list(rd)

def write_rows(p, fields, rows):
    with p.open('w', newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)

assert cfg['mathematical_verdict'] == 'PASS exact three scheme occurrences'
assert cfg['authored_files'], 'A sealed complete authored-file handoff is required.'
for item in cfg['required_reviews']:
    assert sha(Path(item['path']))==item['sha256'], item['path']
before=json.loads((C/'CURRENT_STATE.json').read_text())
assert (before['printed_occurrences'],before['printed_units'])==(303,153)
prior_pair={x:sha(R/x) for x in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']}
assert prior_pair==cfg['prior_pdf_sha256']

D=C/'FRESH_BOUNDARY_MAIN_FINAL'
D.mkdir(exist_ok=False)
copied=[]
for item in cfg['authored_files']:
    source=Path(item['path']); name=Path(item['destination'])
    assert not name.is_absolute() and '..' not in name.parts
    assert sha(source)==item['sha256'],str(source)
    dest=D/name;dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,dest);dest.chmod(0o444)
    copied.append({'path':str(name),'bytes':dest.stat().st_size,'sha256':sha(dest)})
dump(D/'A_COPY_RECEIPT.json',{'at':NOW,'who':WHO,'files':copied,
 'external_primary_source_bodies':False,'full_target_copies':False})

source=Path(cfg['frozen_body_path']).read_text()
assert hashlib.sha256(source.encode()).hexdigest()=='6a5cebdd830d9f11483bfc0fe2c33efbcc74be1283b4868dc9bf7f43b642265c'
book=source
first=book.index('\\paragraph{Authorship and status.}')
last=book.index('\\subsection{Statement, conventions, and scope}')
book=book[:first]+r'''\paragraph{Origin and methods.}
The original finite-generation questions and statements occur in
Grothendieck's Montpellier notes, cote~29, scans~61, 64 and~68
\cite{c2arith:Manuscripts}.
The principal equal-characteristic scheme method below is attributed by
\cite[Sections I.2, I.3, I.5, and II.6]{c2boundarymain:targetv2},
dated 6 December 2026, to Claude Opus 5.5 (Anthropic).
The present reconstruction and expanded exposition are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The argument combines reduced surface sections, Katz's categorical
extension theorem, finite projective module gluing, proper formal
existence, and an equivariant comparison of components and subgroup orbits.

'''+book[last:]
book=book.replace('The source log distinguishes directly read statements and proofs from\nstandard theorems used without reproducing their complete source proofs.\n','')
book=book.replace('Alternatively, the target uses SGA 2.', 'A second proof uses SGA 2.')
book=book.replace('\\subsection{Completion of the registered assertions}',
                  '\\subsection{Finite generation and the codimension-two consequence}')
tail=book.index('\\paragraph{Preservation of other complete methods.}')
book=book[:tail]+r'''\paragraph{Other finite-generation methods.}
The projective, characteristic-zero and regular normal-crossings arguments
of Theorem~\ref{c2boundary:positive}, and the fixed-group Kummer smallness
and open-pronilpotent arguments of Theorem~\ref{c2boundary:small},
retain their separate hypotheses and proofs.
The theorem above concerns finite generation of the original-boundary
group; finite presentation of that group, finite generation of deletion
kernels, and algebraic-space extensions are separate assertions.
'''
addition=Path(cfg['affine_addition_book_path']).read_text()
assert hashlib.sha256(addition.encode()).hexdigest()==cfg['affine_addition_book_sha256']
anchor='\\begin{proof}[Proof of Corollary~\\ref{c2boundarymain:compound}]'
assert book.count(anchor)==1
book=book.replace(anchor,addition+'\n'+anchor)
old=r'''Orgogozo's Theorem 4.11 applies to algebraic schemes over a
separably closed field of characteristic exponent \(p\geq1\).
It gives a topological finite presentation of
\(\pi_1(V)^{(p')}\), hence finite generation.
The algebraically closed \(k\) meets its field hypothesis.
The stated scheme scope is not silently replaced by normal or
separated schemes.'''
new=cfg['compound_proof_replacement']
assert old in book
book=book.replace(old,new)
CHAPTER.write_text(book)
(C/'FIXED_BOUNDARY_MAIN_BOOK_EDITORIAL_DIFF.patch').write_text(''.join(
 difflib.unified_diff(source.splitlines(True),book.splitlines(True),
 fromfile='frozen/c2boundary_main_source_aware_section.tex',
 tofile='chapters/11_fixed_boundary_general.tex')))

frozen_proofs=re.findall(r'\\begin\{proof\}(?:\[[^\n]*\])?(.*?)\\end\{proof\}',source,re.S)
book_proofs=re.findall(r'\\begin\{proof\}(?:\[[^\n]*\])?(.*?)\\end\{proof\}',book,re.S)
preserved=[]
for n,p in enumerate(frozen_proofs):
    normalized=p.replace('Alternatively, the target uses SGA 2.','A second proof uses SGA 2.')
    if old in normalized: normalized=normalized.replace(old,new)
    assert normalized in book_proofs, f'Full old proof {n+1} not retained with recorded adaptation'
    preserved.append({'proof_index':n+1,'frozen_sha256':hashlib.sha256(p.encode()).hexdigest(),
      'book_sha256':hashlib.sha256(normalized.encode()).hexdigest()})

bibitems=json.loads(Path(cfg['book_bibitems_path']).read_text())
bib=(R/'TOME_BIBLIOGRAPHY.tex').read_text()
for key,value in bibitems.items():
    assert '\\bibitem{'+key+'}' not in bib
    bib=bib.replace('\\end{thebibliography}',value+'\n\n\\end{thebibliography}')
(R/'TOME_BIBLIOGRAPHY.tex').write_text(bib)
dump(C/'FIXED_BOUNDARY_MAIN_BIBITEMS.json',bibitems)
tome=(R/'TOME.tex').read_text()
anchor='\\input{chapters/11_fixed_boundary_restricted.tex}\n'
assert tome.count(anchor)==1
(R/'TOME.tex').write_text(tome.replace(anchor,anchor+'\\input{chapters/11_fixed_boundary_general.tex}\n'))

_,rows=read_rows(R/'records/ADJUDICATIONS.tsv')
adjudications={x['row_id']:x for x in rows if x['row_id'] in IDS}
assert set(adjudications)==set(IDS)
for x in adjudications.values():
    assert sha(R/x['proof_record'])==x['proof_sha256']
    assert sha(R/x['comparison_record'])==x['comparison_sha256']
raw=[]
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
    for n,row in enumerate(csv.DictReader(f,delimiter='\t'),2):
        if row['eid'] in IDS:
            payload=json.loads(row['text'].rstrip().removesuffix(','))
            raw.append({'index_line':n,'row':row,'parsed_complete':True,
              'text_sha256':hashlib.sha256(row['text'].encode()).hexdigest()})
assert len(raw)==3
dump(C/'UNIT_MANIFEST_FIXED_BOUNDARY_MAIN.json',[
 [label,CHAPTER.name,[adjudications[rid]['cluster']],[rid]] for rid,label in zip(IDS,LABELS)])

human_components=json.loads(Path(cfg['human_components_path']).read_text())
extra=json.loads((C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json').read_text())
assert not(set(human_components)&set(extra['sources']))
extra['sources'].update(human_components);dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra)
fields,current_human=read_rows(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not(set(IDS)&{x['row_id'] for x in current_human})
_,old_human=read_rows(R/'records/HUMAN_ENTRY_CENSUS.tsv')
old_human={x['row_id']:x for x in old_human if x['row_id'] in IDS}
pattern=re.compile(r'\\begin\{(theorem|corollary)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(book)}
for rid,label in zip(IDS,LABELS):
    row=dict(old_human[rid]);assert row['whole_entry_tier']=='a'
    row.update({'placement_status':'Exact inherited human statement and new full source-aware proof integrated; no whole-volume completion',
      'checked_scope':statements[label],
      'human_source_keys':'; '.join(human_components),
      'human_exact_locations':json.dumps({k:v['locator'] for k,v in human_components.items()},ensure_ascii=False),
      'human_component_tiers':json.dumps(human_components,ensure_ascii=False),
      'evidence':row['evidence']+'; records/C2_INTEGRATION/FIXED_BOUNDARY_MAIN_EXACT_BINDINGS.json; records/C2_INTEGRATION/FIXED_BOUNDARY_MAIN_A_DISTINCT_REVIEW.md',
      'original_reader':row['original_reader']+'; current exact integration '+WHO,
      'printed_label':label})
    current_human.append(row)
write_rows(C/'C2_HUMAN_ENTRY_CENSUS.tsv',fields,current_human)

dump(C/'FIXED_BOUNDARY_MAIN_EXACT_BINDINGS.json',{
 'at':NOW,'who':WHO,'mathematical_verdict':cfg['mathematical_verdict'],
 'new_expected_census':[306,156],'preintegration_census':[303,153],
 'prior_exact_pdf_pair':prior_pair,'prior_pair_visual_receipt':cfg['prior_visual_receipt'],
 'occurrences':IDS,'labels':LABELS,'raw_complete_index_rows':raw,
 'unchanged_historical_adjudications':list(adjudications.values()),
 'unchanged_historical_human_placements':list(old_human.values()),
 'frozen_body_sha256':hashlib.sha256(source.encode()).hexdigest(),
 'book_sha256':sha(CHAPTER),'complete_original_proofs_preserved':preserved,
 'additional_proof_count':len(book_proofs)-len(frozen_proofs),
 'independent_phase':'The 07:58:53 FINAL remained partial for the broad main and is unchanged. Full main proof learned only after target exposure; source-aware credit only.',
 'readiness':'New full book build, geometry and all-page visual review pending.',
 'scope_exclusions':['algebraic spaces','mixed-characteristic local theorem','finite presentation of full original-boundary group','finite generation of deletion kernels'],
 'checks':cfg['required_reviews']})
events=cfg['actual_events']
for e in events:
    assert 'TOME_I_A' in e['who']
    e.setdefault('statement_id',LABELS[0]);e.setdefault('linked_statement_ids',';'.join(LABELS))
write_rows(C/'FIXED_BOUNDARY_MAIN_CHECK_EVENTS.tsv',
 ['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
print(json.dumps({'at':NOW,'chapter_bytes':CHAPTER.stat().st_size,'chapter_sha256':sha(CHAPTER),
 'old_proofs_preserved':len(frozen_proofs),'new_proofs':len(book_proofs)-len(frozen_proofs),
 'added_occurrences':3,'added_units':3,'new_current_events':len(events),'files_copied':len(copied),
 'build_and_visual':'pending for changed source state'}))
