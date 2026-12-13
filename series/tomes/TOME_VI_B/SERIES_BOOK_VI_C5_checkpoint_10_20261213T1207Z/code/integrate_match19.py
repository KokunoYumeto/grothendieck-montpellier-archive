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



U=B/'records/independent_exact_match18';V=B/'records/overlaps19';V.mkdir(exist_ok=True)
C=B/'chapters';main=(B/'TOME.tex').read_text()
chap={k:(B/(k+'.tex')).read_text() for k in re.findall(r'\\input\{(chapters/[^}]+)\}',main)}
changes={}
def replace(c,old,new):
 assert chap[c].count(old)==1,(c,old[:64])
 chap[c]=chap[c].replace(old,new,1);changes[c]=chap[c]
def loc(label):
 token=r'\label{'+label+'}'
 cs=[k for k,t in chap.items() if token in t]
 assert len(cs)==1,(label,cs)
 return cs[0]
def after(label,txt):
 c=loc(label);t=chap[c];start=t.index(r'\label{'+label+'}')
 end=t.index(r'\end{proof}',start)+len(r'\end{proof}')
 replace(c,t[start:end],t[start:end]+'\n\n'+txt.strip()+'\n')
def afterenv(label,txt):
 c=loc(label);t=chap[c];start=t.index(r'\label{'+label+'}')
 end=start+re.search(r'\\end\{(?:lemma|corollary|theorem|proposition|counterexample)\}',t[start:]).end()
 replace(c,t[start:end],t[start:end]+'\n'+txt.strip())
M={x['eid']:x for x in rows(U/'mapping.tsv')}
hold={'E:SA32:A-SA32-100163','E:SA32:A-C-SA32-100069'}
anchors=dict(zip('filtered-inputs transport-opposite pointed-identities loop-corner cube-comparison coefficients zero-stable finite-sphere-test quillen-inclusions diagonal set-coefficients strict-bifibration segment-assumptions'.split(),
'thm:total-ordered-injections prop:equivalence-transport-obstruction thm:open-closed-derivator-recollement thm:open-closed-derivator-recollement prop:four-reverse-axioms thm:reversible-cofiber-recognition cor:zero-stable-class-and-finite-free-example cor:steenrod-finite-primary-endpoints prop:interval-recognition thm:total-ordered-injections thm:smooth-proper-universal-base-change prop:path-cartesian-lifts prop:diagram-localizer'.split()))
paragraphs={};extras={}
for file in ['consequences.tex','held_notes.tex']:
 for ids,txt in re.findall(r'^% (B-[0-9 B\-]+)\n(.*?)(?=^% B-|\Z)',(U/file).read_text(),re.M|re.S):
  lab=re.search(r'\\label\{par:match-([^}]+)\}',txt)[1]
  for i in ids.split():extras[i]=lab
  paragraphs[lab]=txt.strip()
