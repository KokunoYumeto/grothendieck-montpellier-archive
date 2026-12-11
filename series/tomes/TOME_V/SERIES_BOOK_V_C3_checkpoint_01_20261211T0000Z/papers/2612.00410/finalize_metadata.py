from pathlib import Path
import csv, difflib, hashlib, json, re
from datetime import datetime, timezone

HERE=Path(__file__).resolve().parent
ROOT=Path('/home/agent/work_SERIES_BOOK_V_C2')
NOW=datetime.now(timezone.utc).isoformat()
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def dump(name,data): (HERE/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
def info(path):
    p=Path(path); b=p.read_bytes()
    return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}

pub=HERE/'PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex'
can=HERE/'02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex'
body=pub.read_text(); canonical=can.read_text()
scope=json.loads((HERE/'SIX_ORIGINALS_SCOPE_COMPARISON.json').read_text())
source=ROOT/'sources/TOME_V/stratified/returns/POLISH_TOPOLOGY_PERIODS/papers/01_tubes/main.tex'
original=source.read_text()
def statement(text,label):
    for m in re.finditer(r'\\begin\{(theorem|lemma|corollary|proposition|counterexample|example)\}(?:\[[^\]]*\])?.*?\\end\{\1\}',text,re.S):
        if r'\label{'+label+'}' in m.group():
            return {'literal_statement':m.group(),'line_start':text[:m.start()].count('\n')+1,'line_end':text[:m.end()].count('\n')+1,'statement_sha256':hashlib.sha256(m.group().encode()).hexdigest()}
    raise ValueError(label)

