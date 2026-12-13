"""Correct a TSV boolean interpretation and make determinant variance explicit."""
from pathlib import Path
from datetime import datetime,timezone
import csv,io,json,hashlib
r=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
p=r/'records/CH03_SOURCE_LABEL_CONCORDANCE.tsv';old=p.read_bytes();rows=list(csv.DictReader(io.StringIO(old.decode()),delimiter='\t'))
flags={x['delta_item_id']:x['scope_remark'].lower()=='true' for x in csv.DictReader((r/'records/CH03_SCOPED_APPLICATION_POST14_FORMAL_DESTINATIONS.tsv').open(),delimiter='\t')}
changes=[]
for x in rows:
 if x['source_table']=='CH03_SCOPED_APPLICATION_POST14_FORMAL_DESTINATIONS.tsv':
  v='Scope remark' if flags[x['occurrence_id']] else 'Formal declaration; exact hypothesis and status retained in inventory.'
  if x['scope']!=v:changes.append({'occurrence':x['occurrence_id'],'old':x['scope'],'new':v});x['scope']=v
assert len(changes)==15
s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);new=s.getvalue().encode()
with (r/'records/history/CH03_SOURCE_LABEL_CONCORDANCE_before_boolean_correction.tsv').open('xb') as f:f.write(old)
p.write_bytes(new)
q=r/'NOTATION.md';oldnote=q.read_bytes();text=oldnote.decode();a='L^(kr) tensor p*det(p*L^k)^(-1)';b='$L^{kr} \\otimes p^*\\det(p_*L^k)^{-1}$';assert text.count(a)==1
newnote=text.replace(a,b).encode()
with (r/'records/history/NOTATION_before_determinant_variance_correction.md').open('xb') as f:f.write(oldnote)
q.write_bytes(newnote)
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','cause':'String False is truthy in Python; the initial ancillary concordance scope field misclassified15 formal rows as scope remarks. Interpret the explicit True/False string. The printed NOTATION source-label table never displayed this ancillary scope field.','changes':changes,'concordance_rows':len(rows),'formal_declarations_in_later17':15,'scope_remarks_in_later17':2,'old_concordance_sha256':sha(old),'new_concordance_sha256':sha(new),'old_notation_sha256':sha(oldnote),'new_notation_sha256':sha(newnote),'determinant_variance':'p^* is pullback and p_* inside the determinant is direct image; formula unchanged.','master_or_proof_changes':0}
out=r/'records/CH03_NOTATION_METADATA_CORRECTION.json'
with out.open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='changes'},indent=2))
