#!/usr/bin/env python3
from pathlib import Path
import csv, json, hashlib, datetime
R=Path(__file__).resolve().parents[1];D=R/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
sources={
 'Mao':('Zhouhang Mao','Revisiting derived crystalline cohomology, BSMF152 (2024)','Definition3.53, Example3.54 p.706; §3.5 pp.714–718, Proposition3.98','a','Complete named printed arguments and selected original pages inspected by the recorded workers; earlier animation theory not recursively reverified.'),
 'Quillen':('Daniel Quillen','Homology of commutative rings, MIT notes','Definition8.4 pp.8.1–8.2; Theorem10.3 pp.10.1–10.2','a','Actual original scans and complete Theorem10.3 proof inspected; no whole-course verification.'),
 'Barr':('Michael Barr','Toposes without points, JPAA5 (1974)','Theorem4.1 through Corollary4.7, pp.275–278','a','Correct author-hosted paper read; the supplied coalgebra paper is a different work.'),
 'AvilesZapata':('Antonio Avilés; José M. Zapata','Boolean-valued models as a foundation for locally L0-convex analysis and conditional set theory, arXiv1709.07185','§1, Theorems1.1–1.4, supplied lines201–308','a','Complete section read; the transfer, maximum, mixing and extensional-function principles are stated without proofs.'),
 'SGA4V':('Artin; Grothendieck; Verdier','SGA4, Exposé V','Proposition1.7, Corollary1.7.1; Proposition8.2.7 and Lemma8.2.8','a','Supplied human French text and general point-free argument read; no new facsimile collation.'),
 'StacksPD':('The Stacks Project Authors','Divided-power axioms, algebra and envelopes','Tags07GL,07GM;07H4 initial basis;07H5–07H6;07H8–07H9','a','Exact displayed statements and arguments read, including the ordinary relative-envelope universal property.'),
 'StacksFlat':('The Stacks Project Authors','Flat sheaves and inverse image','Tags03EW and05VD; supplied sites-modules.tex4421–4457 and7211–7323','a','Complete displayed arguments read; fixed coefficient inverse image is retained.'),
 'StacksLazard':('Daniel Lazard; The Stacks Project Authors','Flat modules as filtered colimits of finite free modules','Tag058G; supplied algebra.tex19675–19742','a','Complete stated theorem/proof read; earlier flat factorization input not recursively reopened.'),
 'StacksKoszul':('The Stacks Project Authors','Koszul regularity and the cotangent complex','Tags08SJ and062I','a','Complete proofs read; ordinary graded terminology is distinguished from the Quillen condition.'),
 'IllusieQuestion':('Luc Illusie','Complexe cotangent et déformations II','VIII, Question2.2.4.2, printedp.285','b','Held corrected French text read; historical question only, no proof and no new facsimile audit.'),
 'Elliott':('Jesse Elliott','Birings and plethories of integer-valued polynomials, CIRM2 (2010)','Theorem4 pp.54–55; Proposition13 p.57','a','Human statements read from publication and supplied source; no printed proofs at these statements.'),
 'BorgerWieland':('James Borger; Ben Wieland','Plethystic algebra','§§1.1–1.8 pp.250–253','a','Actual author-hosted publication and universal product relations read by root.'),
 'Hua':('Michel Hua','Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes, hexagon2611.00125v3','§35 pp.172–178; Theorem35.6 pp.177–178','a','Exact human free-epimorphism co-operation statement read; no extra scalar-injectivity hypothesis and no local Lean replay.'),
 'StacksML':('The Stacks Project Authors','Mittag–Leffler product criterion','Proposition10.89.5, Tag059M','a','Complete displayed proof read by root and reopened by the separate target reviewer.'),
 'StacksEpi':('The Stacks Project Authors','Ring epimorphism tensor criterion','Lemma10.107.1, Tag04VN','a','Exact human statement read; its proof is omitted in the source.'),
 'StacksReduced':('The Stacks Project Authors','Geometric reducedness over perfect fields','Lemma10.45.6, Tag00I4','a','Exact source and displayed proof read by the field reviewer.'),
 'StacksGroups':('The Stacks Project Authors','Reduced group schemes over perfect fields','Lemma39.8.4, Tag047P','a','Statement and printed short proof read by the field reviewer; finite-type scope retained.')}
