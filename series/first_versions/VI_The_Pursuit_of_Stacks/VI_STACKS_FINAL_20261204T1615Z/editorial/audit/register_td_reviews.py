from pathlib import Path
import csv, re, hashlib
base=Path('work/editorial')
a=base/'audit'
def read(p):
 with p.open() as f: return list(csv.DictReader(f,delimiter='\t'))
def write(p, data):
 with p.open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
expert={r['arc']:r for p in ('T_INDEPENDENT_EXPERT.tsv','D10_32_INDEPENDENT.tsv') for r in read(a/p)}
tfield=read(base/'SEARCH_topos.tsv')
dfield=read(base/'SEARCHES_descent.tsv')
groups=[1,26,27,30,28,3,4,6,31,32,8,29,9,8,36,11,12,9,13,14,15,16,17,18,19,21,21,25,20,33,33,35,24,23,22]
hashes=[]
for prefix in ['T','D']:
 out=[]
 for arc,v in expert.items():
  if not arc.startswith(prefix):continue
  cp=base/'chapters'/f'{arc}.tex'; rowsfile=base/'records-by-author'/f'{arc}.tsv'
  for p in (cp,rowsfile):
   hashes.append(dict(arc=arc,file=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
  for r in read(rowsfile):
   k=r['kind']; note=v['expert_test']
   if k=='IDEAS':note=v['archive_witness']+' — '+note
   if k=='LITERATURE':note=v['source_verification']+' | Edition-level attribution: '+r['checked_statement']
   if k=='PASSAGE':
    c,n,lo,hi=re.search(r'(\d+(?:-\d+)?)/(\d+), lines (\d+)[–-](\d+)',r['source_or_locator']).groups()
    p=Path('source/his_french',c,f'{c}_scan{n}.tex')
    data='\n'.join(p.read_text().splitlines()[int(lo)-1:int(hi)]); assert data.strip()
    note=f'{c}/{n} original French; lines {lo}–{hi}, SHA-256 '+hashlib.sha256(data.encode()).hexdigest()+' | '+r['checked_statement']
   if k=='FIELD':
    sr=tfield[groups[int(arc[1:])-1]-1] if prefix=='T' else next(z for z in dfield if z['query'].startswith(arc+' '))
    note='Dated search witness: '+sr['query']+' | caveat or decision: '+sr['decision']
    if arc=='T22':note+=' | Rechecked Theorem A examples, mapping-cylinder/retract argument B and separation C against source manuscript.'
   if k=='RESULTS':
    note=({'T04':'Concordance and independent direct-image checks only. Separate original unavailable.','D22':'Absolute linearization theorem cited with proof cross-reference; no local-coefficient consequence claimed.'}.get(arc,'Archive argument; no separate project theorem claimed by this row.'))
   if k=='CHECK' and arc=='T22':
    note={'weakloc-A':'Two-component comma obstruction; localizer witnesses separate sesquilinear closure, finite exceptions and countable exceptions, cf. T expert checks and independent accession notes.','weakloc-B':'Checked retract and composable-pair saturation, cofibration cylinder plus forward gluing, and transfer through the simplicial construction. Transfinite induction uses arbitrary filtered closure.','weakloc-C':'The four examples separate absolute/relative Theorem A, gluing, sequence closure and arbitrary filtered closure. Relative detection needs the additional hypotheses.'}[r['id']]
   out.append(dict(arc=arc,record=k,id=r['id'],section=r['section'],checked_against=r['source_or_locator'],independent_basis=note))
 write(a/f'{prefix}_INDEPENDENT_ROWS.tsv',out)
write(a/'TD_REVIEWED_FILES.tsv',hashes)