assert set(paragraphs)==set(anchors),paragraphs.keys()
for k,a in reversed(list(anchors.items())):
 txt=paragraphs[k]
 if k=='set-coefficients':continue
 if k=='filtered-inputs':txt+=r'''
A second example uses the monoid $\{1,a,b\}$ with $xa=a$,
$xb=b$ for every $x$. The element $a$ gives a transformation
from the constant functor to the identity. But in the free
abelian group on its arrows any affine postcomposition of $a$
is still $[a]$, and similarly for $b$. There is no equality
between the two, contrary to the necessary condition of
Lemma~\ref{lem:total-directed-affine}. Thus this weakly
contractible one-object category also fails totality.
'''
 if k=='coefficients':txt+=r'''
There is a second proof of the relative axiom that avoids stable
coefficients. For $A\xrightarrow{u}B\xrightarrow{v}C$, put
$f=vu$. Take the normalized double complex over $R$ on pairs
of strings
\[
 a_0\to\cdots\to a_q,\qquad
 f(a_q)\to c_0\to\cdots\to c_p.
\]
Deleting $a_q$ or $c_0$ composes across the join. The two
simplicial directions commute by associativity. For a fixed
first string the second direction is the nerve of $f(a_q)/C$,
which has an initial object. Its augmentation therefore
identifies total homology with $H_*(A;R)$. The analogous
augmentation for $B$ commutes with $u$. For each fixed string
starting at $c_0$ the other direction compares $A/c_0$ and
$B/c_0$. Under the slice hypothesis these maps give homology
isomorphisms. Summing over the strings and filtering the
total complexes in this order now gives an isomorphism on total
homology. The two filtrations are finite in each total degree.
This proves $u\in W_R$ with the indicated variance.
'''
 if k=='finite-sphere-test':txt+=r'''
One can dispense with the finite complex. Let $N$ bound the
mod-$p$ homology of $Z$. Universal coefficients make
$H_i(Z;\mathbb Z)[p]$ a quotient of $H_{i+1}(Z;\mathbb F_p)$,
so $H_i(Z;\mathbb Z)=0$ for $i\geq N$ with $i>0$: any nonzero
primary torsion group contains an element of order $p$. If the
reduced integral homology is nonzero let $d$ be its largest
nonzero degree and $A$ its group in that degree. Then $d\geq2$ and
\[
 H^{d+1}(Z;\mathbb Z_{(p)})\cong
 \operatorname{Ext}^1_{\mathbb Z}(A,\mathbb Z_{(p)})
 \cong\operatorname{Hom}(A,\mathbb Q/\mathbb Z_{(p)})\ne0 .
\]
Indeed $\mathbb Q$ is injective and has no nonzero torsion.
A nonzero map from a subgroup of order $p$ extends to $A$
since the quotient on the right is divisible. No finite
generation of $A$ enters this argument. In all degrees above
$d+1$ cohomology with any abelian coefficients vanishes by
the same universal coefficient theorem. As before one lifts a
nonzero class up the Postnikov tower of $S^{d+1}_{(p)}$. Use
fibrations in the tower and lift the chosen representatives,
adjusting each homotopy by the homotopy lifting property. This
gives a compatible system of maps, hence a map into the
homotopy limit, which is the sphere localized at $p$ since
each homotopy group of its tower stabilizes. Its bottom class
contradicts sphere nullity. The simply connected acyclic $Z$
that remains is contractible.
'''
 if k=='quillen-inclusions':txt=txt.replace('Before Proposition','In applying Proposition').replace('The preliminary tests alone',r'''With the inclusions $TC\subseteq C\cap W$ and
$TF\subseteq F\cap W$ in hand, the three equivalent conditions
of the proposition hold or fail together for any such two
systems: in its proof only these inclusions, two out of three,
factorization and the retract argument are used. Its second
condition can then be written $TF=F\cap W$.
The preliminary tests alone''')
 after(a,txt)
 paragraphs[k]=txt

after('prop:diagram-actual',r'''\paragraph{A skeletal test.}\label{par:match-skeletal}
The direct filtered comma argument for the augmentation appears
in Proposition~\ref{prop:paths-exact-colimits}.

For a second presentation of the failure in
Proposition~\ref{prop:diagram-actual}, take the skeleta
$K_r=\operatorname{sk}_r N(\mathbf B C_2)$ and put
$D_r=c\,\operatorname{Sd}^2 K_r$ with the actual functors
induced by the inclusions. Their colimit is
$c\,\operatorname{Sd}^2 N(\mathbf B C_2)$ because both left
adjoints preserve colimits. The Quillen equivalence used in
Proposition~\ref{prop:diagram-cylinder} identifies $BD_r$ with
$|K_r|$ naturally up to weak equivalence: its derived unit
is a weak equivalence on every simplicial set. Likewise the
categorical colimit has classifying space of type $BC_2$. Every $K_r$ has finitely
many nondegenerate simplices. If the identity of $BC_2$ came
from a stage, the mod-two cohomology of $BC_2$ would retract
from that of $K_r$. It is nonzero in every degree by the
cellular calculation of Example~2.42 in
\cite[p.~144]{Hatcher2002}, contradicting the bound $r$.
''')
after('thm:smooth-proper-universal-base-change',r'''\paragraph{The two fibre formulas.}\label{par:match-fibre}
Take $g$ to be the inclusion of $y$. The pullback is the
strict fibre, and the Kan extensions to the point are the
homotopy limit and homotopy colimit. Thus in presheaf variance
\[
 (f_*F)_y\simeq\operatorname{holim}_{X_y^{\rm op}} F|_{X_y}
 \quad\text{for proper }f,\qquad
 (f_!F)_y\simeq\operatorname{hocolim}_{X_y^{\rm op}} F|_{X_y}
 \quad\text{for smooth }f .
\]
''')
links=re.findall(r'^% (B-\d+) (\S+)\n(.*?)(?=^% B-|\Z)',(U/'links.tex').read_text(),re.M|re.S)
assert len(links)==6
for i,label,s in links:
 if s.strip().splitlines()[0] not in chap[loc(label)]:afterenv(label,s)
print('chapters',list(changes))

inv,events=[rows(B/name) for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==5035
idx={x['source_id']:x for x in inv if x['source']=='index'}
which={r['printed_label']:r for r in inv if r['printed_label'] and r['source'] in ['printed statement','paper']}
aux={l:n for l,n in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]+)\}',(B/'TOME.aux').read_text(),re.M)}
old={u['id']:{k:u.get(k) for k in ['id','run','model','date','checks','title','line','same_as']} for l in open(I/'LIBRARY_UNITS.jsonl') for u in [json.loads(l)] if u['id'] in M}
rec='records/independent_exact_match18/'
admitted={};together=[]
def event(label,eid,t,why,who=WHO):
 events.append(dict(statement_id=label,date=NOW,who=who,type=t,outcome=why,original_statement_id=eid))
