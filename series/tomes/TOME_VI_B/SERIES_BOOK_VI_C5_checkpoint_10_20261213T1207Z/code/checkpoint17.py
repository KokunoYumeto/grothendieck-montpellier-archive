from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T14:39:12+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_17.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint17';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_16_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,447,1,304,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':30,'d':274}
assert len(inv)==5002 and len(rows('LITERATURE.tsv'))==125
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_11_ROW_STATES.tsv')}
assert len(snap)==4975 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==161
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'paths/PRODUCTION.json').read_text())
new=json.loads((ARR/'diagrams/DIAGRAMS_RECEIPT.json').read_text())['original_changes']
new.update(json.loads((ARR/'paths/PATHS_RECEIPT.json').read_text())['original_changes'])
assert len(new)==161
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint17.txt').read_text()

out="""# SERIES_BOOK_VI — checkpoint 17

@STAMP@. **Tome B incomplet, travail en cours.** @TELEGRAM@ Le tome A n’est pas entamé.

## 161 décisions depuis le point 16, dont des entrées parallèles

@IDS@

## Résultats et rectifications

- E:CATHOT:A.5–6 et E.10. La référence à Raptis, remarque 4.9, est répétée. Une cible fibrante ne suffit ni à calculer les composantes ni à conserver la fibrance de la catégorie de foncteurs. Les deux échecs ont un même témoin ; utiliser le cylindre après subdivision et les deux remplacements. Contrôle de distance sur la clôture alternée à six sommets : 275 applications, couches 1, 2, 9, 36, 112, 115.
- E:CATHOT:E.8–15, E.19. Distinguer le diagramme véritable de son image dans la catégorie homotopique ; rectification nécessaire pour la formule conditionnelle de 4.135. Les tests de groupes de 4.136–137 précisent la borne et les quantificateurs. La réfutation en E.13 vise la nécessité universelle, par les segments finis de ℕ. En E.14 elle vise les tests seuls, par la catégorie pointée à cinq flèches et 34 triples. Les produits finis changent la réponse.
- E:CATHOT:E.1 et E.16. V ms. 43, scan 045 ligne 22 : « isomorphismes » est trop fort en général, un point et deux points discrets le montrent ; lecture de l’encre incertaine. VII 136 : existence d’un modèle local et non localité du représentant ; VII 149 omis dans le rapprochement. IX 10, 22 et 25 : réserve sur un système particulier, relation envisagée et rôle distinct de l’équivalence faible et de la cofibration. Les 29 lignes et les tests figurent dans E16_audit.md.
- E:CATHOT:E.26–27. Les solutions antérieures sont E:PATHS:C.P3 et C.P4, et non les mentions ouvertes locales de CATHOT. Trois arguments pour la comparaison effective. Ne pas invoquer la finalité ordinaire de la suite : pour les puissances avec ajout à droite, le choix de la position d’un signe positif sépare les composantes. Ne pas remplacer non plus une équivalence faible par un inverse modulo transformations : le cycle à quatre sommets donne des tours non bornés.
- VII 63 : le deuxième aller-retour va vers la constante en b, avec identités aux extrémités. Correction déjà imprimée en 2001, p. 42 ; test 0→1. Lignes 5–28 françaises et 5–34 anglaises. Pour le recollement par translations deux rayons impairs donnent le dual ; tester 1 et 1. Au rayon zéro les deux bouts coïncident. En VII 93 le renversement ne permute pas les deux variables : une application dans un sens contre deux après permutation. Voir READING_FLAGS.tsv et les tests dans le texte.
- E:FINMON:F:relative-interval : 4 565 substitutions aux bornes 3,3,4 ; 2 741 si les trois bornes valent 3. E:INDLOCAL:C.20, vérification en cours : le tiré en arrière par −→mot vide part du chemin vide et fournit une identité négative. E:INDLOCAL:C.10 : 16 couples d’indices, 32 carrés si on compte les deux côtés.
- Correction de notre propre renvoi à Quillen : proposition 2 et corollaire 1 p. 92. Shoikhet, arXiv v4 p. 26 : la flèche canonique sur n→n+1 part du chemin court vers son prolongement dans la convention cofibrée de la p. 14 ; argument direct en 4.152. Détails par source et par ligne dans les dossiers diagrams et paths.

## État

Revue 11 : quinze changements réels ; aucune heure consécutive sans mouvement. Sur 4 623 entrées : 447 décidées, une ouverte, 4 175 en attente ; 75 idées en sus. 5 002 lignes d’inventaire ; 304 énoncés numérotés et 17 rubriques de routine, 125 références. Niveaux : (a) 30, (b) 0, (c) 0, (d) 274. Aucun cas (c), donc aucune recherche de ce type à énumérer. Aucun énoncé de niveau (c) ne figure dans un texte humain que nous détenons ou que nous avons pu ouvrir. Aucune provenance ne repose sur un texte d’IA ; les crédits des modèles sont séparés.

@PAGE@ pages ; journaux finaux : zéro débordement, caractère manquant ou référence non résolue. @VISUAL@ Vérificateur d’origine :

@CHECK@

Pièces utiles : pour E:DER_LOCALIZERS:B1, une preuve du passage des cinq axiomes à l’inclusion des cofibrations triviales dans les équivalences sans hypothèse d’accessibilité, ou un contre-exemple ; la proposition 4.1 de OWN_RESULTS pour E:FINMON:E4 et E:FINMON:prop:E-R10-audit ; la liste R3 pour E:S2COUNT:TASK.A1. Le travail continue sur le tome B.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values())).replace('@VISUAL@',visual['sample_fr']).replace('@CHECK@',check.strip())
name='SERIES_BOOK_VI_checkpoint_17_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+'\n## Production and earlier findings\n\nOne 3.56342 pt overrun in the isolated all-type draft was corrected by shortening the heading on independence. Zero overfull boxes, missing characters or unresolved references in either final log. The two full builds also passed before the last alignment and endpoint clarifications. I inspected the ten rendered sheets (110 pages, including all pages of sections 4.28 and 4.29 and a sample across the volumes), enlarging physical reader pages 278 and 279 for the two cancellation drawings. The French and English extraction hashes match the five selected path passages, including the extra English lines on scan324. All 68 printed-entry records refer to the current auxiliary file. The 63 distinct results links are counted against the GitHub restriction by the supplied checker, whose seven findings are preserved unchanged. See records/paths/PRODUCTION.json, records/diagrams/COMPARISON.md and records/paths/COMPARISON.md for exact scope, source comparisons, pressure tests and the version-specific Shoikhet issue. The ongoing investigations of localization and B1 are not counted in this batch.\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 17 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n304 numbered statements; 447 decisions; one open, 4,175 awaiting decision plus 75 ideas. Continue B; next review about 14:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':4175,'inventory_rows':len(inv),'numbered':304,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_07_historical.json')
js(q,dict(checkpoint=17,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_16_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint17/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_17_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




