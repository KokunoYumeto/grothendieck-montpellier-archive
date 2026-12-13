from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T10:51:37+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_12.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint12';R.mkdir(parents=True,exist_ok=True)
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
  elif src.name in ('independent_split_review','independent_proper_class_review') and (p.name.endswith('.statement.tex') or p.suffix in {'.txt','.xml','.xhtml','.gz'}):reason='reconstructible statement from the supplied index or paper access, not the proof'
  elif src.name=='independent_actions_review' and p.name=='statements.txt':reason='reproducible statement selection; retain the selector'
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
for d in ['independent_product_review','strict_source_review','independent_prufer_review','independent_monoids_review','independent_actions_review','independent_weight_nine_review','independent_patch_review','independent_finite_tests_review','independent_s2_review','independent_word_standalone','independent_proper_class_review','independent_split_review']:
 copy_own(H/d,B/'records'/d)
copy_own(H/'independent_totality_review',B/'records/total_action_chapter/independent')
copy_own(H/'production_visual_review_20261210',B/'records/production_visual_review_20261210')
for n in ['editorial_ii3','editorial_ii5','editorial_ii6']:
 copy_own(H/'recovery_after_outage/editorial_galois'/n,B/'records'/n)
shutil.copy2(__file__,B/'code/build_checkpoint12.py')
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name!='SERIES_BOOK_VI_checkpoint_12_out.md':shutil.copy2(p,hist/p.name)
js(R/'AUTHORED_COPY_MANIFEST.json',manifest);js(R/'EXCLUDED_INPUTS_AND_RENDERINGS.json',excluded)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==149 and len(op)==1 and len(tiers)==186 and len(registry)==17
assert len(rows('PROVENANCE.tsv')[0])==9
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name;d=fitz.open(p);pdfs[name]={'pages':len(d),'bytes':p.stat().st_size,'sha256':sha(p)}
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text());assert audit['build_success'] and audit['typesetting_log_gate']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:assert audit['final'][stem]['pdf_sha256']==pdfs[stem+'.pdf']['sha256']
check=(B/'build/tome_done_checkpoint12.txt').read_text();assert 'not complete: 7 problems' in check
visual=json.loads((B/'records/patches/PRODUCTION.json').read_text())
adm=json.loads((B/'records/patches/PATCHES_RECEIPT.json').read_text())
new=adm['original_changes'];assert len(new)==19
assert len(rows('LIBRARY_LINKS.tsv'))==30
assert len(rows('LITERATURE.tsv'))==90
assert len(inv)==4884 and len(op)==1
tele=json.loads((ROOT/'records/TELEGRAM_CP12.json').read_text())
if tele.get("fetch"):assert not json.loads(tele['fetch']['content'])['files']
assert [p['pages'] for p in pdfs.values()]==[212,213]
assert len(rows('STATEMENT_STATUS.tsv'))==187
review=json.loads((B/'records/PROGRESS_REVIEW_08.json').read_text())
assert review['original_decisions']==149 and {x['source_id'] for x in review['qualifying_changes']}==set(new)
from collections import Counter
assert Counter(x['tier'] for x in tiers)==dict(a=20,d=166)
ids='\n'.join('- '+e+' — '+v['status']+' ; '+v['label']+'.' for e,v in new.items())
out=r'''# SERIES_BOOK_VI — checkpoint 12

@STAMP@. **Tome B incomplet.** Aucun nouveau télégramme traité. Le relevé du dossier a échoué à ce point de sauvegarde (erreur interne lors des deux lectures et du listage direct). La dernière liste vérifiée était vide. La lecture sera retentée. Le travail mathématique du tome A n'a pas commencé.

## Dix-neuf entrées de l'index décidées depuis le point 11

@IDS@

Les §§4.16–4.19 commencent page imprimée 123 et finissent page 140 de l'édition CC0. Les seize identifiants dans l'ordre sont lem:bounded-patches-type, prop:bounded-patches-representation, prop:raptis-bounded-representation, cor:bounded-patches-filtration, prop:patch-integration, ex:patch-no-adjoint, lem:patch-reversal, thm:patch-mono-epi, prop:patch-one-type-values, prop:patch-one-type-base, prop:finite-test-filtered, thm:finite-test-sequential, lem:patch-torus, thm:patch-size, cor:patch-two-examples, prop:small-base-types.

Sur tout petit ensemble ordonné on peut représenter le système par une bifibration ordinaire. Plus généralement il suffit que toutes les flèches soient moniques ou toutes épiques. Une base de type \(1\) permet des transports par isomorphismes de catégories. Pour les tests ayant au plus \(\lambda\) flèches et un complexe de Kan ayant au plus \(\lambda\) simplexes, une catégorie ayant au plus \(2^\lambda\) flèches suffit. Sur tous les tests de l'univers le foncteur est petit colimite de représentables si et seulement si le but est un \(1\)-type. Sur les tests finis, la présentation filtrante existe toujours ; la présentation séquentielle équivaut à la dénombrabilité de chaque valeur.

Les deux énumérations des monoïdes d'ordre au plus cinq concordent sur les \(4\,292\) tables avec unité prescrite et leurs \(273\) classes. Parmi \(677\) couples d'une classe représentée et d'un idempotent autre que l'unité, \(662\) permettent la réduction vérifiée. Le rectangle avec unité est la seule exception aux types de groupes finis.

## Corrections et tests

- E:STRATA:E.7 : « Refuted » vise l'existence générale des adjoints. L'énoncé négatif est vrai. L'inclusion d'un sommet dans le groupoïde contractile à deux objets manque le second sommet ; les deux ensembles de flèches vers son point ou depuis lui sont vides. Pour le second relèvement, imposer une fibration triviale sur les transitions. La construction de E.10 préserve le sens scindé fixé ; le même sommet omis montre qu'une application de diagrammes ne préserve pas nécessairement l'autre sens.
- Dans la preuve intégrée de E:CATHOT:D.6 et le premier texte sur D.7, lire « flèche coégalisante » et non « égaliseur ». Le cocône avec deux cylindres ne fournit aucune propriété universelle. Même pour deux flèches identiques d'un point, le diagramme à deux arêtes donne un cercle, pas le point. Vérifier aussi les identifications des extrémités en D.4 : la flèche de l'intervalle ne s'itère qu'après identification de sa source et de son but.
- A.5 : classes d'isomorphisme, sans quotient par l'opposition. Ce dernier donnerait \(156\) au lieu de \(228\) en ordre cinq. Les conventions gauche et droite se lisent sur les égalités \(Me=eMe\) et \(eM=eMe\). Un coin trivial du rectangle sans ces égalités donnerait un faux résultat. Hatcher, corollaire 4.33 : pp. 367–368 ; la page 368 seule finit la preuve.

## Notes sur les sources lues pour les preuves en cours

Ces contrôles portent sur les versions indiquées. Ils sont détaillés dans les dossiers finite_target_classes, coefficient_realization et moore_detection du travail de supplementary_nul_continuation.

- May–Ponto, épreuve d'auteur 116.pdf, p. 199, déf. 10.2.1 : pour \(\xi:X\to Y\), le but en homologie est \(H_*(Y;\mathbb F_p)\). P. 216, démonstration de la prop. 11.1.4, utiliser l'implication de l'équivalence sur \(\mathbb Z_T\) à celle sur \(\mathbb F_T\). Pour \(T=\{2\}\), \(B\mathbb Z[1/2]\to *\) est une équivalence modulo deux mais sa source a \(H_1(-;\mathbb Z_{(2)})=\mathbb Q\).
- Même version, p. 199, prop. 10.1.23 : distinguer le produit tensoriel ordinaire et son complété. Pour \(A=\bigoplus_{n\ge1}\mathbb Z\), les résidus compatibles de \((p^n)_n\) ne sont pas dans l'image de \(\bigoplus_n\mathbb Z_p\). Compléter ou restreindre par exemple au type fini sur \(\mathbb Z_{(p)}\). Cette objection vise seulement la lecture non complétée.
- Strom, arXiv:1205.0705v1 p. 7, th. 9 : si \(P=\bigvee_k\Sigma B\), remplacer le terme spécialisé par \(\bigvee_k\Sigma^2 B\). Avec \(A=*,X=B=S^2,k=2\), on doit obtenir deux \(4\)-sphères et non une \(3\)-sphère.
- Dans la source LaTeX fournie de HTT, preuve du lemme superlocal, lignes 1396–1430 : uniformiser le nom de l'objet final, prendre \(\mathrm{id}_Y\) et calculer dans \(\mathcal C_{X/}\), ce que confirme le dernier paragraphe. Pas d'attribution de cette notation à une autre édition.
- Huang–Wu, arXiv:1706.02918v2, p. 9, preuve du th. 4.1 : pour la fibre nommée \(S^{2n+1}\{p^r\}\), lire l'application de degré \(p^r\) sur \(S^{2n+1}\), comme l'impose le degré inférieur \(2n\) des lacets. Leur lemme 3.2 p. 8 donne déjà le facteur de poids neuf au premier deux. Le nouveau calcul matriciel traite simultanément les parités et le premier trois sans division par neuf.
- Pour E:REVLOC:G.6, sur des sources générales, prendre les sphères localisées en deux. Le cofibre de l'application de degré trois sépare cette convention des sphères entières ; la distinction disparaît dans la classe primaire considérée. La section historique intégrale manque.

## Décisions mathématiques en attente d'intégration

E:CATHOT:D.6 : réponse négative avec le témoin de E:FINMON:thm:E-wedge et E:FINMON:cor:E-uncountable. La preuve du bouquet E:S2COUNT:thm:Mr-wedge et celles des cycles et sphères E:S2COUNT:lem:Mr-ring, E:S2COUNT:prop:Mr-homology, E:S2COUNT:lem:Mr-duality, E:S2COUNT:lem:Mr-spheres sont jointes en travail séparé. Le sixième élément donne exactement \(2^{\aleph_0}\) classes vers \(S^2\) ; ni suite de représentants finis ni représentant dénombrable localement fini. Pour l'ordre des flèches, la transposition du rectangle préserve l'ordre des lettres. Une inversion de la liste exige le signe \((-1)^{n(n+1)/2}\). Contrôles : \(158\) chaînes sphériques, \(218\,084\) évaluations de cobords, quatre témoins négatifs, une preuve entièrement indépendante sur les modules à droite, une autre méthode par lettres ordonnées dont l'auteur avait reçu des indications de contexte. Aucun de ces résultats supplémentaires n'est compté dans les dix-neuf décisions.

E:RESIDUE:A.4 et A.8 : les deux relations finies sont contrôlées en représentation comprimée, sans valeur décimale générale ni liste développée de toutes les classes. Pour la fonction de préfixe, sauter les coordonnées déjà fixes. Les \(79\,029\) orbites sur les \(77\) ordres finis, vide compris, ont été recalculées (\(15\,341\) et \(63\,688\), dont \(407\) et \(829\) avec adjoints à droite). Ce calcul ne certifie pas la contractilité d'un total. Les propositions pour E:REVLOC:G.2–G.7 et E:REVLOC:D.3.4–D.3.6, D.3.8 figurent dans leurs dossiers de travail distincts ; la relecture de poids neuf a contrôlé les deux déterminants. La stricte inclusion primaire reste à décider. Pour E:REVLOC:D.2.12, lire PRIMITIVE_BOCKSTEIN puis ODD_SQUARE_SECOND_PROOF ; la première méthode couvre les deux parités dès deux lacets, la seconde seule laisse de côté le deuxième étage dans la parité paire. Le cas d'un seul lacet fournit le contre-test.

Dans les dossiers en rédaction, E:S2COUNT:prop:Mr-Karoubi, E:S2COUNT:prop:Mr-Sweeney-resolution, E:S2COUNT:prop:Mr-auxiliary et E:S2COUNT:prop:Mr-cohomology ont aussi leurs preuves. Lire les textes 07 à 10 de records/residue. Les primitives intégrales de produits doubles et triples ont passé les \(343\) tests sur deux lettres jusqu'à longueur deux. Le changement de signe échoue dans les \(343\) cas. Les homologies à une et deux lettres sont déjà chez Sweeney, deuxième version, exemples 5.2–5.3 ; l'identification des sphères n'est pas une conséquence de l'homologie seule.

## Contrôle du tome

À la revue 08, \(149\) entrées décidées sur \(4\,623\), une ouverte (E:DER_LOCALIZERS:B1, inclusion pour une classe propre), \(4\,473\) entrées et \(75\) idées en attente. Aucun chapitre entièrement admis. Aucune revue consécutive sans mouvement. Revue suivante vers 11:46 UTC. \(186\) résultats numérotés et \(17\) rubriques de routine, \(90\) notices bibliographiques. Sur les \(186\) résultats, accès et composition : (a) \(20\), (b) \(0\), (c) \(0\), (d) \(166\). Aucun cas (c) à justifier ou correspondant à un texte humain accessible. Aucune provenance humaine n'est fondée sur un texte d'IA ; les apports d'IA sont enregistrés séparément.

Les deux éditions ont \(212\) et \(213\) pages. Avant et après : zéro débordement, zéro caractère absent ; renvois encore indéfinis à la première passe, aucun en fin de compilation. Trente pages vues dans chaque édition, avec agrandissement des tables. Le vérificateur intact indique « not complete: 7 problems » : \(4\,548\) lignes à compléter pour cinq champs, \(4\,514\) pour le motif et \(26\) lignes de liens exigés par le répertoire pour \(30\) correspondances. Aucun contournement du contrôle.

Pièces qui permettraient de comparer les variantes historiques : RESIDUE/sections/A.tex avec la convention exacte des actions et les quatre carrés ; REVLOC/sections/D3_Moore_spheres.tex, D3_large_targets.tex et la définition historique de la classe de G.6 ; derivateurs_notes_out_20261115/EDITORS_INSIGHTS_AND_OUR_ANSWERS_20261115.md pour II.3 et II.5. Pour l'inclusion E:DER_LOCALIZERS:B1, il manque soit un argument de réduction à un ensemble d'intervalles au niveau de chaque flèche, soit un exemple qui sépare réellement les deux classes sous les cinq hypothèses. Le travail se poursuit.
'''.replace('@STAMP@',STAMP).replace('@IDS@',ids)
name='SERIES_BOOK_VI_checkpoint_12_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Earlier findings, in reverse chronological order\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 12 — '+STAMP+'\n\nNo numbered message taken in; Drive listing failed after two reads and a separate listing. 186 numbered statements; 149 original decisions plus one open; 17 routine entries, 212/213-page PDFs. Nineteen index decisions since the previous checkpoint, all counted in review 08. No chapter admitted as a whole. Next formal review about 11:46 UTC. Work continues on Tome B.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4473,'inventory_rows':len(inv),'numbered':186,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':'not complete: 7 problems','new_original_ids':list(new),'whole_tome_complete':False,'authored_files_copied':len(manifest)}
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
js(H/'CHECKPOINT_12_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))



