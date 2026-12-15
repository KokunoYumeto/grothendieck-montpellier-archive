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


T=B/'chapters/stable_coefficients.tex'
s=T.read_text()
parts={
'components':r"""The positive-degree comparison in the proof of
\cite[Lemma~5.3, p.~6, after (5.3)]{ChuangLazarevCoeff29}
can miss whole summands. In the formula for \(\Theta_X\)
in \cite[proof of Theorem~5.3.4, p.~26]{RaptisRiveraCoeff30}
one must use conjugation in the multiplication.
Both issues occur for the rational homology of
\(\Omega\mathbb {RP}^2\).""",
'toen':r"""On connected pointed spaces over \(\mathbb Q\),
\(P\)-equivalence implies \(\mathcal O\)-equivalence.
The converse fails for \(BC_2\to *\)."""}
inv=rows(B/'INVENTORY.tsv');prov=rows(B/'PROVENANCE.tsv');ties=rows(B/'SOURCE_TIERS.tsv')
ev=rows(B/'CHECK_EVENTS.tsv')
N=B/'records/stable30'
docs=json.loads((N/'statements.json').read_text())
for k,stmt in parts.items():
 l='rem:coeff30-'+k
 d=next(t for t in docs if t['label']==l)
 old=r'\begin{remark}['+d['title']+']\n\\label{'+l+'}\n'
 assert s.count(old)==1
 a=s.index(old)+len(old)
 b=s.index(r'\end{remark}',a)
 proof=s[a:b].strip()
 if k=='components':
  proof=proof.replace('Two details of the proofs\nare worth separating. Write', 'Write')
  proof=proof.replace('The map from loops of the cover includes the identity summand.',r"""Indeed each component is equivalent to the identity component
by translation by any one of its points. Lifting loops to the
universal cover identifies the identity component. Thus the
map from loops of the cover includes the identity summand.""")
 else:
  proof=proof.replace('the sign representation detects a\nnontrivial affine completion.',r"""the sign representation
\(C_2\to\mathbb G_m(\mathbb Q)\) cannot factor through the
trivial group. Thus the affine completion is nontrivial,
so the criterion of the same lemma fails.""")
 s=s[:a-len(old)]+old.replace('begin{remark}','begin{counterexample}')+stmt+'\n\\end{counterexample}\n\\begin{proof}\n'+proof+'\n\\end{proof}'+s[b+len(r'\end{remark}'):]
 d.update(env='counterexample',statement=stmt)
 row=next(y for y in inv if y['source_id']==l)
 row.update(kind='counterexample',statement=stmt)
 pr=next(x for x in prov if '['+l+']' in x['statement'])
 pr['statement']=pr['statement'].replace('Remark ','Counterexample ')
 ev.append(dict(statement_id=l,date=NOW,who=WHO,type='targeted proof check',outcome='Separated the argument from its statement. Componentwise translation and the sign representation give the counterexamples. Historical label retained.',original_statement_id=l))
T.write_text(s)
js(N/'statements.json',docs)
q=B/'chapters/spectral_tests.tex'
k='BakerRichterSpec30'
assert k not in q.read_text()
q.write_text(q.read_text().replace('applies to suspension spectra.\n\nTake',r"""applies to suspension spectra.

There is a second proof, directly before reduction modulo
\(p\). Use the Adams splitting
\[
                 KU_{(p)}\simeq
                    \bigvee_{i=0}^{p-2}\Sigma^{2i}E(1)
\]
as recorded in
\cite[Introduction, p.~692]{BakerRichterSpec30}.
Smash with the cofiber of the map being tested. The term
\(i=0\) detects vanishing in one direction and the finite sum
of shifts gives the other.

Take"""))
assert k in q.read_text()
with (B/'TOME_references.bib').open('a') as f:
 f.write(r"""
@article{BakerRichterSpec30,
 author={Baker, Andrew and Richter, Birgit},
 title={On the {$\Gamma$}-cohomology of rings of numerical polynomials and {$E_\infty$} structures on {$K$}-theory},
 journal={Commentarii Mathematici Helvetici}, volume={80}, number={4},
 year={2005}, pages={691--723}, doi={10.4171/CMH/31}
}
""")
li=rows(B/'LITERATURE.tsv');y=dict.fromkeys(li[0],'')
loc='Baker and Richter, Introduction, p. 692, displayed Adams splitting, doi 10.4171/CMH/31'
y.update(key=k,access_tier='a',scope=loc,reading_record='records/fibrations29/br30.tsv, printed article and preprint',source='TOME_references.bib')
li.append(y)
l='ce:spec30-ku'
pr=next(x for x in prov if '['+l+']' in x['statement'])
for ky,v in [('names','Baker, Andrew and Richter, Birgit'),('sources',k),('locators',loc),('read','records/fibrations29/br30.tsv')]:pr[ky]+=' / '+v
tr=next(x for x in ties if x['printed_label']==l)
tr['human_inputs_access']+=' / '+loc
ev.append(dict(statement_id=l,date=NOW,who=WHO,type='targeted proof check',outcome='Integral splitting also verified in the printed article, p. 692. It gives a distinct direct proof by smashing, retained beside the rational and residue comparison.',original_statement_id='E:REVLOC:E.9'))
for dir in ['fibrations29','spectral30']:
 a=B/('records/'+dir+'/PRIMARY_LOCATORS.tsv')
 save(a,rows(a)+[dict(key=k,locators=loc)])
for n,d in [('INVENTORY',inv),('PROVENANCE',prov),('SOURCE_TIERS',ties),('CHECK_EVENTS',ev),('LITERATURE',li)]:save(B/(n+'.tsv'),d)
js(N/'PROOF_FORMAT.json',dict(at=NOW,who=WHO,changes=list(parts),adams_loc=loc,retained_labels=True))
print('Saved',len(docs),len(li),NOW)
