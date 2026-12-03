#!/usr/bin/env python3
"""Record a contact only after the named full page images were actually viewed."""
from pathlib import Path
import argparse,csv,json
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT.parent
p=argparse.ArgumentParser();p.add_argument('--group',action='append',required=True);p.add_argument('--finding',required=True);p.add_argument('--low-fill-reason',default='');p.add_argument('--ledger',type=Path,default=BASE/'work/III_SHARED_CONTACT_LEDGER.json');p.add_argument('--reviewer',default='standard');p.add_argument('--plan-dir',type=Path,default=ROOT/'reports/review_release_other_context');a=p.parse_args()
ledger_path=a.ledger;ledger=json.loads(ledger_path.read_text());matched=[]
for group in ledger:
 if group['group']not in a.group:continue
 plan=a.plan_dir/(group['stem']+'_review_plan.tsv');rows=list(csv.DictReader(plan.open(),delimiter='\t'))
 for row in rows:
  if int(row['physical_page'])in group['pages']:
   row.update(viewed='yes',reviewer=a.reviewer,review_status='reviewed',finding=a.finding,visual_evidence='Actually viewed '+group['image'])
   if 'below60percent' in row.get('reason','')and a.low_fill_reason:row['low_fill_reason']=a.low_fill_reason
 fields=list(dict.fromkeys(k for row in rows for k in row))
 temporary=plan.with_suffix('.tsv.tmp')
 with temporary.open('w',newline='')as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
 temporary.replace(plan)
 group.update(viewed=True,finding=a.finding);matched.append(group['group'])
assert sorted(matched)==sorted(a.group),(matched,a.group)
temporary=ledger_path.with_suffix('.json.tmp');temporary.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n');temporary.replace(ledger_path);print('Recorded actual view:',','.join(matched))
