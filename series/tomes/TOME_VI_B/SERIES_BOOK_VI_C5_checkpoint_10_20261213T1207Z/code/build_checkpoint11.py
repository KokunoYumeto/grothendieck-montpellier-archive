from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T10:06:03+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_11.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint11';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
manifest=[];excluded=[]
def copy_own(src,dst):
 for p in sorted(src.rglob('*')):
  if p.is_symlink():excluded.append({'file':str(p),'reason':'symlink not followed'});continue
  if not p.is_file():continue
  rel=p.relative_to(src);reason=None
  if p.suffix in {'.zip','.pyc'} or '__pycache__' in p.parts:reason='prior archive or reproducible cache'
  elif set(rel.parts)&{'primary_ii','primary_pages','primary','texmfcache','texmfvar','texmfconfig','texbuild'}:reason='unchanged human primary PDF, page rendering, or text extraction'
  elif src.name=='strict_source_review' and (p.suffix in {'.html','.txt'} or p.name in {'STRICT_EVIDENCE.json','source_3.json'}):reason='unchanged HTML, source extraction or verbatim extracts; historical analysis and metadata only'
  elif p.suffix in {'.html','.htm','.djvu','.epub'}:reason='source HTML or book'
  elif p.name=='MayPonto_111_116.txt':reason='unchanged human primary text extraction'
  elif p.name in {'permutation_check','permutation_minimal'} or (p.stat().st_mode & 0o111 and not p.suffix):reason='rebuildable executable'
  elif p.suffix=='.pdf':reason='source or intermediate PDF outside the two current manuscript editions'
  elif p.suffix in {'.png','.jpg'}:reason='reproducible full-page inspection rendering'
  if reason:excluded.append({'file':str(p),'reason':reason});continue
  q=dst/rel;q.parent.mkdir(parents=True,exist_ok=True)
  if not q.exists() or sha(p)!=sha(q):shutil.copy2(p,q)
  assert sha(p)==sha(q)
  manifest.append({'source':str(p),'saved':str(q.relative_to(ROOT)),'bytes':q.stat().st_size,'sha256':sha(q)})
copy_own(H/'recovery_after_outage',B/'records/recovery_20261210/agents')
copy_own(H/'independent_moore_review',B/'records/moore_finite_part/independent')
copy_own(H/'independent_hopf_review',B/'records/independent_hopf_review')
copy_own(H/'independent_witness_review',B/'records/independent_witness_review')
for d in ['independent_product_review','strict_source_review','independent_prufer_review','independent_monoids_review']:
 copy_own(H/d,B/'records'/d)
copy_own(H/'independent_totality_review',B/'records/total_action_chapter/independent')
copy_own(H/'production_visual_review_20261210',B/'records/production_visual_review_20261210')
for n in ['editorial_ii3','editorial_ii5','editorial_ii6']:
 copy_own(H/'recovery_after_outage/editorial_galois'/n,B/'records'/n)
