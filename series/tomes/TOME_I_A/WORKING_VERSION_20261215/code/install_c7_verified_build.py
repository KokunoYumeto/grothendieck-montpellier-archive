"""Install a completed source-stable build and update exact PDF crosswalks."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re,shutil
import fitz
A=Path(__file__).resolve().parents[1]
rp=A/'records/C7_incremental_build_report.json'
r=json.loads(rp.read_text());assert r['source_stable']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,digest in r['source_files'].items():assert sha(A/name)==digest,name
installed=[]
for x in r['results']:
 assert x['status']=='COMPILED' and not any(x['diagnostics'].values()),x
 out=Path(x['output']);name=x['edition'];pdf=out/(name+'.pdf')
 assert sha(pdf)==x['sha256']
 for ext in ('.pdf','.log'):shutil.copyfile(out/(name+ext),A/(name+ext))
 with fitz.open(A/(name+'.pdf')) as d:pages=len(d)
 assert sha(A/(name+'.pdf'))==x['sha256']
 blg=(out/(name+'.blg')).read_text(errors='replace')
 warnings=[l for l in blg.splitlines() if l.startswith('Warning--')]
 installed.append(dict(edition=name,pages=pages,bytes=pdf.stat().st_size,sha256=x['sha256'],bibtex_warning_count=len(warnings),bibtex_warning_scope='Existing missing-field bibliography warnings; full .blg retained in task build directory.'))
def group(s,i):
 assert s[i]=='{';depth=1;j=i+1
 while depth:
  if s[j]=='{':depth+=1
  elif s[j]=='}':depth-=1
  j+=1
 return s[i+1:j-1],j
normal=next(x for x in r['results'] if x['edition']=='TOME')
aux=(Path(normal['output'])/'TOME.aux').read_text()
labels={}
for m in re.finditer(r'\\newlabel\{([^}]+)\}\{',aux):
 body,end=group(aux,m.end()-1)
 number,j=group(body,0);page,k=group(body,j);labels[m.group(1)]=(number,page)
p=A/'LIBRARY_LINKS.tsv'
with p.open() as f:reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
for row in rows:
 assert row['label'] in labels,row['label']
 row['theorem_number'],row['page']=labels[row['label']]
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
r['installation']={'installed_utc':now,'source_hashes_rechecked':True,'editions':installed,'crosswalk_rows_refreshed':len(rows),'all_crosswalk_labels_matched':True}
rp.write_text(json.dumps(r,indent=2)+'\n')
text='\n\n## Current accepted-source pair — '+now+'\n\nBoth editions completed the bibliography and settling passes on unchanged active source hashes. All final TeX diagnostic gates are empty: errors, overfull boxes, missing glyphs, undefined references/citations, duplicate labels and rerun requests. This pair includes the accepted carry, finite-quadratic, gerbe and theta block through original1202. Original1198 remains open only at its extended boundary clause.\n\n'
for x in installed:text+='- '+x['edition']+': '+str(x['pages'])+'pages; '+str(x['bytes'])+'bytes; SHA-256 '+x['sha256']+'; '+str(x['bibtex_warning_count'])+' BibTeX missing-field warnings.\n'
text+='\nAll '+str(len(rows))+' result links matched the current normal auxiliary labels and were refreshed. PDFs and matching final logs were installed and read back. No full-volume visual audit is claimed; exact diagnostics and source hashes are in records/C7_incremental_build_report.json.\n'
with (A/'PROOFREAD.md').open('a') as f:f.write(text)
print(json.dumps(r['installation'],indent=2))