full=[]
specs=[
 ('U00946','thm:singular-fibers',['thm-fibre-product','lem-fibre-pages','lem-fibre-control'],[
  {'clause':'Closed PL and smooth six-dimensional total spaces, proper surjective Hurewicz maps to the circle, a nonmanifold fibre, and exactly one smooth critical point.','canonical_labels':['bv:sf:singular-maps','bv:sf:alln:pages','bv:sf:alln:control'],'morphism':r'Take \(n=5\) and \(B=\{b_0\}\). The maps \(T_{\rm sm},T_{\rm PL}\) identify the totals with standard \(S^5\times S^1\); \(U_*=\Phi_*T_*^{-1}\) transports the quotient lift. The conjugacy \(T_{\rm sm}\Phi_{\rm sm}^{-1}\Phi_{\rm PL}T_{\rm PL}^{-1}\) is asserted only as a homeomorphism.'}
 ]),
 ('U00959','ex:cannon',['ex-fibre-cannon'],[
  {'clause':'Proper topological source bundles between manifold object spaces with nonmanifold source fibres.','canonical_labels':['bv:cm:suspension-factor','bv:cm:nonmanifold-fibres'],'morphism':r'With \(F=\Sigma H\), the actual \(hJ:F\times\mathbb R\to S^5\setminus\{h(a_-),h(a_+)\}\) gives the object charts. The source chart \(((z,w),v)\mapsto(w,(z,v))\) and inverse have fibre \(F\amalg F\).'},
  {'clause':'Transverse collective faces in a topological manifold whose specified individual face components are not manifolds with boundary.','canonical_labels':['bv:cm:nonmanifold-faces','bv:cm:proof:5-1','bv:cm:proof:5-2','bv:cm:proof:5-3'],'morphism':r'On \(F\times[0,1]^2\), the corner map \((r,s)\mapsto(r-s,\min(r,s))\), followed by \(hJ\), supplies ambient charts; the inverse is \((a,b)\mapsto(a+b,b)\) for \(a\ge0\), and \((b,b-a)\) for \(a\le0\). Original coordinate collars and source projections are explicit. The endpoint local-homology calculation makes a hypothetical face boundary exactly \(F\times\{0,1\}\), contradicting the suspension-vertex group calculation.'}
 ]),
 ('U00960','prop:positive-regular',['prop-fibre-regular'],[
  {'clause':'PL source bundles between PL manifold pieces have PL manifold fibres.','canonical_labels':['bv:cm:regular-sources','bv:cm:proof:6-2','bv:cm:proof:6-4','bv:cm:proof:6-6'],'morphism':r'The supplied bundle map identifies the germ with \(F\times\mathbb R^m\). The actual cone-join map and simplex-link computation cancel that Euclidean factor; the retained-flag restrictions give the indexed vertical corner charts.'},
  {'clause':'Proper smooth completed source systems with the prescribed product-transverse base faces and projection identities have corner fibres and face-preserving local bundle maps.','canonical_labels':['bv:cm:regular-sources','bv:cm:proof:6-7','bv:cm:proof:6-8','bv:cm:proof:6-9','bv:cm:proof:6-10'],'morphism':r'The actual corner chart is \(\Psi=(u\circ p,t\circ p,\eta,\rho)\). Compatible fields satisfy \(dq_{kj}X_j=X_kq_{kj}\). Their ordered flows \(\Theta_j\) have the reversed negative-time inverse and satisfy \(q_{kj}\Theta_j(z,x)=\Theta_k(q_{kj}(z),x)\). This is the full system assertion, not merely its one-space specialization.'},
  {'clause':'Additional proof clause: incoming faces and their retained intersections are PL or smooth manifolds from the specified transverse target collars, without requiring source bundles for this face assertion.','canonical_labels':['bv:cm:proof:6-3','bv:cm:proof:6-8'],'morphism':r'The collar product \(P\times[0,\epsilon)^r\) has exactly its indexed coordinate-zero sets as faces; PL cancellation makes \(P\) a manifold, while smooth independent defining functions give the corner charts directly.'},
  {'clause':'The first-stage and posted proposition also state the generic proper smooth map to an open base, with every corner stratum submersive.','canonical_labels':['bv:sf:regular-open-base'],'morphism':r'The separately printed corollary gives \((u,v)\mapsto(u,v_{m+1},\ldots,v_\ell,p(u,v))\), tangent lifts, and both ordered-flow maps. It uses one space and no horizontal faces. The corollary alone is not recorded as coverage of the full original system unit.'}
 ])
]
for unit,label,descendants,clauses in specs:
    rec={'unit':unit,'original_label':label,'source_file':str(source),'source_sha256':sha(source),**statement(original,label),'first_stage_descendant_labels':descendants,'complete_current_clause_mapping':clauses,'review_scope':'Exact original statement and adjacent proof read at the present source bytes; full canonical clause coverage by the displayed labels. No mutation or retrospective check-date change.'}
    full.append(rec)
scope['original_worklist_full_scope']=full
scope['last_scope_update_UTC']=NOW
scope['nonmathematical_differences'][0]='The posted title footnote adds source-attributed AI author and checking metadata; the exact source bytes are preserved.'
scope['nonmathematical_differences'][1]='The posted abstract and closing method give GPT-6 Astra (OpenAI), ChatGPT Pro mode. The first-stage wording is preserved in its source file; this comparison does not independently verify historical events.'
for row in scope['six_results']:
    if row['label']=='ex-fibre-cannon':
        row['full_original_unit_scope']='U00959 has two clauses. This six-result row covers the product-bundle clause; the collective/individual face clause is covered in bv:cm:nonmanifold-faces, with its full proof. See original_worklist_full_scope.'
        row['canonical_locations']=['bv:cm:suspension-factor','bv:cm:nonmanifold-fibres']
    elif row['label']=='prop-fibre-regular':
        row['full_original_unit_scope']='The posted proposition includes a generic one-space proper map over an open base. Its precise canonical corollary is bv:sf:regular-open-base. U00960 additionally requires the whole completed source system, retained in bv:cm:regular-sources and proofs6-2--6-10. Neither scope is silently substituted for the other.'
        row['canonical_locations']=['bv:cm:proof:6-2','bv:sf:regular-open-base','bv:cm:regular-sources']
