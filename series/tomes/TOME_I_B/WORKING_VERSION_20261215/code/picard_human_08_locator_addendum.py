"""Additive locator correction only; never changes the frozen Picard08 proposal."""
import datetime, hashlib, json, os
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'SERIES_BOOK_I/TOME_I_B/records'
P='HUMAN_PICARD_08_OCTAHEDRAL'
READER='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session'
def bind(p):
    p=Path(p)
    return dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
def write_new(p,data):
    raw=data if isinstance(data,bytes) else (json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o444)
    with os.fdopen(fd,'wb') as f:f.write(raw)
    return bind(p)
f=R/(P+'_FREEZE.json')
assert bind(f)['sha256']=='2d8b9f4936a2ae89b28cb4076249335b72e5bc9f6bfc0e52bfeaf9a19b075b69'
source=R/(P+'_SOURCE_RECEIPTS.json')
cards=json.loads(source.read_text())['sources']
conrad=next(x for x in cards if x['source_key']=='CONRAD_08')
before=conrad['exact_locator']
assert 'propositions2.5–2.6' in before
after=before.replace('propositions2.5–2.6','lemmes2.5–2.6')
moment=datetime.datetime.now(datetime.timezone.utc).isoformat()
note=r'''# HUMAN_PICARD_08_OCTAHEDRAL — addendum de localisateur01

Correction de présentation additive après le gel, sans modification d'aucun octet gelé.

## Noms des résultats de Conrad

Dans la carte CONRAD_08, les résultats2.5 et2.6 sont des **lemmes**, et non des propositions. Les numéros, les pages PDF5–9, les preuves effectivement lues et toutes les descriptions de portée sont inchangés. Les résultats3.1 et3.2 sont bien des propositions, et3.3 un théorème. La correction ne porte que sur le champ propre `exact_locator` et sa présentation correspondante dans SCOPE_COMPARISON ; elle n'affecte aucun énoncé brut, aucune preuve, aucun hash de source et aucun crédit humain ou IA.

## Précision sur Beauville

La réserve du paquet concernant la classification des groupes d'ordre premier à la caractéristique ne doit pas être lue comme l'affirmation que les générateurs explicites du normalisateur de Klein cessent de fonctionner en caractéristique trois. Le calcul de Klein et ses générateurs restent un antécédent humain explicitement crédité dans le théorème4.2(3) et sa preuve. Le paquet évite seulement de déduire une assertion relative sur tous les schémas d'une classification sur les corps ou d'appliquer directement la proposition de classification pour un groupe dont l'ordre viole sa convention. Le manuscrit relatif de Grothendieck et le traitement actuel sur les schémas tests sont conservés séparément. Aucun nouvel examen indépendant du cas de caractéristique trois n'est enregistré.

## Statut

Les treize propositions demeurent trois(a) et dix(d), toutes en attente de racine. L'addendum ne crée aucun placement accepté, verdict mathématique, événement de contrôle, crédit indépendant, mouvement ou chapitre. La vérification finale d'en-têtes qui a repéré le terme erroné est un contrôle de localisateur documentaire. Les lectures plus larges demeurent exactement celles déclarées dans les cartes gelées.
'''
obj=dict(packet=P,addendum='LOCATOR_ADDENDUM_01',recorded_at_utc=moment,reader=READER,root_approved=False,scope='Own presentation locator correction; no raw source or statement transformation',frozen_parent=bind(f),source_receipts=bind(source),correction=dict(source_key='CONRAD_08',field='exact_locator',old_value=before,new_value=after,application_rule='Apply this one exact replacement in own displayed locator only; never rewrite frozen files or raw source bodies.'),primary_bindings=conrad['local_files'],code_binding=bind(Path(__file__)),math_verdicts=0,accepted_placements=0,new_check_events=0,independent_credit=0,strict_movement=False)
md=write_new(R/(P+'_LOCATOR_ADDENDUM_01.md'),(note+'\nHorloge réelle : '+moment+'.\n\nLecteur : '+READER+'.\n').encode())
obj['note_binding']=md
j=write_new(R/(P+'_LOCATOR_ADDENDUM_01.json'),obj)
for b in [obj['frozen_parent'],obj['source_receipts'],obj['code_binding'],md]+obj['primary_bindings']:
    assert bind(ROOT/b['path'])==b
print(json.dumps(dict(addendum=j,note=md,parent_freeze=obj['frozen_parent'],recorded_at_utc=moment,status='PASS: additive locator correction only; frozen bytes unchanged'),ensure_ascii=False,indent=2))
