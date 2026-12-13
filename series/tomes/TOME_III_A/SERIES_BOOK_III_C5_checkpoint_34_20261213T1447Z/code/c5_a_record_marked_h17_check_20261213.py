"""Record a bounded actual marked finite proof check; keep the integral native open."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, os, tempfile

A = Path(__file__).resolve().parents[1]
D = A / 'records/C5_root/marked_h17_check_20261213'
W = A / 'records/C5_workers'
R = A / 'records/C5_root/marked_h17_review_20261213'
sha = lambda data: hashlib.sha256(data).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
csv.field_size_limit(10**9)
assert not D.exists()
pins = {
 W/'h17_marked_mod8_native_ab_20261213/MARKED_MOD8_ATTEMPT_PRE_COMPARISON.tex':'cb075ad6ccbc0e3f8cdf2935aff3b5426d1644eaf226eeb5f8a3f70c423dac1b',
 W/'h17_finite_obstruction_continuation_native_ab_20261213/CONTINUATION_PRE_COMPARISON.tex':'6069c7c0176b6656edd5c54caa94ec04c2bf458c6fe903d6abb677a486199b59',
 W/'h17_finite_scope_clarification_native_ab_20261213/CRITICAL_SCOPE_NOTE.md':'a056cbc70ebc351926607e2850c4affc52fdc3423b996ef0c36d9f59ccc3bf03',
 R/'finite_marked_control.py':'4372390a254ddecf14c53ac2a3c6f14e22fd8c006979eb71f5b32e17a0655842',
 R/'FINITE_CONTROL_RESULT.json':'e58031573c5d81dafa62364adf17f7a02336311b7c36188e10c2311cd1941317',
 A/'records/C5_root/cubic_companion_check_20261213/INTEGRATION.json':'cdeb5adfa167126187d67632246fff1b9388a2f5589cf29dab7a4e028e1f6773',
}
for path, digest in pins.items(): assert sha(path.read_bytes()) == digest, str(path)
control = json.loads((R/'FINITE_CONTROL_RESULT.json').read_text())
assert control['marked_affine_group_order'] == 384
assert len(control['outer_class_equivalence_cases']) == 24
assert control['negative_control_automorphism_conjugacy_fails']
assert control['negative_control_finite_frame_uniqueness_fails']
reviewed_at = now()
review = {
 'actual_review_completed_at_utc':reviewed_at,
 'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
 'type':'source-aware targeted mathematical proof check of a marked finite dependency',
 'actual_read_scope':[
  'The complete419-line frozen attempt was actually read in bounded windows1–210 and211–419 before this check. The complete195-line continuation and its freeze receipt were then read. No truncated output receives reading credit.',
  'The complete78-line critical scope clarification was actually read in the current bounded output. The root-authored finite-control source and complete result, including all24 cases, were reread in full.',
  'The source-native statement and exact source locator were reopened directly from the quoted22-column inventory record; its native integral conclusion is deliberately not assigned a completed status.'
 ],
 'verified_steps':[
  r'The marked affine presentation uses \(a=(0,U),b=(0,L),c=(e_1,U)\), \(R=UL\), and retains the ordered source commutators \(c_0=t,d_0=t^{-1}w^{-1}\). The two braid relations, far commutation and \((abc)^4=1\) agree with the exact finite multiplication.',
  r'The explicit quotient is \(H_8=(\mathbb Z/8)^2\rtimes\langle R\rangle\), of order384, with \(\langle R\rangle\) of order6. Its marked \(u\)-centralizer is precisely \(\langle u\rangle\). These identities and the Nielsen action on \(t,w\) were independently checked by the root program.',
  r'At the declared actual-action interfaces, the two finite actions agree up to composition by an inner automorphism precisely when \(5^{\epsilon_g}\nu_g^{-1}\in\mu_6\). Writing \(\nu_g=\omega^k c_g\) modulo8, this is \(\chi_{\mathrm{H17},8}=a(c_g)+\epsilon_g=0\), with \(a(c)=(c^2-1)/8\bmod2\). All12 norm-one units and all24 root/scalar/frame cases were checked.',
  r'The separately checked cubic companion fixes the sign character \(\beta_1(\nu_g)=b(c_g)=\psi_3(g)\); it does not determine the independent \(a\)-character or frame parity.',
  r'On \(N=\ker(\lambda,\rho_2)\) only, normalized finite-character transport gives \(\nu_g=1-2D_g\pmod8\), with \(D_g=d_yf_g(\omega,-1)\pmod4\) scalar. Then \(a(1-2D_g)=\binom{D_g}{2}\pmod2\). The remaining finite equality is \(D_g(D_g-1)=d_xA_g(-1,-1)\pmod4\).',
  r'The derivative normalization \(d_xA(-1,-1)=2m_2(A)\pmod4\) follows directly in \((\mathbb Z/4)\rtimes\{\pm1\}\): \(x\mapsto(1,-1)\), \(y\mapsto(0,-1)\), and the positive commutator maps to central \((2,1)\). The congruence image of the positive commutator is central \(5I\), giving the same parity.',
  r'The word \(A_0=[x,y]\,x[x,y]x^{-1}\,x^2[x,y]x^{-2}\) is the identity in the tested affine quotient but maps to \(5I\) in the tested congruence quotient. Its nontrivial finite centralizer representative proves only that the reduced frame conditions do not uniquely choose the parity of the actual global frame.'
 ],
 'terminology_correction':r'The valid comparison is \(\Psi_g=\operatorname{Ad}(h_g)\circ\Phi_g\), equality of outer classes. It is not conjugacy of these elements of \(\operatorname{Aut}(H_8)\). The frozen419 wording is corrected by the195 successor and78-line scope note without overwriting the frozen file.',
 'negative_controls':[
  r'The finite map \(-I\) is inner and nonidentity: comparison with the identity up to inner composition does not imply conjugacy to the identity inside the automorphism group.',
  r'The extra finite frame represented by \((1,\overline{5I})\) defeats the claim that the reduced frame conditions force a unique parity. It is not asserted to lift to the globally normalized identity frame.'
 ],
 'exposure':'Source-aware mathematical review of the two frozen worker derivations. The finite control was authored separately by root from the stated definitions; this is not a new independent reconstruction of the native theorem.',
 'verdict':'PASS for the explicitly marked finite quotient, the conditional outer-class criterion, and the stated reduction on N, with the terminology correction incorporated.',
 'boundary':r'No actual GT counterexample or actual global-frame witness is constructed. No vanishing of \(\chi_{\mathrm{H17},8}\), full profinite H17 compatibility, native integral comparison, \(\xi_{2,3}=\tau+\psi_3\), or \(B_{\mathrm{rel}}=0\) is proved. This is not asserted to be a reduction equivalent to the entire native integral theorem.',
 'proof_pins':{str(p.relative_to(A)):h for p,h in pins.items()},
 'finite_control_completed_at_utc':control['actual_completed_at_utc'],
 'new_independence':0,'native_status_change':False,
}
old=(A/'INVENTORY.tsv').read_bytes()
assert sha(old)=='88d46ccfc71b2b8093594d58df821c2639533f317c4cf30644eff6cd93c5bfdb'
physical=io.StringIO(old.decode(),newline='').readlines()
reader=csv.reader(io.StringIO(old.decode(),newline=''),delimiter='\t')
fields=next(reader); previous=reader.line_num
header=''.join(physical[:previous]).encode(); rows=[]; records=[]
for cells in reader:
 assert len(cells)==22
 rows.append(dict(zip(fields,cells)))
 records.append(''.join(physical[previous:reader.line_num]).encode()); previous=reader.line_num
assert header+b''.join(records)==old and len(rows)==10511
index=next(i for i,r in enumerate(rows) if r['row_id']=='A-9b97d354672a8ccf6b46')
before=rows[index].copy(); row=before.copy()
assert row['status']=='' and row['source_id']=='E:GT_AFTER_H17:prop:lr-integral-cubic-beta'
event=dict(statement_id=row['source_id'],date=reviewed_at,who=review['actor'],type='targeted proof check',
 outcome='PASS for the marked modulo-eight dependency and conditional outer-class criterion; the native integral comparison remains undecided.',
 scope=r'Complete419-line attempt and195-line continuation checked with the78-line scope correction and independently authored exact finite control. The marked quotient has384 elements, its marked centralizer has6, and all24 scalar/frame cases satisfy the stated outer-composition criterion. On \(N\), the remaining finite condition is \(D(D-1)=d_xA(-1,-1)\pmod4\). Negative controls detect confusion with automorphism conjugacy and false finite frame uniqueness. No actual global-frame vanishing, complete native reduction, GT witness or new independence.',
 record=str((D/'ROOT_PROOF_REVIEW.json').relative_to(A)),check_id='C5-A-MARKED-H17-MOD8-ROOT-01')
checks=json.loads(row['checks']); assert isinstance(checks,dict)
assert not any(e['check_id']==event['check_id'] for e in checks['this_run'])
checks['this_run'].append(event); row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
row['processing_state']=r'Actual source-aware marked modulo-eight dependency check completed, including exact affine marking, outer-composition criterion and its derivative reduction on \(N\). The actual global-frame equality and the native integral identification remain undecided; finite ambiguity is not a GT counterexample.'
assert all(row[k]==before[k] for k in fields if k not in ['checks','processing_state'])
buf=io.StringIO(newline=''); csv.DictWriter(buf,fields,delimiter='\t',lineterminator='\n').writerow(row)
old_raw=records[index]; records[index]=buf.getvalue().encode(); new=header+b''.join(records)
ec=(A/'CHECK_EVENTS.tsv').read_bytes(); assert sha(ec)=='fb55697f18d34394dacb349a45d0bd72581536cdacc0a90dc67afc9e2a85b205'
er=csv.DictReader(io.StringIO(ec.decode(),newline=''),delimiter='\t'); events=list(er); ef=er.fieldnames
assert len(events)==283 and len(ef)==8 and set(ef)==set(event)
assert not any(e['check_id']==event['check_id'] for e in events)
buf=io.StringIO(newline=''); csv.DictWriter(buf,ef,delimiter='\t',lineterminator='\n').writerow(event); new_ec=ec+buf.getvalue().encode()
D.mkdir(parents=True)
(D/'BEFORE_NATIVE_RECORD.tsv').write_bytes(old_raw)
(D/'ROOT_PROOF_REVIEW.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'CHECK_EVENT.json').write_text(json.dumps(event,ensure_ascii=False,indent=2)+'\n')
def atomic(path,data):
 fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.marked-h17-')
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