dump('SIX_ORIGINALS_SCOPE_COMPARISON.json',scope)
dump('THREE_ORIGINAL_WORKLIST_FULL_SCOPE.json',{'created_UTC':NOW,'source':info(source),'units':full,'registry_mutation':False})

mapping_tex=r'''\section*{Complete scope of the three original worklist units}
The source blocks and their adjacent proofs were read at the current
bytes recorded in the companion JSON.  The six first-stage statements
and these three original units are kept as separate mappings.
\begin{description}
\item[\texttt{U00946}.] The original six-dimensional singular-fibre
theorem is the case \(n=5\), \(B=\{b_0\}\) of
\texttt{bv:sf:singular-maps}.  Its actual standard-total maps and
source conjugacy appear in (M4)--(M19).  The pages and full Hurewicz
control have the separate labels \texttt{bv:sf:alln:pages} and
\texttt{bv:sf:alln:control}.
\item[\texttt{U00959}.] The product-bundle clause is proved by
\texttt{bv:cm:suspension-factor} and \texttt{bv:cm:nonmanifold-fibres}.
The second clause, concerning transverse collective faces and
nonmanifold individual face components, is proved by
\texttt{bv:cm:nonmanifold-faces}, including the quadrant chart,
coordinate collars, actual source lifts and endpoint obstruction.
The first-stage label \texttt{ex-fibre-cannon} states only the former
product example; it is not substituted for this entire original unit.
\item[\texttt{U00960}.] The complete source-system assertion is
\texttt{bv:cm:regular-sources}, with the actual maps in its
Sections~6-2--6-10.  This includes retained vertical intersections,
incoming-face charts and compatible smooth flows for the finite
restricted diagram.  The generic proper smooth map over an open
base, separately stated by the first-stage
\texttt{prop-fibre-regular}, is printed explicitly as
\texttt{bv:sf:regular-open-base}, with the coordinate minor, tangent
lifts, ordered flows and their reverse inverse.  The latter
specialization alone is not a replacement for the full system.
\end{description}
'''
(HERE/'THREE_ORIGINAL_WORKLIST_FULL_SCOPE.tex').write_text(mapping_tex)
st=HERE/'SIX_ORIGINALS_SCOPE_COMPARISON.tex'
text=st.read_text(); marker=r'\section*{Complete scope of the three original worklist units}'
if marker in text: text=text[:text.index(marker)]
st.write_text(text+'\n'+mapping_tex)

metadata=json.loads((HERE/'CANONICAL_STATEMENT_PROVENANCE_METADATA.json').read_text())
ids={r['statement_id'] for r in metadata['current_statements']}
new=[
 {'statement_id':'bv:sf:low-dimensional-collapse','kind':'proposition','source_parent_ids':[],'original_worklist_unit_ids':[],'proof_units':['05_PRESCRIBED_VALUES_AND_LOW_DIMENSIONS.tex','05a_HIRSCH_COMPONENT_SUPPLEMENT.tex'],'human_inputs':['HatcherAT','NCHirsch1976'],'change_scope':'New numbered statement of the fully written small-dimensional contractible-page conclusion answering Q3.','exact_provenance_scope':r'Compact contractible smooth \(W^n\), \(0\le n\le3\), ordinary double and collapse of \(W_+\). Both quotients are compact topological manifolds; the collapsed point has the explicit collar/cone Euclidean chart. Dimension zero uses two isolated points. No extension to arbitrary PL pages is claimed in this printed proposition. Parent ids are empty; no artificial original source antecedent is introduced.'},
 {'statement_id':'bv:sf:regular-open-base','kind':'corollary','source_parent_ids':['BV-E-003993'],'original_worklist_unit_ids':['U00960'],'proof_units':['CANONICAL_02i_HEADER.tex','07_ADDITIONAL_V1_RESULTS.tex','chapters/02j_consequence_margins.tex sections6-8--6-10'],'human_inputs':['CMEhresmann1950'],'change_scope':'Separately numbered generic proper smooth all-corner-strata submersion over a base without boundary.','exact_provenance_scope':r'The single-space coordinate chart, tangent fields, ordered-flow trivialization and inverse are printed completely. This supplies the exact generic clause of the posted proposition. U00960 itself has the fuller completed-system scope and is covered by bv:cm:regular-sources; this corollary alone is not a whole-unit verdict.'}
]
for row in new:
    if row['statement_id'] not in ids:
        row.update({'legacy_current_rows':[],'check_type':'Authored completion after exposure; not a new independent statement-only proof.','current_review_state':'Final nonwriter delta and root integration receipts are recorded separately; no registry mutation by this metadata.'})
        metadata['current_statements'].append(row)
