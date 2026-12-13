from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T11:38:35+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_13.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint13';R.mkdir(parents=True,exist_ok=True)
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
  elif set(rel.parts)&{'tex-check','reviewtmp','texcheck','luatex-cache','texmf','texmf-var','texmf-dist','texmf-cache','cache','var','primary_ii','primary_pages','primary','texmfcache','texmfvar','texmfconfig','texbuild'}:reason='unchanged human primary PDF, page rendering, or text extraction'
  elif src.name=='strict_source_review' and (p.suffix in {'.html','.txt'} or p.name in {'STRICT_EVIDENCE.json','source_3.json'}):reason='unchanged HTML, source extraction or verbatim extracts; historical analysis and metadata only'
  elif p.suffix in {'.html','.htm','.djvu','.epub'}:reason='source HTML or book'
  elif src.name in ('independent_split_review','independent_proper_class_review') and (p.name.endswith('.statement.tex') or (p.suffix in {'.txt','.xml','.xhtml','.gz'} and not p.name.endswith('SHA256.txt'))):reason='reconstructible statement from the supplied index or paper access, not the proof'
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
for d in ['independent_product_review','strict_source_review','independent_prufer_review','independent_monoids_review','independent_actions_review','independent_weight_nine_review','independent_patch_review','independent_finite_tests_review','independent_s2_review','independent_word_standalone','independent_proper_class_review','independent_split_review','independent_stages_referee','independent_envelope_review','independent_height_review']:
 copy_own(H/d,B/'records'/d)
copy_own(H/'independent_totality_review',B/'records/total_action_chapter/independent')
copy_own(H/'production_visual_review_20261210',B/'records/production_visual_review_20261210')
for n in ['editorial_ii3','editorial_ii5','editorial_ii6']:
 copy_own(H/'recovery_after_outage/editorial_galois'/n,B/'records'/n)
shutil.copy2(__file__,B/'code/build_checkpoint13.py')
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('SERIES_BOOK_VI_checkpoint_*_out.md'):
 if p.name!='SERIES_BOOK_VI_checkpoint_13_out.md':shutil.copy2(p,hist/p.name)
js(R/'AUTHORED_COPY_MANIFEST.json',manifest);js(R/'EXCLUDED_INPUTS_AND_RENDERINGS.json',excluded)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert len(original)==4623 and len(dec)==197 and len(op)==1 and len(tiers)==215 and len(registry)==17
assert len(rows('PROVENANCE.tsv')[0])==9
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name;d=fitz.open(p);pdfs[name]={'pages':len(d),'bytes':p.stat().st_size,'sha256':sha(p)}
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text());assert audit['build_success'] and audit['typesetting_log_gate']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:assert audit['final'][stem]['pdf_sha256']==pdfs[stem+'.pdf']['sha256']
check=(B/'build/tome_done_checkpoint13.txt').read_text();assert 'not complete: 7 problems' in check
visual=json.loads((B/'records/compact/PRODUCTION.json').read_text())
adm=json.loads((B/'records/compact/COMPACT_RECEIPT.json').read_text());wa=json.loads((B/'records/words/WORDS_RECEIPT.json').read_text())
new={**wa['original_changes'],**adm['original_changes']};assert len(new)==48
assert len(rows('LIBRARY_LINKS.tsv'))==58
assert len(rows('LITERATURE.tsv'))==100
assert len(inv)==4913 and len(op)==1
tele=json.loads((ROOT/'records/TELEGRAM_CP13.json').read_text())
if tele.get("fetch"):assert not json.loads(tele['fetch']['content'])['files']
assert [p['pages'] for p in pdfs.values()]==[243,246]
assert len(rows('STATEMENT_STATUS.tsv'))==216
review=json.loads((B/'records/PROGRESS_REVIEW_08.json').read_text())
assert review['original_decisions']==149 and len(dec)-review['original_decisions']==len(new)
from collections import Counter
assert Counter(x['tier'] for x in tiers)==dict(a=21,d=194)
ids='\n'.join('- '+e+' — '+v['status']+' ; '+v['label']+'.' for e,v in new.items())

