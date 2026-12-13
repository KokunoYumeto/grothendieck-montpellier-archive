from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T18:24:20+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_22.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint22';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_21_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,805,2,489,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':37,'d':452}
assert len(inv)==5187 and len(rows('LITERATURE.tsv'))==151
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_15_ROW_STATES.tsv')}
assert len(snap)==5121 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==86
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'interval22/PRODUCTION.json').read_text())
new={k:v for f in ['exactness22/EXACTNESS','kan22/TOWER','kstar22/KSTAR','interval22/ENDPOINT'] for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
assert len(new)==86
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint22.txt').read_text()


out=r"""# SERIES_BOOK_VI — point 22

@STAMP@. **Tome B incomplet ; poursuite du travail.** @TELEGRAM@

## Depuis le point 21 : 86 décisions sur l’index, 66 énoncés numérotés supplémentaires

Les quatre groupes concernent l’exactitude (18), les complexes de Kan et la composition (14), les deux cercles (36) et les cribles et intervalles (18). Les identifiants multiples d’un même énoncé sont conservés. Une preuve unique est imprimée quand les arguments coïncident. Les contrôles indépendants sont dus au même modèle.

@IDS@

## Rectifications, réponses et tests

- E:RESIDUE:F.5 et E:TOTAL_ASPHERICITY:D.7 : la totalité faible n’entraîne pas l’exactitude. Le résultat se trouve déjà dans Hexagon 2611.01026v1, §§3–4. La colonne de deux différences a pour source une seule copie du représentable. Chaque support non vide possède un sommet privé, donc le noyau est nul pour tout anneau unitaire non nul. Après colimite cette colonne est nulle sur R. Ne pas intervertir ligne et colonne : les 40 320 ordres du contrôle testent cette distinction. Pour une paire, cinq coefficients non nuls et dix sommets suffisent et sont nécessaires dans l’exemple.
- B-00343 et B-04513 : l’énoncé négatif A.9 est prouvé ; l’assertion positive de composition totale est réfutée en chaque degré fini fixé au moins deux, sur des catégories dénombrables à ensembles de morphismes entre deux objets finis. Le résultat positif pour les catégories finies subsiste. Le cône initial satisfait le test de l’étage inférieur, son cocrible plein des cocycles conserve sa classe en degré n. Voir 1.100–1.103. Les deux questions strictes et les assertions de reconnaissance avaient déjà leurs contre-exemples en 1.71. La question groupée B-04513 est maintenant traitée en entier.
- Pour le calcul des chemins d’Adámek, Koubek et Reiterman, appliquer B.5–B.6 sur la longueur réelle. Les termes mixtes sont 4k−i−j et 4k+1−i−j. P. 387, les indices de la famille conservée avant suppression vont jusqu’au nombre r de flèches et non jusqu’à la borne n. Le décompte relatif évite la copie de départ. Les deux classes d’augmentation un restent distinctes dans toutes les continuations admissibles, sans supposer que les images sont convexes.
- B-04567 et B-04591, même exemple. Sans monomorphismes, remplacer « la composante est un cercle » par « son premier groupe d’homologie est non nul ». Deux relèvements donnent 15 sommets, 20 arêtes et rang 6 ; un seul donne le cercle. Les couples arbitraires des contre-exemples 1.124–1.126 ne sont pas présentés comme flèches d’un étage construit. Le contrôle métrique donne une distance de 45 au lieu de 46 ; la permutation des composantes en fusionne deux ; les 45 comparaisons strictes ferment un cycle. Le seuil rationnel de 1.131 concerne tous les k assez grands.
- B-02875 : la reconnaissance par la cofibration ordinaire échoue même pour un complément ponctuel et après tout changement de complément. Deux flèches parallèles suffisent. Le critère de couniversalité est distinct. Pour C048 la dichotomie vaut dès n=1. La tranche a trois objets maximaux à cette longueur, mais la branche de plus agit par l’identité. Le test avec la sphère seule détecte W₂, que le contrôle avec le cône ne peut pas détecter. Voir 1.134 et 1.139–1.140.
- Les lignes d’intégration 172 et 177 ont un champ EID vide ; les fichiers et lignes indiqués identifient C:protected-cycles et C:protected-two-images. La ligne 692 regroupe C:universal-nontotal et C:survival-question, sous 612.4. Le critère de la sphère, B-04518, est celui de Cisinski, corollaire 9.2.15 et proposition 9.2.17, pp. 369–370.

- En préparation, hors des 86 : dans la prépublication d’Evans, Hubička et Nešetřil, remarque 3.2, p. 18, la borne pour le graphe des paires d’une relation clairsemée échoue. Sur huit points de base, ajouter un témoin privé par paire. Chaque triplet compte son propre témoin, mais sur la base le graphe a 28 arêtes au lieu des 24 permises. Pour la preuve du théorème 3.16(1), p. 23, omettre le premier voisin dans l’orbite des paires non adjacentes. Voir independent_frex22. Ces indications visent le texte de la prépublication consultée.
- Dans la même comparaison préparatoire, l’énoncé de densité au plus 2 de E:FREX:D:shadow est correct. La borne stricte de la preuve demande un ensemble non vide (sur le vide elle dirait 0<0). Pour E:FREX:D:expansion, ne pas chercher la classe non nulle dans la position (1,0) de la suite spectrale d’extension de Kan : aucun différentiel supérieur n’atteint ce terme ni n’en sort, et l’aboutissement en degré un est nul. Inverser les deux catégories comma donne, sur le test du point et de l’arête, trois objets isolés au lieu de la catégorie vide.

## Éléments utiles pour les dossiers en cours

Les textes originaux de DER_FOLLOWUP A.1–A.14, y compris A.9 demandé au point 21, ont été retrouvés et comparés. Pour la suite, le retour brut FINMON_CP2_checkpoint_27_20261126T0120Z, notamment sections/base_reductions.tex, aiderait à contrôler les différences avec les versions intégrées. Pour B-00208, un critère intrinsèque de réalisation d’un type d’homotopie par une catégorie ou par un monoïde fini serait utile ; le minimum de 49 flèches concerne les posets à torsion en degré un. Pour B-00452, il faudrait un argument pour TC ⊆ C ∩ W sous les cinq hypothèses quand les intervalles forment une classe propre. La rédaction se poursuit.

## État

Tome B : 805 décisions, deux questions ouvertes instruites, 3 816 entrées restant à examiner sur 4 623, plus 75 idées. 489 énoncés numérotés et 151 entrées bibliographiques. Les deux éditions ont @PAGE@ pages. Le contrôle d’achèvement demeure négatif. Revue horaire suivante vers 18 h 46 UTC. Le tome A reste fermé.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values()))
name='SERIES_BOOK_VI_checkpoint_22_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+"""

## Technical record

The 18, 14, 36 and 18 decisions have disjoint EID sets. Section 1.15 ends at 1.140. The finite restriction in the composition theorem and the change from strict to total were separately checked. The original partial placement at F:open is now resolved on all components. The first post-integration completion check detected a missing proof label at 1.75. Its proof runs through the totality theorem and the projective resolution; the final text now states the assembly and explicitly labels the proof. The log gate was already clear before that correction. Superseded physical sample pages and independent research fragments are not substitutes for these two editions. Status and source tiers are recorded separately from independent human review, which is not claimed. The ordinary edition and the reader's edition are built from one source. See the production record for diagnostics and link target comparisons. The unmodified completion report below governs admissibility; neither successful compilation nor this checkpoint is a completed tome.

"""+check+'\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 22 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n489 numbered statements; 805 decisions; two open, 3,816 awaiting decision plus 75 ideas. Continue B; next review about 18:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':3816,'inventory_rows':len(inv),'numbered':489,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_21_historical.json')
js(q,dict(checkpoint=22,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_21_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint22/VALIDATION.json',outgoing=name,sha256s=pdfs))
members=[]
with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if 'luatex-cache' in p.parts:continue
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
js(H/'CHECKPOINT_22_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