for row in metadata['current_statements']:
    row.update(statement(canonical,row['statement_id']))
    row.update({'canonical_file':'chapters/02i_singular_fiber.tex','staged_file':str(can)})
    if row['statement_id']=='bv:sf:regular-open-base':
        row['human_inputs']=['CMEhresmann1950','BVsfGIMM2026']
        row['exact_provenance_scope'] += (' The known corner-bundle statement is credited to Goodwillie, Igusa, Malkiewich and Merling, arXiv2303.14892v4, Definition2.33 p21 and Lemma2.34 with proof p22. The trivial-group open-base local model is reached by the explicit coordinate change and permutation displayed in the proof.') if 'BVsfGIMM2026' not in row.get('credit_update_keys',[]) else ''
        row['credit_update_keys']=['BVsfGIMM2026']
metadata['publication_sha256']=sha(pub); metadata['staged_sha256']=sha(can)
metadata['last_updated_UTC']=NOW
metadata['six_original_parent_mapping']=[{k:v for k,v in r.items() if k in ['inventory_id','label','workbench_tag','original_worklist_unit_ids','original_worklist_mapping','sources','exact_scope_comparison','full_original_unit_scope','canonical_locations']} for r in scope['six_results']]
metadata['original_worklist_full_scope']=full
metadata['final_delta_from']='PUBLICATION reader snapshot 0de0ea4c; canonical reader snapshot68810ab3.'
dump('CANONICAL_STATEMENT_PROVENANCE_METADATA.json',metadata)
cols=['statement_id','kind','line_start','line_end','statement_sha256','literal_statement','change_scope','exact_provenance_scope','source_parent_ids','original_worklist_unit_ids','human_inputs']
with (HERE/'CANONICAL_STATEMENT_PROVENANCE_METADATA.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,cols,delimiter='\t');w.writeheader()
    for r in metadata['current_statements']:
        w.writerow({k:(';'.join(r.get(k,[])) if isinstance(r.get(k),list) else r.get(k,'')) for k in cols})

ledger=json.loads((HERE/'PRIMARY_SOURCE_READ_LEDGER.json').read_text())
rows=[
 {'key':'SFHatcher','url':'https://pi.math.cornell.edu/~hatcher/AT/AT.pdf','path':str(ROOT/'primary_external_C2/hatcher/AT.pdf'),'actual_read_scope':'Printed253--254 text read; native254, full statement, printed proof and diagram of Theorem3.43 personally viewed. Root independently read253--254. Exact substitution A empty, B boundary, R integers, k=n-i; collar Proposition3.42 p253.','limits':'The imported Theorem3.35 and the exercise on the boundary fundamental class have not been newly reaudited.'},
 {'key':'SFFarberSchutz','url':'https://maths.dur.ac.uk/users/dirk.schuetz/d10.pdf','path':str(ROOT/'recovered_second_reset/archive_inventory/singular_full_nonwriter/primary_review_images/farber_schutz_d10.pdf'),'actual_read_scope':'This author read author pp1--2 and8--9, including Theorem1 and the rank-one/integral attribution. The nonwriter archive_inventory read all9pages; its receipt is GATE5_ADDITIONAL_SOURCE_COMPARISONS.md.','limits':'This author does not claim a full9-page read. The integral-case proof is referred by this source to Farber2002 Theorem2.1; that earlier primary was not freshly read or claimed. Used as a theorem-statement comparison, with the actual form/map identities proved here.'},
 {'key':'SFFunarPinteaZhang','url':'https://www-fourier.univ-grenoble-alpes.fr/~funar/2010pams.pdf','path':str(ROOT/'recovered_second_reset/archive_inventory/singular_full_nonwriter/primary_review_images/funar_pintea_zhang2010.pdf'),'actual_read_scope':'Printed355 and363 text read, including dimension convention, Proposition4.1 and its printed proof. The same passages were read by the nonwriter.','limits':'The Huebsch--Morse input inside that proof is not newly audited. The comparison needs only its actual factorization through the smooth homeomorphism, and proves all fibre/bundle restriction maps. No m>=n>=2 existence assertion is applied to targetS1.'},
 {'key':'SFFerryGeometric','url':'https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ferrygt.pdf','path':str(ROOT/'recovered_second_reset/archive_inventory/singular_full_nonwriter/primary_review_images/ferry_geometric_topology_notes.pdf'),'actual_read_scope':'Complete Chapter4 p14 read personally: Definition4.1, Theorem4.2, Proposition4.3, Lemma4.4 and its full printed proof. The nonwriter archive_inventory separately read the same block.','limits':'The known PL manifold-factor implication is credited to Ferry. The present proof specifies the actual cone-join map and the boundary and zero-dimensional cases. No full read of the remaining notes is claimed.'},
 {'key':'SFGIMM','url':'https://arxiv.org/pdf/2303.14892v4','path':str(ROOT/'recovered_second_reset/archive_inventory/singular_full_nonwriter/primary_review_images/goodwillie_igusa_malkiewich_merling_2303_14892v4.pdf'),'actual_read_scope':'Complete author pp21--22 read personally, including Definition2.33 and Lemma2.34 with its full printed proof. Nonwriter archive_inventory separately read these passages and version/title metadata.','limits':'Version4 dated6November2026. Only the trivial-group open-base specialization is used. The coordinate change chi is supplied here to identify the local model, not attributed as a literal formula printed by the authors. No audit of the remaining equivariant h-cobordism paper is claimed.'}
]
for r in rows:
    r.update(info(r['path']));r['exists']=True
    ledger['sources']=[x for x in ledger['sources'] if x['key']!=r['key']]+[r]
ledger['last_updated_UTC']=NOW
dump('PRIMARY_SOURCE_READ_LEDGER.json',ledger)
def esc(s):
    return str(s).replace('\\',r'\textbackslash{}').replace('&',r'\&').replace('_',r'\_').replace('%',r'\%').replace('#',r'\#')
lt=[r'\section*{Actual primary-source reading scope}',r'This is a post-exposure source-access record. Human primary copies remain outside the output package.']
for r in ledger['sources']:
    lt += [r'\subsection*{'+esc(r['key'])+'}',esc(r['actual_read_scope']),esc(r['limits']),r'\url{'+r['url']+'}']
(HERE/'PRIMARY_SOURCE_READ_LEDGER.tex').write_text('\n\n'.join(lt)+'\n')

chron=json.loads((HERE/'AUTHOR_EXPOSURE_AND_CHRONOLOGY.json').read_text())
chron['posted_attribution_scope']='The posted v1 title footnote lines18--19, abstract27 and method146 attribute the 3 December work to GPT-6 Astra (OpenAI), ChatGPT Pro mode. First-stage alternative source bytes stay unchanged; no independent historical-event verification.'
chron.setdefault('reviewed_snapshots',[])
old=chron.get('final_review_body')
if old and old.get('sha256')!=sha(pub) and not any(x.get('sha256')==old.get('sha256') for x in chron['reviewed_snapshots']):chron['reviewed_snapshots'].append(old)
chron['final_review_body']={**info(pub),'lines':len(body.splitlines()),'delta_from_0de0ea4':'Numbered smooth-page lowdim proposition and explicit double/quotient charts; Hatcher citation; human title/abstract/PDF metadata; exact FS/FPZ source comparisons; original AI bibliography attribution. No frozen source modified.'}
chron['canonical_derivative']={**info(can),'lines':len(canonical.splitlines()),'canonical_mutation':False,'additional_delta':'Explicit generic proper all-corner-strata submersion corollary with local chart, tangent lifts and inverse flow product.'}
chron['low_dimension_frozen_derivation_read']={**info(ROOT/'statement_only_low_dimensions/PROOF.md'),'full_read_completed_UTC':NOW,'mode':'Post-freeze full exposed comparison; no freshness claim.','scope':'Full377-line smooth-page statement and proof read. The newly numbered proposition has exactly this smooth scope; explicit double and quotient maps were added after this exposure.'}
chron['latest_revision_UTC']=NOW
dump('AUTHOR_EXPOSURE_AND_CHRONOLOGY.json',chron)

for target,oldname,outname in [
 (pub,'PUBLICATION_SINGULAR_ALL_DIMENSIONS_reader_snapshot_0de0ea4.tex','REVIEW_DELTA_FROM_0de0ea4.patch'),
 (can,'02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED_reader_snapshot_68810ab3.tex','CANONICAL_DELTA_FROM_68810ab3.patch')]:
    before=(HERE/oldname).read_text(); after=target.read_text()
    (HERE/outname).write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=oldname,tofile=target.name)))
