from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T16:54:17+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_20.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint20';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_19_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,639,2,382,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':31,'d':351}
assert len(inv)==5080 and len(rows('LITERATURE.tsv'))==144
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_14_ROW_STATES.tsv')}
assert len(snap)==5080 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==0
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'strict20/PRODUCTION.json').read_text())
new={k:v for f in ['overlaps20/MATCH','finite20/FINITE','strict20/STRICT'] for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
assert len(new)==113
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint20.txt').read_text()


out=r"""# SERIES_BOOK_VI — point 20

@STAMP@. **Tome B incomplet ; le travail continue.** @TELEGRAM@

## Depuis le point 19 : 112 décisions et une question partiellement résolue

Les identifiants désignent les entrées sources. Plusieurs d’entre elles ont une même preuve. Pour les fiches négatives, « refuted » vise l’assertion mise à l’épreuve. Le contre-exemple indiqué est démontré.

@IDS@

## Rectifications et contrôles

- E:SA32:B-200076 (B-02538). 157-3, ms. 228, scan 278 : \(n\ge 2\) compte les paires, soit au moins quatre flèches. Le résumé anglais à deux flèches est faux ; B-03009 donne le bon seuil. Pour \(n=1\), les deux prédécesseurs incomparables du puits commun interdisent l’adjoint à droite. Dès \(n=2\), les deux voisinages sont disjoints. La lecture incertaine du second bout est conservée dans READING_FLAGS.tsv.
- B-03061. L’adjonction descend bien. En revanche le feuillet 157-3, ms. 257, scan 307, dit « à gauche ». Pour les préfaisceaux l’évaluation au terminal est adjointe à droite aux constantes. Sur \(0\to1\), le préfaisceau \(F(1)=\varnothing,\ F(0)=*\) n’a pas de flèche vers la constante vide, alors que l’évaluation en 1 donne l’identité de l’ensemble vide. L’erreur de côté est déjà dans le manuscrit.
- E:CATHOT:G.2, G.6, G.17. Un bouquet simplement connexe à croissance plus qu’exponentielle écarte la seule finitude en chaque degré. Le plan projectif écarte le seul groupe fondamental fini pour les monoïdes (Ben-Bassat, v1, conjecture 7.1, p. 17 ; le théorème C demeure valide). Minimum pour le plan projectif : trois objets et neuf flèches pour les catégories, treize et quarante-neuf pour les posets. Le support du Bockstein donne \(e\ge3v-3\). Deux calculs de Smith concordent sur 4 703 cas ; facteur 2 au témoin, aucun aux deux suppressions. La borne 49 et l’exclusion de \(K(\mathbb Z,2)\) étaient déjà acquises dans l’intégration fournie. La caractérisation intrinsèque sans borne d’homologie reste ouverte.
- E:FINMON:A3(i)-nilpotence, A3(ii), A3(iii). Distinguer le statut négatif de la question de la preuve positive du contre-exemple. Sur les six tables, seule la classe 190 a le carré non nul, détecté sur son involution. Un groupe cyclique fini non trivial a une homologie positive d’exposant borné sans avoir un groupe universel trivial. Sans restriction sur le groupe fondamental, l’enveloppe acyclique contenant le groupe d’ordre deux donne le troisième test. Le contrôle séparé d’ordre sept donne 18 507 440 tables à identité fixée, dont 1 590 150 à groupe universel non trivial et 1 846 classes de celles-ci à isomorphisme et opposé près.
- E:INDLOCAL:E.1. Le comptage est prouvé, et la classification par les 2-types est fausse : un seul foncteur strict, deux classes de cocycles sur le groupe d’ordre deux. E.4 : descendre seulement les objets ne suffit pas ; sur le quotient vers le groupe trivial il reste une transformation contre deux. B.1, B.4 et E.5 : dans toutes les dimensions strictes le passage aux groupoïdes se fait sur le diagramme donné. Le premier argument utilise l’extension des classes le long d’un morphisme acyclique, le second la filtrance pour l’injectivité, le troisième les catégories bornées. La réflexion intégrale traite aussi les sources non connexes.
- Repères : Barmak–Minian v1, corollaire 2.15, p. 7 ; Lück–Oliver, corollaire 2.7, p. 595 dans la publication (2.8 dans la version préalable). La catégorie du plan projectif est attribuée à Tanaka par Carcacía-Campos, théorème 6.2, p. 24 et figure 5. Le contrôle des sources est détaillé dans records/finite20.
- L’ancienne table des liens donnait quatre adresses que les PDF n’imprimaient pas : 653.46 au résultat 1.6, 653.52, 653.27 et 653.23 au 1.14. Elles sont rétablies. Les 112 annotations de chaque PDF couvrent les 109 adresses distinctes pour 110 entrées, une fusion et trois renvois répétés. Les 96 identifiants d’intégration sont imprimés en entier, les codes courts restant séparés. La vérification des adresses est indépendante du vérificateur de complétude inchangé.
- Dossiers de travail, sans décision comptée : pour la vérification du minimum projectif complexe, la normalisation initiale pouvait conserver deux signes ; au format (4,5), le décompte passe de 2 081 représentants à 1 518, sans candidat dans les deux cas. Pour l’exemple d’asphéricité, 31 176 graphes positifs comptent les ordres 3 à 7 ; il y en a 31 178 à partir de l’ordre 1. Pour le théorème 6.24, une preuve indépendante par cochaînes propose de resserrer l’exposant. Vérification en cours. Pour \(\mathbb{CP}^2\), les contrôles donnent 23 éléments pour les monoïdes et 22 flèches pour les cônes d’actions, sans conclusion pour toutes les catégories sur cette seule base. Vérification des colliers : les renvois à C.1 des lignes d’intégration 72, 77 et 81 doivent être rapprochés de B.5 et B.6, pp. 377–380 ; la lecture du lemme p. 378 (c) et (d) donne par les coordonnées \(4k-i-j\) et \(4k+1-i-j\) au lieu de \(+j\). La comparaison ligne à ligne se poursuit. La nouvelle dérivation de 6.24 omettait la justification de l’égalité des noyaux pour un même idéal : des épimorphismes scindés dans les deux sens sont inversibles par finitude, d’où la conjugaison. Essai pondéré : 12 130 répartitions, 59 866 restrictions et contre-épreuve sur un cercle recouvert de deux arcs.
- Le contrôle automatique a refusé la consultation de la revue CATHOT, OWN_RESULTS.md, faute de rattachement établi au tome B, et de la preuve supplémentaire INDLOCAL, sections/A.tex, en raison du périmètre des tomes. Les huit preuves de B.1, B.4, E.1–6 ont été comparées dans les fichiers autorisés des sections B et E. La preuve directe supplémentaire de A.2 est conservée à part, sans prétendre l’avoir confrontée à l’original.

## État

Sur 4 623 entrées : 639 décidées, deux explicitement ouvertes et 3 982 en attente. Il reste aussi 75 idées. 5 080 lignes d’inventaire ; 382 énoncés numérotés et 17 rubriques de routine ; 144 références. Niveaux des énoncés : (a) 31, (b) 0, (c) 0, (d) 351. Aucun (c), donc aucune recherche de ce type à énumérer. Aucun énoncé de niveau (c) ne figure dans un texte humain que nous détenons ou que nous avons pu ouvrir. Les crédits historiques des modèles sont séparés des références humaines. Contrôle du message 001 : les 730 lignes propres au tome sont réparties en 22 connues, 19 affinements, 689 de nos travaux ; 66 lacunes closes et 20 ouvertes dans ce relevé historique, 12 suppressions d’hypothèses. Voir INDEX_COUNTS.json.

@PAGE@ pages ; journaux finaux : zéro débordement, caractère manquant ou renvoi irrésolu. @VISUAL@ Vérificateur d’origine :

@CHECK@

Pièces utiles : l’argument de petitesse pour E:DER_LOCALIZERS:B1 ou un exemple violant la borne avec le relèvement requis ; un critère nécessaire et suffisant en homologie non bornée pour E:CATHOT:G.17 ; la proposition 4.1 de OWN_RESULTS pour E:FINMON:E4 ; la liste R3 pour E:S2COUNT:TASK.A1 et la section A de la réponse INDLOCAL du tome B pour la comparaison de A.2. Le travail se poursuit.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values())).replace('@VISUAL@',visual['sample_fr']).replace('@CHECK@',check.strip())
name='SERIES_BOOK_VI_checkpoint_20_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+"""
## Verification for the two printed editions

Since the last archive 113 original statuses changed, including the unrestricted part of G.17 left explicitly open. Review 14 has 118 changes against its own comparison instant, including five preceding this archive period. The 36 numbered additions are 4.183–192 and 6.1–26. The execution records for sources and precomparison limits are records/overlaps20, records/finite20 and records/strict20. Related research packets are retained; their proposed labels are not additional decisions. Refer to the receipt for each actually integrated change. The additional direct proof of INDLOCAL A.2 was not compared with its original proof. See records/independent_ind_strict/VERIFICATION.md for the two rejected access requests and actual sources used. No inference of insufficient mathematical proof is drawn from a refused source access alone.

The first attempted Chapter 6 assembly stopped on a fragment delimiter in a PDF link. Escaping it fixed the macro error. The next edition pair had zero overflows, no missing characters and no final undefined references. Those first counts, samples and final diagnostics are recorded in records/finite20/PRODUCTION.json. The home address of results-library references is now set once in resultslibrary.sty. The original 108 link annotations retained their pages and exact URIs; four links previously absent were identified by the separate coverage audit, and have been supplied. For each edition code/render_strict20.py checks all 109 distinct indexed URLs, 112 annotations in the printed chapters, and 96 printed integration labels. A full integration label is the id in the integration entry, not its library tag. The eight short tags without an EID match have not been used as a substitute for the integrated text. The 96 direct integration matches are a navigational crosswalk, not a certification that the integration's entire proof set has been discharged. Rows placed by subject, including rows with empty eid, must also be compared. No checker changes have been made. Six incomplete-field groups remain. There were eleven BibTeX warnings concerning incomplete bibliographic fields; do not assign guessed dates. Final scans and the first-versus-last pass counts for the latest pair follow. No overflows, missing characters or dangling references in the delivered PDF pair.

"""+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 20 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n382 numbered statements; 639 decisions; two open, 3,982 awaiting decision plus 75 ideas. Continue B; next review about 17:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':3982,'inventory_rows':len(inv),'numbered':382,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_19_historical.json')
js(q,dict(checkpoint=20,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_19_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint20/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_20_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