for eid,x in M.items():
 if eid in hold:continue
 r=idx[eid];a=x['root_labels'].split();num=x['inventory_id'];assert r['row_id']==num and not r['status'],eid
 if a[0].startswith('sec:'):a=[a[1],a[0]]+a[2:]
 z=extras.get(num);suffix=''
 if z:a+=['par:match-'+z];suffix=paragraphs[z]
 if eid=='E:S2COUNT:CD:E8':a+=['par:match-skeletal','prop:paths-exact-colimits']
 if eid=='E:STRATA:D.4':a+=['par:match-fibre']
 if eid=='E:TOTAL_ASPHERICITY:D:general-localizer':a+=['lem:total-directed-affine']
 for h in a:loc(h)
 lab=a[0];pn=aux[lab]
 txt=chap[loc(lab)];stmt=re.split(r'\\end\{(?:lemma|corollary|theorem|proposition|counterexample|construction|example)\}',txt.split(r'\label{'+lab+'}')[1])[0]
 assert len(stmt)<6500,(lab,len(stmt))
 isknown=eid in ['E:STRATA:D.1','E:STRATA:D.2','E:TOTAL_ASPHERICITY:A:filtered','E:TOTAL_ASPHERICITY:A.9','E:TOTAL_ASPHERICITY:A.1']
 st='refuted' if z=='diagonal' else 'known, cited' if isknown else 'proved'
 how='The manuscript conjecture fails, by the nonfiltered category of ordered injections. ' if z=='diagonal' else ''
 how+=x['individual_argument']+' '+x['comparison']
 if z:how+=' Additional printed argument: par:match-'+z+'.'
 if eid=='E:DER_LOCALIZERS:A46':how+=' Both the top integral class for potentially divisible torsion and finite extraction are given.'
 if eid=='E:TOTAL_ASPHERICITY:D:homology-localizer':how+=' Alternative proof by the two filtrations of joined strings is included.'
 if eid=='E:S2COUNT:CD:E8':how+=' Both the comma proof and skeletal example now included.'
 attribution=which.get(lab,{}).get('credited_to','See PROVENANCE.tsv at '+lab)
 checks=WHO+' '+NOW+' targeted proof check. '+rec+'mapping.tsv and proofs.tsv. '+x['ai_check']+' '+how
 if eid in old:checks+=' Prior record: '+json.dumps(old[eid].get('checks'),ensure_ascii=False)

 r.update(reason=how,printed_components='; '.join(a),printed_label=lab,statement=(stmt.strip()+'\n'+suffix).strip(),place='Chapter '+pn.split('.')[0]+', '+pn+' and supporting arguments: '+'; '.join(a[1:]),status=st,checks=checks,credited_to=attribution+'; '+x['human_method'],processing_state='mathematics admitted; production tracked separately')
 admitted[eid]=dict(row=num,label=lab,status=st)
 event(lab,eid,'targeted proof check',x['ai_check']+' '+x['comparison']+' '+rec+'before.tsv, FREEZE.json, proofs.tsv.',BASE+'paths_match')
 event(lab,eid,'targeted proof check',how+' '+rec+'mapping.tsv.')
 if st=='refuted':event(lab,eid,'refuted','Conjecture; see '+lab+' and par:match-diagonal for the two directions.')
 if num in ['B-04617','B-04425']:event(lab,eid,'computation or formal certificate',rec+'finite_model.py and finite_model.json. Separate finite presentations; two-colour word check and category isomorphism.',BASE+'paths_match')
 together.append(dict(eid=eid,inventory_id=num,anchor=lab,components=r['printed_components'],status=st,argument=how,original_kind=x['status'],credits=x['credit']+'; '+WHO,reading=rec+'mapping.tsv',scope=x['human_method']))
assert len(admitted)==38
print('decisions',len(admitted))

r=B/'code/relations_links.py';t=r.read_text();assert 'assert len(res)==75' in t
r.write_text(t.replace('assert len(res)==75','assert len(res)==81'))
for n,z in changes.items():(B/(n+'.tex')).write_text(z)
save(B/'INVENTORY.tsv',inv);save(B/'CHECK_EVENTS.tsv',events);save(V/'DECISIONS.tsv',together);js(V/'INHERITED.json',old)
js(V/'MATCH_RECEIPT.json',dict(at=NOW,who=WHO,original_changes=admitted,awaiting=sorted(hold),whole_tome=False,chapters={n:sha(B/(n+'.tex')) for n in changes}))
print(NOW)

