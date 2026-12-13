#!/usr/bin/env python3
"""Record the complete root-checked parallel-arrow slice calculation."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil

b=Path(__file__).resolve().parents[1]
src=Path('/tmp/SERIES_BOOK_VI/recovery_after_outage/editorial_galois/editorial_ii4')
dst=b/'records/editorial_ii4'
shutil.copytree(src,dst,dirs_exist_ok=True)
now=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
eid='E:DER_EDITORS_ANSWERS:II.4'
label='reg:editorial-parallel-arrow-slice'
locator='records/editorial_ii4/editorial_parallel_arrow_slice.tex'
statement=r'''Let \(X\) have two objects \(0,1\), two distinct arrows \(a,b:0\to1\), and no further nonidentity arrows. Its slice \(\Phi=X/1\) has objects \(A=(0,a)\), \(B=(0,b)\), and \(T=(1,\mathrm{id}_1)\), with only the two nonidentity arrows \(A\to T\) and \(B\to T\). Thus \(\Phi\setminus\{T\}\) is a disconnected open subcategory with two objects, and \(\Phi\) is not irreducible. Here open means a full object sieve; a nonempty category is irreducible exactly when every pair of its objects has a common predecessor. In particular, \(X\) itself is irreducible, whereas its slice is not.'''
scope='Every clause of the indexed answer is checked: the slice and its terminal object, the entire complement, the sieve convention, disconnectedness, failure of irreducibility, and the equivalence with common predecessors. Nonemptiness is explicit. No surrounding assertion of Proposition 2.1 is silently included.'
check='Root read the complete candidate proof and exact original row, checked all slice morphisms and both directions of the sieve equivalence, read primary manuscript pp. 11--15 (printed pp. 7--9), and actually viewed physical PDF p. 11. Distinct targeted review after proof exposure; not blind; no formal certificate or human expert review.'
loci='Grothendieck Chapter II, manuscript pp. 12--13 and 15; printed pp. 7--9; counterexample and symbol gloss printed p. 9, physical PDF p. 11.'
reading='Official 8 July 2001 edition, Der-ChII-234.pdf, SHA256 1b4020301695b671d9132cc6da4e7e359d8af4af215b46eb85e7bcc1ae8cb140. Root read the complete local argument and viewed the exact counterexample page; no autograph or whole-book reading is claimed.'
proof='\n'.join(x for x in (dst/'editorial_parallel_arrow_slice.tex').read_text().splitlines() if not x.startswith('%')).strip()

def rows(n):
 with (b/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); a=list(r); return r.fieldnames,a
def save(n,f,a):
 with (b/n).open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=f,delimiter='\t',lineterminator='\n'); w.writeheader();w.writerows(a)

f,a=rows('INVENTORY.tsv'); before={r['row_id']:dict(r) for r in a}
r=next(r for r in a if r['source_id']==eid)
assert not r['status']
r.update(statement=statement,place='Verification registry; '+locator,printed_label='not separately numbered; '+label,status='known, cited',checks=check,credited_to='Grothendieck; Künzer; Malgoire; Maltsiniotis; AI lineage recorded separately',reason=scope,processing_state='exact original scope admitted; complete routine proof in registry',source_title='The slice of a parallel-arrow category',printed_components=label)
assert [r['row_id'] for r in a if r!=before[r['row_id']]]==['B-00241']
save('INVENTORY.tsv',f,a)
original_decisions=sum(r['source']=='index' and bool(r['status']) and not r['status'].startswith('open') for r in a)
f,a=rows('RESULTS_REGISTRY.tsv'); assert eid not in {r['instance'] for r in a}
a.append(dict(instance=eid,statement=statement,method='The slice of a parallel-arrow category',printed_components=label,proof=proof,quantifier_check=scope,check=check,locator=locator,origin='known',origin_scope='Known counterexample and explicit editorial symbol correction; exact source access tier (a). No new numbered result or priority claim.',statement_faithfulness=scope,formal_or_ai_check=check,human_expert_review='none recorded',human_provenance='Grothendieck; Künzer; Malgoire; Maltsiniotis; GrothendieckDerivateursIIEdition; '+loci,ai_credit='Current complete proof by GPT-6 Astra (OpenAI), ChatGPT Pro mode, editorial_galois; distinct root verification. Inherited AI answer is credited as such, not as a human source.',results_library_number='No number assigned in the supplied library index',results_library_url='No link assigned in the supplied library index'))
save('RESULTS_REGISTRY.tsv',f,a); registry_count=len(a)
f,a=rows('PROVENANCE.tsv'); assert len(f)==9
a.append(dict(statement=eid+' ['+label+']',role='uses',names='Grothendieck;Künzer;Malgoire;Maltsiniotis',sources='GrothendieckDerivateursIIEdition',locators=loci,new_and_whose='No new theorem. Explicit full calculation by GPT-6 Astra (OpenAI), ChatGPT Pro mode, editorial_galois; full distinct root review.',read=reading,checked_by=who,checked_at=now));save('PROVENANCE.tsv',f,a)
f,a=rows('CHECK_EVENTS.tsv');a.append(dict(statement_id=label,date=now,who=who,type='full exact-scope proof and primary-source review; registry admission',outcome='PASS; known, cited. '+check+' '+scope,original_statement_id=eid));save('CHECK_EVENTS.tsv',f,a)
(dst/'ROOT_REVIEW.md').write_text('# Root review of the parallel-arrow slice\n\n'+statement+'\n\n'+scope+'\n\n'+check+'\n\n'+reading+'\n\nThe two singleton lower objects are disjoint nonempty sieves. Thus the proof uses the exact irreducibility criterion, rather than disconnectedness of an arbitrary subcategory. The lower object in the original parallel-arrow category is a common predecessor, but is not initial because the two outgoing arrows are distinct.\n\nChecked at '+now+' by '+who+'.\n')
receipt=dict(checked_at=now,checked_by=who,original=eid,row_id='B-00241',status='known, cited',proof=locator,proof_sha256=hashlib.sha256((dst/'editorial_parallel_arrow_slice.tex').read_bytes()).hexdigest(),original_decisions=original_decisions,original_open=1,registry_count=registry_count,printed_statement_change=0,qualifying_new_movement=True,blind=False,whole_tome_complete=False)
(dst/'ADMISSION_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
with (b/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## Parallel-arrow slice decision — '+now+'\n\nExact original II.4 is admitted as known, cited, with its full proof in the registry. This is the third genuinely new original decision after review 05. Totals: 100 original decisions plus one open row, 17 routine registry entries, and 137 numbered statements. II.3 remains undecided because the plural corrections in its original answer have not all been identified; the verified partial argument is retained separately.\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
