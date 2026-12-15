from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib,runpy
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI')
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'supports_blind23'
F=H/'supports_blind23';dest=B/'records/independent_supports_blind23';dest.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(F/'BEFORE.md')=='1c5f2086dec37473c9246a5d8b342c95c4e9eb858381b20b836421d7c5775a14'
assert sha(F/'adjust.py')=='d12cfece0f4785a1a6fea8103c526b5ec5c57a594e792aa04c0fc2b5b50691c8'
for f in F.iterdir():
 if f.is_file() and f.suffix in ('.md','.py','.sha256','.tsv','.json','.txt'):shutil.copy2(f,dest/f.name)
f=B/'chapters/open_supports.tex';old=f.read_text();u=runpy.run_path(str(dest/'adjust.py'))['extend'](old)
assert len(u)>len(old)+3900 and u.count('\\label')==old.count('\\label') and u.count('\\cite')==old.count('\\cite')
rr=json.loads((B/'records/frexB23/SUPPORT_RECEIPT.json').read_text())
p=B/'CHECK_EVENTS.tsv'
with p.open(newline='') as fp:v=list(csv.DictReader(fp,delimiter='\t'))
for n in (189,193,195,203,204,205,206):
 lab=rr['labels'][str(n)];why='Re-derived before access to the proofs; the same model. See records/independent_supports_blind23/BEFORE.md (time and digest preserved), COMPARISON.md, and the added arguments in §1.20. Strong substructures invariant under ambient automorphisms.'
 ids=[e for e,a in rr['original_changes'].items() if a['label']==lab]
 v.append(dict(statement_id=lab,date=NOW,who=WHO,type='independent re-proof',outcome=why,original_statement_id=';'.join(ids) or lab))
with p.open('w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=list(v[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(v)
f.write_text(u)
(B/'records/frexB23/COMPARISON.md').open('a').write('\n\n### Additional blind check, '+NOW+'\n\n'+why+' See also code/support_additions23.py. No new bibliographical premise or change of scope. The optional reduction via dual Ramsey was not used.\n')
print(NOW,len(u)-len(old),sha(f))
