"""Integrate five fully reviewed results, without deciding an existence gate."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil, subprocess, sys

B = Path(__file__).resolve().parents[1]
W = Path('/workspace/scratch/09f3b1492ff9/work')
N = W/'supplementary/nul'
F = W/'localizers_next'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
RECEIPT = B/'records/FREE_FIBRE_FINITE_LOOPS_INTEGRATION.json'
assert not RECEIPT.exists(), 'One-shot integration already executed'

def readtab(p):
    with p.open(newline='') as h:
        return list(csv.DictReader(h, delimiter='\t'))

def writetab(p, rows):
    with p.open('w', newline='') as h:
        z = csv.DictWriter(h, fieldnames=list(rows[0]), delimiter='\t')
        z.writeheader(); z.writerows(rows)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

assert len(readtab(B/'SOURCE_TIERS.tsv')) == 116
assert (F/'ROOT_FREE_ADJOINT_REVIEW.md').exists()
assert (N/'ROOT_FINITE_LOOP_REVIEW.md').exists()
packets = [
    (F/'free_adjoint_homotopy_fibre_section_v2.tex', 'free_adjoint_homotopy_fibre', 4, 17,
     '18a0e2ac8e52549c645a321242c29828d57f64dc06effbdb7b686c7b4dd3b031'),
    (N/'FINITE_LOOP_STRICTNESS_TESTS.tex', 'finite_loop_tests', 5, 39,
     '49c48eda5f39c4129905d5bccc2ef6b1f15fe449ba5357b30999a33082ba8d4a'),
]
reasons = {
 'lem:comma-precomposition-adjunction': 'The explicit unit and counit give the correctly oriented comma precomposition adjunction. Every generated base change is a nerve equivalence, so Cegarra’s theorem identifies the homotopy fibre.',
 'prop:free-adjoint-homotopy-fibre': 'The canonical double comparison is proved locally equivalent under the specified strict base embedding. The cocartesian mate calculation gives the ordinary equivalence over the base, then Cegarra gives the homotopy-fibre sequence. The rectangular-band equivalence remains undecided.',
 'prop:hspace-desuspends-nullification-test': 'The ordinary nullification retains connectivity, primary homology and the H-space structure. Bousfield’s full-component Key Lemma descends the mapping-space vanishing one suspension at a time until the identity is null.',
 'lem:countable-nullification-continuum-bound': 'The explicit transfinite cone construction has at most the continuum many cells. Compact-cell containment and regularity of the first uncountable ordinal force every map from a suspended countable generator to vanish; no countable-output or continuum-hypothesis assertion is made.',
 'prop:finite-loop-primary-chain-tests': 'Minimal reversible classes and the chain recurrence give the exact vanishing equivalences. The localization-loop comparison gives actual finite deloopings; the stable class, continuum bound and non-polyGEM and non-infinite-loop exclusions are proved. No test value is proved nonzero.'
}
sources = {
 'lem:comma-precomposition-adjunction': ('Cegarra', 'Cegarra2010Fibres', 'arXiv v3 pp.11–22: comma convention, Lemma 3.1, Theorem 3.2 and full local proof', 'free_fibre'),
 'prop:free-adjoint-homotopy-fibre': ('Dawson;Paré;Pronk;Clarke;Scherer;Zeilberger;Cegarra', 'DawsonParePronk2003;ClarkeSchererZeilberger2026;Cegarra2010Fibres', 'DPP author preprint Definitions 1–2 pp.11–12, Theorem 2 pp.19–22, Section 4 pp.22–25; CSZ arXiv v3 Section 2.2 pp.24–28 and Section 2.5 pp.31–32; Cegarra Theorem 3.2 pp.13–22', 'free_fibre'),
 'prop:hspace-desuspends-nullification-test': ('Bousfield', 'Bousfield1996ULP', 'Theorem 1.1 and cone construction p.34; Key Lemma 1.6 and complete proof p.35; proof of Theorem 1.7 p.35', 'finite_loops'),
 'lem:countable-nullification-continuum-bound': ('Bousfield;Hatcher', 'Bousfield1996ULP;Hatcher2002', 'Bousfield cone construction following Theorem 1.1 p.34; Hatcher Proposition A.1 and full proof p.520', 'finite_loops'),
 'prop:finite-loop-primary-chain-tests': ('Bousfield;Farjoun;Hatcher', 'Bousfield1997;DrorFarjounLFCSPreprint;HatcherSerreSS', 'Bousfield Theorem 5.2 and proof via Key Lemma 5.3 and Lemmas 5.4–5.5 pp.1330–1331, Lemma 8.13 and proof p.1341; Dror Farjoun Theorem B p.4 and Sections 2.1–2.3, 2.5 pp.6–8; Hatcher Theorem 1.7 and proof pp.14–17', 'finite_loops'),
}
facts, bodies = {}, {}
for p, stem, chapter, first, expected in packets:
    assert sha(p) == expected, p
    s = p.read_text(); s = s[s.index('\\section'):]
    if stem == 'finite_loop_tests':
        old = r'\cite[Theorem~5.2, p.~1330]{Bousfield1997}'
        assert old in s
        s = s.replace(old, old + '\n' + r'\cite[Theorem~B, p.~4, and proof in \S\S2.1--2.3 and 2.5, pp.~6--8]{DrorFarjounLFCSPreprint}', 1)
    else:
        old = 'the elementary relation is an instance of interchange, and changes in'
        assert old in s
        s = s.replace(old, r'the elementary relation is an instance of interchange' + '\n' + r'\cite[Definitions~1--2, pp.~11--12, and Theorem~2, pp.~19--22]{DawsonParePronk2003}, and changes in', 1)
    matches = list(re.finditer(r'\\begin\{(lemma|proposition)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', s, re.S))
    for i, m in enumerate(matches):
        kind, title, label, statement = m.groups()
        facts[label] = dict(kind=kind, title=title, statement=statement.strip(), chapter=chapter, number=f'{chapter}.{first+i}', stem=stem)
    bodies[stem] = s
assert set(facts) == set(reasons)

inventory = readtab(B/'INVENTORY.tsv')
original_status_before = {r['source_id']:r['status'] for r in inventory if r['source']=='index'}
for label, q in facts.items():
    row = {k:'' for k in inventory[0]}
    row.update(row_id='B-PRINTED-CH'+q['number'].replace('.', '-'), source='printed statement', source_id=label,
        kind=q['kind'], statement=q['statement'], place=f'Chapter {q["chapter"]}', printed_label=label,
        status='proved', checks='Complete distinct root proof and exact primary-source review '+NOW,
        credited_to='Named human inputs and inherited/current AI assembly separately credited in PROVENANCE.tsv',
        reason=reasons[label], processing_state='mathematically checked; production delta pending',
        source_title=q['title'], printed_components=label)
    inventory.append(row)
for stem, s in bodies.items():
    (B/'chapters'/f'{stem}.tex').write_text(s)
writetab(B/'INVENTORY.tsv', inventory)
assert original_status_before == {r['source_id']:r['status'] for r in inventory if r['source']=='index'}

provenance = readtab(B/'PROVENANCE.tsv')
assert list(provenance[0]) == ['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']
tiers = readtab(B/'SOURCE_TIERS.tsv')
events = readtab(B/'CHECK_EVENTS.tsv')
for label, q in facts.items():
    names, keys, locators, record = sources[label]
    review = 'records/'+record+'/ROOT_REVIEW.md'
    writer = 'alpoge_source_audit' if record=='free_fibre' else 'supplementary_nul_continuation'
    row = {k:'' for k in provenance[0]}
    row.update(statement=f'{q["kind"].capitalize()} {q["number"]} ({q["title"]}) [{label}]', role='uses', names=names,
        sources=keys, locators=locators,
        new_and_whose='Complete compound deduction by GPT-6 Astra (OpenAI), ChatGPT Pro mode; '+writer+'. Human results are inputs; no claim of priority. '+reasons[label],
        read='Root read the whole proof and the primary passages specified in '+review+'. No human expert or formal certificate is claimed.',
        checked_by=WHO+'; complete distinct proof review', checked_at=NOW)
    provenance.append(row)
    tiers.append(dict(zip(tiers[0], [label,'d','whole printed compound statement',
        'a: named human inputs directly inspected at the recorded loci',
        'Complete present deduction from known results; no exact whole human statement is asserted', review])))
    row = {k:'' for k in events[0]}
    row.update(statement_id=label, date=NOW, who=WHO, type='targeted proof check', outcome='PASS. '+reasons[label],
        original_statement_id='No whole original EID decided; the individual component crosswalk is retained in records/'+record)
    events.append(row)
for names, keys, loci, rec in [
    ('Dawson;Paré;Pronk;Clarke;Scherer;Zeilberger;Cegarra', 'DawsonParePronk2003;ClarkeSchererZeilberger2026;Cegarra2010Fibres', 'Free adjoints, free fibrant double category, and comma homotopy fibre at the statement-specific loci', 'free_fibre'),
    ('Bousfield;Farjoun;Hatcher', 'Bousfield1996ULP;Bousfield1997;DrorFarjounLFCSPreprint;Hatcher2002;HatcherSerreSS', 'Nullification, localization-loop comparison, compact-cell containment, and Serre-class comparison at the statement-specific loci', 'finite_loops')]:
    row={k:'' for k in provenance[0]}; row.update(statement='paper', role='rests_on', names=names, sources=keys,
        locators=loci, new_and_whose='Named human inputs to the current compound results. The existence questions remain unresolved.',
        read='Exact scope and actual readings in records/'+rec+'/ROOT_REVIEW.md', checked_by=WHO, checked_at=NOW)
    provenance.append(row)
writetab(B/'PROVENANCE.tsv', provenance)
writetab(B/'SOURCE_TIERS.tsv', tiers)
writetab(B/'CHECK_EVENTS.tsv', events)

for rec in ['free_fibre','finite_loops']:
    (B/'records'/rec).mkdir(parents=True, exist_ok=True)
free_names=['free_adjoint_homotopy_fibre_section.tex','free_adjoint_homotopy_fibre_section_v2.tex',
    'FREE_ADJOINT_HOMOTOPY_FIBRE.md','FREE_ADJOINT_HOMOTOPY_FIBRE_RECEIPT.json',
    'FREE_ADJOINT_UNDER_BASE_ADDENDUM.md','FREE_ADJOINT_V2_RECEIPT.json','ROOT_FREE_ADJOINT_REVIEW.md']
for name in free_names:
    p=F/name
    if p.exists(): shutil.copy2(p, B/'records/free_fibre'/name)
shutil.copy2(F/'ROOT_FREE_ADJOINT_REVIEW.md', B/'records/free_fibre/ROOT_REVIEW.md')
for p in N.iterdir():
    if p.is_file() and (p.name.startswith(('FINITE_LOOP_STRICTNESS_', 'LOOP_NULLIFICATION_PRIMARY_', 'INDEPENDENT_CARDINALITY_')) or p.name=='ROOT_FINITE_LOOP_REVIEW.md'):
        shutil.copy2(p, B/'records/finite_loops'/p.name)
shutil.copy2(N/'ROOT_FINITE_LOOP_REVIEW.md', B/'records/finite_loops/ROOT_REVIEW.md')

bib_path=B/'TOME_references.bib'; bib=bib_path.read_text()
new_bib=r'''
@article{DawsonParePronk2003,
 author={Dawson, Robert and Par\'e, Robert and Pronk, Dorette},
 title={Adjoining adjoints},
 journal={Advances in Mathematics}, volume={178}, number={1}, year={2003}, pages={99--140},
 doi={10.1016/S0001-8708(02)00068-3},
 url={https://www.sciencedirect.com/science/article/pii/S0001870802000683},
 note={The inspected version is the author preprint: Sections 1.2 and 4, Theorems 2 and 3. Its printed page numbers are used in the text, not the publisher pagination.},
 keywords={verified}
}
'''
farjoun=(N/'LOOP_NULLIFICATION_PRIMARY_REFERENCE.bib').read_text().rstrip()
assert farjoun.endswith('}')
farjoun=farjoun[:-1].rstrip()+',\n  keywords = {verified}\n}\n'
for block in [new_bib, farjoun]:
    key=re.search(r'@\w+\{([^,]+),',block)[1]
    assert not re.search(r'@\w+\{'+re.escape(key)+',',bib),key
    bib+='\n'+block.strip()+'\n'

verified_metadata = [
 dict(key='Yuan2022Semiadditive', path='/tmp/SERIES_BOOK_VI/nul_primary/Yuan_Semiadditive.pdf',
      sha256='e79bb868f57d7cdbeca8f301a9f00bef9cdc85b5a58162ca2721f07091ee6ee3',
      basis='Root title-page text, official arXiv v1 metadata (26 August 2022, 14 pages), and official OUP metadata for IMRN 2024(1), 675–697, DOI 10.1093/imrn/rnad044. The mathematical reading remains the recorded arXiv loci.'),
 dict(key='May1975Classifying', path='/tmp/SERIES_BOOK_VI/nul_primary/May1975_Classifying.pdf',
      sha256='b18faf5caba5efc4ed5c6c82adca636f5c5aa39deb635b86e3c5fdf4a21333bb',
      basis='Root actually viewed the scanned title page: J. Peter May, Memoirs AMS number 155, January 1975, Providence. This is a metadata check in addition to the separately recorded earlier proof-page readings.'),
 dict(key='BachmannElmanto2021Slices', path='/tmp/SERIES_BOOK_VI/nul_primary/Bachmann_Elmanto2021_Slices.pdf',
      sha256='7a53415ffd864a374d5c875e11c6fd2c3e15dfeb1e493cb8c991da0f82a4ecee',
      basis='Root read the published title-page text: Algebraic Geometry 8(5) (2021), 626–636, DOI 10.14231/AG-2021-019. Lemma 18, Corollary 19 and Proposition 20 were previously read at their exact loci.')
]
for item in verified_metadata:
    assert sha(Path(item['path']))==item['sha256']
    pat=r'(@\w+\{'+re.escape(item['key'])+r',.*?)(?=\n@|\Z)'
    m=re.search(pat,bib,re.S); assert m and 'keywords' not in m[0]
    block=m[0].rstrip(); assert block.endswith('}')
    block=block[:-1].rstrip()+',\n  keywords = {verified}\n}\n'
    bib=bib[:m.start()]+block+bib[m.end():]
bib_path.write_text(bib)
(B/'records/BIBLIOGRAPHIC_METADATA_20261210.json').write_text(json.dumps(dict(at_utc=NOW, reviewer=WHO,
    scope='Three missing verification markers supplied from actual metadata checks; this changes no mathematical status.',
    entries=verified_metadata, farjoun_limit='The author and title are verified from the primary text. No publication year is asserted; the source is explicitly undated. Its public text retrieval, not unavailable raw PDF bytes, is hashed in the reading receipt.'),ensure_ascii=False,indent=2)+'\n')

p=B/'TOME.tex'; text=p.read_text()
for anchor, addition in [('equivalence_transports','free_adjoint_homotopy_fibre'),('reconstruction_obstruction','finite_loop_tests')]:
    key=r'\input{chapters/'+anchor+'}'; assert key in text
    text=text.replace(key,key+'\n'+r'\input{chapters/'+addition+'}',1)
needle='These are the proved deductions and constructions supplied in this text.'
text=text.replace(needle,r'''Cegarra's fibre theorem and the free-adjoint constructions of
Dawson--Par\'e--Pronk and Clarke--Scherer--Zeilberger give the precise
comparison in Proposition~\ref{prop:free-adjoint-homotopy-fibre}.
Bousfield's nullification results and Dror Farjoun's loop comparison give
the finite-loop tests of Proposition~\ref{prop:finite-loop-primary-chain-tests};
their nonvanishing is not asserted.
'''+needle,1)
p.write_text(text)
p=B/'code/build_statement_status.py'; text=p.read_text()
j=text.index('\n"""',text.index('DECISIONS = r"""')+20)
text=text[:j]+''.join('\n'+label+'|o|'+reasons[label] for label in facts)+text[j:]
p.write_text(text)
subprocess.run([sys.executable,str(p)],check=True)
receipt=dict(at_utc=NOW, new_printed_statements=5, new_original_decisions=[], printed_total=121,
    inventory_rows=len(inventory), indexed_rows_with_current_status=sum(bool(x) for x in original_status_before.values()),
    chapter_counts=[18,17,27,18,41], production_status='pending build and actual visual review',
    source_hashes={str(p):h for p,_,_,_,h in packets},
    adaptations=['Added the directly read Dror Farjoun proof citation to the loop comparison.',
                 'Added the directly read DPP fence-relation locators.',
                 'Added two verified bibliographic records, with the Farjoun publication date explicitly undated.',
                 'Filled three bibliography verification markers from completed primary metadata checks.'],
    movement='No original inventory-row status change, whole chapter admission, or strict reduction of an existence gate is claimed by this integration alone.')
RECEIPT.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
