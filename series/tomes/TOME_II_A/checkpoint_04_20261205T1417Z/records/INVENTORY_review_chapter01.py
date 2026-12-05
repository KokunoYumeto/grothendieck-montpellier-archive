#!/usr/bin/env python3
"""Prepare reviewable decisions; never apply their acceptance statuses."""
import csv, json, pathlib, hashlib, re, collections

BASE=pathlib.Path(__file__).resolve().parents[1]
REC=BASE/'records'
csv.field_size_limit(10**9)
def load_tsv(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def save_tsv(name,rows,fields):
    with (REC/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(rows)
def save_jsonl(name,rows):
    (REC/name).write_text(''.join(json.dumps(r,ensure_ascii=False,sort_keys=True)+'\n' for r in rows))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
inv={r['source_id']:r for r in load_tsv(BASE/'INVENTORY.tsv')}
props=load_tsv(REC/'INVENTORY_CHAPTER01_ACCEPTANCE_PROPOSALS.tsv')
accepted_hash='786236e205115ca026550efb62e379c7d0774312394abe731f47df191ce1963e'
checks={
 'reviewed_chapter_sha256':accepted_hash,
 'fresh_statement_only':['records/PD_STATEMENT_ONLY_REPROOF.md','records/PD_EXTRA_STATEMENT_ONLY_REPROOF.md'],
 'root_derivations':['records/ROOT_PD_BLIND.md','records/ROOT_PD_EXTRA_BLIND.md'],
 'source_comparison':['records/CHAPTER_01_SOURCE_CHECKS.md','records/CHAPTER_01_OPENED_IDENTITIES.json','records/CHAPTER01_EXTRA_SOURCE_CHECKS.json'],
 'referee':'records/CHAPTER01_REFEREE.md, final-version addendum accepted exact 786236e205... body',
 'visual':'records/CHAPTER01_READER_VISUAL.json; root reports both editions passed',
 'scope':'Same-model statement-only derivations and later source-exposed referee are distinct phases; root main alone does not establish every classical foundation; inventory work is exact identity/scope comparison, not another blind proof.'
}
primary={
 'E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-026':'cor:pd-generated-envelope',
 'E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-028':'cor:pd-generated-envelope',
 'E:DOSSIER_CRISTAUX_DESCENTES:CL-SA15-041':'cor:pd-dvr-quotient',
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-33':'cor:pd-generated-envelope',
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-36':'cor:pd-generated-envelope',
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-76':'prop:pd-principal-sequence',
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-77':'ex:pd-three-generator-ring',
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-79':'ex:pd-three-generator-ring',
 'E:DOSSIER_CRISTAUX_DESCENTES:SA15-81':'cor:pd-dvr-quotient',
 'DRAFT_RESULT:HUA:PD:ANNIHILATOR':'cor:pd-annihilator-length',
 'DRAFT_RESULT:HUA:PD:LENGTH':'cor:pd-annihilator-length',
}
decisions=[];review=[]
for p in props:
    if not p['proposed_status']:continue
    sid=p['source_id'];r=inv[sid];labels=[x for x in p['printed_labels'].split(';') if x]
    label=primary.get(sid,labels[0] if labels else '')
    if sid.startswith('FINDING:') and '#4.' in sid:label='ex:pd-derivation-term'
    try:oldchecks=json.loads(r['checks'])
    except (ValueError,TypeError):oldchecks={'retained_original_checks_text':r['checks']}
    if not isinstance(oldchecks,dict):oldchecks={'retained_original_checks':oldchecks}
    oldchecks['current_chapter_01']=checks
    reason=(p['source_statement']+' Current placement: '+', '.join(labels)+'. '+p['coverage_reason'])
    target=dict(place='Chapter 01 / '+label,printed_label=label,chapter_key='01',
       status=p['proposed_status'],current_run_status='Current statement scope matched; writer, separate referee and visual/build records retained; root row acceptance',
       checks=json.dumps(oldchecks,ensure_ascii=False),credited_to=p['credited_to'] or 'Current proof and inherited source credited at the listed printed labels; no novelty-priority assertion',
       reason=reason,proof_location='; '.join('chapters/02_divided_powers_transport.tex#'+x for x in labels),
       routing_status='source/current statement scope matched at accepted chapter version',routing_reason=p['coverage_reason'])
    decisions.append({'source_id':sid,'set':target,'review_state':'PROPOSAL ONLY: root approval required; not loaded by builder','accepted_body_sha256':accepted_hash,'all_printed_labels':labels,'source_location':r['source_location'],'source_version_scope':p['coverage_relation']})
    review.append({'row_id':r['row_id'],'source_id':sid,'status_if_approved':p['proposed_status'],'primary_label':label,'all_labels':';'.join(labels),'statement':p['source_statement'],'scope_judgment':p['coverage_reason'],'credited_to':p['credited_to'],'source_location':r['source_location'],'review_state':'root decision pending'})
save_jsonl('INVENTORY_CHAPTER01_INITIAL136_DECISIONS_PROPOSED.jsonl',decisions)
save_tsv('INVENTORY_CHAPTER01_INITIAL136_REVIEW.tsv',review,['row_id','source_id','status_if_approved','primary_label','all_labels','statement','scope_judgment','credited_to','source_location','review_state'])
assert len(review)==136,len(review)

# The published auxiliary numbers are read, never guessed. This candidate uses
# exactly the required main table schema and remains outside LIBRARY_LINKS.tsv.
aux=(BASE/'TOME.aux').read_text();reader_aux=(BASE/'TOME_WITH_HIS_TEXT.aux').read_text()
def aux_entry(text,label):
    m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{([^}]*)\}\{([^}]*)\}',text)
    if not m:raise ValueError('Missing actual aux label '+label)
    return m.group(1),m.group(2)
