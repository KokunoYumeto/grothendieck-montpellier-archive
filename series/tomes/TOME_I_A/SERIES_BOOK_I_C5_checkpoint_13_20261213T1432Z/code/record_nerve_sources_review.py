#!/usr/bin/env python3
"""Exact nerve statement/entry bindings, faults and immutable review receipt."""
import csv,hashlib,json,re
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path

B=Path('SERIES_BOOK_I/TOME_I_A');R=B/'records';NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'
CUR='cd3f160c147938d09ae9b3c0d8b111b9279b9e4a36f936481dc5e18dfc446174'
V1='ffae1b8a2c78d5af13d478c2fa9efb1ddc7da17e0d0eed7b45a4def5c4bbc387'
OLD='d62d89e1cccdd200dade56e1cd1af9a51d2684c55df4a95923e8d03c69eee56b'
P=[json.loads(l) for l in (R/'PAPER_STATEMENTS.jsonl').open()]
S=[json.loads(l) for l in (R/'SOURCE_RECORDS.jsonl').open()]
INDEX={x['row_id']:x for x in S if x['source_kind']=='index'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def tsv(path,rows):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def paper(h,label):return next(p for p in P if p['whole_file_sha256']==h and p['label']==label)

SCOPES={
'th-realize':r'For every nonempty finite simplicial complex $L$, finite-poset levels give a good one-sided simplicial presheaf topos with $X_0=X_1=\mathrm{Set}$, exact flat-preserving transition left adjoints and injective-preserving vertex pullbacks. At a designated object the first comparison is $C_*(\Sigma^2|L|;\mathbb Z)\otimes_{\mathbb Z}^L M\to M$ for every $M\in D(\mathrm{Ab})$, and the second is $M\oplus M\to M$. Any set of constructions can coexist, with possibly infinite levels.',
'cor-torsion':r'For finitely generated abelian $T$ and $j\geq3$, the only positive integral homology can be $T$ in degree $j$. For $T=\mathbb Z/m$ with $m\geq1$, positive rational homology vanishes; over $\mathbb F_p$ there is one copy in degrees $j,j+1$ if $p\mid m$ and none otherwise.',
'th-global':r'For $K=\Delta[N]/D$ with $N\geq2$ and $D\supseteq\operatorname{sk}_1\Delta[N]$, the rational first comparison is an isomorphism globally iff $D$ contains the face $\{1,\ldots,N\}$ iff both comparisons are isomorphisms for every coefficient complex. A minimal missing face $J$ in that facet has reduced integral homology $\mathbb Z^{\min J}$ in degree $|J|-1$ only.',
'lem-bar':r'For a simplicial small-category presheaf topos with every $d_{0!}$ exact, the constant-coefficient derived image at $(n,x)$ is the category-chain bar on $J_n=(\Delta/[n])^{\mathrm{op}}$, with coefficient $(d_{0!}\underline{\mathbb Z})(C(\alpha)x)$ at $\alpha:[i]\to[n]$; arbitrary unbounded coefficients use derived tensor with $M$.',
'lem-stars':r'Pointed-star level functors, with $C_0=C_1=\{*\}$, give the canonical one-sided square, exact flat-preserving module left Kan extensions and injective-preserving vertex pullbacks, including infinite pointed stars.',
'prop-sheets':r'At a surviving face $J=\{j_0<\cdots<j_n\}$, the first comparison is the augmented chains of the initial simplex on $J$ with a sheet on each $J_{\geq a}$ attached along $D|_{J_{\geq a}}$, for all $a=1,\ldots,j_n$ and all coefficient complexes. The second comparison is the fold $M^{\oplus(j_0+1)}\to M$.',
'prop-floor':r'At every topos point of every level in a finite quotient-star example, rational invertibility of the first comparison forces its reduced integral homology to be a finite family of finite abelian groups in degrees at least $3$. Every such family is realized at one point. Finite-poset points are all object evaluations.',
'ex-sphere':r'For $d\geq2$, $K=\Delta[d+1]/\operatorname{sk}_{d-1}\Delta[d+1]$ has, at $x=(1,\ldots,d+1)$, first-comparison homology $\mathbb Z$ in degrees $0,d$ only and second fold $\mathbb Z^2\to\mathbb Z$. All other level-$d$ objects have only degree zero. The $d=2$ top class is primitive.',
'prop-const':r'An essential one-sided simplicial presheaf topos with $X_0=\mathrm{Set}$ has every constant-abelian-group second comparison invertible, but fails the unrestricted square: for flat $Q(a)=0,Q(1)=\mathbb Z$, its mate at $x\in C_2$ is $\mathbb Z^2\to\mathbb Z$ by addition.',
'prop-slice':r'For a simplicial object $N$ in any topos, the one-sided condition on $\mathcal T/N_n$ is equivalent to all adjacent-edge Segal isomorphisms $N_n\simeq N_1\times_{N_0}\cdots\times_{N_0}N_1$, and implies the second square. No enough-points hypothesis is needed.',
'prop-fork':r'For an augmented algebra $A\twoheadrightarrow k$ over a field and a fork $E(V)=(V,0,0)$, the genuine derived left adjoint is $(k\otimes_A^L V)[1]$, whereas its specified normalized first-total bar gives $(k\otimes_A V)[1]$. The comparison is the augmentation shifted by one, with coefficient $+1$ on the second-leaf orientation; both level adjoints are exact.'
}
ESCOPE={
'theorem-star':SCOPES['ex-sphere']+r' The degree-$0$ cohomology is the constant diagram and degree $-d$ is supported only at $x$, with zero map to $*$. The same holds over every field. The topoi are not two-sided and not all transitions are localizations.',
'lemma-derived-stars':r'For pointed stars $C,D$, a basepoint-preserving functor $f$ and an arbitrary constant ring $R$, $(\operatorname{Lan}_fV)(*)=V(*)$ and $(\operatorname{Lan}_fV)(b)=\bigoplus_{f(a)=b}V(a)$ for $b\ne *$. The structure map is the sum to $V(*)$; the functor is exact and flat-preserving.',
'proposition-derived-decalage':r"For a good one-sided simplicial ringed topos with cartesian coefficients, assume each $d_{0,i!}$ is exact on short exact sequences of flat modules. Then $Lq'_!$ exists on $D^-$; for flat $L$ its level-$n$ value is the category bar $C_\bullet((\Delta/[n])^{\mathrm{op}},G_{n,L})$, with the specified canonical augmentation to the induced first nerve.",
'proposition-derived-fork':r'For the predecessor fork with $k$ a field and $A=k[t]$, the derived image of $(k,0,0)$ is $k[2]\oplus k[1]$, the displayed normalized bar gives $k[1]$, and the comparison is the positive projection. The integration variant states the same explicit resolution on visible quotient data $0\to A\xrightarrow{t}A\to k\to0$; that conditional calculation is also checked.',
'theorem-localization':SCOPES['prop-slice']+r' All slice transitions are essential, and the equivalent intermediate condition is $N_{n+1}\simeq N_n\times_{N_0}N_1$ along the last edge.',
'theorem-restricted':SCOPES['prop-const']+r' The exact cell boundary is $(d_0y,d_1y,d_2y,d_3y)=(x,x,*,*)$; both simplicially closed extra relation families are required.',
'example-derived-integral-sphere':r'The two-triangle opposite face-poset complex has strict-chain ranks $8,18,12$, boundary ranks $7,11$ and only units on nonzero Smith diagonals. With the given orientations, $\partial U_i=-c$, $z=U_0-U_1$ is primitive, its connecting image is $-c$, and the subdivision map sends $T_0-T_1$ to $-z$.'
}
EVID='records/independent/NERVE_DEFECTS_REVIEW_BY_SOURCES.md; records/independent/NERVE_DEFECTS_ROOT_RECONSTRUCTION.md; records/NERVE_DEFECTS_CELL_CHECKS.json; records/NERVE_DEFECTS_INTEGRAL_SPHERE_CHECKS.json'

# All current statements have been read in full, regardless of old crosswalk.
current=[]
for label,scope in SCOPES.items():
 p=paper(CUR,label)
 current.append({'label':label,'whole_file_sha256':CUR,'statement_sha256':p['statement_sha256'],
 'source_paths':'; '.join(p['source_paths']),'statement_lines':f"{p['line_start']}–{p['line_end']}",
 'automatic_inventory_crosswalk':'; '.join(p['row_ids']),
 'checked_scope_latex':scope,
 'outcome':'No mathematical gap found in this exact current scope; separate source-aware AI review; not inventory admission',
 'crosswalk_boundary':'Automatic E aliases are not statement identities. Required entry is separately checked in NERVE_DEFECTS_ENTRY_CHECKS.tsv.',
 'evidence':EVID,'who':WHO,'checked_at':NOW})
tsv(R/'NERVE_DEFECTS_CURRENT_STATEMENT_CHECKS.tsv',current)

rows=[]
def add(eid,p,scope,mode,boundary='',fault=''):
 idx=INDEX.get(eid);metadata=idx.get('imported_assertions',{}) if idx else {}
 bindings=[dict(source_kind=s['source_kind'],locators=s.get('locators',[]),raw_text_sha256=s.get('raw_text_sha256')) for s in S if s['row_id']==eid and s['source_kind'] in ('index','integration variant')]
 rows.append({'inventory_id':eid,'label':p['label'],'source_whole_file_sha256':p['whole_file_sha256'],
 'source_statement_sha256':p['statement_sha256'],'source_paths':'; '.join(p['source_paths']),
 'statement_lines':f"{p['line_start']}–{p['line_end']}",
 'required_raw_statement_sha256':idx['raw_text_sha256'] if idx else p['statement_sha256'],
 'required_statement_at':metadata.get('statement_at',''),
 'required_proof_at':metadata.get('proof_at',''),
 'exact_index_integration_bindings':js(bindings),'checked_scope_latex':scope,
 'check_mode':mode,'version_boundary':boundary,
 'outcome':'Literal old statement needs positive-modulus correction; counterexample recorded' if fault=='m0' else 'No gap found for the exact stated/corrected scope; root mathematical adjudication remains separate',
 'variant_fault':fault,'evidence':EVID,'who':WHO,'checked_at':NOW})

for label,scope in ESCOPE.items():
 add('E:VOL_III_D_SCHEMES:'+label,paper(OLD,label),scope,
     'Literal required index and each integration variant read; actual predecessor proof read and current proof compared where relevant',
     'General décalage and detailed sphere certificate checked on their own older scopes, not inherited from narrower current aliases.',
     'Integration1258 prose contradicts its own correct y-boundary display; d1y=x is required.' if label=='theorem-restricted' else '')
for label in ['cor-torsion','th-global','prop-floor']:
 p=paper(CUR,label);add(p['row_ids'][0],p,SCOPES[label],'Complete current source-aware check')
for label,scope in SCOPES.items():
 p=paper(V1,label)
 if label=='cor-torsion':
  scope=r'The first realization clause for finitely generated $T$ is checked. The second clause writes $T=\mathbb Z/m$ without imposing $m\ne0$; literally it claims rational invisibility for $m=0$, which is false. The corrected theorem requires $m\geq1$ and is separately checked in the current entry.'
 add(p['row_ids'][0],p,scope,'Full version diff plus exact matching proof/definition comparison; current full proof already checked',
     'All proof environments identical to current; ten statements identical. Only cor-torsion adds m≥1 in current.',
     'm0' if label=='cor-torsion' else '')
for label,scope in ESCOPE.items():
 p=paper(OLD,label);add(p['row_ids'][0],p,scope,'Actual predecessor statement and relevant full proof read, with fresh targeted argument/certificate',
     'Seven named predecessor labels only; other 22 predecessor statements are not granted a blanket check')
assert len(rows)==28 and len({r['inventory_id'] for r in rows})==28
tsv(R/'NERVE_DEFECTS_ENTRY_CHECKS.tsv',rows)

paths={}
for h in [CUR,V1,OLD]:
 p=next(x for x in P if x['whole_file_sha256']==h)
 q=Path('inputs/TOME_I_A')/p['source_paths'][0]
 assert sha(q)==h
 paths[h]=q
textcur=paths[CUR].read_text();textv1=paths[V1].read_text()
proofs=lambda s:re.findall(r'\\begin\{proof\}.*?\\end\{proof\}',s,re.S)
assert proofs(textcur)==proofs(textv1)
versions=[]
for label in SCOPES:
 a=paper(V1,label);b=paper(CUR,label);equal=a['statement_sha256']==b['statement_sha256']
 assert equal==(label!='cor-torsion')
 versions.append({'label':label,'old_whole_sha256':V1,'current_whole_sha256':CUR,
 'old_statement_sha256':a['statement_sha256'],'current_statement_sha256':b['statement_sha256'],
 'statement_identical':equal,'all_proof_environments_identical':True,
 'difference':'None in statement/proof; editorial metadata changed' if equal else 'Current adds m≥1; old zero-modulus literal counterexample is retained',
 'old_source_path':str(paths[V1]),'current_source_path':str(paths[CUR])})
tsv(R/'NERVE_DEFECTS_VERSION_RECONCILIATION.tsv',versions)

faults=[
 {'fault_id':'NERVE_OLD_COR_TORSION_ZERO_MODULUS','inventory_id':'PAPER:ffae1b8a2c78:cor-torsion','raw_statement_sha256':paper(V1,'cor-torsion')['statement_sha256'],'source_path':str(paths[V1]),'line':35,
  'literal_issue':r'No nonzero/positive convention for m occurs in the full v1 statement or preceding setup. The proof discusses finite cyclic summands, but the statement permits $m=0$ literally.',
  'counterexample':r'Take $m=0$, $T=\mathbb Z$, $j=3$, and the first-clause realization of $\Sigma^2S^1\simeq S^3$. It has $\widetilde H_3(-;\mathbb Q)=\mathbb Q$, contradicting rational invisibility. Every prime divides 0, but the same sphere has no degree-4 $\mathbb F_p$ homology, contrary to the second asserted pattern.',
  'correction':r'Impose $m\geq1$ (or equivalently a nonzero finite cyclic modulus after replacing a negative m by |m|). The current statement does impose m≥1.',
  'disposition':'Literal false variant preserved; corrected positive-modulus theorem separately checked; no silent restricted approval.'},
 {'fault_id':'NERVE_INTEGRATION_Y_FACE_PROSE','inventory_id':'E:VOL_III_D_SCHEMES:theorem-restricted','raw_statement_sha256':'755cf9ee834727ed4fa7855c1fc34fbc6c5c0a7cc845b436289c3a0dc1cd0791','locator':'index/STACKS_INTEGRATION.jsonl:1258',
  'literal_issue':r'The displayed boundary is $(x,x,*,*)$, but subsequent prose describes only d0y=x with all other faces equal to *. These conflict at d1y.',
  'correction':r'Read $d_0y=d_1y=x$, $d_2y=d_3y=*$. This is the unchanged displayed formula and actual current/predecessor source construction.',
  'disposition':'Raw wording/hash unchanged; corrected exact scope is checked and the prose error explicitly identified.'}]
(R/'NERVE_DEFECTS_VARIANT_FAULTS.json').write_text(json.dumps(faults,indent=2,ensure_ascii=False)+'\n')

review=R/'independent/NERVE_DEFECTS_REVIEW_BY_SOURCES.md'
receipt={'frozen_at':NOW,'worker':WHO,'review_file':str(review),'review_sha256':sha(review),'immutable_review':True,
 'root_reconstruction_sha256':sha(R/'independent/NERVE_DEFECTS_ROOT_RECONSTRUCTION.md'),
 'source_exposure':'Complete root reconstruction first; current full proof next; relevant predecessor proofs and exact variants afterwards. This is source-aware, not a blind additional proof.',
 'counts':{'current_statements':11,'unique_required_entries':28,'literal_false_old_variant':1,'integration_prose_fault':1},
 'files':{str(p.relative_to(B)):sha(p) for p in [R/'NERVE_DEFECTS_CURRENT_STATEMENT_CHECKS.tsv',R/'NERVE_DEFECTS_ENTRY_CHECKS.tsv',R/'NERVE_DEFECTS_VERSION_RECONCILIATION.tsv',R/'NERVE_DEFECTS_VARIANT_FAULTS.json',R/'NERVE_DEFECTS_CELL_CHECKS.json',R/'NERVE_DEFECTS_INTEGRAL_SPHERE_CHECKS.json']},
 'no_inventory_or_adjudication_changes':True}
(R/'independent/NERVE_DEFECTS_REVIEW_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(js(receipt['counts']));print(receipt['review_sha256'])
