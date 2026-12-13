#!/usr/bin/env python3
"""Pin the fourteen literal editorial obligations to current prose and records."""
from pathlib import Path
import csv, datetime, hashlib, json, re

BOOK=Path(__file__).resolve().parents[1]
ROOT=BOOK.parent
REC=BOOK/'records'
R=REC/'research'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write_tsv(p, rows):
    with p.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def loc(name,start,end=None):
    p=BOOK/name;ls=p.read_text().splitlines()
    a=next(i for i,s in enumerate(ls,1) if start in s)
    b=next((i for i,s in enumerate(ls[a-1:],a) if end and end in s),a)
    return f'{name}:{a}–{b}' if b!=a else f'{name}:{a}'
at=datetime.datetime.now(datetime.timezone.utc).isoformat()
packet=list(csv.DictReader((R/'CH03_LOW_FACTOR_EDITORIAL_STATEMENTS_ONLY.tsv').open(),delimiter='\t'))
notes={x['packet_id']:x for x in packet if re.fullmatch(r'N\d\d',x['packet_id'])}
assert len(notes)==14

# These are manual scope judgments after opening the exact passages, not keyword admissions.
decisions={
'N01':('satisfied in current text','notation / mathematical definition',
 loc('chapters/03_parity_mixed_tensors.tex','We write \\(C_H^+(X)\\)','idempotence of'),
 'The first C+ occurrence in the actual chapter order defines an algebraic even cohomological projector; u=2v−id gives parity. Chow idempotence and membership in the narrow ring are expressly excluded. The later finite-field section restates the same definition.',
 'none'),
'N02':('satisfied after authorized editorial repair','category definition',
 loc('chapters/03_products_parity.tex','The \\emph{marked Frobenius diagram category}','between the original objects.'),
 'Multiplication, unit, trace, mark, symmetry, evaluation and coevaluation generate the morphisms under composition, tensor product and rational linear combinations; finite direct sums and direct summands are now explicit. The category is generated, not the full ambient Chow subcategory.',
 'none; the added finite-sum wording does not enlarge endomorphisms between the original objects'),
'N03':('satisfied in current text','definition and premise placement',
 loc('chapters/03_even_and_finite_field.tex','Here Kimura finite-dimensionality means','has $a$ rows.')+'; '+loc('chapters/03_geometric_criteria.tex','A rational Chow motive is','Schur-finiteness condition.')+'; '+loc('chapters/03_geometric_criteria.tex','\\begin{lemma}[The purely even dimension threshold]','h(S) is'),
 'The chapter defines exterior/symmetric eventual vanishing before the geometric applications. The purely even threshold is then a separate stated lemma, followed by the partial-trace proof and the distinct numerical-nilpotence route. Curve negativity has its own exact O’Sullivan locator.',
 'none'),
'N04':('satisfied by the present reformulation','intrinsic versus algebraic parity',
 loc('chapters/03_chow_finite_criteria.tex','We use schematic supergroup representations','The symmetric group acts')+'; '+loc('chapters/03_chow_finite_criteria.tex','The parity element','and are even.'),
 'There is no undeclared motivic Pi in the current argument. Signed permutations and diag(1u,−1v) act on the explicitly defined rational superspace F; algebraic parity is introduced independently only for the full-motive theorem. No Chow projector is inferred from formal superspace parity.',
 'none'),
'N05':('satisfied after authorized editorial repair','type / input arity',
 loc('chapters/03_chow_finite_criteria.tex','A \\emph{pure expression} of type','pairing on $V$')+'; '+loc('chapters/03_chow_finite_criteria.tex','There is a finite list','following identities'),
 'The first theorem now displays Pν:V^(tensor rν)→L^(tensor dν) and defines rν as its number of V inputs, alongside homogeneity and the earlier type definition.',
 'none'),
'N06':('satisfied after authorized editorial repair','superspace / coordinate notation',
 loc('chapters/03_chow_finite_criteria.tex','We use schematic supergroup representations','The symmetric group acts')+'; '+loc('chapters/03_chow_finite_criteria.tex','The second factor acts','entry counts input slots'),
 'Even morphisms, Q^(u|v)=Q_even^u⊕Q_odd^v, signed permutations, and polynomial even / exterior odd coordinate generators are now explained at the first definitions. The later noetherianity argument remains unchanged.',
 'none'),
'N07':('satisfied in current text','partition notation',
 loc('chapters/03_diagonal_graphs.tex','For a partition $\\lambda$, let','and, for $m>0$'),
 'The dimension corollary defines the length of a partition, doubled parts 2λ, the standard-tableau number and the hook-length formula before using them. Partition length is the number of its parts, which are nonzero by the partition convention.',
 'none'),
'N08':('satisfied in current text','canonical marking / known-source credit',
 loc('chapters/03_k3.tex','For a projective complex K3 surface','remaining relation'),
 'The canonical degree-one class is characterized by points on rational curves; independence and the divisor/Chern/small-diagonal consequences are cited to Beauville–Voisin Theorem 1 and Proposition 3.2 at their exact printed pages.',
 'none'),
'N09':('satisfied by reordered statement and explicit introductory reference','cross-reference',
 loc('chapters/03_chow_relations.tex','For K3 surfaces the first remaining','and Corollary')+'; '+loc('chapters/03_k3.tex','The transcendental projector uses','\\label{cor:ch03-k3-stable-range}'),
 'The introduction explicitly cites the unconditional stable-range corollary. The transcendental corollary no longer asserts an unstated 45-factor bound; its following sentence leads immediately to the bound itself. The obsolete forward numerical assertion is not silently retained.',
 'none; another explicit ref in the intervening sentence is optional rather than a mathematical gap'),
'N10':('satisfied for current matched bibliography entries','bibliographic completeness',
 'TOME_references.bib: keys BCE-Bloch1984; CH03-OSullivan2011; CH03-Tavakol2018; current Chapter3 cited entries',
 'Bloch and O’Sullivan now have article titles, years, journals, volumes and pages. Tavakol is explicitly the 2018 publication with the pinned arXiv:1406.7403v2 author-version pagination. Current primary receipts distinguish the opened versions; this editorial audit does not claim a fresh full audit of those primary proofs.',
 'none for the stated bibliographic repairs'),
'N11':('documentary repair recorded; supplied-version retrieval pinned','source retrieval, not mathematics',
 'records/research/CH03_N_DOCUMENTARY_MANIFEST.tsv; records/research/CH03_MANUSCRIPT_CENSUS_RECEIPT.json; records/research/CH03_N_EDITORIAL_AUDIT_RECEIPT.json',
 'The source is the supplied TOME_II_B.zip, with its immutable SHA256 and original upload identifier. Exact French/English 11/055 and 11/057 paths, hashes and paired read scopes are pinned. The current record does not invent an independently verified public manuscript repository or claim a facsimile inspection.',
 'No public transcription-repository URL was independently verified; reproducible retrieval of the supplied version is documented. This is not a missing mathematical clause.'),
'N12':('documentary repair recorded for current proof/check corpus','certificate / worker provenance, not mathematics',
 'records/research/CH03_N_DOCUMENTARY_MANIFEST.tsv; records/CH03_THEOREM_A_EXACT_CONTROLS.json; records/CH03_THEOREM_B_EXACT_CONTROLS.json; records/CH03_MATRIX_FERMAT_SEPARATE_FIRST_SAVE.json; records/CHECKPOINT_08_SAVE_RECEIPT.json',
 'The attached manifest records exact current scripts, certificate records, worker first-save/comparison files, reproduction entrypoints and hashes. The checkpoint receipt supplies an immutable package revision. This pass pins existing controls and their limits; it does not rerun them or substitute finite controls for proof. Legacy source events remain in the master history.',
 'none for documentary identification of the current artifacts; no new claim that uninspected legacy certificates were rerun'),
'N13':('satisfied in current proof prose','production vocabulary',
 loc('chapters/03_spink_fermat.tex','The non-torsion modified-diagonal','cycle calculation connecting')+'; '+loc('chapters/03_spink_fermat.tex','Bloch\'s theorem makes','Ceresa statement'),
 'The Fermat argument names Bloch’s theorem, Ellenberg–Logan–Srinivasan’s corollary and the precise Beauville input. Source-opening and worker chronology are confined to receipts and bibliography notes; no opened-theorem placeholder or worker run identifier remains in Chapter3 proof prose.',
 'none'),
'N14':('satisfied after authorized note-only spacing repair','typographic production',
 'records/CH03_N_EDITORIAL_REPAIR_RECEIPT.json; TOME_references.bib; all current chapters/03_*.tex',
 'The obsolete on30November phrase is absent. Current chapter citations use ordinary spacing; 28 bibliography-note fields received only whitespace insertion in compressed locators/dates. Every non-whitespace bibliography character and exact number sequence was preserved.',
 'none for the specified spacing defects'),
}

