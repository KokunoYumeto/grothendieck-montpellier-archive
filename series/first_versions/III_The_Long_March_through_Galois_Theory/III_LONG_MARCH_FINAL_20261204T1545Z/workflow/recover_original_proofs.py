"""Restore named previous-input proof modules, checking each against the supplied manifest."""
from pathlib import Path
import zipfile,csv,hashlib,shutil
root=Path(__file__).resolve().parents[1]
recover=root/'working/source-recovery'
archive=next(recover.glob('06_VOL_I_A*'))
ledger=root/'deliver/planning/galois/arithmetic-missing.tsv'
folder=recover/'original-arithmetic'; folder.mkdir(exist_ok=True)
for f in (root/'source/volumes/VOL_I_A_TOWER/papers/arithmetic_quotient').glob('*.tex'):
 shutil.copy2(f,folder/f.name)
rows=[]
with zipfile.ZipFile(archive) as z:
 for r in csv.DictReader(ledger.open(),delimiter='\t'):
  data=z.read(r['attachment_path'])
  sha=hashlib.sha256(data).hexdigest()
  assert sha==r['sha256'],r
  (folder/r['manuscript_file']).write_bytes(data)
  rows.append([r['manuscript_file'],r['attachment_path'],sha])
with (root/'deliver/planning/galois/recovered-arithmetic-sources.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['module','verified_source_member','sha256']);w.writerows(rows)
print(len(rows),'modules restored at their exact required hashes;',len(list(folder.glob('*.tex'))),'files in assembled proof directory')
