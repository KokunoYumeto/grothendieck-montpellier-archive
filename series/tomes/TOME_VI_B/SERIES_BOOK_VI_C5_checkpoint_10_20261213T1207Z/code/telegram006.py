from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')




R=B/'records/telegram006'
changes={}
def edit(name,old,new):
 p=B/'chapters'/(name+'.tex')
 t=changes.get(p,p.read_text())
 assert t.count(old)==1, (name,old)
 changes[p]=t.replace(old,new)
edit('finite_models',r'''We use McDuff's realization theorem in the form proved by
Fiedorowicz \cite[Theorem~4.7, p.~321]{Fiedorowicz1984}, applied to a
connected simplicial model.''',r'''McDuff's realization theorem
\cite[Theorem~1, p.~313]{McDuff1979Direct}
gives the first assertion. We may use a connected simplicial model
as in Fiedorowicz \cite[Theorem~4.7, p.~321]{Fiedorowicz1984}.''')
edit('positive_words',r'''of McDuff, in the form recorded in \cite[proof of Lemma~4.3,
p.~356]{SchwedeWd25}.''',r'''of McDuff \cite[Lemma~4, p.~315]{McDuff1979Direct}.
Indeed both inclusions of the trivial monoid are right-free.
See also \cite[proof of Lemma~4.3, p.~356]{SchwedeWd25}.''')
edit('total_action_criterion',r'''Mitchell; see Mitchell's announcement
\cite[pp.~9--10]{Mitchell1973Oberwolfach} and Isbell's finite-family''',r'''Mitchell \cite[Theorem~1, p.~994, and Lemma~1, p.~995]{IsbellMitchell1973Direct}.
See also Mitchell's account
\cite[pp.~9--10]{Mitchell1973Oberwolfach} and Isbell's finite-family''')
edit('total_action_criterion',r'''finite. Isbell and Mitchell's example uses these ordered injections
\cite[pp.~9--10]{Mitchell1973Oberwolfach}''',r'''finite. Isbell and Mitchell used ordered injections to separate
affine filtering from ordinary filtering
\cite[Theorem~3, pp.~995--996]{IsbellMitchell1973Direct}.
See also \cite[pp.~9--10]{Mitchell1973Oberwolfach}''')
edit('predimension',r'''criterion of Isbell and Mitchell
\cite[pp.~9--10]{Mitchell1973Oberwolfach}''',r'''criterion of Isbell and Mitchell
\cite[Theorem~1, p.~994]{IsbellMitchell1973Direct}
\cite[pp.~9--10]{Mitchell1973Oberwolfach}''')
p=B/'TOME_references.bib'
assert 'McDuff1979Direct' not in p.read_text()
changes[p]=p.read_text().rstrip()+r'''

@article{McDuff1979Direct,
 author={McDuff, Dusa},title={On the classifying spaces of discrete monoids},
 journal={Topology},volume={18},pages={313--320},year={1979},
 doi={10.1016/0040-9383(79)90022-3},
 url={https://doi.org/10.1016/0040-9383(79)90022-3},keywords={verified}}
@article{IsbellMitchell1973Direct,
 author={Isbell, John and Mitchell, Barry},title={Exact colimits},
 journal={Bulletin of the American Mathematical Society},year={1973},volume={79},
 number={5},pages={994--996},doi={10.1090/S0002-9904-1973-13296-3},
 url={https://doi.org/10.1090/S0002-9904-1973-13296-3},keywords={verified}}
'''
L=rows(B/'LITERATURE.tsv');prov=rows(B/'PROVENANCE.tsv');inv=rows(B/'INVENTORY.tsv');tiers=rows(B/'SOURCE_TIERS.tsv');events=rows(B/'CHECK_EVENTS.tsv')
source='records/telegram006/RECEIPT.md'
links=[
 ('McDuff1979Direct','Dusa McDuff','On the classifying spaces of discrete monoids',1979,{'prop:wd25-prefix':'Lemma 4, p. 315, with the trivial monoid as the common submonoid.','prop:countable-monoid':'Theorem 1, p. 313, without size bounds. The countable refinement in the book is separate.'}),
 ('IsbellMitchell1973Direct','John Isbell and Barry Mitchell','Exact colimits',1973,{'thm:total-affine-exactness':'Theorem 1, p. 994 and Lemma 1, p. 995 for integral coefficients. The proof in the book covers the indicated coefficient rings.','lem:total-ordinal-affine-cones':'Theorem 3, pp. 995–996. The book supplies explicit interpolation with integer coefficients.','thm:total-ordered-injections':'Theorem 3, pp. 995–996. The extra totality and marked-point conclusions are separate.'})]
for k,n,t,y,labels in links:
 c=dict.fromkeys(L[0],'')
 c.update(key=k,access_tier='a',source='TOME_references.bib',reading_record=source,scope=' '.join(labels.values()),authors=n,title=t,date=str(y),used_in=' '.join(labels),how_used=' '.join(labels.values()),identifier=k)
 L.append(c)
 for lab,loc in labels.items():
  v=next(z for z in prov if '['+lab+']' in z['statement'])
  prov.append(dict(statement=v['statement'],role='uses',names=n,sources=k,locators=loc,new_and_whose='Direct attribution. '+loc,read=source,checked_by=WHO,checked_at=NOW))
  w=next(z for z in tiers if z['printed_label']==lab)
  w['human_inputs_access']+=' '+k+' '+loc
  w['search_record']+=' '+source
  for u in inv:
   if u['printed_label']==lab and u['status']:
    u['credited_to']+=' '+n+', '+loc
    u['checks']+=' '+WHO+' '+NOW+' direct source check in '+source+'.'
  events.append(dict(statement_id=lab,date=NOW,who=WHO,type='used and rechecked in this run',outcome=k+' '+loc+' Previously cited supporting sources retained. '+source,original_statement_id=lab))
assert not (R/'APPLIED.json').exists()
for p,t in changes.items():p.write_text(t)
for p,l in [('INVENTORY',inv),('LITERATURE',L),('PROVENANCE',prov),('SOURCE_TIERS',tiers),('CHECK_EVENTS',events)]:save(B/(p+'.tsv'),l)
js(R/'APPLIED.json',dict(at=NOW,who=WHO,changed={str(p.relative_to(B)):sha(p) for p in changes},new_placements=0))
add('REPORT','Direct sources received on 11 December', (R/'RECEIPT.md').read_text()+'\n\nThe direct locators are now inserted and logged in the bibliography, literature table, inventory and sources of the corresponding statements. Five check events were added. No change of status was counted.')

