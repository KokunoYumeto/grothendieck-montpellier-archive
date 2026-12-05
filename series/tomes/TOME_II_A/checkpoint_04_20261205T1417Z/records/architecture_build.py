from pathlib import Path
import csv,json,re,collections
ROOT=Path('/workspace/scratch/0e748bc84120'); SRC=ROOT/'source'; OUT=ROOT/'deliverables'; REC=OUT/'records'
B=SRC/'draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book'
CH={
 '01': 'Divided powers, principal parts and infinitesimal transport',
 '02': 'Infinitesimal sites, stratifications and crystalline comparison',
 '03': 'Frobenius, Cartier descent and crystalline realizations',
 '04': 'Finite group schemes, Barsotti–Tate groups and Dieudonné crystals',
 '05': 'Universal extensions, deformation and integral reconstruction',
 '06': 'Finite torsion and special inertia',
 '07': 'Integral and Frobenius-stable Lefschetz theorems',
 '08': 'Ordinary hypersurfaces and finite monodromy',
 '09': 'Theta systems and Frobenius ranks',
 '10': 'Nonordinary theta monodromy',
 '11': 'Gauss–Manin connections, Picard–Fuchs equations and projective connections',
 '12': 'Cartier trace, exact-form duality and curve Frobenius',
 '13': 'Weak-formal cohomology and rigid comparison',
 '14': 'Witt groups, polynomial laws and representation operations',
 '15': 'Simplicial models, universal cochains and reconstruction',
 '16': 'Divided-power forms, integral repairs and numerical obstructions',
 '17': 'Coalgebras, shadows and automorphisms of operations',
 '18': 'The current crystalline and prismatic comparison landscape',
 'A': 'Ancillary assigned results: descent, coefficients and mathematical crosslinks',
 'B': 'Assigned-source reconciliation and documentary records'
}
unit_ch={
 '01_infinitesimal_transport':'01','02_infinitesimal_sites':'02','03_divided_power_algebra':'01',
 '04_crystalline_realization':'03','05_frobenius_cartier':'03','06_universal_extensions':'05',
 '07_integral_lefschetz':'07','08_hypersurface_monodromy':'08','09_weak_formal':'13',
 'a_01_operations_witt':'14','a_02_operations_finite_sets':'14','a_03_operations_simplicial_models':'15',
 'a_04_operations_universal_cochains':'15','a_05_operations_polynomial_laws':'14',
 'a_06_operations_pd_forms':'16','a_06b_operations_integral_repair':'16',
 'a_07_operations_shadows':'17','a_08_operations_coalgebras':'17','a_09_operations_automorphisms':'17',
 'c_cartier_connections':'03','c_cartier_trace_pairing':'12','c_connection_torsors':'11',
 'c_gauss_manin_filtration':'11','c_pcurvature_triviality':'11','c_period_derived_torsors':'11',
 'c_picard_connections':'11','c_picard_fuchs':'11','c_projective_connections':'11'}
fields=['source_path','scope','canonical','chapter_key','chapter_title','theorem_like_environments','proof_environments','word_tokens','note']
unit_rows=[]
for p in sorted(B.rglob('*.tex')):
 t=p.read_text(); direct=p.parent==B; isbody=direct and '\\documentclass' not in t
 c=collections.Counter(re.findall(r'\\begin\{([^}]+)\}',t))
 if isbody:
  ck=unit_ch.get(p.stem,'TOME_B'); scope='Tome A' if ck!='TOME_B' else 'Tome B'
  note='Canonical current top-level mathematical body; recheck every statement before reuse.' if ck!='TOME_B' else 'Cross-tome source only; do not reproduce the excluded Tome B subject.'
 else:
  ck='duplicate';scope='support/revision';note='Edition wrapper, compiled-build source, preamble, smoke test or historical revision; not a distinct mathematical body.'
 unit_rows.append(dict(source_path=str(p.relative_to(SRC)),scope=scope,canonical='true' if isbody else 'false',chapter_key=ck,chapter_title=CH.get(ck,ck),theorem_like_environments=sum(c[k] for k in c if k.rstrip('*') in ['theorem','maintheorem','proposition','lemma','corollary','claim','counterexample','construction','computation']),proof_environments=c['proof'],word_tokens=len(t.split()),note=note))