out=r'''# SERIES_BOOK_VI — checkpoint 13

@STAMP@. **Tome B incomplet.** Le dossier des télégrammes a pu être relu à 11 h 35 UTC et était vide. Aucun message reçu. Le travail mathématique du tome A n'a pas commencé.

## Décisions depuis le point 12 : 48 entrées distinctes

@IDS@

## Corrections et tests

- E:CATHOT:D.6 et E:S2COUNT:TASK.B3 : c'est la réponse affirmative à la question de dénombrabilité qui est réfutée. Les catégories d'au plus cinq flèches passent le test à valeurs dans \(S^2\) ; une catégorie à six flèches donne \(2^{\aleph_0}\) classes. La preuve utilise les coordonnées non nulles en une infinité de degrés, avec contrôle des changements de point base. Le minimum est celui de toutes les catégories finies, pas seulement des monoïdes. Dans les deux conventions de barre, transposer le rectangle ne renverse pas l'ordre des lettres. La comparaison signée et les contrôles des primitives figurent en 4.50–59.
- E:SA32:A-SA32-100262 : la réfutation porte sur la proposition affirmative de conservativité de Montpellier 157-2, ms. 52, aussitôt mise en doute par l'auteur. Le décalage des permutations finitaires sur les entiers naturels agit comme l'identité sur chaque test et omet la transposition de 0 et 1. Pour la plénitude, l'inverse des restrictions pour deux ensembles infinis de cardinaux différents ne peut être réalisé : il imposerait une injection du plus grand groupe dans le plus petit. Les deux tests sont distincts. Scans 053–054 relus ; le lecteur contient scan 054, lignes 4–20, avec deux lectures en suspens, lignes 12 et 18.
- Dossier intégré 611 : pour le fibré sur \(\mathbf{CP}^2\), appliquer Hatcher 4.44, p. 377, à \(n=2\) ; 4.45 seul traite la droite. Rectifications de nos renvois : Hatcher 4.33, pp. 367–368 ; Hovey, lemme 1.2.6 p. 11 et théorème 1.2.10(ii) p. 13. Dossier 614 : l'ancienne méthode utilise aussi le monoïde à une lettre (4.56), absent de la liste de dépendances. L'espace de lacets d'un 1-type fini est discret à homotopie près. En 4.74 le comptage des relations de couverture donne une preuve indépendante.
- Dossier 604, E:S2COUNT:CD:boundedtests : pour les composantes disjointes, assembler les isomorphismes de catégories de foncteurs avant les composantes et la colimite filtrante. Le calcul d'injectivité concerne la cible complétée ; le test à onze flèches de 4.78 exclut l'argument plus fort avec la cible inchangée. Le seuil reste le même.
- Lectures de la suite primaire : Cohen, chapitre III, p. 311, renvoie à 1.2(6) (Jacobi) pour la suspension, lire 1.4(3), pp. 218–219. Page 341, pour Nishida, lire 1.1(6), p. 214, au lieu de 1.1(7). May, *A general algebraic approach to Steenrod operations*, a deux propositions 6.5 : la suspension, pp. 186–187, puis la dernière opération à deux, pp. 187–188. Contrôles sur les pages dans les dossiers de lecture ; ces erreurs de renvoi ne réfutent pas les formules.
- E:REVLOC:D.2.27 renvoie pour \(J_1^*\) à D.2.24 ; la déclaration de D.2.24 dans l'index ne définit pas ce symbole. Le coefficient de \(\{b,c\}\) doit être nommé explicitement dans la base employée et confronté à l'ancienne définition. Les preuves proposées pour E:REVLOC:D.2.13, D.2.16, D.2.24, D.2.25, D.2.27, D.2.28, D.2.29 et D.2.36 figurent dans les dossiers de relecture. Elles ne sont pas comptées dans les 48 entrées. La non-extension de l'application canonique et celle de toute application sont des problèmes distincts.

- E:CATHOT:F.5, dossier préparatoire : Freyd, réimpression de 2004, p. 4, distingue mal l'application d'espaces de l'homomorphisme ; prendre le même premier \(p\) dans les deux occurrences de \(\mathbf Z/2\) ou fixer \(p=2\) (un élément d'ordre 2 n'a pas d'image d'ordre 3). Page 7, il y a quatre recouvrements énumérés et non trois. La note 8 p. 5 confirme le cas libre. E:CATHOT:F.12 et F.13 ont une première preuve distincte en contrôle, par un tableau rationnel ; le fichier historique CATHOT/sections/F.tex faciliterait la comparaison.

- Mukherjee–Sen, arXiv:0905.2279v3, p. 23, dernière ligne de la preuve de la proposition 5.9 : remplacer \(f_0=f_1\) par \([f_0]=[f_1]\). Sur le simplexe de dimension deux avec groupes triviaux, le cobord de la cochaîne valant 1 sur [1,2] et 0 ailleurs diffère du cocycle nul sur [0,1,2]. Ils sont pourtant verticalement homotopes. Le prisme donne le cobord requis.
- E:CATHOT:F.6, première preuve séparée : le télescope de degré deux a une classe d'ordre infini dans \(\widehat{\mathbb Z}_2/\mathbb Z\) (prendre les positions factorielles à partir de 2). L'image de chaque groupe fondamental de test est contenue dans un sous-groupe cyclique. Cela donne aussi le défaut d'épimorphie dans la catégorie ind ordinaire.

## État et pièces utiles

Sur 4 623 entrées d'index, 197 décidées, une ouverte (E:DER_LOCALIZERS:B1), 4 425 en attente et 75 idées à examiner. La question des cinq axiomes pour une classe propre reste ouverte, y compris après les réductions en cours de vérification. La revue 08 avait enregistré 149 décisions et aucune revue consécutive sans mouvement ; la comparaison horaire suivante aura lieu vers 11 h 46 UTC.

215 résultats numérotés, 17 rubriques de routine et 100 notices bibliographiques. Accès et composition des résultats : (a) 21, (b) 0, (c) 0, (d) 194. Aucun cas (c), donc aucune recherche de ce type à énumérer et aucune entrée (c) énoncée dans un texte humain conservé ou accessible. Aucune provenance ne repose sur un texte d'IA ; les contributions des modèles sont consignées séparément.

Éditions de 243 et 246 pages. Avant et après : zéro débordement, zéro caractère manquant dans les deux éditions ; renvois indéfinis à la première passe, aucun à la dernière. 36 pages examinées dans chacune, avec agrandissement des pages physiques 173 à 175 du lecteur. Le vérificateur intact donne « not complete: 7 problems » : 4 500 lignes pour chacun de cinq champs, 4 466 pour le motif, et 53 lignes de liens vers les résultats (58 entrées rapprochées, 53 destinations distinctes).

Pièces utiles : l'original de OWN_RESULTS avec sa proposition 4.1 pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit ; la liste R3 de E:S2COUNT:TASK.A1 ; la définition originelle de \(J_1^*\) en REVLOC ; pour E:DER_LOCALIZERS:B1, une comparaison qui ne suppose pas l'accessibilité du localisateur ou un contre-exemple effectif vérifiant les cinq axiomes. Le travail continue.
'''.replace('@STAMP@',STAMP).replace('@IDS@',ids)
name='SERIES_BOOK_VI_checkpoint_13_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Earlier findings, in reverse chronological order\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 13 — '+STAMP+'\n\nThe incoming folder was empty. No message taken in. 215 numbered statements; 197 original decisions plus one open; 17 routine entries, 243/246-page PDFs. Forty-eight original decisions since the previous checkpoint; compare with review 08 at the formal review about 11:46 UTC. No additional chapter admitted as a whole. Work continues on Tome B.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4425,'inventory_rows':len(inv),'numbered':215,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':'not complete: 7 problems','new_original_ids':list(new),'whole_tome_complete':False,'authored_files_copied':len(manifest)}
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
js(H/'CHECKPOINT_13_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




