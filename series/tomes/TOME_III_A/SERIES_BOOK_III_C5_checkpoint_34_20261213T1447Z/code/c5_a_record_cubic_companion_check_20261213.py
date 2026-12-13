"""Bind an actual source-aware cubic-clause check without deciding an all-prime entry."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, os, tempfile

A = Path(__file__).resolve().parents[1]
D = A / 'records/C5_root/cubic_companion_check_20261213'
C = A / 'records/C5_workers/cubic_companion_statement_attempt_native_c_20261213'
AB = A / 'records/C5_workers/cubic_clause_peer_native_ab_20261213'
sha = lambda data: hashlib.sha256(data).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
csv.field_size_limit(10**9)
assert not D.exists()
pins = {
 C/'CUBIC_COMPANION_PRE_COMPARISON.tex':'c13511f1ebe214480d47f6e1ea15bbb2420aa91350f9a1032727c4a5c482eee2',
 C/'DERIVATION_FREEZE.json':'30c97d2d9efbc1aa6dfcd8a3453f6f0cc8c43174cb0c8df6e4f0a412ef6d31f6',
 C/'ROOT_PROOF_POST_FREEZE_CRITICAL_REVIEW.md':'8d98070984dae1166630341738e0d65a029029db583fa183b73fc8db6fba787b',
 C/'ROOT_PROOF_POST_FREEZE_REVIEW_RECEIPT.json':'f2f7bf100a8a678c3aec81fc4454f89c690ae5f81d667172e68c0c36c2cd3b2d',
 AB/'MATHEMATICAL_REVIEW.md':'2df6707bb736a3f4631d2163b42ae2999a88a3095dc2e885f1ad9a745ec0dedf',
 AB/'REVIEW_RECEIPT.json':'7b71e0a1582d7ecd0f40a2e145fdf26cba1386a57d6442b76ff6a6c395f62a9a',
 A/'records/C5_root/cubic_companion_clause_20261213/ROOT_SOURCE_AWARE_DERIVATION_01.tex':'361e7af3fcf41834aa710ca7ea958f856f0b4b0aa2e368ab470753997e5fd696',
 A/'records/C5_workers/furusho_zero_coordinate_transport_operator_20261213/FINITE_CHARACTER_FOX_TRANSPORT.tex':'46722d3ce4a0f962e2738d2010765b5bb4ab704684f9a61545b54432a7b03457',
 A/'chapters/01h_quadratic_arithmetic_restriction.tex':'088c6081376c8564ea6a2e309ef021492fe003ef3d359f2cc018e4f441eb51af',
 A/'chapters/01i_general_kummer_parity.tex':'b54bee36e8762fddeb79444662a88f4f68fb04cedad69fca78a73259c0c95057',
}
for path, digest in pins.items(): assert sha(path.read_bytes()) == digest, str(path)
reviewed_at = now()
review = {
 'actual_review_completed_at_utc':reviewed_at,
 'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
 'type':'source-aware targeted mathematical proof check',
 'actual_read_scope':[
  'All325 lines of the C pre-comparison derivation were actually read in complete bounded windows1–175 and176–325 before this receipt;176–325 were reread completely during the final check. Its freeze and exposure receipt were read completely.',
  'All154 lines of the operator finite-character transport and its51-line receipt and17-line seal were actually read before this receipt.',
  'All172 lines of the C post-freeze critique and all337 lines of the AB critique were actually read in complete bounded outputs. Both exact review receipts were read completely.',
  'Canonical01i lines1–205 and canonical01h lines125–590 were reread completely during this check. Earlier full relevant canonical interface readings remain as recorded; the preceding truncated combined call receives zero new reading credit.'
 ],
 'verified_steps':[
  r'Continuous Fox derivatives in finite semidirect products retain the mixed order-two and order-three characters. The corrected two-factor derivatives and four-factor derivative give \(B(t,t^{-2})=B(-1,t)\); at \(t=\omega\) this gives the actual cubic diagonal.',
  r'The marked compact-cover chain kernel has generator \((-1,1)\), and the action scalar is \(1+(\omega-1)d_y=B(\omega,\omega)\). The nontrivial cubic deck summand kills the peripheral fillings. This is the scalar entering \(\beta_1\).',
  r'The two-cycle relation gives \(d_x(U,V)=-d_y(V,U)\). Together with the fundamental identity it proves the symmetry needed by the C proof directly, without importing the full-torsion beta–gamma assertion.',
  r'The accepted integral cyclic-cover symmetry gives \(c_1=c_2\) and \(c_0=-2c_1\). The concrete finite class-two quotient with generator and commutator coordinates modulo four provides the same coefficient comparison without a logarithm or an exponent-four claim.',
  r'The half-Kummer affine extension has cocycle \(C=(\widetilde\epsilon(u)+u_2\widetilde\epsilon(v)-\widetilde\epsilon(uv))/2\). Its class is \(\epsilon^2+b\epsilon=\delta_3+bc_3\), the canonical normalizer companion class. Arithmetic transgression is injective by the accepted Kronecker–Weber interface.',
  r'The alternative four-torsion computation has the correct cubic model, halving coordinates, root-difference field and scalar sign. The two complete peer reports bind this source-aware root derivation and explicitly check its marked-cover scalar.',
  r'The actual factorization \(M=N(H\cap M)\) and the homomorphism laws give precisely \(\widetilde\psi_3=\rho_{3,2}/2\bmod2\) on \(M\).'
 ],
 'exposure':'Root previously read the historical companion proof1–290 and relevant human and canonical interfaces before its own284-line derivation; C and AB retain their own recorded exposure histories. No source-aware comparison is relabeled as an independent reconstruction.',
 'verdict':'PASS for the cubic companion clause at the exact accepted canonical interfaces; direct two-cycle justification discharges the symmetry step.',
 'boundary':r'The all-odd-prime native, the independent torus character \(\alpha_1\), marked H17 equivariance, \(\xi_{2,3}=\tau+\psi_3\), and \(B_{\mathrm{rel}}=0\) are not decided.',
 'proof_pins':{str(p.relative_to(A)):h for p,h in pins.items()},
 'new_independence':0,'native_status_change':False,'book_conversion_pending':True
}
old=(A/'INVENTORY.tsv').read_bytes()
physical=io.StringIO(old.decode(),newline='').readlines()
reader=csv.reader(io.StringIO(old.decode(),newline=''),delimiter='\t')
fields=next(reader); previous=reader.line_num
header=''.join(physical[:previous]).encode(); rows=[]; records=[]
for cells in reader:
 assert len(cells)==22
 rows.append(dict(zip(fields,cells)))
 records.append(''.join(physical[previous:reader.line_num]).encode()); previous=reader.line_num
assert header+b''.join(records)==old and len(rows)==10511
index=next(i for i,r in enumerate(rows) if r['row_id']=='A-2f88cb710186acb5ca3b')
before=rows[index].copy(); row=before.copy()
assert row['status']=='' and row['source_id']=='E:GT_AFTER_H17:thm:companion-kummer-equality'
event=dict(statement_id=row['source_id'],date=reviewed_at,who=review['actor'],type='targeted proof check',
 outcome='PASS for the cubic companion clause on the full multiplier kernel; the all-odd-prime native theorem remains undecided.',
 scope=r'Complete325-line source-aware derivation checked, with the154-line finite-character transport and two complete peer reports on the284-line root derivation. Finite Fox specialization, exact compact-cover scalar, modulo-four cyclic coefficient comparison, four-torsion arithmetic calculation and arithmetic transgression have been checked at the accepted canonical interfaces. The conclusion is only \(\widetilde\psi_3=\rho_{3,2}/2\bmod2\) on \(M\); no marked H17, other-prime or relative-vanishing conclusion. No new independence.',
 record=str((D/'ROOT_PROOF_REVIEW.json').relative_to(A)),check_id='C5-A-CUBIC-COMPANION-ROOT-CLAUSE-01')
checks=json.loads(row['checks']); assert isinstance(checks,dict)
assert not any(e['check_id']==event['check_id'] for e in checks['this_run'])
checks['this_run'].append(event); row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
row['processing_state']=r'Actual source-aware proof check completed for the cubic clause \(p=3\) on \(M\), including two arithmetic arguments. All-prime native status remains undecided; book conversion of this bounded clause is pending.'
assert all(row[k]==before[k] for k in fields if k not in ['checks','processing_state'])
buf=io.StringIO(newline=''); csv.DictWriter(buf,fields,delimiter='\t',lineterminator='\n').writerow(row)
old_raw=records[index]; records[index]=buf.getvalue().encode(); new=header+b''.join(records)
ec=(A/'CHECK_EVENTS.tsv').read_bytes(); er=csv.DictReader(io.StringIO(ec.decode(),newline=''),delimiter='\t'); events=list(er); ef=er.fieldnames
assert len(events)==282 and len(ef)==8 and set(ef)==set(event)
assert not any(e['check_id']==event['check_id'] for e in events)
buf=io.StringIO(newline=''); csv.DictWriter(buf,ef,delimiter='\t',lineterminator='\n').writerow(event); new_ec=ec+buf.getvalue().encode()
D.mkdir(parents=True)
(D/'BEFORE_NATIVE_RECORD.tsv').write_bytes(old_raw)
(D/'ROOT_PROOF_REVIEW.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'CHECK_EVENT.json').write_text(json.dumps(event,ensure_ascii=False,indent=2)+'\n')
def atomic(path,data):
 fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.cubic-clause-')
 try:
  with os.fdopen(fd,'wb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
  os.replace(tmp,path)
 finally:
  if os.path.exists(tmp): os.unlink(tmp)
assert (A/'INVENTORY.tsv').read_bytes()==old and (A/'CHECK_EVENTS.tsv').read_bytes()==ec
actual=now()
try: atomic(A/'INVENTORY.tsv',new); atomic(A/'CHECK_EVENTS.tsv',new_ec)
except BaseException:
 atomic(A/'INVENTORY.tsv',old); atomic(A/'CHECK_EVENTS.tsv',ec); raise
receipt=dict(actual_integrated_at_utc=actual,completed_at_utc=now(),actual_actor='/root',row_id=row['row_id'],changed_fields=['checks','processing_state'],status_before='',status_after='',unchanged_other_inventory_raw_records=len(rows)-1,all_source_statement_bytes_preserved=True,inventory_before_sha256=sha(old),inventory_after_sha256=sha(new),checks_before_sha256=sha(ec),checks_after_sha256=sha(new_ec),inventory_rows=len(rows),CHECK_rows=len(events)+1,new_proved_entries=0,new_independence=0,mathematical_review_sha256=sha((D/'ROOT_PROOF_REVIEW.json').read_bytes()),source_or_PDF_or_chapter_admission_changed=False)
(D/'INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2)); print('receipt_sha256',sha((D/'INTEGRATION.json').read_bytes()))
