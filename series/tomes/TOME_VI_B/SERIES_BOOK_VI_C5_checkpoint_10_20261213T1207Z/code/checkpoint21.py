from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,shutil,zipfile,re
import fitz
H=Path('/tmp/SERIES_BOOK_VI');ROOT=H/'deliverables/SERIES_BOOK_VI';B=ROOT/'TOME_VI_B'
NOW=datetime.now(timezone.utc);STAMP=NOW.isoformat()
assert NOW>=datetime.fromisoformat('2026-12-10T17:39:18+00:00'),'Regular checkpoint time has not arrived'
ZIP=H/'SERIES_BOOK_VI_checkpoint_21.zip';assert not ZIP.exists(),'Immutable checkpoint already exists'
R=B/'records/checkpoint21';R.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def rows(n):
 with (B/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))

ARR=B/'records'
hist=ROOT/'records/checkpoint_outgoing';hist.mkdir(parents=True,exist_ok=True)
old=ROOT/'SERIES_BOOK_VI_checkpoint_20_out.md'
if old.exists():shutil.move(old,hist/old.name)
inv=rows('INVENTORY.tsv');original=[r for r in inv if r['source']=='index'];registry=rows('RESULTS_REGISTRY.tsv');tiers=rows('SOURCE_TIERS.tsv')
dec=[r for r in original if r['status'] and not r['status'].startswith('open')];op=[r for r in original if r['status'].startswith('open')]
assert (len(original),len(dec),len(op),len(tiers),len(registry))==(4623,719,2,423,17)
from collections import Counter
assert Counter(t['tier'] for t in tiers)=={'a':36,'d':387}
assert len(inv)==5121 and len(rows('LITERATURE.tsv'))==145
snap={x['row_id']:x for x in rows('records/PROGRESS_REVIEW_14_ROW_STATES.tsv')}
assert len(snap)==5080 and sum(1 for r in original if snap[r['row_id']]['status']!=r['status'])==80
pdfs={}
for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:
 p=B/name
 with fitz.open(p) as doc:pdfs[name]=dict(pages=len(doc),sha256=sha(p),size=p.stat().st_size)
visual=json.loads((ARR/'small_sieve21/PRODUCTION.json').read_text())
new={k:v for f in ['targets21/TARGETS','small_sieve21/WEIGHTS'] for k,v in json.loads((ARR/(f+'_RECEIPT.json')).read_text())['original_changes'].items()}
assert len(new)==80
ids='\n'.join('- '+k+' — '+u['status']+' ; '+u['label']+'.' for k,u in new.items())
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
assert audit['typesetting_log_gate'] and all(pdfs[k+'.pdf']['sha256']==v['pdf_sha256'] for k,v in audit['final'].items())
check=(B/'build/tome_done_checkpoint21.txt').read_text()