with (REC/'ARCHITECTURE_UNIT_MAP.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fields,delimiter='\t');w.writeheader();w.writerows(unit_rows)

volume_routes={'01_hypersurface':'08','02_inertia':'06','02b_small_primes':'06','03a_theta_monodromy':'09','03b_frobenius_ranks':'09','03c_nonordinary_monodromy':'10','04_lefschetz':'07','05a_ordinary_crystals':'02','05b_weak_formal':'13'}
lex=[
 ('06',r'inertia|torsion.index|Honda.cocycle|wild.index|special.character'),
 ('13',r'weak.formal|weak.complet|Monsky|rigid.cohom'),
 ('07',r'weak.Lefschetz|stable.Lefschetz|crystalline.restriction|Tango|Mukai'),
 ('10',r'nonordinary.monodromy|nonordinary.*image|fixed.surface.gap'),
 ('09',r'theta|Hasse.divisor|Heisenberg|Frobenius.rank|supersingular.rectangular|Cartier.matrix|polarization'),
 ('08',r'hypersurface|plane.curve|plane.*monodromy|finite.frame.algebra'),
 ('12',r'Cartier.trace|exact.form.*duality|Pfaffian|Hodge.and.conjugate'),
 ('11',r'Gauss.Manin|Picard.Fuchs|Schwarzian|projective.connection|p.curvature|line.connection|connection.torsor|period.*endpoint'),
 ('05',r'Lubin.Tate|universal.extension|co.Lie|display|Poincar[eé].*radi|invariant.derivative|proper.descent'),
 ('04',r'Barsotti|Dieudonn|finite.flat.group|p.divisible.group|Witt.covector'),
 ('03',r'Cartier|F.isocrystal|Frobenius.descent|crystalline.realization'),
 ('02',r'stratification|infinitesimal.site|infinitesimal.crystal|ordinary.crystal'),
 ('01',r'divided.power.algebra|PD.ideal|principal.parts|factorial|PD.*quotient|PD.*nilpot|divided.power.*axiom'),
 ('16',r'Caradot|numerical.lift|PD.*cochain|divided.power.*form|integral.repair|saturation.*tail|common.admissible|weight.repair|scaled.closure'),
 ('17',r'coalgebra|shadow|automorphism|analyzer|continuous.dual'),
 ('15',r'universal.cochain|walking.complex|disk.restriction|simplicial|homotopy|Ext'),
 ('14',r'Witt.group|quadratic.form|polynomial.law|representation|finite.set|hermitian|Grothendieck.group')]

def statement(r):
 t=r['text']
 for key in ['statement','as_he_states','title']:
  m=re.search(r'"'+key+r'"\s*:\s*"((?:\\.|[^"\\])*)"',t)
  if m:
   try:return json.loads('"'+m.group(1)+'"')
   except:return m.group(1)
 return t

def route(r):
 t=statement(r); s=r['statement_at']+' '+r['proof_at']
 for k,v in volume_routes.items():
  if k in s:return v,'volume-'+k,'Explicit volume manuscript path: '+k
 if 'E_IIIB_01_LIFTING' in s or 'E_IIIB_10_NUMERICAL' in s:return '16','integral-obstructions','Explicit divided-power cochain paper path'
 if 'E_IIIB_02_REDUCED' in s:return '04','full-faithfulness','Explicit reduced Dieudonné counterexample paper path'
 if any(q in s for q in ['E_IIIB_03_LUBINTATE','E_IIIB_04_DERIV','E_IIIB_05_POINCARE']):return '05','integral-formal-groups','Explicit formal-group paper path'
 for k,v in unit_ch.items():
  if k in s:return v,k,'Canonical mathematical unit path'
 for v,pat in lex:
  if re.search(pat,t,re.I):return v,'topic-'+v,'Statement text matches mathematical topic '+CH[v]
 if 'RESEARCH_SA08' in r['source']:return '16','integral-operations','Research source concerns integral divided-power theories; subtopic needs judgment'
 if 'RESEARCH_SA09' in r['source']:return '15','cochain-reconstruction','Research source concerns universal cochains and reconstruction; subtopic needs judgment'
 if 'RESEARCH_SA17' in r['source']:return 'A','descent-coefficients','Assigned auxiliary descent or coefficient-algebra result; mathematical connection needs judgment'
 if 'RESEARCH_SA15' in r['source'] or r['source'] in ['POLISH_CRISTAUX','CRISTAUX_FINISH']:return '09','crystalline-source-reconciliation','Assigned crystalline research source; exact theorem family needs judgment'
 return 'B','unassigned-source-review','No reliable subject route yet; retain exact assigned row for individual reconciliation'

rows=list(csv.DictReader((SRC/'index/ENTRIES_TOME.tsv').open(),delimiter='\t'))
routes=[]
for r in rows:
 ck,sk,why=route(r);st=re.sub(r'\s+',' ',statement(r))[:170]
 routes.append(dict(eid=r['eid'],chapter_key=ck,chapter_title=CH[ck],section_key=sk,rationale=why+'; statement begins: '+st,routing_status='provisional',evidence_source=r['statement_at']))
with (REC/'ARCHITECTURE_ROW_ROUTES.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,['eid','chapter_key','chapter_title','section_key','rationale','routing_status','evidence_source'],delimiter='\t');w.writeheader();w.writerows(routes)
counts=collections.Counter(x['chapter_key'] for x in routes)
volume=[]
for p in sorted((SRC/'volumes/VOL_III_B_CRYSTALS/papers').glob('*.tex')):
 t=p.read_text();c=collections.Counter(re.findall(r'\\begin\{([^}]+)\}',t));key=p.stem.split('_papers_',1)[1]
 volume.append(dict(source_path=str(p.relative_to(SRC)),paper=key,chapter_key=volume_routes[key],theorem_like=sum(c[k] for k in c if k.rstrip('*') in ['theorem','maintheorem','proposition','lemma','corollary','claim','counterexample','construction','computation']),proofs=c['proof'],word_tokens=len(t.split())))
with (REC/'ARCHITECTURE_VOLUME_COUNTS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,list(volume[0]),delimiter='\t');w.writeheader();w.writerows(volume)
summary={'canonical_bodies':sum(x['canonical']=='true' for x in unit_rows),'tome_a_bodies':sum(x['canonical']=='true' and x['scope']=='Tome A' for x in unit_rows),'tex_files':len(unit_rows),'canonical_word_tokens':sum(x['word_tokens'] for x in unit_rows if x['canonical']=='true'),'tome_a_word_tokens':sum(x['word_tokens'] for x in unit_rows if x['canonical']=='true' and x['scope']=='Tome A'),'all_tex_word_tokens':sum(x['word_tokens'] for x in unit_rows),'volume_statement_environments':sum(x['theorem_like'] for x in volume),'volume_proof_environments':sum(x['proofs'] for x in volume),'provisional_routes':dict(counts)}
(REC/'ARCHITECTURE_COUNTS.json').write_text(json.dumps(summary,indent=2)+'\n')
plan=['# TOME_II_A mathematical plan','', 'Version: 5 December 2026. This is the working plan and row route, not a completion certificate. All index entries are retained. Individual theorem/proof checks, source comparisons and exact duplicate judgments are distinct gates.','', '## Mathematical chapter sequence','', '| Key | Chapter | Provisional index rows |','| --- | --- | ---: |']
for k,title in CH.items():plan.append(f'| {k} | {title} | {counts[k]} |')
plan+=['','The opening is followed immediately by **New findings**, with checked status and proof-page references. Chapter numbers in this plan describe mathematical placement and do not certify that a chapter has been written. The full row assignment is `records/ARCHITECTURE_ROW_ROUTES.tsv`: every one of the 6,897 eids has its own row and evidence locator. All current routes are provisional. Claims spanning topics require placement by their exact statement, not by a keyword hit.','', '## Order and dependency gates','', '1. Establish divided powers, ordinary principal parts and their distinct differential modules. Cite known foundations with exact opened locators; prove only the additional forms and corrections actually needed.','2. Distinguish the ordinary infinitesimal site, the crystalline site, weak-formal tests and their coefficient categories before any comparison statement.','3. Fix relative Frobenius, Cartier, covariance and signs. Introduce finite group schemes, co-Lie complexes and Barsotti–Tate groups before reconstruction, deformation and inertia.','4. Treat integral Lefschetz and stable restriction before their hypersurface/abelian-surface applications. Preserve the differences between stable ranks and groups, geometric generic and fixed-surface assertions, geometric and arithmetic images.','5. Build connections and their affine cohomology before Gauss–Manin, Picard–Fuchs, Cartier duality and projective connections.','6. Develop polynomial laws and finite-set operations before universal cochains, integral divided-power forms, repairs, shadows and reconstruction.','7. State newer prismatic comparisons only after their hypotheses and exact relationship to the crystalline results have been verified.','', '## Canonical earlier units','', 'The 110 TeX files contain 40 top-level mathematical bodies, 28 within Tome A and 12 devoted to excluded cycle/Fourier subjects. The remaining files are edition wrappers, build copies, preambles or historical revisions. `records/ARCHITECTURE_UNIT_MAP.tsv` identifies every source path and its canonical status; no wrapper is a distinct proof obligation. Word counts are whitespace-token counts, not a claim about typeset length.','', '| Canonical source body | Placement |','| --- | --- |']
for u in unit_rows:
 if u['canonical']=='true':plan.append(f"| `{Path(u['source_path']).name}` | {u['chapter_key']}: {u['chapter_title']} |")
plan+=['','## Mandatory expanded volume proof corpus','', '| Manuscript | Placement | Theorem-like environments | Proof environments |','| --- | --- | ---: | ---: |']
for v in volume:plan.append(f"| `{v['paper']}` | {v['chapter_key']} | {v['theorem_like']} | {v['proofs']} |")
plan+=['','A theorem-environment count is a locating aid. Definitions, examples with claims, prose constructions, alternate proofs and introduction/body duplicates still need judgment. These nine manuscripts are not replaced by the shorter survey units. The ten standalone papers in `ours/PAPERS.tsv` bring additional obligations, especially formal-group lattices, invariant derivatives, Poincaré radii and divided-power cochain obstructions.','', '## First current verification unit','', 'The bounded Cartier pairing corrections form the first statement-only verification packet in `records/BLIND_STATEMENTS_FIRST.md`: CT9-1 through CT9-5, with a separate finite PD coefficient theorem for source checking. The Cartier unit belongs mathematically to Chapter 12. It must not be relabelled a completed Chapter 1 merely because it is verified first. Its preliminary status remains inherited checked work plus current independent re-proof pending. The initial proof packet contains no source proof or approach hints.','', '## Scope conflicts and ancillary routing','', 'The supplied index contains statements from cotes outside the 18 supplied Tome A cotes, including graph-embedding and profinite-group statements. Every such eid remains in the inventory. Appendix A is an ancillary mathematical destination for a statement whose proof is needed here; Appendix B is a reconciliation destination, not a licence to omit it. A known result used only as a boundary or an excluded Tome B subject is stated only at its required scope and cited by its exact source. A genuinely duplicated or nonmathematical record receives its own reason identifying its content and survivor. No generic out-of-scope deletion is permitted.','', 'Examples requiring individual decisions include `E:DOSSIER_CRISTAUX_DESCENTES:D12-1218` (graph embeddings in surfaces) and `E:DOSSIER_DE_RHAM:CL-SA09-138E-013` (central profinite extension sections). Their source pages are not supplied among the 18 cotes; inherited reading must retain its attribution, and no new page inspection may be claimed.','', '## Completion gate for each chapter','', 'Each chapter requires: every assigned statement reconciled; strongest checked hypotheses fixed; required proofs derived and compared; all main theorems independently re-proved from statements by a worker not shown their proofs; decisive tests including a failing control; exact opened-source attributions; separate explicitly incomplete statements; notation reconciliation; both LuaLaTeX builds; log repair and page-image inspection. The complete tome then requires separate refereeing and expert/newcomer readings. The supplied checker is a necessary syntactic gate and cannot replace these judgments.','']
(OUT/'TOME_PLAN.md').write_text('\n'.join(plan))
print(json.dumps(summary,indent=2))
