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


V=B/'records/ordinal_extension';D=B/'chapters/ordinal_extension.tex';assert not D.exists()
body=(V/'assembly.tex').read_text()
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5002 and len(tiers)==304
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==14,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))


human={'H':('Mark Hovey','Hovey1999','Corollary 1.2.6 and Theorem 1.2.10(ii), pp.11,13.'),
 'C':('Denis-Charles Cisinski','Cisinski2006','Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.'),
 'B':('Joan Bagaria, Carles Casacuberta, A. R. D. Mathias and Jiří Rosický','BCMR2015','Theorems 5.1 pp.561–562, 5.2(a) p.563 and 7.5 pp.572–573.')}
spec=[
('C','A replacement built outside the working universe detects small weak monomorphisms by sections under the source.'),
('C','One endomorphism with small image suffices for the lifting inclusion at a given left map.'),
('C','A homotopy of boundary values transports relative extension classes bijectively.'),
('C','Failure forces a full universe of extensions of one bounded boundary up to relative homotopy.'),
('CH','Words between two small factorizations recover the extension classes of the external replacement.'),
('CH','Local smallness at one target is equivalent to the existence of a small fibrant replacement for the least class.'),
('CH','A counterexample forces a proper class of retractions of one coproduct inclusion.'),
('C','Failure is equivalent to a cofinal ordinal of strictly ordered replacements up to relative homotopy.'),
('C','For one arrow a small weakly terminal family of weak enlargements is equivalent to a small factorization.'),
('C','One failed square at each chosen stage suffices, with one fixed value in the target on a cofinal subfamily.'),
('C','An initial one-step receiver can coexist with any hypothetical failure after changing the base.'),
('C','For each prescribed finite number of rounds a separate change of base gives a single receiver through that depth.'),
('C','One bounded parameter witnesses the failure of all small bounds on decompositions into weak projections.'),
('CB',r'Intermediate classes definable by $\Sigma_1$ formulas suffice; the $\Sigma_2$ version uses a supercompact cardinal above the parameters and signature.')]
labels={};notes=[];leads=[];status=[];rec='records/ordinal_extension/COMPARISON.md'
for n,m in enumerate(ms,39):
 env,title,label,stmt=m.groups();labels[n]=label
 h,scope=spec[n-39];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 st='proved';what=env.capitalize()+' 3.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+'.'
 data=dict(statement=stmt.strip(),place='Chapter 3, '+section,printed_label=label,status=st,checks=check,credited_to='ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH3-'+str(n),source='printed statement',source_id=label,kind=env,**data))


 credit=scope+' '+WHO+'; same-model work and the boundary of independence recorded in '+rec+'. Extends the analysis of E:DER_LOCALIZERS:B1. Not a claim to priority or a proof of that general assertion.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='The named human inputs at their indicated loci. '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='d',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,'E:DER_LOCALIZERS:B1','targeted proof check',scope+' '+rec)
 status.append(label+'|o|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')
for n,work,proof,why in [(46,'b1_chain_verify','chain.tex','Ordinal sequence, including nonreturn.'),(47,'b1_terminal_verify','terminal.tex','Weak terminality and one-map factorization.'),(42,'b1_hom_verify','hom.tex','Bounded relative extension classes and retraction.')]:
 folder=B/'records'/('independent_'+work)
 event(labels[n],'E:DER_LOCALIZERS:B1','independent re-proof',why+' '+str((folder/proof).relative_to(B))+'; same-model check from statement.',BASE+'separation',(folder/'frozen-utc.txt').read_text().splitlines()[0])
for n in [41,42,44,45]:
 event(labels[n],'E:DER_LOCALIZERS:B1','computation or formal certificate','Finite groupoid control on transport and gluing; finite absorption identity. No theorem-level certificate. code/groupoid_tracks.py.')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'





edit(t,r'\input{chapters/stage_tests}',r'''\input{chapters/stage_tests}
\input{chapters/ordinal_extension}''')
marker=r'\noindent\textit{Paths and changes of type.}'
edit(t,marker,r'\noindent\textit{The size of the lifting problem.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
bib=B/'TOME_references.bib'
updates[bib]=bib.read_text()+r'''
@article{BCMR2015,
 author={Bagaria, Joan and Casacuberta, Carles and Mathias, A. R. D. and Rosick\'y, Ji\v{r}\'i},
 title={Definable orthogonality classes in accessible categories are small},
 journal={Journal of the European Mathematical Society}, volume={17}, year={2015},
 pages={549--589},doi={10.4171/JEMS/511},url={https://ems.press/content/serial-article-files/32021?nt=1},keywords={verified}}
'''
assert labels[52]=='thm:definable-intermediate-classes'
assert labels[44]=='thm:absolute-morphism'
a=B/'chapters/interval_question.tex'
updates[a]=a.read_text().rstrip()+r'''

In a negative instance the ordinary localization at the least
class would already fail local smallness at one of the two
objects. The same coproduct inclusion would admit a proper class
of retractions by Corollary~\ref{cor:absolute-idempotents}.
Conversely local smallness at both objects suffices by
Theorem~\ref{thm:absolute-morphism} and the proof of the corollary.
For a single left map the exact remaining alternative is given
by Theorem~\ref{thm:relative-extension-dichotomy}. None of these
cardinality criteria proves its own bound for an arbitrary family.
'''
z=idx['E:DER_LOCALIZERS:B1']
z['checks']+=' '+NOW+' Further necessary and sufficient criteria: '+rec+'. General statement remains open.'
event('par:proper-class-open-gate','E:DER_LOCALIZERS:B1','targeted proof check','Fixed relative extension dichotomy and ordinary size obstruction do not imply their required bounds in general.')
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## External replacement and ordinary local smallness — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'RECEIPT.json',dict(at=NOW,who=WHO,labels=labels,original_changes={},open_item='E:DER_LOCALIZERS:B1',sha256=sha(D)))
print(NOW,len(inv),len(tiers))

