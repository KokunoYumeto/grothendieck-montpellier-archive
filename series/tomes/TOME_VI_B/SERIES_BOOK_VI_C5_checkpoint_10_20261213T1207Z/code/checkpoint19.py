from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T16:09:14+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_19.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint19';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_18_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,527,1,346,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':30,'d':316}
assert len(inv)==5044 and len(rows('LITERATURE.tsv'))==128
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_13_ROW_STATES.tsv')}
assert len(snap)==5035 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==5
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'categorical19/PRODUCTION.json').read_text())
new={k:v for f in ['endpoint_supplements/ENDPOINT','overlaps19/MATCH','kan19/KAN','categorical19/CAT'] for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
assert len(new)==66
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint19.txt').read_text()


out=r"""# SERIES_BOOK_VI — checkpoint 19

@STAMP@. **Tome B incomplet, travail en cours.** @TELEGRAM@

## 66 décisions depuis le point 18, reprises d’un même résultat comprises

@IDS@

## Rectifications, vérifications et différences de portée

- E:SA32:A-SA32-100163, E:SA32:A-C-SA32-100069. 157-1, scans 183–184, II ms.39–40, édition p.26 : « restent valables » est affirmatif. Sous l’hypothèse ponctuelle les deux changements de base ordinaires sont valides. L’existence seule des huit adjoints sur les côtés ne suffit pas. Sur un carré de revêtements dénombrables, coefficients ensembles finis, les quatre tailles sont \(2\to1, 2\to4, 2\to1, 0\to2\). Une autre preuve indépendante en caractéristique trois donne \(4\to1,2\to16,8\to2,0\to16\). Ces deux preuves du même modèle ont été écrites séparément. Le poset à sept éléments traite l’existence pour un seul diagramme ; ses 69 diagrammes cibles ont été contrôlés.
- E:PATHS:A.5, A.8 et E:RESIDUE:F.7. La totalité ne suffit pas. Le retour initial laissait ouverte la nécessité de la filtrance. L’intégration du tome B, lignes 285 et 292, la démontre déjà. La classification, par composantes et y compris le vide, est reprise avec ses preuves par groupes et par posets. Dans ce travail, l’injectivité en un degré fixé \(d\ge2\) pour les monoïdes commutatifs libres suffit. Le témoin associe un cycle à un cocycle de valeur un. L’autre preuve restreint les diagrammes à trois objets et aux flèches longues ayant une ou deux décompositions. Sur les deux tests négatifs le rang en degré deux passe de un à zéro sur trois corps ; ajouter un objet terminal annule le défaut. Pour tout ensemble non borné de niveaux, l’exemple des injections a une source d’homologie entière de rang un en chaque degré, un but de type cercle.
- E:PATHS:A.9 et E:POLES:D.6. Le dernier sommet a degré un, les 456 applications inverses degré zéro. E:PATHS:D.2–3 : la catégorie pointée finie est rectifiable, mais n’a pas les produits finis. E:PATHS:E.3–6 : le mot vide invalide la dualité invoquée au ms.161 de VII. Le modèle éventuel passe les deux tests homotopiques, sans donner les deux relèvements universels sur la flèche ni sur le monoïde à cinq éléments. Les 125 triplets et 10 648 dédoublements d’arête ont été vérifiés.
- E:PATHS:E.7 : le produit amalgamé de la grille perd l’équivalence, avec but de type \(S^3\) pour toute longueur positive considérée ; deux preuves, dont le calcul des flèches traversantes, rejoué jusqu’à trois blocs. E.9 : la classe rationnelle ne conserve pas cette propriété par tiré en arrière, échec en degré zéro pour le groupe d’ordre deux. E.10 : une strate unique perd un idempotent ; l’espace des chemins de sortie se contracte, la localisation a deux composantes. E.13 : les tests finis ne détectent pas la surjectivité sur le groupe fondamental. E.12 et E:TOTAL_ASPHERICITY:G:counterexample : le chemin issu de l’origine initiale de la fourche donne une catégorie contractile mais ni filtrante ni totale ; son image finale a le type de la sphère de dimension deux.
- Le résultat 2.19 du chapitre II rejeté en marge et la conjecture restante aux pp.36–36ter sont différents. Celle-ci est fausse par les injections croissantes. 157-5 scan 626 (2.5) : pour l’inclusion duale on prend une cofibration suivie d’une équivalence, puis la rétraction de la deuxième flèche. 157-4 scan 276 : la preuve du segment utilise bien la clause Loc(1c) au scan 269.
- Ébauches en contrôle, non incluses dans les décisions : B-02538 permet à tort deux flèches ; le feuillet 278 de 157-3 prend \(n\ge2\) pour \(2n\) flèches. Avec deux flèches le puits commun n’a pas de plus grand prédécesseur aux bouts. Pour la comparaison des hamacs la fibre stricte du mot vide n’est pas en général la fibre dérivée. Il faut vérifier les unités sur tous les mots, et calculer la colimite sur les mots non vides.
- Ordre des tomes : un lecteur a consulté prématurément l’archive A en suivant le renvoi de la ligne 285 du tome B. Voir records/independent_cat_colimit/POST_FREEZE_SCOPE.md. Trois ouvertures en lecture seule, un extrait de travail supprimé, aucune modification ; le travail d’édition de A n’a pas commencé. La rédaction utilise le texte déjà présent dans l’intégration B. Les deux preuves indépendantes du critère ne dépendent pas de cet accès.

## État

Sur 4 623 entrées, 527 décidées, une ouverte, 4 095 en attente ; 75 idées en sus. 5 044 lignes, 346 énoncés numérotés et 17 rubriques de routine, 128 références. Niveaux : (a) 30, (b) 0, (c) 0, (d) 316. Aucun cas (c), donc aucune recherche de ce type à énumérer. Aucun énoncé de niveau (c) ne figure dans un texte humain que nous détenons ou que nous avons pu ouvrir. Aucune provenance ne repose sur un texte d’IA ; les crédits des modèles sont séparés.

@PAGE@ pages ; journaux finaux : zéro débordement, caractère manquant ou référence non résolue. @VISUAL@ Vérificateur d’origine :

@CHECK@

Pièces utiles : pour E:DER_LOCALIZERS:B1, un théorème assurant la petitesse locale de la localisation ordinaire aux deux buts prescrits sans hypothèse d’accessibilité, ou un exemple qui viole la borne avec la propriété de relèvement à gauche ; la proposition 4.1 de OWN_RESULTS pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit ; la liste R3 pour E:S2COUNT:TASK.A1. Le travail continue sur le tome B.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values())).replace('@VISUAL@',visual['sample_fr']).replace('@CHECK@',check.strip())
name='SERIES_BOOK_VI_checkpoint_19_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Production and earlier findings\n\nNineteen additional numbered results and 66 original decisions. The 75 changes in review 13 span a different time window; 5 subsequent decisions are not part of that review. See records/kan19/COMPARISON.md, records/categorical19/COMPARISON.md, records/overlaps19/DECISIONS.tsv and records/independent_paths_second/mapping.tsv. The first full assembly with the Artin supplement changed a bibliography after a pass; one citation in the first edition needed regeneration (PreBibAudit.json). Neither pass had an overflow or missing character. Fresh full passes resolve the citation. Visual samples and log counts are recorded in records/categorical19/PRODUCTION.json. The original checker report is build/tome_done_checkpoint19.txt.\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 19 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n346 numbered statements; 527 decisions; one open, 4,095 awaiting decision plus 75 ideas. Continue B; next review about 16:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4095,'inventory_rows':len(inv),'numbered':346,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_18_historical.json')
js(q,dict(checkpoint=19,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_18_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint19/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_19_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




