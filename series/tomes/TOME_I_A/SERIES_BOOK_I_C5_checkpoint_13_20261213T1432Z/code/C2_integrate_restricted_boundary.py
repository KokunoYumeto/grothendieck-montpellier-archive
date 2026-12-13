"""One-time, exact-scope integration of the two inherited restricted compounds.

Historical adjudication/source records are immutable.  This is an integration
receipt generator, not a mathematical proof certificate or a new blind proof.
"""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re, shutil, zipfile

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
S = Path('/tmp/series_book_i_c2/fresh_full_boundary_r2/restricted_derivative')
D = C / 'FRESH_BOUNDARY_RESTRICTED_FINAL'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
IDS = ['E:RESEARCH_SA12:D:fixed-boundary-positive',
       'E:RESEARCH_SA12:D:fixed-boundary-small']
LABELS = ['c2boundary:positive', 'c2boundary:small']
CHAPTER = R / 'chapters/11_fixed_boundary_restricted.tex'
assert not CHAPTER.exists(), 'This is a recorded one-time integration.'

def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()

def read_rows(p):
    with p.open(newline='') as f:
        rd = csv.DictReader(f, delimiter='\t')
        return rd.fieldnames, list(rd)

def write_rows(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def dump(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

assert sha(S/'c2boundary_full_section.tex') == 'e8fb43f1cae83f044e0778e3b0f4d4c575c0e5443737bcb861475ab72c09044e'
assert sha(S/'READ_ONLY_SEAL.json') == '1a11e94da64c53e827e8de8bd9a68e6924e0abf872d095ff0c9515955362c81e'
assert sha(S/'restricted_boundary_authored_package.zip') == '590414012bf98e236192910dc948ee59d5f45b3b514317bafd981f8314f228c2'
assert sha(C/'FRESH_FULL_BOUNDARY_SEALED/FINAL.md') == '72fca30098be391ef35928f87a17567a8a134bc3a4922a60b30aaa195209dfac'
assert sha(C/'FIXED_BOUNDARY_RESTRICTED_ROOT_DISTINCT_REVIEW.md') == '469be2f110820973eb9fa597b5185da47c2d5f5845d6bc3ac99656bd54f1a1c9'
assert sha(C/'FIXED_BOUNDARY_RESTRICTED_A_DISTINCT_REVIEW.md') == '1a0f5d457a32144799c5679636d055a1ce1eeeda3c00956a3737c50dd093b341'

before = json.loads((C/'CURRENT_STATE.json').read_text())
assert (before['printed_occurrences'], before['printed_units']) == (301,151)
prior_pair = {f: sha(R/f) for f in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']}
assert prior_pair == {
    'TOME.pdf':'61a8c6958ad76af1dd606c052044ef3e4b3bd17a01323d2487f7ab4f43204dbc',
    'TOME_WITH_HIS_TEXT.pdf':'371fb2232da92eec557dee4a5954e0fd76fdc4c5845b06bce11f0b92d8e99eaa'}

inv = json.loads((S/'DELIVERABLE_INVENTORY.json').read_text())
assert not inv['external_primary_source_bodies'] and not inv['original_target_source_copies']
D.mkdir(exist_ok=False)
copied = []
with zipfile.ZipFile(S/'restricted_boundary_authored_package.zip') as z:
    assert set(z.namelist()) == set(inv['formal_final_files'])
    for name in inv['formal_final_files']:
        assert '/' not in name and '\\' not in name
        src = S/name
        assert z.read(name) == src.read_bytes()
        shutil.copy2(src, D/name)
        (D/name).chmod(0o444)
        copied.append({'path':name, 'bytes':src.stat().st_size, 'sha256':sha(src)})
dump(D/'A_COPY_RECEIPT.json', {'at':NOW, 'who':WHO, 'files':copied,
    'external_primary_source_bodies':False, 'full_target_copies':False,
    'source_archive_sha256':sha(S/'restricted_boundary_authored_package.zip')})

source = (S/'c2boundary_full_section.tex').read_text()
book = source
production = '''This is a source-aware derivative of the two restricted assertions with
occurrence identifiers
\\begin{quote}\\small\\ttfamily
E:RESEARCH\\_SA12:D:fixed-boundary-positive\\par
E:RESEARCH\\_SA12:D:fixed-boundary-small
\\end{quote}
The exact comparison and access chronology are recorded separately.
Every theorem in this supplement has its displayed hypotheses. In
particular, no finite-generation theorem for an arbitrary original-boundary
quotient on a normal proper scheme is asserted here.

'''
assert production in book
book = book.replace(production, '')
book = book.replace('Original-boundary quotients: conventions and exact scope',
                    'Original-boundary quotients and positive cases')
book = book.replace('A scheme in this supplement', 'A scheme in this section')
book = book.replace('\\textbf{Method retained from the source.}', '\\textbf{Method.}')
book = book.replace('Normal crossings: valuation comparison and the source route',
                    'Normal crossings: valuation comparison')
book = book.replace('Source proof of clause~', 'Proof of clause~')
book = book.replace('The source method uses valuation-delta weak approximation,',
                    'The first method uses valuation-delta weak approximation,')
book = book.replace('Source method for the smallness part of Theorem~',
                    'First proof of the smallness part of Theorem~')
book = book.replace('The index argument retained from the source', 'The index argument')
book = book.replace('''Only the normal case of this lemma is needed in the two smallness
reductions below. This formulation avoids changing the scope of
either registered original-boundary assertion.''',
'''Only the normal case of this lemma is needed in the two smallness
reductions below.''')
key_map = {'SGA1':'c2covers:SGA1', 'Orgogozo2003':'c2finite:Orgogozo',
           'StacksDTame':'Stacks', 'C2BoundaryFL':'c2boundary:FultonLazarsfeld',
           'ILOXXID':'c2boundary:GabberPublished',
           'C2BoundaryGabberDraft':'c2boundary:GabberDraft',
           'AHLS2026':'c2boundary:AHLS', 'SteinWeakD':'c2boundary:Stein',
           'Rydh2010':'c2boundary:Rydh'}
for old,new in key_map.items():
    book = book.replace('{'+old+'}', '{'+new+'}')
CHAPTER.write_text(book)
(C/'FIXED_BOUNDARY_BOOK_EDITORIAL_DIFF.patch').write_text(''.join(
    difflib.unified_diff(source.splitlines(True),book.splitlines(True),
        fromfile='frozen/c2boundary_full_section.tex',
        tofile='chapters/11_fixed_boundary_restricted.tex')))

frozen_proofs = re.findall(r'\\begin\{proof\}(?:\[[^\n]*\])?(.*?)\\end\{proof\}',source,re.S)
book_proofs = re.findall(r'\\begin\{proof\}(?:\[[^\n]*\])?(.*?)\\end\{proof\}',book,re.S)
assert len(frozen_proofs)==len(book_proofs)==13
for old,new in zip(frozen_proofs,book_proofs):
    for a,b in key_map.items():old=old.replace('{'+a+'}','{'+b+'}')
    assert old==new, 'Every complete proof body must remain byte-identical modulo citation keys.'

bibtext = (S/'c2boundary_bibliography.tex').read_text()
bibitems = {}
for m in re.finditer(r'\\bibitem\{([^}]+)\}.*?(?=\\bibitem|\\end\{thebibliography\})',bibtext,re.S):
    key=m[1]
    if key in ['SGA1','Orgogozo2003','StacksDTame']:continue
    body=m.group().strip().replace('{'+key+'}', '{'+key_map[key]+'}')
    body=body.replace('Published locators used by the source:', 'Published locators:')
    bibitems[key_map[key]]=body
bib=(R/'TOME_BIBLIOGRAPHY.tex').read_text()
for k,v in bibitems.items():
    assert '\\bibitem{'+k+'}' not in bib
    bib=bib.replace('\\end{thebibliography}',v+'\n\n\\end{thebibliography}')
(R/'TOME_BIBLIOGRAPHY.tex').write_text(bib)
dump(C/'FIXED_BOUNDARY_BIBITEMS.json',bibitems)

tome=(R/'TOME.tex').read_text(); anchor='\\input{chapters/11_finite_covers_additional.tex}\n'
assert anchor in tome
tome=tome.replace(anchor,anchor+'\\input{chapters/11_fixed_boundary_restricted.tex}\n')
(R/'TOME.tex').write_text(tome)

_,adjrows=read_rows(R/'records/ADJUDICATIONS.tsv'); adj={x['row_id']:x for x in adjrows if x['row_id'] in IDS}
assert len(adj)==2
for row in adj.values():
    assert sha(R/row['proof_record'])==row['proof_sha256']
    assert sha(R/row['comparison_record'])==row['comparison_sha256']
raw=[]
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open(newline='') as f:
    for line,row in enumerate(csv.DictReader(f,delimiter='\t'),2):
        if row['eid'] in IDS:
            raw.append({'index_record':line,'row':row,'statement_sha256':hashlib.sha256(row['text'].encode()).hexdigest()})
assert {x['statement_sha256'] for x in raw}=={
    '1a20aee89f6cb3b34d7e2ebf6f2a76ef8001071362a29c2b988d320c5347b418',
    'fa1f5f04b39e22e5c4c7ae49e01b62bce031f6989d5f3b3897407daa0a4bf936'}
_,variants=read_rows(R/'records/HUMAN_FIXED_BOUNDARY_ENTRY_MAP.tsv')
variants=[x for x in variants if x['eid'] in IDS]
target=Path('/tmp/series_book_i_c2/recovery/selected_sources/41e6450da399__paper_D.tex')
assert sha(target)=='41e6450da399adac4925b8f03f77fd76b9f7853ad38c218db228e3dc47acaaa5'
targetlines=target.read_text().splitlines(True)
targetspans=[]
for a,b in [(5,83),(3461,3549)]:
    bb=''.join(targetlines[a-1:b]).encode()
    targetspans.append({'lines':[a,b],'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()})

pattern=re.compile(r'\\begin\{theorem\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{theorem\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(book)}
assert set(LABELS)<=set(statements)
dump(C/'UNIT_MANIFEST_FIXED_BOUNDARY_RESTRICTED.json',[
    [lab,CHAPTER.name,[adj[rid]['cluster']],[rid]] for rid,lab in zip(IDS,LABELS)])

source_components={
 'C2BoundarySGA1':{
  'tier':'a','full_source':'Alexander Grothendieck and collaborators; Exposé XIII by Michèle Raynaud after unpublished notes of Alexander Grothendieck, Revêtements étales et groupe fondamental (SGA1), recomposed annotated edition, arXiv:math/0206203.',
  'locator':'IX4.12,5.2; X2.9–2.11,3.1–3.3; XIII §0,2.12,5.2,6.2.',
  'actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_full_boundary and /root/fresh_full_boundary/restricted_derivative; TOME_I_A',
  'actual_scope_read':'Exact statements and bounded proof passages, with XIII6.1–6.2 and Kummer proof inspected; full limits in FRESH_FULL_BOUNDARY_SEALED/SOURCE_LOG_R2.md and FRESH_BOUNDARY_RESTRICTED_FINAL/DERIVATIVE_SOURCE_LOG.md.',
  'access_boundary':'Earlier source reads retain their actual dates. No entire SGA1 rereading, no recursive prerequisite completion, and no reliance on the mislabeled SGA4.txt.'},
 'C2BoundaryFultonLazarsfeld':{
  'tier':'a','full_source':'William Fulton and Robert Lazarsfeld, Connectivity and its applications in algebraic geometry, author-hosted notes.',
  'locator':'§0.1/0.4 and Theorem2.1(A), complete proof, printed pp37–38; https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Lazarsfeld.Connectedness.Notes.pdf',
  'actual_reader':WHO+'; prior separate reader /root/fresh_full_boundary',
  'actual_scope_read':'Current primary PDF: irreducible-variety/arbitrary-algebraically-closed-field conventions and entire 2.1(A) statement/proof read; no Cohen–Macaulay hypothesis.',
  'access_boundary':'Actual bounded primary reading in this post-CP05 review; no complete67-page source read claimed.'},
 'C2BoundaryOrgogozo':{
  'tier':'a','full_source':'Fabrice Orgogozo, Altérations et groupe fondamental premier à p, Bulletin SMF131(2003),123–147.',
  'locator':'Theorem4.11 and complete printed proof, p143; https://www.numdam.org/article/BSMF_2003__131_1_123_0.pdf',
  'actual_reader':WHO+'; earlier distinct readers /root and /root/fresh_full_boundary',
  'actual_scope_read':'Exact characteristic exponent p≥1 statement and full short printed proof read directly again; p=1 includes characteristic zero.',
  'access_boundary':'The alterations/Lefschetz prerequisites cited by the short proof were not recursively reread. Old contrary review is preserved with a separate correction.'},
 'C2BoundaryGabberDraft':{
  'tier':'a','full_source':'Frédéric Déglise, Le théorème de finitude pour les coefficients non abéliens, ExposéXXI in Illusie–Laszlo–Orgogozo, archived human-primary draft arXiv:1207.3648v1.',
  'locator':'Theorems1.1–1.4, printed389; Lemma3.4(ii) and complete twisting/proper-composition proof, printed394–395.',
  'actual_reader':WHO+'; separate original reader /root/fresh_full_boundary; derivative reader /root/fresh_full_boundary/restricted_derivative',
  'actual_scope_read':'A current reviewer read the complete displayed theorem statements/introduction and Lemma3.4 proof. The independent worker additionally read the degree-dependent surface/ultraproduct argument as recorded in PROGRESS_R5_GABBER_AUDIT.md.',
  'access_boundary':'No prime-invertibility condition is imported into1.3; normality is retained. The draft numbering is not equated silently to published numbering.'},
 'C2BoundaryGabberPublished':{
  'tier':'b','full_source':'Frédéric Déglise, published ExposéXXI, Astérisque363–364(2014),529–553.',
  'locator':'Published Theorem1.3 and Lemma3.2.1(ii) are the target-cited locators; https://www.numdam.org/item/AST_2014__363-364__529_0/',
  'actual_reader':WHO+'; derivative reader /root/fresh_full_boundary/restricted_derivative',
  'actual_scope_read':'Official bibliographic metadata only directly read; mathematical argument checked in the separately identified primary archived draft.',
  'access_boundary':'Published PDF endpoint unavailable in derivative audit. No direct published-proof read claimed.'},
 'C2BoundaryAHLS':{
  'tier':'a','full_source':'Piotr Achinger, Katharina Hübner, Marcin Lara and Jakob Stix, Tame fundamental groups of rigid spaces, arXiv:2608.12601v1.',
  'locator':'Proposition2.2.3 and Theorem2.6.1; https://arxiv.org/html/2608.12601v1',
  'actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_full_boundary; TOME_I_A',
  'actual_scope_read':'Definitions2.2.1–2, full2.2.3 proof, bounded scheme descent passages and full2.6.1 proof; exact list in SOURCE_LOG_R3.md.',
  'access_boundary':'All-valuation theorem only after regular normal-crossings comparison. No whole rigid/logarithmic portion reading.'},
 'C2BoundaryStein':{
  'tier':'a','full_source':'William Stein, Algebraic Number Theory, a Computational Approach,14November2012.',
  'locator':'Theorem14.3.1; https://wstein.org/books/ant/ant.pdf',
  'actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_full_boundary/restricted_derivative; TOME_I_A',
  'actual_scope_read':'Title/date, arbitrary-field inequivalent-valuation density statement and accompanying proof actually read.',
  'access_boundary':'Bounded primary passage; not the entire book.'},
 'C2BoundaryStacksAbhyankar':{
  'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.',
  'locator':'Tags0BRM and0EYG; https://stacks.math.columbia.edu/tag/0BRM ; https://stacks.math.columbia.edu/tag/0EYG',
  'actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_full_boundary/restricted_derivative; TOME_I_A',
  'actual_scope_read':'Exact DVR statement/proof and regular-divisor statement/local Kummer proof passages through the finite root algebra.',
  'access_boundary':'Residue separability and regular-base hypotheses retained. No arbitrary singular-boundary extension.'},
 'C2BoundaryRydh':{
  'tier':'a','full_source':'David Rydh, Submersions and effective descent of étale morphisms, Bulletin SMF138(2010),181–230.',
  'locator':'Theorem5.19(ii); https://davidrydh.se/papers/submersion20100305.pdf',
  'actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_full_boundary/restricted_derivative; TOME_I_A',
  'actual_scope_read':'Exact theorem statement and publication identity read: universally closed surjective finite-presentation morphisms give effective descent.',
  'access_boundary':'Whole article/proof not reread by derivative worker. Same required finite-proper descent input is independently sourced in the read SGA1 IX4.12 passage.'}}

# Original human question/statement credit remains, with its inherited reader/date.
_,old_sources=read_rows(R/'records/HUMAN_FIXED_BOUNDARY_SOURCES.tsv')
g=next(x for x in old_sources if x['source_key']=='Groth_C29_61_64_68')
source_components['C2BoundaryGrothOrigin']={
 'tier':'a','full_source':g['authors']+', '+g['title']+'.',
 'locator':g['exact_locator'],'actual_reader':g['who'],
 'actual_scope_read':g['scope_actually_read'],
 'access_boundary':'Original recorded date '+g['recorded_at']+'. '+g['edition_or_scope_caveat']+' Historical broader statement credit only; no full broad-main proof imported.'}
extra=json.loads((C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json').read_text())
assert not (set(extra['sources']) & set(source_components))
extra['sources'].update(source_components);dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra)
fields,rows=read_rows(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not (set(IDS)&{x['row_id'] for x in rows})
_,old_human=read_rows(R/'records/HUMAN_ENTRY_CENSUS.tsv');old_human=[x for x in old_human if x['row_id'] in IDS]
for rid,lab in zip(IDS,LABELS):
    keys = (['C2BoundaryGrothOrigin','C2BoundarySGA1','C2BoundaryFultonLazarsfeld','C2BoundaryOrgogozo','C2BoundaryAHLS']
      if lab.endswith(':positive') else
      ['C2BoundaryGrothOrigin','C2BoundarySGA1','C2BoundaryOrgogozo','C2BoundaryGabberDraft','C2BoundaryGabberPublished','C2BoundaryStein','C2BoundaryStacksAbhyankar','C2BoundaryRydh'])
    comps={k:source_components[k] for k in keys}
    rows.append({'row_id':rid,'whole_entry_tier':'d',
       'placement_status':'Inherited exact occurrence integrated after fresh restricted main reconstruction and distinct complete proof reviews',
       'checked_scope':statements[lab],'human_source_keys':'; '.join(keys),
       'human_exact_locations':json.dumps({k:v['locator'] for k,v in comps.items()},ensure_ascii=False),
       'human_component_tiers':json.dumps(comps,ensure_ascii=False),
       'whole_statement_search':'Inherited compound tier(d) retained. Exact human component statements and source methods are identified; no exhaustive priority search or broader-main proof claim.',
       'evidence':'records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_EXACT_BINDINGS.json; records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_DERIVATIVE_REVIEW.md; records/C2_INTEGRATION/FRESH_BOUNDARY_RESTRICTED_FINAL/DERIVATIVE_SOURCE_LOG.md',
       'original_reader':WHO+'; original human-reader dates and distinct worker scopes retained in components',
       'root_approval_record':'records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_ROOT_DISTINCT_REVIEW.md; records/APPROVED_FIXED_BOUNDARY_HUMAN_PLACEMENTS_01.json',
       'printed_label':lab})
write_rows(C/'C2_HUMAN_ENTRY_CENSUS.tsv',fields,rows)

bindings={'at':NOW,'who':WHO,'status':'mathematical integration PASS; new full build/visual gates pending',
 'cp05_snapshot_unchanged':{'census':[301,151],'pdf_sha256':prior_pair,'visual_receipt':'visual_aggregate_20261211T0815Z/ALL_PAGE_FINAL_OBSERVER_REVIEW.json'},
 'new_expected_census':[303,153], 'occurrences':IDS,'printed_labels':LABELS,
 'exact_original_index_rows':raw,'exact_old_human_variant_records':variants,
 'historical_adjudications_unchanged':list(adj.values()),'historical_human_census_unchanged':old_human,
 'current_source_path_external':str(target),'current_source_sha256':sha(target),'actual_full_target_proof_reads':targetspans,
 'integration_variant_note':'The integration variant raw carrier is absent from the restored completion input; its exact full statement and hash are retained in immutable HUMAN_FIXED_BOUNDARY_ENTRY_MAP.tsv. It is not counted twice and no fresh raw-carrier read is asserted.',
 'frozen_derivative_sha256':sha(S/'c2boundary_full_section.tex'),'book_derivative_sha256':sha(CHAPTER),
 'all_13_proof_bodies_equal_modulo_citation_keys':True,'bibliography_key_map':key_map,
 'general_main_three_occurrences_admitted':False,'current_scope_correction':'Regular nonprojective schemes with arbitrary non-normal-crossings boundary remain within the unresolved general main scope.',
 'original_broader_citation_error':'Orgogozo4.11 includes characteristic exponent1; immutable older review correction remains separately recorded.'}
dump(C/'FIXED_BOUNDARY_RESTRICTED_EXACT_BINDINGS.json',bindings)

review='''# Distinct full derivative review and exact integration: restricted boundary

Reviewer: '''+WHO+'''
Recorded at actual UTC: '''+NOW+'''

## Actual reading

The reviewer displayed and read all831 lines of the frozen36,730-byte
`c2boundary_full_section.tex`, SHA256
`e8fb43f1cae83f044e0778e3b0f4d4c575c0e5443737bcb861475ab72c09044e`.
The first returned read was clocked08:26:51.641739UTC; the derivative worker
acknowledged the completed review at08:28:05.364515UTC. An earlier oversized
attempt was truncated and is not counted. All needed chunks were reopened.
The subsequent reading covered the complete frozen comparison/source log,
the exact original source's positive proof1–83 and smallness3461–3549,
and both original index statements. Current original statement hashes match
the immutable old occurrence map. The integration-variant carrier is not
present locally; its preserved exact statement/hash remains honestly inherited.

## Mathematical verdict

PASS only the two exact registered compounds. The generic-parameter curve
argument and the fixed curve over the original field both remain. For the
second, the curve is fixed before the covering; Fulton–Lazarsfeld gives
connectedness, and the local Kummer model makes the finite pullback regular.
Thus puncturing preserves connectedness and gives a uniform tame-curve bound.
Characteristic zero uses Orgogozo with exponent1. The regular normal-crossings
case retains both the all-valuation comparison route and the projective
modification route. Regular codimension-two purity is not broadened to a
singular base. Finite normalization and proper descent prove the possibly
nonnormal/nonreduced projective consequence componentwise, without asserting
an unchanged numerical generator bound.

Both codimension-two smallness methods remain in full: proper nonabelian
composition with twisted fibers, and the1-constructible torsor stack with its
inner automorphism sheaves. Both global methods remain: weak-approximation
valuation-delta Kummer data with finite proper-descent fibers, and arbitrary
uniformizers with extension to the entire regular locus and restrictions to
one open subgroup for each fixed finite target. The proof never treats
pullback as injective. Dense-open restriction injectivity is used only on a
normal base where generic isomorphisms extend.

The open-subgroup index and induced-wreath arguments are both complete.
For each fixed open subgroup, Orgogozo yields one bound for all primes other
than the characteristic; smallness supplies the finite pro-p Frattini rank.
Coordinatewise generators then generate every finite nilpotent quotient by
the coprimality of Sylow orders. This is not a finite-generation proof for
the arbitrary original-boundary group itself.

## Sources and chronology

Primary sources actually reopened in this post-CP05 review: Fulton–Lazarsfeld
§0.1/0.4 and full Theorem2.1(A) proof; Orgogozo4.11 and its full short proof;
the original Gabber draft ExposéXXI1.1–1.4/introduction and complete3.4
proper-composition proof. The official published Déglise page was metadata
only. Exact URLs and limits are in the current component catalogue. The
remaining human readings retain the separate worker's actual identity and
scope, not a fictitious repeat reading here. No reliance on mislabeledSGA4.txt.

The distinct sealed main reconstruction, root review, and A review of FINAL
already have their own dates and immutable evidence. This derivative review
is source-aware, and it receives no new blind-reconstruction credit.

## Editorial and integration changes

All13 complete proof bodies are byte-identical to the frozen derivative
modulo citation-key normalization. Only production metadata, occurrence IDs,
working labels such as source-method, and the section title were edited.
The original frozen files, their entire authored package, and the actual
editorial unified diff are preserved. Six new bibliography entries are added;
SGA1, Orgogozo, and Stacks citations reuse existing entries. The two old
approved statuses and their original578-event ledger dates are untouched.

No auxiliary lemma becomes a separately admitted occurrence. The expected
post-integration census303/153 follows only from the two exact old IDs.
The CP05 census301/151 and its exact210/213-page PDF/visual receipts remain
historical. This record claims no new whole-PDF build, geometry or visual pass.
The three inherited general-boundary occurrences remain unprinted.
'''
(C/'FIXED_BOUNDARY_RESTRICTED_DERIVATIVE_REVIEW.md').write_text(review)
dump(C/'FIXED_BOUNDARY_RESTRICTED_DERIVATIVE_REVIEW.receipt.json',{
 'at':NOW,'who':WHO,'review_sha256':sha(C/'FIXED_BOUNDARY_RESTRICTED_DERIVATIVE_REVIEW.md'),
 'chapter_sha256':sha(CHAPTER),'verdict':'PASS exact two restricted compounds',
 'independent':False,'proof_count':13,'broad_main_admission':False})

ef=['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids']
common={'statement_id':LABELS[0],'outcome':'PASS exact two restricted compounds only',
 'linked_statement_ids':';'.join(LABELS),
 'scope':'Five positive clauses; original-divisor smallness and every-open pronilpotent finite generation. General proper finite generation remains unresolved.'}
events=[]
for date,person,kind,evidence,independence in [
 ('2026-12-11T07:58:53+00:00','/root/fresh_full_boundary','independent restricted main reconstruction',
  'records/C2_INTEGRATION/FRESH_FULL_BOUNDARY_SEALED/FINAL.md; records/C2_INTEGRATION/FRESH_FULL_BOUNDARY_SEALED/FINAL.seal.txt',
  'FINAL sealed before target-proof release; actual incidental post-INITIAL search-snippet exposure and lost/reconstructed packet boundary remain in SOURCE_LOG and seal. Broad main stayed partial.'),
 ('2026-12-11T08:11:03.209046+00:00','/root','distinct complete mathematical review',
  'records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_ROOT_DISTINCT_REVIEW.md',
  'Source-aware distinct review, not a new blind proof.'),
 ('2026-12-11T08:20:52.561426+00:00','/root/integrate_tome_a','distinct complete FINAL review',
  'records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_A_DISTINCT_REVIEW.md',
  'Source-aware read of complete independent FINAL, recorded before this derivative integration.'),
 ('2026-12-11T08:28:43.322810+00:00','/root/fresh_full_boundary/restricted_derivative','full source-aware derivative comparison',
  'records/C2_INTEGRATION/FRESH_BOUNDARY_RESTRICTED_FINAL/SOURCE_COMPARISON.md; records/C2_INTEGRATION/FRESH_BOUNDARY_RESTRICTED_FINAL/READ_ONLY_SEAL.json',
  'Target proofs seen after independent phase; derivative comparison and additional primary checks only.'),
 (NOW,'/root/integrate_tome_a','distinct complete derivative and exact occurrence check',
  'records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_DERIVATIVE_REVIEW.md; records/C2_INTEGRATION/FIXED_BOUNDARY_RESTRICTED_EXACT_BINDINGS.json',
  'Source-aware complete proof review and exact scope binding; no computation or new blind proof credit.')]:
    events.append({**common,'date':date,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; '+person,
      'type':kind,'evidence':evidence,'independence':independence})
write_rows(C/'FIXED_BOUNDARY_RESTRICTED_CHECK_EVENTS.tsv',ef,events)
print(json.dumps({'at':NOW,'chapter_bytes':CHAPTER.stat().st_size,'chapter_sha256':sha(CHAPTER),
 'proof_bodies_preserved':len(book_proofs),'new_occurrences':2,'new_units':2,
 'new_actual_events_registered':len(events),'authored_files_copied':len(copied),
 'build_and_visual':'pending for new source state'}))
