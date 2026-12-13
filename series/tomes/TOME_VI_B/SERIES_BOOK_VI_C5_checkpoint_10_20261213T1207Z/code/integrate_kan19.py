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

D=B/'chapters/kan_coverings.tex';assert not D.exists()
V=B/'records/kan19';U=B/'records/independent_kan_blind';U.mkdir(exist_ok=True)
for p in (H/'kan_blind').iterdir():
 if p.is_file() and p.suffix in {'.tex','.md','.sh','.json','.py','.tsv','.log'}:shutil.copy2(p,U/p.name)
body=(V/'assembly.tex').read_text()
alt=(U/'four_mates.tex').read_text().split(r'\begin{proof}')[1].split(r'\end{proof}')[0]
body+=r'''
\subsection{Another construction over a field of characteristic three}
\label{subsec:kan-finite-field}
The same four failures can be obtained using only unions of
finite matrix groups. We give a second proof of
Counterexample~\ref{cex:kan-global-coverings}. For this proof
denote the square by
\[
\begin{tikzcd}
 D\ar[r,"a"]\ar[d,"b"']\&B\ar[d,"v"]\\
 A\ar[r,"u"']\&C .
\end{tikzcd}
\]
'''+alt.replace('Take '+r'\(C=BG\)',r'Take \(C=\mathbf B G\)').replace('in the order of the statement',r'in the order of left and right change along \(u\), then left and right change along \(v\)')
body=body.replace('in the order of the statement','in this order')
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5035 and len(tiers)==337
idx={x['source_id']:x for x in inv if x['source']=='index'}
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary|counterexample)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==2,len(ms)
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))