spec={
 'theorem-pd-absolute-topos':('d',['Mao','Quillen','Barr','AvilesZapata','SGA4V','StacksFlat','StacksLazard','StacksPD','IllusieQuestion']),
 'proposition-pd-foundations':('d',['StacksPD']),
 'theorem-pd-ordinary-known':('a',['Mao','Quillen']),
 'lemma-pd-inverse-tor':('d',['SGA4V','StacksFlat','Quillen']),
 'lemma-pd-inverse-envelope':('d',['StacksPD','SGA4V']),
 'lemma-pd-boolean-interpretation':('d',['Barr','AvilesZapata','StacksFlat','StacksPD']),
 'proposition-pd-graded-flatness':('d',['StacksLazard','StacksPD','Barr','AvilesZapata']),
 'theorem-pd-finite-detection':('d',['Mao','Quillen','StacksKoszul','StacksPD','Barr','AvilesZapata']),
 'theorem-pd-sharpness':('d',['StacksPD']),
 'theorem-relative-flat-overring':('d',['Elliott','BorgerWieland','Hua','StacksML','StacksEpi']),
 'thm-epi-integer-valued':('d',['Elliott','BorgerWieland','Hua','StacksML','StacksEpi']),
 'theorem-int-relative-field':('d',['BorgerWieland','StacksReduced','StacksGroups'])}
formatted={
 'theorem-pd-finite-detection':r'For an $\mathbf F_p$-algebra with a Koszul-regular ideal generated by $r\geq1$ elements, put $N=r(p-1)$. Injectivity of the relative divided-power graded map in weights $1,\ldots,N$ is equivalent to agreement of all positive prescribed base operations in the absolute envelope and to an isomorphism of divided-power pairs. The same holds in any Grothendieck topos with locally at most $r$ such generators, without finiteness assumptions on the base ideal or envelopes.',
 'theorem-pd-sharpness':r'For a prime $p$, $r\geq1$ and $1\leq d_i<p$, take $T=\mathbf F_p[e,z]/(e,z)^2$, $A=\Lambda=T[x_1,\ldots,x_r]$, $w=\prod_i x_i^{d_i}$ and $H=w(e,z)$. The specified divided powers satisfy $H^{[p+1]}=0$ and give graded quotient $\Gamma_T(x_1,\ldots,x_r)/(zw)$. Its coefficient in multidegree $\alpha$ is $T/(z)$ exactly when $\alpha_i\bmod p\geq d_i$ for every $i$, and is $T$ otherwise. First loss occurs in weight $\sum_i d_i$. Taking $d_i=p-1$ proves optimality of $r(p-1)$ with the stated Noetherian, flat-base and ordinary-regular hypotheses.',
 'theorem-relative-flat-overring':r'For an injective epimorphism $R\hookrightarrow S$ with an embedding of $S$ into an $R$-flat algebra, put $B=\{f\in S[X]:f(R)\subset R\}$. If $B$ is $R$-flat, $S\otimes_RB\longrightarrow S[X]$ is an isomorphism. The stated product-injection condition for the family $S/R$ gives the unique compatible biring; it holds for flat Mittag–Leffler modules and hence for projective modules. In particular the stated conclusions apply to injective epimorphisms of domains. Flatness of $S$ is not assumed.',
 'thm-epi-integer-valued':r'For an injective ring epimorphism $R\hookrightarrow S$ and flat $B=\{f\in S[X]:f(R)\subset R\}$, either the Mittag–Leffler condition on $B$ or finite generation of every $E_m=\operatorname{span}_R\{(1,r,\ldots,r^m):r\in R\}$ gives the coefficient isomorphism, every finite-arity tensor comparison and the unique compatible ordinary-composition plethory. The required older Noetherian-base statement is a substatement of this checked finite-evaluation formulation.',
 'theorem-int-relative-field':r'For a field $k$, nonzero commutative $k$-algebra $C$, and $A=\{f\in C[X]:f(k)\subset k\}$, a biring compatible with $k[X]\to A$ exists exactly when $k$ is infinite, $C=k$, or $k$ is finite of characteristic two and $C\simeq k[\epsilon]/(\epsilon^2)$. In the first two cases $A=k[X]$. The exceptional case gives the square-zero extension by square-zero elements but cannot lift ordinary polynomial multiplication or ordinary-composition plethory structure. In the other excluded cases even an additive group law compatible with the coordinate map is impossible. A nontrivial finite extension of finite fields gives an underlying scheme admitting no group law at all.'}