links=[];link_receipts=[]
for sid,label in [('E:RESEARCH_SA15:thm:DE-PD-pi','prop:pd-single-operation'),('E:RESEARCH_SA17:B:PD-bounds','thm:pd-canonical-weight')]:
    r=inv[sid];number,page=aux_entry(aux,label);rn,rp=aux_entry(reader_aux,label)
    links.append(dict(eid=sid,library_number=r['library_number'],tome='TOME_II_A',label=label,theorem_number=number,page=page))
    link_receipts.append(dict(eid=sid,label=label,main_number=number,main_page=page,reader_number=rn,reader_page=rp,source_url=r['library_url'],scope='exact main statement match; SA17 match uses its retained stronger integration form' if 'PD-bounds' in sid else 'exact classical p-operation criterion'))
save_tsv('INVENTORY_LIBRARY_LINKS_ROOT_REVIEW.tsv',links,['eid','library_number','tome','label','theorem_number','page'])
(REC/'INVENTORY_CHAPTER01_AUX_LINK_RECEIPT.json').write_text(json.dumps({'acceptance':'proposal only; root owns main table acceptance','chapter_referee_sha256':accepted_hash,'aux_sha256':sha(BASE/'TOME.aux'),'reader_aux_sha256':sha(BASE/'TOME_WITH_HIS_TEXT.aux'),'main_pdf_sha256':sha(BASE/'TOME.pdf'),'reader_pdf_sha256':sha(BASE/'TOME_WITH_HIS_TEXT.pdf'),'rows':link_receipts,'excluded_partial_matches':['E:RESEARCH_SA17:B:finite-PD','E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector'],'exclusion_reason':'The accepted 786236e205... body proves p=2 only. The new all-prime D1 derivation has a separate later print/referee gate.'},ensure_ascii=False,indent=2)+'\n')

groups=collections.defaultdict(list)
for r in review:groups[r['primary_label']].append(r)
out=['# Chapter 1: the initial 136 row decisions for root review','',
 'These are **unapplied proposals** against the accepted body '+accepted_hash+'. The full exact source IDs, original statements, scopes and intended inventory fields are in the TSV and JSONL companions. Each table row below is one independently retained inventory record; physical copies and source versions are not merged. The status column is the candidate disposition after root approval.','',
 'Main exact library links from the accepted aux: 229.66 → 1.8, p.5; 699.224 → 1.29, p.17. Reader pages are 5 and19. See the receipt for the exact PDF/aux hashes; future insertions require fresh number extraction.','']
for label,rows in groups.items():
    out+=['## '+label,'','| Row | Source identity | Candidate status | Exact mathematical scope |','|---|---|---|---|']
    for r in rows:
        sid=r['source_id']
        if sid.startswith('BODY:'):sid='BODY '+sid.rsplit('#',1)[-1]
        elif sid.startswith('S:'):sid='source-body '+sid.rsplit('.tex:',1)[-1]
        elif sid.startswith('IDEA:'):sid='physical IDEA '+sid.rsplit(':',1)[-1]+' ('+r['row_id']+')'
        elif sid.startswith('FINDING:'):sid='unit3 finding '+sid.rsplit('#',1)[-1]
        statement=re.sub(r'\s+',' ',r['statement']).replace('|','\\|')
        out+=['| '+r['row_id']+' | '+sid.replace('|','\\|')+' | '+r['status_if_approved']+' | '+statement+' |']
    out.append('')
(REC/'INVENTORY_CHAPTER01_INITIAL136_REVIEW.md').write_text('\n'.join(out)+'\n')
print(json.dumps({'initial_candidate_rows':len(review),'exact_aux_links':links,'statuses_applied':0},ensure_ascii=False,indent=2))