shutil.copy2(__file__,B/'code/build_checkpoint11.py')
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name!='SERIES_BOOK_VI_checkpoint_11_out.md':shutil.copy2(p,hist/p.name)
js(R/'AUTHORED_COPY_MANIFEST.json',manifest);js(R/'EXCLUDED_INPUTS_AND_RENDERINGS.json',excluded)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==130 and len(op)==1 and len(tiers)==170 and len(registry)==17
assert len(rows('PROVENANCE.tsv')[0])==9
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name;d=fitz.open(p);pdfs[name]={'pages':len(d),'bytes':p.stat().st_size,'sha256':sha(p)}
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text());assert audit['build_success'] and audit['typesetting_log_gate']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:assert audit['final'][stem]['pdf_sha256']==pdfs[stem+'.pdf']['sha256']
check=(B/'build/tome_done_checkpoint11.txt').read_text();assert 'not complete: 7 problems' in check
visual=json.loads((B/'records/strict_answer/PRODUCTION.json').read_text())
adm=json.loads((B/'records/strict_answer/ADMISSION_RECEIPT.json').read_text())
new=adm['original_changes'];assert len(new)==5
assert len(rows('LIBRARY_LINKS.tsv'))==28
assert len(rows('LITERATURE.tsv'))==86
assert len(inv)==4868 and len(op)==1
tele=json.loads((ROOT/'records/TELEGRAM_CP11.json').read_text())
assert not json.loads(tele['fetch']['content'])['files']
assert [p['pages'] for p in pdfs.values()]==[194,196]
assert len(rows('STATEMENT_STATUS.tsv'))==171
ids='\n'.join('- '+e+' — '+v['status']+' ; '+v['label']+'.' for e,v in new.items())
out=r'''# SERIES_BOOK_VI — checkpoint 11

@STAMP@. **Tome B incomplet, travail en cours.** Aucun télégramme entrant numéroté lors du relevé (records/TELEGRAM_CP11.json). Le tome A n'est pas commencé mathématiquement.

## Réponse à la question des bifibrations

Deux bases finies excluent la présentation demandée par Grothendieck, même pour le localiseur des équivalences d'homotopie faibles et même si l'on demande seulement la surjectivité essentielle. L'invariant est le type du total. Le système des chemins a un total contractile. Sur chacune des deux bases, toute composante d'une bifibration ordinaire contient une sphère au sens d'une application de \(S^3\) dont la projection engendre le troisième groupe d'homotopie de la base. Cette conclusion ne suppose ni scindage ni transports par équivalences.

Cinq décisions de l'index depuis le point 10 :

@IDS@

La négation porte sur l'existence d'un représentant du système donné, et non sur l'existence d'une bifibration ayant seulement le même type de fibre abstrait. Les théorèmes et lemmes 4.23–4.28 se trouvent aux pages imprimées 108–116 de l'édition CC0. Les résultats 4.29–4.33, pages 117–123, ajoutent la projection centrale, la réalisation de la sphère, la borne sur les ensembles de morphismes, le calcul du noyau et les deux produits. Les onze identifiants sont lem:seven-element-sphere, thm:seven-bifibration-section, lem:rectangular-secondary, thm:rectangular-no-bifibration, lem:strict-total-invariant, thm:strict-local-system-negative, lem:strict-central-hopf, thm:strict-rectangular-hopf, prop:strict-free-finite-homs, cor:strict-free-comparison et cor:strict-free-products.

Sur le monoïde à sept éléments, deux systèmes de relèvements donnent une section à homotopie près. Sur la bande rectangulaire avec unité, chaque échange doit faire commuter un carré **dans le total**, avec division unique au-dessus de la flèche prescrite. La table comporte \(56\) changements de diagonale, \(504\) opérations et \(224\) faces. Les coefficients des deux valeurs libres s'annulent séparément et seule la ligne \(4\) donne le terme constant \(1\). La projection de la sphère est une application de Hopf à homotopie près. Elle se construit en recollant les disques triangulés ou à l'aide du total libre et de Hurewicz. Le complexe auxiliaire n'est pas identifié à la sphère : le quotient du disque multiplié par le cercle, où l'on écrase chaque cercle du bord séparément, est la sphère.

Le contrôle par insertion centrale a \(13\) termes après simplification. Inverser le signe du terme détecté donne une période \(-1\) et quatre termes de bord non nuls. La table n'a pas été redécouverte à l'aveugle par les vérificateurs ; les calculs et les preuves à partir des nombres ont été refaits séparément. Voir records/strict_answer, records/independent_witness_review et records/independent_product_review.


## Rectifications et tests

- Le renvoi VIc-C008 ne localise pas la question. Lire VIc-C022 et la suite VIc-C023, en particulier Montpellier 157-2, vue 240, manuscrit 186, puis 187. La question vise aussi la catégorie des objets faiblement fibrés. Le test sur les catégories contractiles à objet initial, puis Quillen B, établit le passage aux fibres homotopiques. Pour la comparaison du total et des fibres, crédit aux théorèmes 1 et 2 de Grothendieck, chapitre XI, manuscrit 127 et 131.
- Le cas de G.10 est l'exemple 8.2 de Sweeney, **version 1**, pages 13–14 après adjonction de l'unité et changement d'indices. La seconde version ne justifie pas ce renvoi. Le premier tableau de E:FINMON:thm:C-S3-four donne cette même résolution à un signe près ; les trois autres restent à juger séparément. L'adresse prescrite \(616.1\) est un avis de retrait, non une preuve. Le lien reste dans la correspondance.
- La formulation provisoire sur un cycle toujours non bordant était trop forte. Test : la bifibration identité sur la base de type \(S^2\) a \(H_3=0\). La projection génère toujours \(\pi_3\) ; la période dans le total et la rétraction sont obtenues si la classe primaire y est nulle. Sur les deux bases, le morphisme de comparaison est nul sur tous les \(\pi_n\) pour \(n\geq3\), et le **groupe cible** est nul en degré trois grâce à la surjection déjà démontrée. Rien ici n'annule tous les groupes cibles en degrés supérieurs.
- Hopkins–Smith, pp. 18–19, corollaire 2.7 : pour \(g:Z\to W\), dernier terme \(C_f\wedge W\) et second facteur \(f\wedge1_W\). Tester \(f:0\to\mathbb S,\ g:0\to0\). Dans l'induction du théorème 7, un seul des deux termes extrêmes reçoit le facteur supplémentaire \(F\). Les deux ensemble échouent au test des caractéristiques d'Euler \(-12,-8,-12\). La formule (2.8) demande le type exact, comme on le voit en prenant \(X=\mathbb S/p\) au niveau zéro. La classification n'est pas en cause.
- Hatcher, chapitre sur les suites spectrales, p. 33, preuve du théorème 1.21 : en degré pair commencer en dimension \(2n\), car les cellules de dimension \(2n+1\) et plus ne tuent pas \(\pi_{2n-1}\). Barkan–Heuts–Shi, v1, lemme 4.2 p. 17 : \(k=2,\ E=H\mathbb Z,\ f:S^1\to *,\ V=S^1\) sépare l'équivalence sur les doubles lacets de l'homologie en degré zéro de l'espace d'applications. Les arguments limités aux suspensions suffisamment hautes restent distincts. Chachólski–Dror Farjoun–Flores–Scherer, théorème 3.5(13), pp. 2749–2750 : invoquer (12) dans le carré auxiliaire, puisque la fibre est connexe. Justifications dans les notes finite_thick et smash_stabilization, en cours de revue pour le chapitre 5.


Pour Quillen, les pages \(93,95,96,97\) sont celles des pieds
de page, non les numéros du haut de la même reproduction. En A.5,
les deux calculs coïncident sur chacun des \(273\) représentants,
sa taille d'orbite et l'ordre du groupe associé hors du cas
exceptionnel. La comparaison des preuves reste en cours.

## État et suite

\(170\) énoncés numérotés, \(17\) enregistrements de routine, \(86\) références bibliographiques. Sur les \(4\,623\) entrées initiales, \(130\) décisions et une question expressément ouverte, E:DER_LOCALIZERS:B1 ; il reste \(4\,492\) entrées d'index et \(75\) idées à examiner. La revue 07 à 09:46:07 UTC a enregistré \(30\) changements de statut originaux, dont les cinq ci-dessus. Aucune revue consécutive sans mouvement. Le travail supplémentaire sur la sphère n'est pas compté comme une nouvelle décision d'index. Revue suivante vers 10:46 UTC.

Les éditions comptent 194 et 196 pages. Dans l'état intermédiaire de 188 et 190 pages, une ligne de titre dépassait de \(1{,}13622\) point en CC0. Titre raccourci et page contrôlée. Sur le nouveau texte, zéro débordement et zéro glyphe absent dès la première passe, renvois encore en attente ; après les trois passes et BibTeX, aucun renvoi non résolu et aucun débordement. Inspection visuelle de 36 et 30 pages, dont l'ensemble de la nouvelle section, la table et le passage du manuscrit. \(28\) lignes de correspondance, \(24\) destinations distinctes dans chaque PDF. Le vérificateur inchangé indique « not complete: 7 problems » : \(4\,567\) lignes avec cinq champs essentiels à remplir, \(4\,533\) motifs à établir et les \(24\) lignes des liens prescrits.

La liste des présentations réussies de A.8 est vide. La demande distincte d'énumérer toutes les pseudo-actions reste sous contrôle ; les premières tables sur les ordres finis et le codage des cas généraux sont joints comme travaux en cours. En A.5, la nouvelle énumération fournit \(1,2,7,35,228\) classes et un seul cas rectangulaire exceptionnel. La preuve par idéal minimal et les certificats attendent la comparaison indépendante. Les relectures complémentaires sur E:REVLOC:D.2.14–15 et les tests sphériques n'ont pas encore été admises dans le texte central.

Éléments utiles si disponibles : le fichier intégral derivateurs_notes_out_20261115/EDITORS_INSIGHTS_AND_OUR_ANSWERS_20261115.md pour II.3 et II.5, les sections REVLOC/sections/D3_Moore_spheres.tex et D3_large_targets.tex, la convention d'équivalence d'actions retenue pour A.8, ou un témoin explicite de non-fixité à partie finie nulle. Nous poursuivons sans attendre ces apports.
'''.replace('@STAMP@',STAMP).replace('@IDS@',ids)
name='SERIES_BOOK_VI_checkpoint_11_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Earlier findings, in reverse chronological order\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 11 — '+STAMP+'\n\nNo numbered incoming telegram. 170 numbered statements; 130 original decisions plus one open; 17 routine entries, 194/196-page PDFs. Five index decisions since the previous checkpoint, all counted in review 07, no chapter admitted as a whole. Next formal review about 10:46 UTC. Work continues on Tome B.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4492,'inventory_rows':len(inv),'numbered':170,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':'not complete: 7 problems','new_original_ids':list(new),'whole_tome_complete':False,'authored_files_copied':len(manifest)}
js(R/'VALIDATION.json',receipt)
members=[]
with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if not p.is_file() or p.is_symlink() or p.suffix in {'.zip','.pyc'} or '__pycache__' in p.parts:continue
  rel=p.relative_to(ROOT)
  if len(rel.parts)==1 and re.fullmatch(r'SERIES_BOOK_VI_checkpoint_\d+_out\.md',p.name) and p.name!=name:continue
  assert 'TOME_VI_A' not in rel.parts
  assert p.name not in {'Der-ChII-234.pdf','Wu1995_JamesHopf_v1.pdf','ChenWu2013_LoopDecomposition.pdf'}
  z.write(p,str(Path('SERIES_BOOK_VI')/rel));members.append(str(rel))
with zipfile.ZipFile(ZIP) as z:
 assert z.testzip() is None
 for n,v in pdfs.items():assert hashlib.sha256(z.read('SERIES_BOOK_VI/TOME_VI_B/'+n)).hexdigest()==v['sha256']
 assert z.read('SERIES_BOOK_VI/'+name)==(H/name).read_bytes()
result={'zip':str(ZIP),'bytes':ZIP.stat().st_size,'sha256':sha(ZIP),'files':len(members),'out':str(H/name),'out_bytes':(H/name).stat().st_size,'out_sha256':sha(H/name),'pdfs':pdfs,'prepared_at':STAMP}
js(H/'CHECKPOINT_11_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))