# Selected immutable source and current certificate entries; no source originals are copied.
manifest=[]
source_paths=['source/his_french/11/11_scan055.tex','source/his_english/11/11_scan055.tex',
 'source/his_french/11/11_scan057.tex','source/his_english/11/11_scan057.tex',
 'source/notes/K11-04__K11-04_notes.md','source/notes/K11-04__K11-04_mathnotes.md','source/MANIFEST.tsv']
for name in source_paths:
    p=ROOT/name
    manifest.append(dict(obligation='N11',kind='supplied source identity',path=name,sha256=sha(p),bytes=p.stat().st_size,
                         entrypoint='',reading_or_execution_scope='Paired transcript read scope is recorded in CH03_MANUSCRIPT_CENSUS_RECEIPT.json; metadata pinning here. No new facsimile claim.'))
scripts=[p for p in (BOOK/'code').glob('ch03_*.py') if any(t in p.name for t in ('checks','controls','control.py'))]
records=[p for p in REC.glob('CH03_*.json') if any(t in p.name for t in ('CHECKS','CONTROLS','CONTROL.json','FIRST_SAVE','COMPARISON','PROVENANCE'))]
derivations=[p for p in (REC/'derivations').glob('ch03_*.md')]
for p in sorted(scripts+records+derivations):
    rel=str(p.relative_to(BOOK));kind='reproduction program' if p in scripts else ('saved derivation/comparison' if p in derivations else 'existing check/provenance record')
    manifest.append(dict(obligation='N12',kind=kind,path=rel,sha256=sha(p),bytes=p.stat().st_size,
                         entrypoint='python '+rel if p in scripts else '',
                         reading_or_execution_scope='Existing artifact identity only; not a new execution or independent mathematical validation. Consult its own saved scope and exposure record.'))
