"""Record explicit, completed manual visual inspections; never infers viewing.

Call record only after actually looking at every contact sheet and the listed
full-size images. Gate every entry on the final two-pass receipt and exact hashes.
"""
from pathlib import Path
import json, hashlib, datetime

O=Path(__file__).resolve().parents[1]
R=O/'reports'
ASSIGNED=['AR12_FR_lecture','AR12_FR_complet','AR13_FR_lecture','AR13_FR_complet','AR13_EN_reading','AR13_EN_full','AR156-3_EN_reading','AR156-3_EN_full']

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def receipt(edition):
    start=json.loads((R/'FINAL_BUILD_PLAN.json').read_text())['started_utc']
    rows=[]
    for path in (R/'compile_receipts').glob(edition+'_*.json'):
        d=json.loads(path.read_text())
        if d.get('started_utc','')>=start and d.get('passes')==2 and d.get('exit_code')==0:
            if d['pdf_sha256']==sha(O/(edition+'.pdf')) and all(sha(O/n)==h for n,h in d['input_sha256'].items()):
                rows.append((d['started_utc'],path,d))
    if not rows: raise ValueError('No matching successful final receipt for '+edition)
    _,path,d=max(rows)
    return path,d

def record(edition,full_size,extra,observations,findings=None):
    path,rec=receipt(edition)
    plan_path=R/'visual_plan'/(edition+'.json')
    plan=json.loads(plan_path.read_text())
    assert plan['pdf_sha256']==rec['pdf_sha256']
    target=R/'VISUAL_REVIEW_FINAL_motives.json'
    data=json.loads(target.read_text()) if target.exists() else {'reviewer':'GPT-6 Astra, motives agent','assigned':ASSIGNED,'method':'Actual visual inspection of every planned contact-sheet page, with separately listed full-size and extra pages; final two-pass receipt and current hashes checked before recording. This is a sample, not a visual inspection of every PDF page.','editions':{}}
    pages=sorted({x['physical_page'] for x in plan['pages']}|set(extra))
    assert set(full_size)<=set(pages)
    extras=[]
    for n in extra:
        im=O/'renders/final'/edition/f'extra_p{n:04d}.png'
        assert im.exists(),str(im)
        extras.append({'physical_page':n,'render':str(im.relative_to(O)),'render_sha256':sha(im)})
    prior=data['editions'].get(edition)
    if prior and prior['pdf_sha256']!=rec['pdf_sha256']:
        data.setdefault('historical_editions',{}).setdefault(edition,[]).append(prior)
    data['editions'][edition]={'status':'pass' if not findings else 'findings','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pdf_sha256':rec['pdf_sha256'],'physical_pages_total':plan['physical_pages'],'compile_receipt':str(path.relative_to(O)),'receipt':rec,'visual_plan':str(plan_path.relative_to(O)),'visual_plan_sha256':sha(plan_path),'contact_sheets_actually_viewed':plan['contact_sheets'],'planned_physical_pages_actually_viewed':[x['physical_page'] for x in plan['pages']],'extra_pages_actually_viewed':extras,'all_physical_pages_actually_viewed':pages,'full_size_physical_pages_actually_viewed':sorted(set(full_size)),'observations':observations,'findings':findings or [],'pdf_hash_rechecked_after_review':sha(O/(edition+'.pdf'))==rec['pdf_sha256']}
    data['pending']=[x for x in ASSIGNED if x not in data['editions'] or data['editions'][x]['status']=='superseded_pending_rebuild']
    target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    write_md(data)
    print(edition,'recorded:',len(pages),'pages viewed,',len(set(full_size)),'full-size; pending:',len(data['pending']))

def write_md(data):
    lines=['# Final PDF visual review — motives agent','',data['method'],'','All page numbers below are **physical PDF pages**, not printed folios. A pass records the inspected sample only. No content or style changes were made by the reviewer.','', '## Status','', '| Edition | PDF pages | Pages actually viewed | Full-size pages | Result |','|---|---:|---:|---:|---|']
    for e in ASSIGNED:
        r=data['editions'].get(e)
        lines.append(f"| {e} | {r['physical_pages_total']} | {len(r['all_physical_pages_actually_viewed'])} | {len(r['full_size_physical_pages_actually_viewed'])} | {r['status']} |" if r else f'| {e} | — | — | — | pending final receipt/review |')
    for e in ASSIGNED:
        if e not in data['editions']:continue
        r=data['editions'][e]
        lines.extend(['',f'## {e}','',f"PDF SHA-256: `{r['pdf_sha256']}`.",'',f"Successful matching two-pass receipt: `{r['compile_receipt']}`. Reviewed at {r['reviewed_utc']}; PDF hash rechecked afterward: {r['pdf_hash_rechecked_after_review']}.",'','Pages actually viewed: '+', '.join(map(str,r['all_physical_pages_actually_viewed']))+'.','','Full-size images actually viewed: '+', '.join(map(str,r['full_size_physical_pages_actually_viewed']))+'.','','Observations:',''])
        lines.extend('- '+x for x in r['observations'])
        lines.extend(['','Findings: '+('None requiring correction in the inspected pages.' if not r['findings'] else json.dumps(r['findings'],ensure_ascii=False)), ''])
    lines.extend(['','## Scope and reproducibility','','The JSON report lists every viewed contact sheet and its page membership, the extra renders and their hashes, the exact PDF hash, the matched compilation receipt, the plan hash, the full-size page list, and concrete observations. Rendering alone was not counted as looking at a page. Earlier baseline reviews are separate and do not stand in for these final-hash inspections.'])
    (R/'VISUAL_REVIEW_FINAL_motives.md').write_text('\n'.join(lines)+'\n')
