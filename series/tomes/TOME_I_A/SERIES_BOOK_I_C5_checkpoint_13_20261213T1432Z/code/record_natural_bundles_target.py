"""Bind an actually read natural-bundles target review to exact source records.

This script records byte identity and manually reviewed statement relations;
it is not a mathematical proof checker and edits no inventory or ledger.
"""
from pathlib import Path
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from collections import Counter

ROOT = Path('/workspace/scratch/318630248380')
OUT = ROOT / 'SERIES_BOOK_I/TOME_I_A/records'
CURRENT = ROOT / 'inputs/TOME_I_A/ours/E_IIID_13_NATBUN/src/paper.tex'
STAGE = ROOT / 'inputs/TOME_I_A/ours/E_IIID_13_NATBUN/src/paper_from_stage2.tex'
HISTORICAL = ROOT / 'inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/workbench/prepared/natural_bundles/v1/VOL_III_D_SCHEMES_papers_natural_bundles.tex'
PUBLIC = ROOT / 'inputs/TOME_I_A/our_papers/public/2611.01483v2/algebraic_natural_bundles_and_the_finite_jet_question.tex'
REVIEW = OUT / 'independent/NATURAL_BUNDLES_TARGET_REVIEW.md'
FROZEN = OUT / 'independent/NATURAL_BUNDLES_ROOT_RECONSTRUCTION.md'
ROOT_SOURCES = OUT / 'NATURAL_BUNDLES_ROOT_SOURCE_RECEIPTS.json'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/arithmetic_continue'
NOW = datetime.now(timezone.utc).isoformat()

def sha(value):
    return hashlib.sha256(value if isinstance(value,bytes) else value.encode()).hexdigest()

def norm(value):
    return re.sub(r'\s+',' ',value).strip()

def j(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True)

def math_block(text):
    return text[text.index('\\subsection*{Conventions and locality}'):text.index('\\subsection*{Method and availability}')]

def extract(text):
    result={}
    for m in re.finditer(r'\\begin\{(maintheorem|theorem|lemma|corollary|example|remark)\}(?:\[[\s\S]*?\])?[\s\S]*?\\end\{\1\}',text):
        label=re.search(r'\\label\{([^}]+)\}',m.group())
        if not label: continue
        label=label.group(1)
        if label=='remark-smooth-natural-bundle-comparison': continue
        if label in {'theorem-fixed-order-natural-bundles','theorem-categorical-natural-bundles','theorem-formal-locality-finite-order'}:
            letter={'theorem-fixed-order-natural-bundles':'A','theorem-categorical-natural-bundles':'B','theorem-formal-locality-finite-order':'C'}[label]
            start=text.index('\\begin{proof}[Proof of Theorem '+letter+']')
            end=text.index('\\end{proof}',start)+len('\\end{proof}')
        elif label=='theorem-natural-module-weight':
            start=text.index('\\section{Contracting two charts}')
            end=text.index('\\begin{corollary}[Affine values with an upper weight bound]',start)
        else:
            start=text.index('\\begin{proof}',m.end())
            end=text.index('\\end{proof}',start)+len('\\end{proof}')
        result[label]={
            'statement':m.group(),
            'statement_lines':f'{text[:m.start()].count(chr(10))+1}–{text[:m.end()].count(chr(10))+1}',
            'statement_sha256':sha(m.group()),
            'proof_lines':f'{text[:start].count(chr(10))+1}–{text[:end].count(chr(10))+1}',
            'proof_sha256':sha(text[start:end]),
        }
    return result

current_text=CURRENT.read_text()
stage_text=STAGE.read_text()
current=extract(current_text)
stage=extract(stage_text)
public=extract(PUBLIC.read_text())
root_sources=json.loads(ROOT_SOURCES.read_text())
assert len(current)==12
assert len(public)==10
assert len(root_sources['sources'])==13
assert math_block(current_text)==math_block(stage_text)
assert all(current[k]['statement_sha256']==stage[k]['statement_sha256'] and current[k]['proof_sha256']==stage[k]['proof_sha256'] for k in current)
assert sha(FROZEN.read_bytes())=='4fdef32cfda25494320a2646fd081fa03a72b07252a93861c1cc06158e7bb2b6'

