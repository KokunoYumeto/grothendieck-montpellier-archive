from pathlib import Path
import csv,json,hashlib,re,collections
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
R=B/'records/strict_answer';H=Path('/tmp/SERIES_BOOK_VI');S=H/'source_b'
P=H/'editorial_primary';A=H/'recovery_after_outage/editorial_galois/editorial_ii6/primary'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
utc=datetime.now(timezone.utc).isoformat()
readings={}
def record(key,p,scope,url=None,kind="human"):
 readings[key]=dict(scope=scope,kind=kind,source=url or str(p.relative_to(S)),sha256=sha(p) if p else None,bytes=p.stat().st_size if p else None)

import shutil
U=H/'strict_source_review'
shutil.copy2(U/'W_INFINITY_COMPARISON.md',R/'W_INFINITY_COMPARISON.md')
record('Sweeney2025vOne',U/'source_0.pdf','First version, Definition 2.3 p. 4 and Example 8.2 pp. 13–14 including the projective resolution. Not cited from the second version.','https://arxiv.org/pdf/2502.05276v1')
record('GrothendieckStrictQuestion',U/'DerVI.pdf','Edition Chapter VI, ms. 171 and 186–187, printed pp. 104, 115–116. Also original 157-2, scan 240 ms. 186 inspected by root; range_receipt.json gives partial object hashes, not a whole scan hash.','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChVI-345.pdf')
record('GrothendieckDerivateursXI',U/'DerXI.pdf','Theorems 1 and 2, edition pp. 1 and 4, ms. 127 and 131. Root read argument including the torsor issue pp. 2–3. Direct proof via Theorem B used for the disputed implications.','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXI-890.pdf')
record('GrothendieckDerivateursXII',U/'DerXIIa.pdf','Also Chapter XII, ms. 51–53, Theorem 3, Definition 4, fibre axiom, pp. 36–39. Original French transcription scans 102–104 read by root.','https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIa-012.pdf')
record('Quillen1973',U/'Quillen1973.pdf','Additional reading in §1, p. 95 bisimplicial construction and pp. 96–97 canonical comparison. Scope reported in W_INFINITY_COMPARISON.md.','https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Quillen-Higher-I.pdf')
record('Hovey1999',S/'library/Hovey1999/Hovey1999.txt','Proposition 4.2.8 pp. 109–110, proof, simplicial lifting for the endpoint path object.')
record('Lurie2009HigherTopos',S/'library/Lurie2009HTT/chap0-appendix.tex','Appendix A.2.7, right properness of the Kan model structure, statement and references rather than an independent proof.')
record('Hatcher2002',S/'library/C2_Hatcher2002/C2_Hatcher2002.txt','Theorem 4.32 and Corollary 4.33 including proof pp. 366–368. Other loci preserved in earlier records.')
status=dict(at_utc=utc,readings=readings,source_scope='The earlier records remain in force for the other cited works. Statements and argument boundaries, not whole-article reviews. See COMPARISON.md and W_INFINITY_COMPARISON.md for individual roles.')
(R/'SOURCE_RECORD.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n')
lit=rows(B/'LITERATURE.tsv')
for x in lit:
 if x['key'] in readings:
  a=readings[x['key']]
  x['access_tier']='a' if a['kind']=='human' else 'AI comparison only'
  x['scope']=(x['scope']+' '+a['scope']).strip() if a['scope'] not in x['scope'] else x['scope'];x['reading_record']='records/strict_answer/SOURCE_RECORD.json; '+x['reading_record'] if 'strict_answer/SOURCE_RECORD.json' not in x['reading_record'] else x['reading_record']
save(B/'LITERATURE.tsv',lit)
lib={r['eid']:r for r in rows(S/'index/LIBRARY.tsv')}
aux={k:(num,page) for k,num,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',(B/'TOME.aux').read_text(),re.M)}
res=[]
for x in rows(B/'INVENTORY.tsv'):
 eid=x['source_id'];label=x['printed_label']
 if x['source']=='index' and eid in lib and label in aux:
  num,page=aux[label];res.append(dict(eid=eid,library_number=lib[eid]['library_number'],tome='TOME_VI_B',label=label,theorem_number=num,page=page))
assert len(res)==28,len(res)
save(B/'LIBRARY_LINKS.tsv',res)
print(len(res),len(lit),len(readings))


