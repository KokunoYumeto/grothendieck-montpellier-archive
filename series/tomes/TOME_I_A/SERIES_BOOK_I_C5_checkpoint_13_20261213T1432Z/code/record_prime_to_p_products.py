"""Record the six-row bounded placement; edit no inventory or ledger."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json

ROOT = Path('/workspace/scratch/318630248380')
OUT = ROOT / 'SERIES_BOOK_I/TOME_I_A/records'
PREFIX = 'HUMAN_PRIME_TO_P_PRODUCT'
REVIEW = OUT / (PREFIX + '_REVIEW.md')
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/arithmetic_continue'
NOW = datetime.now(timezone.utc).isoformat()

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def j(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)

def write_tsv(path, rows):
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)

cache = {}
for cache_line, line in enumerate((ROOT/'work/input_registration_cache/SOURCE_RECORDS.jsonl').open(),1):
    r=json.loads(line)
    cache[r['row_id']] = (cache_line,r)
inventory_ids={r['row_id'] for r in csv.DictReader((ROOT/'SERIES_BOOK_I/TOME_I_A/INVENTORY.tsv').open(),delimiter='\t')}

sources=[]
def source(key, authors, title, locator, paths, url, read, caveat='', refs=''):
    sources.append({
        'source_key':key, 'authors':authors, 'title':title,
        'exact_locator':locator, 'local_paths':j(paths),
        'sha256_by_path':j({p:sha(ROOT/p) for p in paths}),
        'url':url, 'component_tier':'a', 'access':'read',
        'scope_actually_read':read, 'edition_or_scope_caveat':caveat,
        'web_refs':refs, 'who':WHO, 'checked_at':NOW,
    })

source('Orgogozo2003_FinitePresentation','Fabrice Orgogozo',
       r'Altérations et groupe fondamental premier à \(p\), Bulletin de la SMF 131(1), 2003, pp. 123–147',
       'Theorem 4.11 and its full printed proof, p. 143; adjacent Theorem 4.10 and proof',
       ['inputs/TOME_I_A/library/Orgogozo2003/Orgogozo2003.txt'],
       'https://www.numdam.org/article/BSMF_2003__131_1_123_0.pdf',
       'Exact statement, all of the short printed proof, and adjacent Lefschetz argument read in held text and original publisher PDF.',
       'Uses alterations, descent, Lefschetz and the surface result of Michèle Raynaud; not a fresh proof of every cited dependency.',
       'turn446553486view1; turn900641405view1')
source('Orgogozo2003_Product','Fabrice Orgogozo',
       r'Altérations et groupe fondamental premier à \(p\), Bulletin de la SMF 131(1), 2003',
       'Proposition 4.7 pp. 140–142; full proof including Lemma 4.8; original PDF pages 18–20',
       ['inputs/TOME_I_A/library/Orgogozo2003/Orgogozo2003.txt'],
       'https://www.numdam.org/article/BSMF_2003__131_1_123_0.pdf',
       'Complete prime-to-characteristic product statement and proof, including descent of covers split on a fibre, direct-image constructibility and local constancy.',
       'The statement explicitly distinguishes the full étale group; no arbitrary fixed-boundary tame extension imported.',
       'turn446553486view2; turn900641405view1')
source('Orgogozo2007_Erratum','Fabrice Orgogozo',
       r'Erratum et complément à « Altérations et groupe fondamental premier à \(p\) »',
       'HAL hal-00196631 version 1, 13 December 2007, Section 1 p. 1; complete three-page erratum and complement read',
       ['inputs/TOME_I_A/library/OrgogozoErratumHAL/OrgogozoErratumHAL.txt'],
       'https://hal.science/hal-00196631/document',
       'Complete correction replacing the proof calculation in Theorem 2.2, together with the three-page complement. The correction does not change the conclusion or hypotheses of Theorem 4.11.',
       'Held complete text inspected. Fresh HAL request returned an access-layer denial; attempted author-page PDF did not resolve. No fresh visual PDF collation.',
       'turn254422605view1; turn466120915view1')
source('MS29_PrimeToP_Product','Alexander Grothendieck, as attributed in the supplied transcription',
       'Montpellier manuscript, cote 29',
       'Complete scans 061, 063, 064 and 065 transcriptions; explicit full-group surjectivity scan 065 lines 4–5',
       [f'inputs/TOME_I_A/his_french/29/29_scan{s}.tex' for s in ['061','063','064','065']],
       'https://grothendieck.umontpellier.fr/29.pdf',
       'Read all supplied physical French transcriptions, uncertainty marks and diagrams; distinguished generation, fixed-boundary tameness, prime-to-characteristic product isomorphism and full-group surjectivity.',
       'Supplied transcription read; no fresh visual collation or handwriting identification. The surjectivity source is a statement without a complete printed proof.')
source('Stacks_GaloisFunctoriality','The Stacks Project authors',
       'Fundamental Groups of Schemes',
       'Theorem 58.6.2, Tag 0BND; Section 58.6, Tag 0BQ8, including Lemma 58.6.3',[],
       'https://stacks.math.columbia.edu/tag/0BND',
       'Full statements and displayed proofs: equivalence with finite continuous sets, base-point changes, functoriality and the field Galois-group computation.',
       'Official primary pages; the AI-integrated product lemma in the held pione chapter is not a human source.',
       'turn466120915view0; turn975353096view1')
source('Stacks_GeometricConnectedness','The Stacks Project authors',
       'Varieties', 'Lemma 33.7.6, Tag 0363, full statement and proof',[],
       'https://stacks.math.columbia.edu/tag/0363',
       'Connectedness over a separably closed field is geometric connectedness; full displayed proof read.',
       '', 'turn975353096view0')
source('Stacks_ArtinSchreier','The Stacks Project authors',
       'Étale Cohomology', 'Section 59.63, Tag 0A3J, exact sequence and proof of Lemma 59.63.1',[],
       'https://stacks.math.columbia.edu/tag/0A3J',
       'Displayed Artin–Schreier exact sequence and the relevant cohomological proof read; the companion gives the explicit torsor and polynomial obstruction.',
       '', 'turn446553486view0')
source('ScholzeWeinstein2020_ProductFailure','Peter Scholze; Jared Weinstein',
       r'Berkeley Lectures on \(p\)-adic Geometry, Annals of Mathematics Studies 207, 2020',
       'Example 16.1.1, printed pp. 140–141 (PDF pp. 150–151); preceding Section 16.1 and following Lemma 16.1.2 read',[],
       'https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf',
       'Actual statement of full product-formula failure for affine lines in positive characteristic and its Artin–Schreier cokernel explanation.',
       r'The displayed example does not specify the exact mixed monomial \(xy\); no such attribution is made.',
       'turn900641405view0; turn252097893view0')

entries=[]
def entry(eid, statement, tier, outcome, scope, keys, relation, proof, origin):
    assert eid in inventory_ids
    line,r=cache[eid]
    entries.append({
        'eid':eid,'cache_line':line,'source_kind':r['source_kind'],
        'registered_raw_sha256':r['raw_text_sha256'],
        'registered_locators':j(r['locators']),
        'statement_latex':statement,'whole_entry_tier':tier,
        'whole_entry_recommendation':outcome,'scope':scope,
        'human_source_keys':j(keys),'human_relation':relation,
        'proof_in_companion':proof,'origin_recommendation':origin,
        'review_file':str(REVIEW.relative_to(ROOT)),
        'review_sha256':sha(REVIEW),
        'exposure':'source-aware; inherited rows and current French transcriptions read before the source comparison',
        'human_expert_review':'none recorded','who':WHO,'checked_at':NOW,
    })

entry('E:DOSSIER_EGA_SGA:CL-SA12-011',
      r'For an algebraic scheme \(X\) over an algebraically closed field of characteristic exponent \(p\), the maximal prime-to-\(p\) quotient \(\pi_1^{(p\prime)}(X)\) is topologically finitely generated.',
      'a','proved','entire geometric generation assertion',
      ['Orgogozo2003_FinitePresentation','Orgogozo2007_Erratum','MS29_PrimeToP_Product'],
      'Open human theorem proves the stronger finite-presentation conclusion with the exact finite-type geometric scope.',
      'Section 2: finite presentation supplies finitely many generators.','known, cited')
entry('E:RESEARCH_SA12:D:prime-to-p',
      r'If \(k\) is algebraically closed of characteristic \(p>0\) and \(X\) is connected and of finite type over \(k\), then \(\pi_1^{(p\prime)}(X)\) is topologically finitely presented, without a resolution-of-singularities hypothesis.',
      'a','proved','whole current proposition, including the final resolution sentence',
      ['Orgogozo2003_FinitePresentation','Orgogozo2007_Erratum'],
      'Exact application of Theorem 4.11; source proof explicitly uses alterations instead of resolution.',
      'Section 2; complete current paper_D.tex statement and proof at physical lines 7125–7141 were read.','known, cited')
entry('E:DOSSIER_EGA_SGA:CL-SA12-015',
      r'For connected finite-type schemes \(X,Y\) over an algebraically closed field of characteristic exponent \(p\), the natural map \(\pi_1^{(p\prime)}(X\times_kY)\to\pi_1^{(p\prime)}(X)\times\pi_1^{(p\prime)}(Y)\) is an isomorphism.',
      'a','proved','whole prime-to-characteristic product statement',
      ['Orgogozo2003_Product','Orgogozo2007_Erratum','MS29_PrimeToP_Product'],
      'Theorem proved by the human author at the exact scope; no full-group or fixed-boundary tame conclusion substituted.',
      'Section 3: route and key descent/direct-image step of the complete inspected human proof.','known, cited')
entry('E:DOSSIER_EGA_SGA:CL-SA12-016',
      r'For connected finite-type schemes \(X,Y\) over an algebraically closed field \(k\), the natural full étale map \(\pi_1(X\times_kY)\to\pi_1(X)\times\pi_1(Y)\) is surjective.',
      'a','proved','whole full-group surjectivity assertion; geometric base points understood',
      ['MS29_PrimeToP_Product','Stacks_GaloisFunctoriality','Stacks_GeometricConnectedness'],
      'Explicit human manuscript assertion without a complete printed proof. Tier (a) follows the prompt rule for a human-stated result; the standard section proof is supplied.',
      'Section 4: complete proof using both sections; no assertion that their images commute.','known archival statement; standard proof supplied')
entry('E:DOSSIER_EGA_SGA:SA12-27',
      r'Over algebraically closed \(k\) of characteristic \(p>0\), the torsor \(z^p-z=xy\) on \(\mathbb A^1_k\times_k\mathbb A^1_k\) disproves the full étale product formula. It does not disprove the prime-to-\(p\) formula.',
      'd','proved','all clauses, including the exact mixed-monomial witness and its limitation',
      ['ScholzeWeinstein2020_ProductFailure','Stacks_ArtinSchreier','Stacks_GaloisFunctoriality','Orgogozo2003_Product'],
      'The exact compound formulation was not found in an inspected human text; its standard components are all human and the assembly is fully proved. No novelty claim.',
      'Section 5: free finite étale algebra, torsor action, polynomial-degree nontriviality, split axis restrictions and character contradiction.','standard assembly, not labelled new')
entry('E:DOSSIER_EGA_SGA:SA12-11',
      r'The row combines finite generation of \(\pi_1^{(p\prime)}(X)\) for algebraic \(X\) over an algebraically closed field with a separate finite-generation question for a proper normal compactification after killing wild inertia at its codimension-one boundary.',
      '', 'partial source placement only',
      'Only the first clause is covered in this companion. The fixed-boundary quotient requires its own investigation.',
      ['Orgogozo2003_FinitePresentation','Orgogozo2007_Erratum','MS29_PrimeToP_Product'],
      'The prime-to-characteristic quotient is not the fixed-boundary tame quotient; no whole-entry verdict follows.',
      'Section 6: exact scope distinction, without an open or proved verdict on the unreviewed clause.','not assigned for the whole compound row')

map_path=OUT/(PREFIX+'_ENTRY_MAP.tsv')
source_path=OUT/(PREFIX+'_SOURCES.tsv')
write_tsv(map_path,entries)
write_tsv(source_path,sources)
assert len(entries)==6 and len({r['eid'] for r in entries})==6
assert len(sources)==8
assert Counter(r['whole_entry_tier'] for r in entries)==Counter({'a':4,'d':1,'':1})

receipt={
    'who':WHO,'recorded_at':NOW,
    'review_sha256':sha(REVIEW),'entry_map_sha256':sha(map_path),'sources_sha256':sha(source_path),
    'entry_count':len(entries),'whole_entry_placed':5,'partial_only':1,
    'whole_entry_tier_counts':dict(Counter(r['whole_entry_tier'] for r in entries if r['whole_entry_tier'])),
    'human_source_receipts':len(sources),'all_ids_exist_in_current_inventory':True,
    'no_tier_c':True,'no_ai_source_used_as_human_provenance':True,
    'ai_material_encountered_but_excluded':'Open Maths; AI-integrated pione.tex product addition; AI-oriented recent-paper mirror; inherited row summaries are exposure, not provenance.',
    'search_record':'Input credits; AG_LITERATURE catalogue; held SGA 1, Orgogozo, ESS and related entries; Numdam original article; held complete HAL erratum; official Stacks; Scholze author-page book. Exact whole mixed-monomial comparison not found; fully proved as an assembly.',
    'proof_paper_path':'inputs/TOME_I_A/runs/grothendieck_archive_transcription_20261110/research_returns/RESEARCH_SA12_final_INCOMPLETE_20261120T2310Z_unzipped/parts/D/paper_D.tex',
    'no_inventory_edit':True,'no_adjudication_edit':True,'no_frozen_file_modified':True,
}
(OUT/(PREFIX+'_RECEIPT.json')).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