manifest_path=R/'CH03_N_DOCUMENTARY_MANIFEST.tsv';write_tsv(manifest_path,manifest)

rows=[]
for note_id in sorted(notes):
    x=notes[note_id];status,kind,where,why,missing=decisions[note_id]
    rows.append(dict(note_id=note_id,inventory_row=x['original_inventory_rows'],eid=x['exact_eids'],
                     inherited_request=x['exact_statement_or_request'],request_source=x['source_locator'],
                     current_disposition=status,kind=kind,current_locator=where,exact_reason=why,
                     remaining_clause_or_limit=missing,mathematical_admission='none; editorial/documentary disposition only'))
table=R/'CH03_N01_N14_CURRENT_AUDIT.tsv';write_tsv(table,rows)

chapters=sorted((BOOK/'chapters').glob('03_*.tex'))
chapter_text='\n'.join(p.read_text() for p in chapters)
for bad in ['on30November','opened theorem']:
    assert bad not in chapter_text
input_hashes={str(p.relative_to(BOOK)):sha(p) for p in chapters+[BOOK/'TOME_references.bib',R/'CH03_LOW_FACTOR_EDITORIAL_STATEMENTS_ONLY.tsv',REC/'CH03_N_EDITORIAL_REPAIR_RECEIPT.json']}
master={n:sha(BOOK/n) for n in ['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl']}
zip_path=ROOT/'upload/TOME_II_B.zip'
receipt=dict(created_utc=at,scope='Fourteen editorial clauses audited against exact current prose and bibliography; no mathematical status or check-event changes.',
             model='Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override',
             note_rows=14,mathematical_or_textual_repairs=12,documentary_rows=2,
             current_statement_or_proof_admissions=0,source_bundle=dict(name='TOME_II_B.zip',sha256=sha(zip_path),bytes=zip_path.stat().st_size,
             supplied_upload_identifier='libfile_fde3_f-364c159639cc8191b7a06cc0e7b69ba0_c6789dc4b4d481919ad633aabe6d84d0',
             retrieval='Original supplied upload; exact archive and inner paths pinned. No invented public transcription repository.'),
             documentary_manifest_rows=len(manifest),input_sha256=input_hashes,
             masters_unchanged=master,program_sha256=sha(Path(__file__)),
             output_sha256={table.name:sha(table),manifest_path.name:sha(manifest_path)})
rp=R/'CH03_N_EDITORIAL_AUDIT_RECEIPT.json';rp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
md=['# N01–N14: current editorial and documentary disposition','',
    f'Audit saved {at}. The fourteen requests are linked to their exact indexed occurrences. No proof event or mathematical admission is created by this table.','',
    'N02/N05/N06 have been repaired under the root’s explicit authorization; the exact pre/post hashes and all note-only bibliography edits are in `records/CH03_N_EDITORIAL_REPAIR_RECEIPT.json`. N11/N12 are resolved as reproducible documentary records at the supplied-version scope, not printed run names. No independent public repository or new facsimile inspection is claimed.','',
    '| Request | Disposition | Exact current locator | Remaining limit |','|---|---|---|---|']
for r in rows:
    md.append('| '+ ' | '.join(str(r[k]).replace('|','\\|') for k in ['note_id','current_disposition','current_locator','remaining_clause_or_limit'])+' |')
md+=['','## Documentary scope','',
      f'The accompanying manifest pins {len(manifest)} source/check/derivation artifacts by exact SHA256. Commands are the current script entrypoints; this audit did not execute those mathematical controls. The original source bundle hash is `{sha(zip_path)}`. Existing source and checkpoint receipts retain the distinction between transcription, current proof, finite test and inherited event.',
      '', '## Completion boundary','',
      'These fourteen requests are editorial or documentary. Their disposition does not establish any source theorem, certify a formerly missing proof, or admit any of the eighty Chapter3 mathematical scope families. The chapter remains subject to its separate exact proof, known-input, source-ownership and layout gates.']
(R/'CH03_N01_N14_CURRENT_AUDIT.md').write_text('\n'.join(md)+'\n')
print(json.dumps({'rows':14,'manifest_rows':len(manifest),'table_sha256':sha(table),'receipt_sha256':sha(rp)},indent=2))