human={'G':('Grothendieck','GrothendieckDerivateursIIEdition','II ms.39–40, 157-1 scans 183–184, 2001 edition p.26, (3.9) to (3.10), editorial notes 51–52.'),
'M':('Maltsiniotis','Maltsiniotis2020','§3.2.29 and §§3.2.31–35, pp.171–177. Related homotopical results only.')}
spec=[('r','GM','Ordinary base change for the two lift tests with connected lift categories holds with the indicated pointwise extensions. The finite coefficient poset witnesses failure of a diagramwise existence condition.'),
('o','G','All four base-change maps can fail for one square of countable covering groupoids with finite-set coefficients, although every restriction has both adjoints, also with arbitrary external parameters.')]
original={'E:SA32:A-SA32-100163':27,'E:SA32:A-C-SA32-100069':27}
units={u['id']:u for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in original}
old={e:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for e,u in units.items()}
S={u['eid']:u for u in rows(I/'ENTRIES_TOME.tsv') if u['eid'] in original}
assert len(S)==len(original)
labels={i:m[3] for i,m in enumerate(ms,26)};notes=[];leads=[];status=[];admitted={}
rec='records/kan19/COMPARISON.md'
for n,m in enumerate(ms,26):
 env,title,label,stmt=m.groups();labels[n]=label
 o,h,scope=spec[n-26];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 ids=[e for e,a in original.items() if a==n]
 st='known, cited' if o=='k' else 'proved'
 what=env.capitalize()+' 2.'+str(n)+' ['+label+']'
 section=re.findall(r'\\section\{([^}]+)\}',body[:m.start()])[-1]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' See '+rec+' and records/kan19/INHERITED.json for prior checks and comparisons.'
 data=dict(statement=stmt.strip(),place='Chapter 2, '+section,printed_label=label,status=st,checks=check,credited_to=names if o=='k' else 'ours; inputs: '+names+'; comparison: '+rec,reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label)
 inv.append(dict(row_id='B-PRINTED-CH2-'+str(n),source='printed statement',source_id=label,kind=env,**data))

 credit=scope+' '+WHO+' checked the indicated proofs and source distinctions. '
 credit+=BASE+'The second proof at 2.27 is a statement-only re-proof by paths_match of the same model, independent of the first group construction. '
 credit+='Earlier index entries: '+(', '.join(e+' '+str(old[e].get('model'))+' '+str(old[e].get('run'))+' '+str(old[e].get('date')) if e in old else e+' '+S[e]['source'] for e in ids) or 'supporting construction for this section')+'. No priority claim.'
 prov.append(dict(statement=what,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level access, versions and limits: '+rec+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='a' if o=='k' else 'd',scope=title,human_inputs_access='a: '+rec,basis=scope,search_record=rec))
 event(label,';'.join(ids) or label,'targeted proof check',scope+' '+rec)
 status.append(label+'|'+o+'|'+scope)
 notes.append('- '+what+' — '+st+'. '+scope+' '+loci)
 if o!='k':leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')











for eid,n in original.items():
 src=idx[eid];assert not src['status']
 reason='The general claim under mere existence of the indicated direct images is false. With pointwise Kan extensions the two formulas hold by ordinary finality. A seven-object poset handles one diagram. Both adjoints on all four categories still fail to force the formulas by either of two countable groupoid examples.'
 st='refuted'
 src.update(dict(data,source_title=src['source_title'],statement=ms[0][4].strip()+'\n'+ms[1][4].strip(),reason=reason,status=st,printed_components='; '.join([labels[27],labels[26],'subsec:kan-finite-field','thm:smooth-proper-universal-base-change']),checks=check+' '+reason+' No earlier human review recorded for the correction.'))
 admitted[eid]=dict(row=src['row_id'],label=labels[27],status=st)
 event(labels[27],eid,'refuted',reason+' Corrected statement: '+labels[26]+'.')
event(labels[26],';'.join(original),'computation or formal certificate','code/individual_kan.py and records/endpoint_supplements/kan_single.json. All 69 test diagrams, both universal properties, missing global extension.')
event(labels[27],';'.join(original),'independent re-proof','Independent re-proof from the statement alone, using a union of fields of characteristic three and two finite cyclic quotients. No hint and no access to the permutation proof. Same model. See records/independent_kan_blind/README.md.',BASE+'paths_match')
event(labels[27],';'.join(original),'computation or formal certificate','90 finite action comparisons in records/independent_kan_nonpointwise/finite_test.py; four failed mates. No claim to have computed an infinite group.',BASE+'collar_methods')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),D:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'






edit(t,r'\input{chapters/editorial_product_square}',r'''\input{chapters/editorial_product_square}
\input{chapters/kan_coverings}''')
marker=r'\noindent\textit{Testing interval classes.}'
edit(t,marker,r'\noindent\textit{Ordinary base change.}'+'\n'+'\n\n'.join(leads)+'\n\n'+marker)
edit(B/'TOME_references.bib','printed pp.1--4.},','printed pp.1--4; manuscript pp.34--40, especially pp.39--40, printed p.26.},')
c=B/'chapters/adjunctions_exact_squares.tex'
header=r'\section{Conventions and the comparison maps}'
edit(c,header,r'''A distinction is necessary for ordinary coefficients. A pair of
adjoints on each side of a square need not compute either
base change, even for coverings. The failure has three steps.
First, evaluation on a connected groupoid replaces a finite-set
diagram by the action of a stabilizer. Second, passage to the
finite actions of these stabilizers turns two restrictions into
equivalences but a third into a forgetful functor. Third, the
free and cofree actions have different sizes from the trivial
action. The comparisons therefore fail. Under the pointwise
hypothesis, connectedness of the factorization categories
suffices instead.

'''+header)
pas=rows(B/'HIS_PASSAGES.tsv')
pas.append(dict(id='ii-transfer',cote='157-1',page_file='157-1_scan183.tex',first_line=44,last_line=44,why='The transfer sentence begins at the foot of ms. 39. The 2001 edition, p.26, confirms the affirmative wording.',commentary='The subject is the pair of comparisons for ordinary presheaves. The sentence continues at the head of the following page, where its scope is qualified.'))
pas.append(dict(id='ii-transfer-hypothesis',cote='157-1',page_file='157-1_scan184.tex',first_line=4,last_line=4,why='Continuation of ms.39 at ms.40. This is exactly the qualification on existence that the examples distinguish.',commentary=r'The pointwise formulas below use extension along the comma projections, not just along the sides of the displayed square. Even if all eight adjoints for those sides exist, the formulas may fail.'))
flags=rows(B/'READING_FLAGS.tsv')
flags.append(dict(cote='157-1',page_file='157-1_scan183.tex',line=44,transcription_has=r'\unsure{remain|do they remain} valid',likely_reading='remain valid',why='Affirmative ending on the manuscript image, repeated without interrogation in the 2001 edition p.26; continuation on ms.40. Read the following parenthesis with the claim.',how_sure='high'))
save(B/'HIS_PASSAGES.tsv',pas);save(B/'READING_FLAGS.tsv',flags)
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Ordinary base change and the eight adjoints — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(V/'INHERITED.json',dict(available=old,entry_evidence={e:{k:v for k,v in u.items() if k!='text'} for e,u in S.items()}))
js(V/'KAN_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes=admitted,whole_chapter=False,whole_tome=False,sha256=sha(D)))
print(NOW,len(inv),len(tiers))




