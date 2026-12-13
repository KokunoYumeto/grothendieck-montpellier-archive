from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T19:09:21+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_23.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint23';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_22_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,888,2,572,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':38,'d':534}
assert len(inv)==5270 and len(rows('LITERATURE.tsv'))==178
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_16_ROW_STATES.tsv')}
assert len(snap)==5235 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==34
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'limits23/PRODUCTION.json').read_text())
new={k:v for f in ["frex23/PREDIMENSION","asph23/ASPHERICITY","convex23/CONVEX","coefficient23/COLUMN","frexB23/SUPPORT","limits23/LIMITS"] for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
assert len(new)==84
assert [x['source_id'] for x in inv if x['source']=='idea' and x['status']]==['VI-col-predimension']
assert {x['source_id'] for x in original if snap[x['row_id']]['status']!=x['status']}=={k for f in ['frexB23/SUPPORT','limits23/LIMITS'] for k in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes']}
assert all(any(x['row_id']==z['row'] and x['status']==z['status'] and x['source_id']==k for x in inv) for k,z in new.items())
assert len(rows('LIBRARY_LINKS.tsv'))==275 and len(rows('INTEGRATION_LINKS.tsv'))==251
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint23.txt').read_text()


out=r"""# SERIES_BOOK_VI — point 23

@STAMP@. **Tome B incomplet ; poursuite du travail.** @TELEGRAM@

## Depuis le point 22 : 83 entrées de l’index et une idée, 83 énoncés numérotés de plus

Ch. 1, §§1.16–1.22, résultats 1.141–223. Les six dossiers concernent la prédimension (11 + une idée), les tests d’asphéricité totale (13), les limites convexes (2), les coefficients et les cycles (23), les supports et les sous-groupes ouverts (22), les limites compactes et les troncatures (12). Toutes les entrées E:TOTEX2 ont désormais une décision. L’ancienne question historique CD:unresolved est résolue négativement. Les autres preuves d’un même résultat ne sont pas des décisions supplémentaires. La revue 16 a constaté 136 mouvements depuis la revue 15, dont une idée ; 34 nouvelles décisions sont postérieures à la revue 16.

@IDS@

## Réponses, rectifications, contrôles

- La ligne d’idées VI-col-predimension est placée en 1.148. En 157-1, vues 140–141, 174–177 et 190–192, distinguer la présentation filtrante et le localisateur du tableau moderne. La densité large de B-01311 est juste ; le pas strict demande une partie non vide. La construction de huit points et 28 témoins privés signalée au point précédent et la réparation par les distances au moins deux sont maintenant incorporées. Elles concernent la remarque 3.2, p. 18, et la preuve du théorème 3.16(1), p. 23, de la prépublication arXiv:1801.01165. Pour la mesure des orientations, le texte pertinent est le travail de 2019 et non celui de 2021. Le test de Kan distingue les catégories comma opposées et le différentiel (2,0) vers (0,1).
- La réciproque de l’équivalence d’Adámek et Reiterman (1976, II.3, p. 100) est fausse. L’exactitude entraîne le point fixe ; le point fixe ne suffit pas. La correction en A.4, p. 370, d’Adámek, Koubek et Reiterman (1981) renvoie directement à la remarque de 1975, référence [1], et non à [3] de 1976. La construction C.1 et le théorème C.2 valent contre les deux. La preuve signée exige le transport à une cible commune : des cycles de longueurs deux et trois de poids respectifs −1 et 1 par élément ont une masse totale de un sans point fixe. Contrôles : 626 cas signés et 252 endomorphismes idempotents. Le test local échoue aussi sur la clôture infinie en zigzag (4.88).
- B-04605 et B-04604, intégration 78 : la somme des deux écarts de marginales est au moins 1 + 3 max t_g, et non seulement 1. L’incidence d’un point privé et l’appariement avec une copie distinguée donnent deux preuves. 49 848 tables rationnelles. Le diagramme de polytopes non vides sans famille compatible existe même sur la catégorie ordonnée totalement asphérique.
- Ne pas confondre le noyau ligne, la partie des cycles à deux couleurs et le noyau colonne. Les deux contrôles filtrants excluent l’appartenance au sous-module, sans exclure le remplacement en degré un ; sur la catégorie ordonnée, l’acyclicité de tous les modules de permutation l’exclut. Les égalisateurs pour quatre et cinq points du cas cyclique et le test des quinze paires sont consignés séparément.
- B-01267, pont des ordres : il faut en outre que l’ensemble E des points soit fini. Le témoin construit est fini exactement dans ce cas. Pour un support vide, l’espace des classes peut être BA ; supprimer les singletons peut détruire la propriété d’intersection. Dans le dictionnaire des orbites le facteur constant est un module à gauche. L’action continue en chaque degré n’assure pas la continuité conjointe sur le produit topologique ordinaire. Le second test des probabilités donne 3p ≤ 1 et 3(1−p) ≤ 1 sur deux ordres des mêmes six points. Les contrôles séparés comprennent 102 085 restrictions et la séparation à 36 lignes. Sept résultats sur les supports ont été redémontrés à partir des énoncés par un autre agent du même modèle.
- Les limites compactes strictes de préfaisceaux non vides donnent l’exactitude même sans cible commune. Avec des cibles communes, le critère de Ramsey porte sur des familles finies et n’exige pas la finitude des ensembles de flèches. Les fibres finies uniformément bornées et seulement finies se comportent différemment. Le dénombrement porte sur 31 178 hypergraphes clairsemés étiquetés. Le chemin ordonné à trois sommets demande six sommets pour égaliser les points sur les entiers et sept pour les arêtes. Parmi les 32 768 graphes sur six sommets, huit conviennent pour les arêtes sur les rationnels et aucun modulo deux.
- En II, p. 36, 157-1, vue 178, ligne 4, le test de finalité porte sur y↓f. Le test y↓Y est toujours satisfait. En XII, p. 88, 157-3, vue 139, ligne 19, rétablir la prime sur U dans U′/H′. Les deux leçons litigieuses se voient déjà sur les manuscrits et dans les éditions. À la ligne 40, en revanche, le W de la transcription française se lit vraisemblablement U′ ; la consultation de la page 63 de l’édition va dans ce sens. Transcription laissée intacte. La proposition 3 du 134-5 est p. 227, feuille 40, vue 41, non p. 228. Les cônes du test diagonal vont vers les deux objets. La troncature en un degré positif fixé teste les revêtements universels, le degré zéro teste la totalité composante par composante. Un groupe non trivial sépare les deux critères.
- Des lignes d’intégration dépourvues d’EID ont été reliées par le fichier, le label et la ligne de l’énoncé ; voir notamment les lignes 174, 179, 180 et 182. Les preuves alternatives et le renforcement d’un contrôle n’engendrent pas un second numéro de bibliothèque.

## Questions encore utiles

Le retour brut FINMON_CP2_checkpoint_27_20261126T0120Z, notamment sections/base_reductions.tex, aiderait à contrôler les différences avec les versions intégrées. Pour B-00208, un critère intrinsèque de réalisation d’un type d’homotopie par une catégorie ou par un monoïde fini serait utile ; le minimum de 49 flèches concerne les posets à torsion en degré un. Pour B-00452, il faudrait un argument pour TC ⊆ C ∩ W sous les cinq hypothèses quand les intervalles forment une classe propre. La rédaction se poursuit.

## État

Tome B : 888 décisions, deux questions ouvertes instruites, 3 733 entrées restant à examiner sur 4 623, plus 74 idées sur 75. 572 énoncés numérotés et 178 entrées bibliographiques. Les deux éditions ont @PAGE@ pages. L’inventaire reste incomplet. Prochaine revue vers 19 h 46 UTC. Le tome A reste fermé.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values()))
name='SERIES_BOOK_VI_checkpoint_23_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+"""

## Technical record

The six batches total 83 EIDs and one original idea, with 83 supporting numbered statements. See records/{frex23,asph23,convex23,coefficient23,frexB23,limits23}/COMPARISON.md and production reports for the exact changes. Independent re-proofs are by the same model only, with the prior exposure recorded separately. The nine fresh arguments in the last set are distinguished from its three targeted comparisons. The old C.6 statement is the corrected exception among 90 TOTEX2 decisions. In the earlier compact layout the opening of 1.189 had one 4.14757pt overflow (physical 169), recast and inspected at the repair, again on physical 170 after repagination. The two graph-list overflows of the worker's private fragment are recorded separately in independent_limits23/READ_ME.md. Both final logs are clean. In each PDF 276 result annotations resolve to 273 distinct destinations; 275 index-to-print links and 251 integration labels checked. No completion or whole-chapter credit follows from the build. The remaining completion report is reproduced literally; it identifies six groups of inventory fields.

"""+check+'\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 23 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n572 numbered statements; 888 decisions; two open, 3,733 awaiting decision plus 74 ideas. Continue B; next review about 19:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':3733,'ideas_pending':74,'inventory_rows':len(inv),'numbered':572,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_22_historical.json')
js(q,dict(checkpoint=23,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_22_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint23/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_23_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




