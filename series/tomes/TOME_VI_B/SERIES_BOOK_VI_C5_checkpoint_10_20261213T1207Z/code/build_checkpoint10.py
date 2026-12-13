from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T09:20:23+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_10.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint10';R.mkdir(parents=True,exist_ok=True)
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
copy_own(H/'independent_totality_review',B/'records/total_action_chapter/independent')
copy_own(H/'production_visual_review_20261210',B/'records/production_visual_review_20261210')
for n in ['editorial_ii3','editorial_ii5','editorial_ii6']:
 copy_own(H/'recovery_after_outage/editorial_galois'/n,B/'records'/n)
shutil.copy2(__file__,B/'code/build_checkpoint10.py')
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name!='SERIES_BOOK_VI_checkpoint_10_out.md':shutil.copy2(p,hist/p.name)
js(R/'AUTHORED_COPY_MANIFEST.json',manifest);js(R/'EXCLUDED_INPUTS_AND_RENDERINGS.json',excluded)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==125 and len(op)==1 and len(tiers)==159 and len(registry)==17
assert len(rows('PROVENANCE.tsv')[0])==9
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name;d=fitz.open(p);pdfs[name]={'pages':len(d),'bytes':p.stat().st_size,'sha256':sha(p)}
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text());assert audit['build_success'] and audit['typesetting_log_gate']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:assert audit['final'][stem]['pdf_sha256']==pdfs[stem+'.pdf']['sha256']
check=(B/'build/tome_done_checkpoint10.txt').read_text();assert 'not complete: 7 problems' in check
visual=json.loads((B/'records/total_action_chapter/PRODUCTION.json').read_text())
adm=json.loads((B/'records/total_action_chapter/ADMISSION_RECEIPT.json').read_text())
new=adm['original_changes'];assert len(new)==25
assert len(rows('LIBRARY_LINKS.tsv'))==25
assert len(rows('LITERATURE.tsv'))==83
assert len(inv)==4857 and len(op)==1
assert (ROOT/'records/TELEGRAM_CP10.json').exists()
ids='\n'.join('- '+e+' — '+v['status']+' ; '+v['label']+'.' for e,v in new.items())
out=r'''# SERIES_BOOK_VI — checkpoint 10

@STAMP@. **Tome B incomplet, travail en cours.** Le tome A n’est pas commencé mathématiquement. Aucun télégramme entrant numéroté dans le dossier relevé pour ce point. Réponse conservée dans records/TELEGRAM_CP10.json.

## Progrès vérifiés depuis le point 09

Nous répondons par la négative à la question de Grothendieck sur la filtrance (chapitre II, manuscrit pp. 34–36ter). L’asphéricité totale faible et l’asphéricité totale homologique intégrale coïncident. Il faut tester les composantes de toutes les catégories d’éléments covariantes, en imposant à la base d’être non vide et connexe. Le passage des revêtements cycliques à de nouvelles actions détecte un groupe fondamental même quand son abélianisé est nul. Appliqué à l’exemple d’Isbell et Mitchell, le résultat donne une catégorie totalement asphérique qui n’est ni filtrante ni tamisante. Pour deux points marqués, la catégorie des cocônes a exactement trois composantes. Nous donnons deux constructions des cônes affines de cible \([2^{n+1}-2]\).

Les 19 résultats 1.19–1.37 ont été redémontrés indépendamment sur leurs énoncés, avant lecture des candidats, puis comparés. Les contrôles exacts couvrent 57 restrictions des cônes, y compris les cas initiaux et des perturbations d’augmentation un qui doivent échouer. Un premier programme de contrôle confondait des substitutions adjacentes avec des projections commutantes ; l’erreur est corrigée et décrite dans DECISIVE_STEPS.md. Ce contrôle ne remplace pas la preuve générale.

Les 25 décisions originales nouvelles, y compris les six compléments, sont les suivantes :

@IDS@

L’inventaire comporte 4 857 lignes. Sur les 4 623 entrées originales, 125 sont décidées, une reste explicitement ouverte et 4 497 attendent encore une décision entière. Restent aussi 75 lignes d’idées. Le tome compte 159 énoncés numérotés, répartis en 37, 25, 27, 22 et 48, et 17 preuves de routine au registre. La bibliographie et le registre des lectures ont 83 entrées. Aucune admission de chapitre entier à cette étape.

## Corrections et tests qui les distinguent

- D.15 : sur l’anneau nul, la somme vide est un morphisme affine même entre objets de composantes distinctes. L’identification des composantes et le critère de connexité échouent sur deux points discrets. L’équivalence nue entre exactitude et filtrance par composante affine subsiste : les deux membres sont vrais, même pour la base vide. L’hypothèse sur l’unité ne leur est donc pas nécessaire.
- D.6 et le résumé II.6 : les catégories discrètes à zéro et deux objets ont des colimites abéliennes exactes, et chaque composante de chaque action est ponctuelle, mais les augmentations de degré zéro ne sont pas des isomorphismes. Le résumé omet les conditions de non-vacuité et de connexité que la classification détaillée donne bien. La décision sur la totalité de II.6 reste suspendue à la relecture des deux autres témoins.
- D:affine-exactness : le rapprochement antérieur avec le critère entier d’Isbell n’identifie pas automatiquement le cas d’un anneau commutatif quelconque. La preuve par noyau et celle par relations finies sont données. La combinaison affine de deux flèches ordinaires ne dispense pas du contrôle des paires déjà affines.

## Lectures et travaux en cours

Deux corrections locales des sources humaines sont consignées avec leurs preuves et leurs images consultées, ces dernières étant exclues de l’archive. Chez Hatcher, chapitre 1 des suites spectrales, p. 53, après le théorème 1.32, la ligne de \(\iota_2\) exige \(K(\mathbb Z_2,2)\). Chez Barnea–Harpaz–Horel, p. 629, preuve du lemme 7.2.4, la description des remplissages suppose le bord prolongeable. Dans le nerf du groupe cyclique d’ordre deux, les côtés courts identités et le côté long non trivial ne forment pas un triangle. Le lemme garde sa conclusion.

Les lectures des pp. 378–380 et 387–388 d’Adámek, Koubek et Reiterman signalent les expressions \(4k-i-j\) et \(4k+1-i-j\), le problème du prolongement artificiel des chemins, le complément dans \(\{1,\ldots,r\}\) et le remplacement de certaines égalités de comptage par des minorations. Les corrections proposées, les contrôles d’interface, la récurrence sur les hypergraphes et les résultats de survie sont conservés comme textes à relire. Aucune décision globale sur ces témoins.

Le modèle central de Hopf admet une nouvelle démonstration indépendante. Un témoin à 56 termes sur le total libre est figé avec sa preuve. Deux calculs, dont celui du rédacteur à partir des quatre coins, confirment le bord nul et la valeur intégrale \(1\), provenant uniquement de la ligne 4. La justification par unicité des divisions est en records/root_hopf_check/ROOT_RECONSTRUCTION.md. La preuve sur données seules par un autre lecteur, les hypothèses de la comparaison et la rédaction centrale sont contrôlées séparément. La conséquence sur la bifibration libre ne compte pas encore dans les décisions originales. Les textes sur le seuil de stabilisation primaire sont également conservés comme travail en cours.

## Production et suite

178 pages CC0 et 179 pages avec les passages sources. À la première passe : une boîte de 1,13622 pt en CC0, aucune dans l’autre édition, références à résoudre. Après trois passes de LuaLaTeX et BibTeX : mêmes chiffres pour les boîtes, aucune au-dessus de 2 pt, aucun glyphe manquant, aucune référence indéfinie. Contrôle visuel de 26 et 27 pages, dont la section entière et le titre de la page physique 111 en CC0. Détails et empreintes : records/total_action_chapter/PRODUCTION.json.

Les 25 lignes des correspondances ont leurs pages et leurs numéros résolus. Chaque PDF comporte 21 annotations distinctes vers la bibliothèque des résultats. Le contrôle inchangé répond « not complete: 7 problems » : 4 572 lignes avec champs essentiels vides, 4 538 motifs à établir, et les 21 adresses des liens demandés détectées par son filtre lexical.

La revue 06 a eu lieu à 08:46:04 UTC. Elle a constaté trois changements originaux, remettant à zéro la série des revues sans mouvement. Les 25 changements ci-dessus lui sont postérieurs. Prochaine revue vers 09:46 UTC. La question ouverte E:DER_LOCALIZERS:B1 conserve sa portée non bornée par un ensemble ; la réduction à un ensemble est traitée séparément.

Le texte brut derivateurs_notes_out_20261115/EDITORS_INSIGHTS_AND_OUR_ANSWERS_20261115.md, en particulier les questions intégrales II.3 et II.5, permettrait de vérifier les antécédents des corrections au pluriel. Pour la nullification primaire, un témoin de classe stable non nulle, sans partie finie, satisfaisant les conditions de la forme normale, reste recherché. Aucune réponse n’est attendue pour continuer.
'''.replace('@STAMP@',STAMP).replace('@IDS@',ids)
name='SERIES_BOOK_VI_checkpoint_10_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Earlier findings, in reverse chronological order\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 10 — '+STAMP+'\n\nNo numbered incoming telegram. 159 numbered statements; 125 original decisions plus one open; 17 routine entries, 178/179-page PDFs. Twenty-five original decisions since review 06, no chapter admitted as a whole. Next formal review about 09:46 UTC. Work continues on Tome B.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4497,'inventory_rows':len(inv),'numbered':159,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':'not complete: 7 problems','new_original_ids':list(new),'whole_tome_complete':False,'authored_files_copied':len(manifest)}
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
js(H/'CHECKPOINT_10_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))