out=r"""# SERIES_BOOK_VI — point 21

@STAMP@. **Tome B incomplet ; poursuite du travail.** @TELEGRAM@

## Depuis le point 20 : 80 décisions originales, 41 énoncés numérotés supplémentaires

La séparation de F.6 figurait déjà dans la rédaction postérieure au retour qui laissait la question ouverte : index intégré, ligne 691, et brouillon, poids à 52 éléments. Les preuves par les supports, les modèles à 22 et à 16 éléments et les scindages optimaux sont comparés à cette rédaction. Les preuves indépendantes sont du même modèle. La preuve sans ordinateur de la borne inférieure et les vérifications finies font partie du tome et des dossiers de contrôle.

@IDS@

## Rectifications et épreuves

- B-03921 et B-03961. L’implication en degré un vers la filtration ou vers la simple connexité de toutes les catégories d’éléments connexes échoue. La fourche à objet initial passe le test de totalité de degré un et porte un préfaisceau de catégorie d’éléments de type cercle. Pour le critère fini, le sens des flèches et le degré au moins deux comptent. Voir 1.38–1.43 et les contrôles dans les deux variances.
- B-02837. La totalité des éléments entraîne celle du préfaisceau. Pour la réciproque, le sous-terminal convient ; l’idempotent à trois étiquettes la réfute sans cette condition. B-01709 vise l’annulation inverse sans hypothèse. Même une inclusion de Dwyer classique peut l’invalider. Le recollement direct subsiste ; pour les réciproques il faut le principe d’excision inverse.
- E:RESIDUE:F.6 et E:TOTAL_ASPHERICITY:F:remaining-equivalence. Les cinq assertions sont fausses, leur équivalence est correcte. Le résumé de la preuve du brouillon sur les cribles doit être complété : l’action du seul revêtement universel ne teste pas la trivialité de l’image. Le sous-groupe cyclique engendré par chaque élément candidat donne une composante surjective sur ce sous-groupe, impossible en homologie intégrale de degré un. Ensuite seulement on passe au revêtement universel. La démonstration plus longue de la ligne 685 de l’intégration donne déjà l’argument.
- Pour les dix endomorphismes croissants au sens large du triangle ordonné, seize est le minimum de cardinalité d’un poids intégralement total qui ne soit pas faiblement total. Les cinq triangles sont \(be=a,dc=a,ed=a,cd=b,eb=c\). Déterminant \(1\), image \(A_5\). Intervertir les deux lettres de la première relation préserve la matrice mais invalide la représentation donnée. Les 38 784 présentations unimodulaires à quatre générateurs et mots réduits de longueur trois passent le contrôle par multiplication partielle et simplification. Les modèles à 16, 22 et 52 étiquettes demandent exactement 5, 7 et 15 copies régulières. La borne 18 du brouillon était suffisante, non annoncée minimale.
- E:TOTAL_ASPHERICITY:F:open reste partiel. Pour la composition stricte on a des contre-exemples finis à tous les degrés. Pour la condition totale, ne pas transférer ce résultat aux degrés au moins deux. La suite de l’enquête concerne les bases infinies. Cette ligne ne compte pas dans les 80.
- En préparation, hors décompte : E:RESIDUE:F.5 et E:TOTAL_ASPHERICITY:D.7. Les hypergraphes ordonnés clairsemés de la publication Hexagon 2611.01026 séparent totalité et exactitude ; les 61 078 candidats jusqu’à sept sommets donnent les mêmes 31 178 structures positives par les tests sur sous-ensembles de sommets et sur familles d’arêtes. Pour E:TOTEX2:C:beta-fixed-subsets, C:necklace-set-colimit et C:ordered-necklace, remplacer le renvoi C.1 par B.5, formules (5)–(7) et lemme, pp. 377–378, puis B.6, pp. 379–380, d’Adámek, Koubek et Reiterman. En (c) et (d), le second indice apparaît avec le signe moins, comme le montrent les extrémités d’un chemin de deux points. Voir les contrôles de independent_total_counter20.

## Éléments utiles pour les dossiers en cours

Pour le cas total de B-04513, B-00343 (DER_FOLLOWUP, A.9) indique déjà un contre-exemple infini en tout degré fini au moins deux. Une démonstration indépendante vient d’être déposée dans independent_total_n21. Les pages originales de A.9 et les remarques qui suivent permettraient la comparaison détaillée ; le contrôle avant insertion se poursuit. Pour la confrontation des textes FINMON_CP2, le retour brut FINMON_CP2_checkpoint_27_20261126T0120Z et les preuves de sections/base_reductions.tex permettraient de comparer au-delà des versions intégrées. Pour les contrôles déjà ouverts, voir aussi les demandes antérieures sur B.1 et G.17. Le travail continue sans attendre de réponse.

## État

Tome B : 719 décisions, deux questions ouvertes instruites, 3 902 entrées à examiner sur 4 623 et 75 idées à placer. 423 énoncés numérotés, 145 entrées bibliographiques ; les deux éditions ont @PAGE@ pages. Le contrôle d’achèvement du tome demeure négatif. Les registres, calculs, textes préparatoires et preuves indépendantes accompagnent les éditions. Prochaine revue horaire vers 17 h 46 UTC. A reste fermé.
""".replace('@STAMP@',STAMP).replace('@TELEGRAM@',(R/'telegram_summary.txt').read_text().strip()).replace('@IDS@',ids).replace('@PAGE@',' et '.join(str(x['pages']) for x in pdfs.values()))
name='SERIES_BOOK_VI_checkpoint_21_out.md'
(ROOT/name).write_text(out);(H/name).write_text(out)
prior=(B/'REPORT.md').read_text()
(B/'REPORT.md').write_text('INCOMPLETE\n\n'+out+"""

## Technical record

The 66 decisions in records/targets21 and the 14 in records/small_sieve21 are disjoint. B-04513 remains explicitly partial. The extra minimum theorem is counted once as a numbered result and zero times as movement against the original plan. Chapter 1 reaches 1.74 and Chapter 2 reaches 2.31. Status and source tiers are recorded separately from independent human review, which is not claimed. The ordinary edition and the reader's edition are built from one source. See the production record for diagnostics and link target comparisons. The unmodified completion report below governs admissibility; neither successful compilation nor this checkpoint is a completed tome.

"""+check+'\n\n'+json.dumps(audit['before_final_passes'],indent=2)+'\n'+json.dumps(audit['final'],indent=2)+'\n\n'+prior.removeprefix('INCOMPLETE').strip()+'\n')
for p in [ROOT/'PROGRESS_LEDGER.md',B/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write('\n## Scheduled checkpoint 21 — '+STAMP+'\n\n'+(R/'telegram_summary.txt').read_text()+'\n423 numbered statements; 719 decisions; two open, 3,902 awaiting decision plus 75 ideas. Continue B; next review about 17:46 UTC.\n')
receipt={'prepared_at':STAMP,'pdfs':pdfs,'original_decisions':len(dec),'original_open':len(op),'original_pending':3902,'inventory_rows':len(inv),'numbered':423,'registry':17,'bibliography':len(rows('LITERATURE.tsv')),'visual_review':visual,'completion_check':check,'new_original_ids':list(new),'whole_tome_complete':False,'independent_check_events_and_other_events':len(rows('CHECK_EVENTS.tsv'))}
js(R/'VALIDATION.json',receipt)
q=ROOT/'CHECKPOINT_MANIFEST.json'
if q.exists():shutil.copy2(q,ROOT/'records'/'CHECKPOINT_MANIFEST_20_historical.json')
js(q,dict(checkpoint=21,created_at_utc=STAMP,status='INCOMPLETE; continuing B',previous_save_receipt='CHECKPOINT_20_SAVE_RECEIPTS.json',validation='TOME_VI_B/records/checkpoint21/VALIDATION.json',outgoing=name,sha256s=pdfs))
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
js(H/'CHECKPOINT_21_LOCAL_BUILD_RECEIPT.json',result);print(json.dumps(result,indent=2))




