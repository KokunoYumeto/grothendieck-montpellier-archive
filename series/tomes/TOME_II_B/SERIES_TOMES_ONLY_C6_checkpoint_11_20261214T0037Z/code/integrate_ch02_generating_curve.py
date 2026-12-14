"""Insert the final known generating-curve consequence with exact receipts."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

R=Path(__file__).resolve().parents[1]
W=R.parent/'tmp_work_cp06/root'
stamp=datetime.now(timezone.utc).isoformat()
for name,dest in [
 ('ch02_generating_curve_h1_derivation.md','records/derivations/ch02_generating_curve_h1_derivation.md'),
 ('ch02_generating_curve_h1_first_save.json','records/CH02_H1_FIRST_SAVE.json'),
 ('CH02_H1_PRIMARY_RECEIPT.json','records/CH02_H1_PRIMARY_RECEIPT.json'),
 ('CH02_H1_INSERTION_PROPOSAL.json','records/CH02_H1_INSERTION_PROPOSAL.json'),
 ('02_generating_curve_hone.tex','chapters/02_generating_curve_hone.tex')]:
 p=R/dest
 assert not p.exists(),str(p)
 p.write_bytes((W/name).read_bytes())
main=R/'chapters/02_cycle_equivalence.tex'
s=main.read_text()
needle='\\section{Nonproper parameters and integral comparison}'
assert s.count(needle)==1
prior=hashlib.sha256(main.read_bytes()).hexdigest()
s=s.replace(needle,'\\input{chapters/02_generating_curve_hone}\n\n'+needle)
main.write_text(s)
p=R/'LITERATURE.tsv'
with p.open() as f:
 rd=csv.DictReader(f,delimiter='\t');fields=rd.fieldnames;rows=list(rd)
milne=[x for x in rows if list(x.values())[0]=='MilneAV'];assert len(milne)==1
for key,val in milne[0].items():
 if 'Theorem 10.15' in val:
  milne[0][key]+='; generating-curve consequence: I Proposition10.1 p42, Theorem12.1 p55, Theorems18.2–18.5 pp72–73, III Corollary9.6 pp114–115; exact root reopening receipt CH02_H1_PRIMARY_RECEIPT.json'
with p.open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=fields,delimiter='\t');wr.writeheader();wr.writerows(rows)
p=R/'CHECK_EVENTS.tsv';before=p.read_bytes()
with p.open() as f:
 rd=csv.DictReader(f,delimiter='\t');fields=rd.fieldnames;events=list(rd)
event=dict(event_id='TOME-II-B-CH02-GENERATING-CURVE-H1',statement_id='known:generating-curve-hone',date=stamp,
 who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root',
 type='used and rechecked in this run',
 outcome='Known Jacobian consequence. Pointed generating curve induces integral l-adic H1 injection for l invertible, and integral Betti injection over C. q∘s=[m] gives s*q*=m on torsion-free H1; Abel map identifies first cohomology. [l] on an elliptic curve rejects finite-coefficient injection. No curve-point surjectivity in dimension greater than one.',
 record='records/derivations/ch02_generating_curve_h1_derivation.md; records/CH02_H1_PRIMARY_RECEIPT.json',
 provenance='current run',source_ids='CH02-LEAF-042; cote14/038 line33; MilneAV I10.1, I12.1, III9.6')
assert event['event_id'] not in {e['event_id'] for e in events}
with p.open('a',newline='') as f:
 csv.DictWriter(f,fieldnames=fields,delimiter='\t').writerow(event)
assert p.read_bytes().startswith(before)
receipt={'at_utc':stamp,'main_before_sha256':prior,'main_after_sha256':hashlib.sha256(main.read_bytes()).hexdigest(),
 'inserted_sha256':hashlib.sha256((R/'chapters/02_generating_curve_hone.tex').read_bytes()).hexdigest(),
 'event':event,'current_events':1+sum(e['provenance']=='current run' for e in events),
 'scope':'Known input and exact manuscript correction; no new novelty claim and no automatic source-row admission.'}
(R/'records/CH02_H1_INTEGRATION.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
with (R/'records/HOW_THE_RUN_WORKED.md').open('a') as f:
 f.write('\n## '+stamp+' — Generating-curve first cohomology\n\nThe leaf-level admission audit isolated the unprinted H1 clause on cote14/038. The existing complete-reducibility argument suggested factoring through the Jacobian and multiplying a quasi-inverse. Root wrote that consequence with its prior exposure disclosed, then reopened MilneAV III Corollary9.6 pp114–115 and the supporting free-lattice and period descriptions. The coefficient distinction is tested by [ell] on an elliptic curve: integral injection survives while mod-ell injection fails. This is printed as a known consequence, not a new finding.\n')
print(json.dumps({'current_events':receipt['current_events'],'label':'known:generating-curve-hone'}))