rows=[]
for cache_line,line in enumerate((ROOT/'work/input_registration_cache/SOURCE_RECORDS.jsonl').open(),1):
    raw=json.loads(line)
    eid=raw['row_id']; label=eid.rsplit(':',1)[-1]
    if label not in current: continue
    source_text=raw.get('raw_text','')
    imported=raw.get('imported_assertions',{})
    target=current[label]
    whole='proved at the recorded mathematical scope'
    if source_text==target['statement']:
        relation='byte-identical statement'
    elif norm(source_text)==norm(target['statement']):
        relation='same statement after whitespace normalization'
    elif raw['source_kind']=='integration variant':
        relation='manually read expanded formulation; definitions made explicit; conclusion covered by the current proof'
        if label=='theorem-natural-module-weight':
            relation+='; does not include the later finite-locally-free global clause'
    elif label=='theorem-natural-module-weight':
        relation='manually read historical weaker statement: omits the later global clause for finite locally free modules and finitely many connected components'
    elif label=='lemma-normal-neighborhood-transition' and 'corrected French edition' in source_text:
        relation='same mathematical kernel identity plus an extra historical online-edition assertion not checked here'
        whole='mathematical identity proved; whole historical editorial assertion not certified by this target review'
    else:
        raise AssertionError((eid,raw['source_kind'],'unreviewed statement difference'))
    note='Current proof checked; no claim that a different historical proof was independently checked.'
    if label=='theorem-natural-module-weight':
        note+=' Sharpness examples are over a nonempty base, as the proof says; take Spec Z if an absolute example is intended.'
    if label=='lemma-normal-neighborhood-transition':
        note+=' Original EGA printed-page collation is in the root source receipt, not this worker’s visual reading.'
    rows.append({
        'eid':eid,
        'source_kind':raw['source_kind'],
        'cache_line':cache_line,
        'registered_locators':j(raw.get('locators',[])),
        'registered_raw_sha256':raw.get('raw_text_sha256',sha(source_text)),
        'registered_whole_file_sha256':imported.get('whole_file_sha256',''),
        'statement_label':label,
        'statement_relation':relation,
        'target_current_path':str(CURRENT.relative_to(ROOT)),
        'target_current_sha256':sha(CURRENT.read_bytes()),
        'target_statement_lines':target['statement_lines'],
        'target_statement_sha256':target['statement_sha256'],
        'target_proof_lines':target['proof_lines'],
        'target_proof_sha256':target['proof_sha256'],
        'recommendation':whole,
        'scope_note':note,
        'review':'records/independent/NATURAL_BUNDLES_TARGET_REVIEW.md',
        'exposure':'source-aware; root reconstruction and current paper read before this target check; no blind reconstruction claim',
        'human_expert_review':'none recorded',
        'who':WHO,
        'checked_at':NOW,
    })

bindings=OUT/'NATURAL_BUNDLES_TARGET_BINDINGS.tsv'
with bindings.open('w',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=list(rows[0]),delimiter='\t')
    writer.writeheader();writer.writerows(rows)

receipt={
    'who':WHO,
    'recorded_at':NOW,
    'review_sha256':sha(REVIEW.read_bytes()),
    'root_frozen_reconstruction_sha256':sha(FROZEN.read_bytes()),
    'bindings_sha256':sha(bindings.read_bytes()),
    'binding_records':len(rows),
    'unique_registered_ids':len({r['eid'] for r in rows}),
    'distinct_current_mathematical_labels':len(current),
    'source_kinds':dict(Counter(r['source_kind'] for r in rows)),
    'version_files':{str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in [CURRENT,STAGE,HISTORICAL,PUBLIC]},
    'current_stage_mathematical_block_identical':True,
    'current_stage_mathematical_block_sha256':sha(math_block(current_text)),
    'current_public_mathematical_block_identical':math_block(current_text)==math_block(PUBLIC.read_text()),
    'public_missing_current_labels':sorted(set(current)-set(public)),
    'public_scope':'Three main theorems only; no module-weight contraction or affine upper-weight corollary. Full diff from stage-2 source read. Extra online-edition sentence not validated here.',
    'labels':current,
    'not_adjudicated_here':'contextual smooth/holomorphic comparison; historical online-edition sentence; no blanket human-provenance or priority assignment',
    'fresh_human_sources':{
        'Cliff':{
            'path':'inputs/TOME_I_A/library/arXiv_1410.8457/universal-D-modules-17-02-24.tex',
            'sha256':sha((ROOT/'inputs/TOME_I_A/library/arXiv_1410.8457/universal-D-modules-17-02-24.tex').read_bytes()),
            'read':'physical lines 1290–1473 and 2427–2474; full Lemma 5.1.3 and Theorem 5.2.1 proof; Proposition 7.2.5 passage',
            'primary_pdf_attempt':'retrieval error in this continuation; root reports separate primary-PDF reading',
        },
        'Stacks0H93':'full statement and proof; turn580372731view0; common base ring maintained',
        'Stacks0H8Z':'full statement and proof; turn580372731view1; arbitrary base change',
    },
    'root_source_receipts_read':{
        'path':str(ROOT_SOURCES.relative_to(ROOT)),
        'sha256':sha(ROOT_SOURCES.read_bytes()),
        'source_count':len(root_sources['sources']),
        'source_keys':[s['source_key'] for s in root_sources['sources']],
        'reading_kind':'This worker read the complete receipt after the target proof check; root remains the reader of its listed human sources. No substitution of reader identity.',
        'not_newly_read_by_this_worker':'KMS; Navarro–Navarro–Tejero Prieto; Frenkel; Katsylo–Timashev; original Montpellier and EGA scans; Stacks 054L, 0H90, 0245, 023E.',
    },
    'no_inventory_edit':True,
    'no_adjudication_edit':True,
    'no_frozen_file_modified':True,
}
(OUT/'NATURAL_BUNDLES_TARGET_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['review_sha256','binding_records','unique_registered_ids','distinct_current_mathematical_labels','current_public_mathematical_block_identical']},ensure_ascii=False))