manifest=json.loads((HERE/'ASSEMBLY_MANIFEST.json').read_text())
manifest['canonical_additional_inputs']=[info(HERE/n) for n in ['CANONICAL_02i_HEADER.tex','CANONICAL_DEPLOYMENT_STATEMENT.tex','CANONICAL_A7_RETAINED.tex']]
manifest['original_worklist_scope_record']='THREE_ORIGINAL_WORKLIST_FULL_SCOPE.json'
dump('ASSEMBLY_MANIFEST.json',manifest)
files=[r['file'] for r in manifest['inputs']]+['CANONICAL_02i_HEADER.tex','CANONICAL_DEPLOYMENT_STATEMENT.tex','CANONICAL_A7_RETAINED.tex','assemble_publications.py','CANONICAL_BIBLIOGRAPHY_ADDITIONS.bib']
dump('CURRENT_UNIT_MANIFEST.json',{'updated_UTC':NOW,'files':[info(HERE/n) for n in files],'primary_PDFs_included':False})
freeze_files=[pub.name,can.name,'ASSEMBLY_MANIFEST.json','CURRENT_UNIT_MANIFEST.json','CANONICAL_STATEMENT_PROVENANCE_METADATA.json','CANONICAL_STATEMENT_PROVENANCE_METADATA.tsv','CANONICAL_BIBLIOGRAPHY_ADDITIONS.bib','SIX_ORIGINALS_SCOPE_COMPARISON.json','SIX_ORIGINALS_SCOPE_COMPARISON.tex','THREE_ORIGINAL_WORKLIST_FULL_SCOPE.json','THREE_ORIGINAL_WORKLIST_FULL_SCOPE.tex','PRIMARY_SOURCE_READ_LEDGER.json','AUTHOR_EXPOSURE_AND_CHRONOLOGY.json','REVIEW_DELTA_FROM_0de0ea4.patch','CANONICAL_DELTA_FROM_68810ab3.patch']
dump('FINAL_TEX_FREEZE_MANIFEST.json',{'frozen_UTC':NOW,'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','status':'Exact review snapshot; readiness depends on the separately completed nonwriter/read/build gates. No publication action.','files':[info(HERE/n) for n in freeze_files],'canonical_mutation':False,'human_primary_PDFs_excluded':True,'retained_A7_sha256':sha(HERE/'CANONICAL_A7_RETAINED.tex')})
print(json.dumps({'publication':sha(pub),'canonical':sha(can),'manifest':sha(HERE/'FINAL_TEX_FREEZE_MANIFEST.json'),'statements':len(metadata['current_statements']),'original_units':[x['unit'] for x in full]},indent=2))
