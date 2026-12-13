from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T08:33:17+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_09.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint09';R.mkdir(parents=True,exist_ok=True)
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
  elif set(rel.parts)&{'primary_ii','primary_pages'}:reason='unchanged human primary PDF, page rendering, or text extraction'
  elif p.name=='MayPonto_111_116.txt':reason='unchanged human primary text extraction'
  elif p.suffix=='.pdf':reason='source or intermediate PDF outside the two current manuscript editions'
  elif p.suffix in {'.png','.jpg'}:reason='reproducible full-page inspection rendering'
  if reason:excluded.append({'file':str(p),'reason':reason});continue
  q=dst/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  assert sha(p)==sha(q)
  manifest.append({'source':str(p),'saved':str(q.relative_to(ROOT)),'bytes':q.stat().st_size,'sha256':sha(q)})
copy_own(H/'recovery_after_outage',B/'records/recovery_20261210/agents')
copy_own(H/'independent_moore_review',B/'records/moore_finite_part/independent')
copy_own(H/'production_visual_review_20261210',B/'records/production_visual_review_20261210')
for n in ['editorial_ii3','editorial_ii5','editorial_ii6']:
 copy_own(H/'recovery_after_outage/editorial_galois'/n,B/'records'/n)
shutil.copy2(__file__,B/'code/build_checkpoint09.py')
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name!='SERIES_BOOK_VI_checkpoint_09_out.md':shutil.copy2(p,hist/p.name)
js(R/'AUTHORED_COPY_MANIFEST.json',manifest);js(R/'EXCLUDED_INPUTS_AND_RENDERINGS.json',excluded)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==100 and len(op)==1 and len(tiers)==140 and len(registry)==17
assert len(rows('PROVENANCE.tsv')[0])==9
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name;d=fitz.open(p);pdfs[name]={'pages':len(d),'bytes':p.stat().st_size,'sha256':sha(p)}
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text());assert audit['build_success'] and audit['typesetting_log_gate']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:assert audit['final'][stem]['pdf_sha256']==pdfs[stem+'.pdf']['sha256']
check=(B/'build/tome_done_checkpoint09.txt').read_text();assert 'not complete: 7 problems' in check
visual={'cc0_delta':'34 pages actually reviewed: physical 1–9, 46–53, 102–105, 143–155; no blocking issue','reader_delta':'At the due time 08:33:17 UTC only physical pages 47–48 had actually been viewed; no issue observed there. Remaining inspection continues after this checkpoint.','whole_volume_review':False,'passed':False}
js(B/'records/PRODUCTION_AT_CHECKPOINT09.json',visual)
out=r'''# SERIES_BOOK_VI — checkpoint 09

Préparé le @STAMP@. **Tome B incomplet ; le travail continue.** Le tome A n’est pas commencé mathématiquement.

## État actuel

Le manuscrit contient 140 énoncés numérotés, répartis en cinq chapitres : 18, 25, 27, 22, 48. L’inventaire contient @ROWS@ lignes, dont 4 623 entrées originales : 100 sont décidées à leur portée exacte, une est explicitement ouverte, et 4 522 restent sans décision entière. Les 75 idées initiales non décidées restent séparées. Le registre contient 17 vérifications avec leurs preuves complètes ; la bibliographie et son registre concordent sur 75 références.

Les deux PDF sont reconstruits : **164 pages CC0 et 165 pages bilingues**. Les références sont résolues, aucun glyphe manquant n’est signalé et aucun débordement ne dépasse le seuil de contrôle. Les 34 pages des deltas CC0 ont été réellement vues. Pour le second PDF, seules les pages physiques 47–48 avaient été vues à l’heure prévue de sauvegarde, sans anomalie ; la vérification restante continue. Aucun contrôle visuel complet du second delta n’est encore revendiqué.

L’outil de fin inchangé répond « not complete: 7 problems » : les cellules réellement indécidées restent vides ; les deux liens vers la bibliothèque de résultats, exigés par le prompt, sont conservés malgré leur signalement lexical par cet outil.

## Messages reçus

Le dossier de télégrammes a été lu directement avant cette sauvegarde : il est vide. Aucun nouveau numéro n’a été pris en compte. La réponse exacte est conservée dans records/TELEGRAM_CP09.json.

## Décisions originales nouvelles

- E:DER_EDITORS_ANSWERS:II.1 : connu et cité. Dans le triangle \(f'=f\alpha\), la source de \(u\) est \(f'(x')\). La catégorie comma entière est calculée ; la correction humaine de \(g\) en \(f'\) est directement lue et vue.
- E:DER_EDITORS_ANSWERS:II.2 : connu et cité. Le critère de restriction des limites vaut pour les préfaisceaux contravariants et les catégories \(x\downarrow\alpha\), avec flèches \(x\to\alpha(x')\), non vides et connexes. L’inverse et \(\alpha^*\xi=\xi'\) sont prouvés ; la correction est \(\xi\in\lim F\).
- E:DER_EDITORS_ANSWERS:II.4 : connu et cité. La tranche de la catégorie à deux flèches parallèles possède trois objets ; retirer son objet final laisse deux ouverts singleton disjoints. Le calcul prouve la non-irréductibilité et son critère par prédécesseurs communs.

Ces trois décisions vont au registre, sans numéro imprimé supplémentaire. Les dix décisions antérieures à la panne sont réintégrées ; leur restauration n’est pas recomptée comme progrès.

## Corrections et tests

La première page de l’édition humaine du chapitre II décrit verbalement une flèche comma dans le sens opposé à celui de sa preuve. Le sens requis est \(x\to\alpha(x')\). Le test sur \([1]\), avec \(F(1)=\{0,1\}\), \(F(0)=\{*\}\), et restriction à l’objet initial, réfute le sens inversé. Le diagramme covariant \(\{0,1\}\to\{*\}\), restreint à l’objet final, montre séparément que la variance ne peut être changée. Ce constat porte sur l’édition inspectée, pas sur un autographe non vu.

La phrase indexée E:DER_EDITORS_ANSWERS:II.6 omet une hypothèse de connexité dans l’équivalence avec les composantes des catégories d’éléments. Le test \(X=e\amalg e\) satisfait la propriété de contractilité de chaque composante de chaque catégorie d’éléments, mais pour \(f:X\to e\), \(f_!1_X\) a deux éléments et n’est pas terminal. La classification antérieure conservée précise « nonempty and connected ». **II.6 reste non décidé dans son ensemble** : ses autres clauses demandent encore leur contrôle complet. Le contre-test et la confirmation locale du responsable sont conservés.

Correction de notre précédent compte rendu de récupération : les versions exactes des deux preuves arithmétiques existaient encore dans le dossier de travail et ont été retrouvées. La perte portait bien sur l’intégration centrale et ses nouveaux PDF. Les empreintes et la chronologie corrigée sont consignées ; aucune identité avec les PDF perdus n’est revendiquée.

## Résultats complémentaires intégrés

Les énoncés 5.46–5.48 prouvent le passage des sections de stabilisation aux lacets et couvertures connexes, puis
\[
\operatorname{loc}(\Sigma^\infty H)=\operatorname{loc}(\mathbb S/p),
\qquad H=(\Omega_0^mP^d(p^r))\langle k\rangle,
\]
pour tout premier \(p\), avec \(r\ge1\), \(d\ge4\), \(m,k\ge1\). Pour une suite explicite \(d_j\to\infty\), \(P^{d_j}(p^r)\) est déjà un rétract pointé de \(\Sigma^mH\) lorsque \(d_j\ge m+k+2\). Les preuves nomment exactement Wu, Chen–Wu et Amelotte–Cohen–Luo ; leurs domaines et exposants distincts restent visibles. Une reconstruction indépendante a été figée avant exposition aux candidats, puis les quatre preuves complètes ont reçu une comparaison distincte favorable. Les preuves de l’inclusion primaire et les lectures de Hatcher sont conservées.

Ce résultat exclut cette famille précise des témoins sans partie stable finie. Il ne décide pas l’existence générale et n’est pas compté comme une nouvelle décision originale. Le dossier conserve aussi la construction de Hopf, sa traduction anglaise, les obstructions complémentaires et les preuves partielles éditoriales. Leur présence dans le ZIP n’est pas une admission automatique dans le livre.

## Ce qui pourrait lever un obstacle

Le fichier derivateurs_notes_out_20261115/EDITORS_INSIGHTS_AND_OUR_ANSWERS_20261115.md, avec les questions qui précèdent les réponses II.3 et II.5, permettrait d’identifier tous les antécédents des corrections au pluriel. Les recherches ciblées dans le paquet B et les suppléments autorisés n’ont pas retrouvé le texte brut. Les parties vérifiées sont conservées ; le travail se poursuit sans attendre ce fichier.

Pour les bifibrations, il manque encore l’annulation ou la non-annulation de la classe intégrale tirée en arrière sur le total libre ; le modèle central de Hopf ne calcule pas ce tiré en arrière. Pour la question primaire plus forte, il manque un témoin de nullification ordinaire dans une classe stable non nulle sans spectres finis, satisfaisant le seuil exact de la forme normale.

## Horloges et sauvegarde

La revue 05, tenue à 07:46 UTC, avait constaté une première heure sans mouvement admissible. Les trois décisions originales ci-dessus sont intervenues depuis ; le compteur sera réévalué à la revue 06 prévue vers 08:46 UTC. La restauration, les nouveaux PDF, les preuves complémentaires et cette sauvegarde ne réinitialisent pas eux-mêmes ce compteur.

Ce point est celui des 45 minutes suivant la sauvegarde confirmée à 07:48:17 UTC. Il contient tous les livrables actuels, preuves, notes, registres, scripts, journaux et reçus. Il exclut les ZIP précédents, les pièces fournies, les textes et pages primaires téléchargés inchangés, ainsi que l’environnement de compilation. La tentative précédente de sauvegarde du ZIP complet dans ChatGPT avait rencontré la limite de stockage ; Drive conserve la copie complète durable, sans suppression d’aucun fichier antérieur. La réception de ce nouveau point est vérifiée séparément avant annonce.
'''.replace('@STAMP@',STAMP).replace('@ROWS@',str(len(inv)))
name='SERIES_BOOK_VI_checkpoint_09_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
shutil.copy2(B/'REPORT.md',R/'REPORT_AT_CHECKPOINT08.md');(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out)
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint09 — '+STAMP+'\n\n140 numbered statements; 100 original decisions plus one open original; 17 routine registry entries; 164/165-page PDFs. Three genuinely new original decisions after review05. Restoration and the Moore section are not original movement. Tome B incomplete; work continues. Next formal review about 08:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4522,'inventory_rows':len(inv),'numbered':140,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':'not complete: 7 problems','new_original_ids':['E:DER_EDITORS_ANSWERS:II.1','E:DER_EDITORS_ANSWERS:II.2','E:DER_EDITORS_ANSWERS:II.4'],'whole_tome_complete':False,'authored_files_copied':len(manifest)}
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
js(H/'CHECKPOINT_09_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))
