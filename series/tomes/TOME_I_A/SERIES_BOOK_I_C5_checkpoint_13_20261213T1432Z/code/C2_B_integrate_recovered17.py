from pathlib import Path
import json,re,hashlib,datetime,csv
R=Path('/tmp/series_book_i_c2/work/SERIES_BOOK_I')
A=R/'TOME_I_A'
out=A/'records/C2_INTEGRATION'
cloud=R/'records/C2/CLOUD_RECOVERY_20261211T0500Z'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def block(s,name):
    begin='BEGIN_'+name+'\n'; end='\nEND_'+name
    assert s.count(begin)==1 and s.count(end)==1, name
    return s.split(begin,1)[1].split(end,1)[0]
arith=(cloud/'A_arithmetic.native.txt').read_text()
vert=(cloud/'A_vertical.native.txt').read_text()
fg=(cloud/'FG209_RECONCILIATION.native.txt').read_text()
at=block(arith,'C2_ARITHMETIC_CHAPTER')
vt=block(fg,'C2_VERTICAL_FIBRATIONS_RECONCILED')
am=json.loads(block(arith,'CANDIDATE_UNIT_MANIFEST_B_WORKER_ARITHMETIC'))
vm=json.loads(block(vert,'CANDIDATE_UNIT_MANIFEST_B_WORKER_VERTICAL'))
ab=json.loads(block(arith,'C2_B_WORKER_ARITHMETIC_BIBITEMS'))
vb=json.loads(block(fg,'C2_FG209_BIBITEMS_JSON'))
rows=json.loads((out/'B_WORKER_ASSIGNED_ROWS.json').read_text())
byid={x['row_id']:x for x in rows}
manifest=[]; bindings=[]
for label,path,ids in am+vm:
    for eid in ids: assert eid in byid, eid
    manifest.append([label,path,[byid[eid]['cluster'] for eid in ids]])
    for eid in ids:
        r=byid[eid]
        for kind in ['proof','comparison']:
            assert h(A/r[kind+'_record'])==r[kind+'_sha256'], (eid,kind)
        bindings.append({'row_id':eid,'cluster':r['cluster'],'printed_label':label,'chapter_filename':path,'checked_scope':r['checked_scope'],'historical_event_id':r['event_id'],'historical_recorded_at':r['recorded_at'],'historical_proof_record':r['proof_record'],'historical_proof_sha256':r['proof_sha256'],'historical_comparison_record':r['comparison_record'],'historical_comparison_sha256':r['comparison_sha256'],'relation':'Complete statement compared to restored checked_scope; accepted qualifications and proof methods retained. No new mathematical status or historical event assigned.'})
assert len(bindings)==17 and len(manifest)==16
assert '\\chapter{' in at and '\\chapter{' not in vt
assert all('\\label{'+label+'}' in vt for label,_,_ in vm)
for path,body in [('chapters/13_arithmetic.tex',at),('chapters/11_finite_covers.tex',vt)]:
    p=A/path
    assert not p.exists(), 'Do not overwrite existing competing chapter: '+path
    p.write_text(body+'\n')
(out/'UNIT_MANIFEST_B_WORKER.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
bib={**ab,**vb}
(out/'B_WORKER_BIBITEMS.json').write_text(json.dumps(bib,ensure_ascii=False,indent=2)+'\n')
(out/'B_WORKER_EXACT_BINDINGS.json').write_text(json.dumps(bindings,ensure_ascii=False,indent=2)+'\n')
# Preserve the current checked log-fibration text as a candidate, without printing or promoting the unadjudicated row.
(out/'B_WORKER_LOG_FIBRATION_CANDIDATE.tex').write_text(block(fg,'C2_LOG_FIBRATION_COMPANION')+'\n')
(out/'B_WORKER_FG209_PROVENANCE.tsv').write_text(block(fg,'C2_FG209_PROVENANCE_TSV')+'\n')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt={'created_at':now,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_b','kind':'source-aware recovery, exact restored-scope comparison and chapter integration','occurrences_mapped':17,'canonical_units_mapped':16,'arithmetic_occurrences':14,'arithmetic_units':13,'vertical_occurrences':3,'vertical_units':3,'source_body_sha256':{p.name:h(p) for p in [cloud/'A_arithmetic.native.txt',cloud/'A_vertical.native.txt',cloud/'FG209_RECONCILIATION.native.txt']},'chapter_sha256':{p:h(A/p) for p in ['chapters/13_arithmetic.tex','chapters/11_finite_covers.tex']},'manifest_sha256':h(out/'UNIT_MANIFEST_B_WORKER.json'),'exact_assignment_ids_and_clusters':True,'all_historical_proof_and_comparison_hashes_match':True,'current_proof_reading':'Full arithmetic assembly and vertical root review reread in restored files; current native full proofs were authored and source-aware reviewed during the outage; theorem statements compared again to each restored checked scope. Historical adversarial referee hash verified; its complete text was not reread in this recovery pass.','native_earlier_review_details':'Full source exposure, actual primary passages, limits, historical source credits and literal proof text retained in the native bodies and RECOVERED_integrate_tome_b.md.','central_registers_modified':False,'compiled':False,'visual_review':False,'independent_reproof':False,'human_expert_review':False,'formal_certificate':False,'unmapped_model_row':'E:RESEARCH_SA12:D:vertical-fibration-models is owned by A worker and must bind to its separate corrected normal/nonnormal and counterexample units.','unmapped_log_row':'E:RESEARCH_SA12:D:log-fibration-criterion exists in INVENTORY but has no restored ADJUDICATIONS.tsv row. Full current source-aware candidate is saved separately; do not claim an old approved binding.','counts_limit':'These are mapped source occurrences and canonical units prepared for the central owner, not asserted new printed counts. Global/Frobenius/SA12 and the remaining16 A34 rows are outside this 17-occurrence manifest.'}
(out/'B_WORKER_INTEGRATION_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
# A current check table with no historical events rewritten.
cols=['statement_id','date','who','type','outcome','row_ids','scope']
with (out/'B_WORKER_CURRENT_CHECK_EVENTS.tsv').open('w') as f:
    w=csv.DictWriter(f,cols,delimiter='\t');w.writeheader()
    for label,path,clusters in manifest:
        ids=[b['row_id'] for b in bindings if b['printed_label']==label]
        w.writerow({'statement_id':label,'date':now,'who':receipt['who'],'type':'source-aware exact-scope integration comparison','outcome':'pass at the restored assigned scope; build pending','row_ids':json.dumps(ids),'scope':'Complete native statement/proof retained; exact assigned IDs and clusters compared; inherited proof hashes verified. No fresh independent or human/formal credit.'})
print(json.dumps(receipt,ensure_ascii=False,indent=2))