fa,adj=read(D/'ADJUDICATIONS.tsv');fi,inv=read(R/'INVENTORY.tsv');idx={r['row_id']:r for r in inv}
placements=[];changes=[]
for r in adj:
 label=r['row_id'].split(':')[-1]
 if label not in spec:continue
 tier,keys=spec[label]
 scope=formatted.get(label,r['checked_scope'])
 evidence={k:r[k] for k in ['event_id','proof_record','proof_sha256','comparison_record','comparison_sha256','relation_to_input']}
 placements.append(dict(eid=r['row_id'],whole_entry_tier=tier,checked_statement_scope=scope,human_source_keys='; '.join(keys),human_exact_locations=json.dumps({k:sources[k][2] for k in keys},ensure_ascii=False),human_component_tiers=json.dumps({k:{'tier':sources[k][3],'access_limit':sources[k][4]} for k in keys},ensure_ascii=False),whole_statement_search='Exact human passages and additional whole-statement searches recorded in HUMAN_PD_INTEGER_PLACEMENT_REVIEW.md. The ordinary-ring theorem is directly human; other full scopes are explicit assemblies, without a novelty claim.',who='Root placement review; actual passage readers preserved in the cited frozen reviews and SOURCE_ACCESS.tsv.',mathematical_evidence=evidence))
 credit='; '.join(dict.fromkeys(sources[k][0] for k in keys))+'; exact roles and reading limits in HUMAN_PD_INTEGER_PLACEMENT_REVIEW.md and APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json. '
 credit+=('The entire ordinary statement is the human theorem.' if tier=='a' else 'The complete assembly or extension retains its preceding GPT-6 Astra (OpenAI), ChatGPT Pro mode manuscript credit and all recorded earlier checks; no novelty claim.')
 changes.append({'row_id':r['row_id'],'before_credit':r['credited_to'],'after_credit':credit,'before_placement':r['human_source_placement']})
 r['credited_to']=credit;idx[r['row_id']]['credited_to']=credit
 r['human_source_placement']='Individually approved whole-entry tier ('+tier+'); exact source roles, locations, limitations and searches in APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json and its readable companion.'
 r['checked_scope']=scope
assert len(placements)==20
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
out=D/'APPROVED_PD_INTEGER_HUMAN_PLACEMENTS_01.json';assert not out.exists()
names=['HUMAN_PD_INTEGER_PLACEMENT_REVIEW.md','independent/PD_ABSOLUTE_TOPOS_SOURCES_REVIEW.md','independent/DIVIDED_POWERS_INVENTORY_REVIEW.md','INTEGER_TENSOR_SOURCE_RECEIPTS.json','independent/INTEGER_TENSOR_SOURCE_REVIEW.md','independent/INTEGER_FIELD_AND_SCALAR_TARGET_REVIEW.md']
obj={'root_approved_at':stamp,'human_placements':placements,'sources':{k:dict(zip(['authors','work','exact_locator','access_tier','reading_boundary'],v)) for k,v in sources.items()},'evidence_sha256':{n:sha(D/n) for n in names},'metadata_changes':changes,'boundary':'Twenty exact previously adjudicated rows; statuses, historical events, proof/review files and printed fields unchanged. Formatted checked-scope companions retain the accepted mathematical scope.'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
write(D/'ADJUDICATIONS.tsv',fa,adj);write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'approved':len(placements),'tiers':{'a':1,'d':19},'sha256':sha(out)},indent=2))
