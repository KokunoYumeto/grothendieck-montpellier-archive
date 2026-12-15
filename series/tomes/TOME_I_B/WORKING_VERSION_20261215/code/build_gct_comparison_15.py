#!/usr/bin/env python3
"""Build a derived full comparison without changing any historical draft."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib
B=Path(__file__).resolve().parents[1];R=B/'records';D=R/'drafts'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inputs={
 'GCT_CHARACTER_KERNEL_ROOT_COMPARISON_15_DRAFT.md':'6d489c7abd9b00b1ec06bd388729f7b92b0349c74aa5bb56e3c2bb573c4ee7e1',
 'GCT_CHARACTER_KERNEL_ROOT_FINAL_ADDITIONS_48.md':'5e73e73abf2761500bc6e54d69c208f249db5a77c32b8d9dbc5a7abbfed9b8ee',
 'GCT_CHARACTER_KERNEL_ROOT_CLOSURE_54.md':'45f9ca112dd04b52366edabd10d80f077a834a98279ae13c9c9fad26f91657e6',
 'GCT_IDENTITY_BRANCH_ROOT_COMPARISON_55.md':'aeb7e947cd25755b70d7df7c06ecb085417775c376379d76d91e4cf8793986ea'}
for n,h in inputs.items():assert digest(D/n)==h
source=D/'GCT_CHARACTER_KERNEL_ROOT_COMPARISON_15_DRAFT.md'
old=source.read_text();s=old
intro=s.splitlines()[2]
s=s.replace(intro,'**Comparaison finale complète, décision centrale séparée.** Crédit : GPT-6 Astra (OpenAI), ChatGPT Pro mode ; root, SERIES_BOOK_I / TOME_I_B ; effort non exposé. Les preuves, sources, calculs et confrontations des dossiers28,32 et51 sont achevés et liés ci-dessous. Les lacunes déclarées avant lecture publique restent attribuées à leur phase réelle ; aucun crédit autonome uniforme n’est créé après exposition. Les candidats20–23,26,28,30,32 et la conséquence51 sont fondus dans une seule décision15. Ce texte est dérivé des brouillons gelés, avec un vrai diff ; seul le reçu central peut modifier le registre.')
s=s.replace("Les groupes symétriques d'ordre zéro et un sont triviaux.","Les groupes symétriques sur zéro ou une lettre sont triviaux.")
before=r'La nouvelle condition résiduelle nécessaire serait \(n<H_*(d,\lambda)\), avec tous les filtres antérieurs conservés. La positivité de \(u\) ne prouve jamais l\'existence d\'un noyau : seule une surjection vers ce noyau sera construite.'
# Locate the full paragraph rather than relying on quote escaping.
para=next(x for x in s.split('\n') if x.startswith('La nouvelle condition résiduelle nécessaire serait'))
s=s.replace(para,r'''La conséquence canonique de la section15 ajoute la branche identité, dans toute dimension et pour tout type de Schur. Posons
\[
H_\dagger(d,\lambda)=\min\{H_*(d,\lambda),(d-1)^2\}.
\tag{5bis}
\]
Alors \(n\ge H_\dagger\) implique \(D_\lambda(d)=A_\lambda(d)\ge P_\lambda(d)\). La nouvelle condition résiduelle nécessaire est \(n<H_\dagger(d,\lambda)\), avec tous les filtres antérieurs conservés. La positivité de \(u\) ne prouve jamais l'existence d'un noyau : seule une surjection vers ce noyau sera construite. La branche identité ne suppose aucune annulation de ce majorant.''')
s=s.replace('Le lecteur séparé32 ne connaît pas ces nombres au gel de ce projet.','Le lecteur séparé32 ne connaissait pas ces nombres au gel du brouillon root ; ses sorties gelées ont ensuite été confrontées terme à terme dans POST32, comme l’expose la section13.')
s=s.replace('## 10. Sources, exposition et comparaisons restant à clore','## 10. Sources, exposition et chronologie des comparaisons')
s=s.replace('Le contrôle séparé28 compare actuellement les preuves, tous les coefficients et les matrices des contrôles communs. Ses annonces intermédiaires ne sont pas traitées comme un gel achevé.','Le contrôle séparé28 a achevé et gelé sa comparaison des preuves, de tous les coefficients et des matrices des contrôles communs. Son gel réel et les vérifications ultérieures sont consignés en section13.')
last=next(x for x in s.split('\n') if x.startswith('Le lecteur32 dispose du seul énoncé32'))
s=s.replace(last,'Le lecteur32 a reçu le seul énoncé32 et a déclaré ses mémoires de23/27. Aucune de ses preuves ni données n’avait été reçue au gel du brouillon root. La preuve root du majorant était gelée avant son paquet ; ses deux calculs et la synthèse restent ciblés, après connaissance des dossiers antérieurs. INITIAL32, FINAL32 et POST32 ont depuis été lus et comparés intégralement. Les contre-épreuves, les petites matrices et les comparaisons de programmes figurent aux sections11–13. Les imports primaires postérieurs à INITIAL restent postérieurs ; aucun événement uniforme indépendant n’est ajouté.')
a=(D/'GCT_CHARACTER_KERNEL_ROOT_FINAL_ADDITIONS_48.md').read_text()
a=a[a.index('## Deux limites'):]
a=a.replace('## Deux limites démontrées, avec les plafonds réellement utilisés','## 11. Deux limites démontrées, avec les plafonds réellement utilisés')
a=a.replace('## Placement exact du plafond intérieur stable','## 12. Placement exact du plafond intérieur stable')
a=a.replace('les états intermédiaires retenus et les \\(47\\) coefficients','les nombres d’états intermédiaires, les coefficients finaux et les \\(47\\) coefficients')
assert 'les états intermédiaires retenus' not in a
c=(D/'GCT_CHARACTER_KERNEL_ROOT_CLOSURE_54.md').read_text()
c=c.replace(r'n<H_*(d,\lambda)',r'n<H_\dagger(d,\lambda)')
c=c.replace('le premier bord30 et le majorant32.','le premier bord30, le majorant32 et la branche identité51 prouvée en section15.')
f=(D/'GCT_IDENTITY_BRANCH_ROOT_COMPARISON_55.md').read_text()
f=f[f.index('## 1. Décision de portée'):]
for n in range(1,5):f=f.replace(f'## {n}. ',f'### 15.{n}. ')
f=f.replace("Le nouveau seuil complet proposé est","Le nouveau seuil complet est")
f=f.replace('La vérification finale51 et la comparaison complète des calculs précèdent l’intégration du seuil dans la décision15.','La vérification finale51 et la comparaison complète des calculs ont été achevées avant la décision15.')
f=f.replace("La vérification finale51 et la comparaison complète des calculs précèdent l'intégration du seuil dans la décision15.","La vérification finale51 et la comparaison complète des calculs ont été achevées avant la décision15.")
A=R/'independent/GCT_TRANSFER_RELATIONS_RESEARCH_51'
assert digest(A/'FINAL_REPORT_51.md')=='478eaadf9b703c42b0d6a60f4261ae82585f3312dc3aa41c422ed32d0e2afde0'
fr=(A/'FINAL_REPORT_51.md').read_text()
dual=fr[fr.index('### 8.1.'):fr.index('## 9. Rejeu')]
dual=dual.replace('### 8.1.','### 15.5.').replace('### 8.2.','### 15.6.')
post=r'''### 15.7. Confrontation achevée de la branche identité

La rédaction root55, exposée à PRE51 et à son programme, a été gelée le 10 décembre 2026 à 22:05:57.013266 UTC avant la lecture de FINAL51. Elle n’est pas indépendante. FINAL51 a été gelé à 22:07:52.428323 UTC et POST51 à 22:15:29.927923 UTC. Le détail des projecteurs moyens et du bord carré ci-dessus est celui reconstruit dans FINAL51, relu par root ; sa provenance est conservée. L’audit primaire lit le théorème1.3 et le lemme2.1 de Sra avec leurs preuves complètes utilisées, puis qualifie explicitement la provenance mixte humain/IA de la notice. Le résultat connu appartient à la comparaison14, sans découverte nouvelle revendiquée ici.

Root56 a recalculé les \(70\) options paramétriques, \(236\) options de jets et \(63\) options de seuil, les \(30\) classes de caractères par Newton, les \(221\) déterminants de Vandermonde et \(495\) mineurs affines par SymPy. Il a aussi réellement rejoué le programme51 inchangé dans un dossier neuf. Ses valeurs propres de seuil sont des valeurs au témoin ; POST51 les a de nouveau déduites des formules générales à ce témoin. Chaque option et chacun des \(32\) prédicats nommés concorde. Aucun code fixé à cet exemple n’est présenté comme un évaluateur universel.

POST51 compare les neuf captures autorisées, les trente caractères et chaque coefficient de leurs séries, chaque contribution rationnelle, les \(202\) cases de la bande de Pieri, tous les moments et tous les termes des déterminants. Le JSON root56 conserve les vérifications agrégées des déterminants ; les listes individuelles complètes sont dans son rejeu inchangé. Cette différence de stockage est déclarée. Les trois anciens diffs et le pont entre les deux replays ont été régénérés et appliqués exactement. Les sorties ne diffèrent que par deux horodatages. Le passage historique du brouillon55 de \(0644\) à \(0444\) est conservé avec ses empreintes identiques, sans modifier l’observation antérieure.

Les \(29\) pièces manifestées de FINAL51, ses trois pièces de gel, les \(19\) pièces de POST51 et ses trois pièces de gel sont liés séparément. La référence vers le reçu14, laissée fermée par le mandat limité du lecteur51, a déjà été vérifiée par root56 et est revérifiée par la décision centrale. Aucune correction mathématique de FINAL51 n’est nécessaire. L’ambiant du témoin est strictement positif par le vecteur donné, sa dimension exacte n’est pas affirmée, et la multiplicité du permanent reste inconnue.
'''
final=s.rstrip()+'\n\n'+a.rstrip()+'\n\n'+c.rstrip()+'\n\n## 15. La branche identité complète le critère\n\n'+f.rstrip()+'\n\n'+dual.rstrip()+'\n\n'+post.rstrip()+'\n'
out=R/'GCT_ROOT_GATE_COMPARISON_15.md';diff=R/'GCT_ROOT_GATE_COMPARISON_15_DRAFT_TO_FINAL.diff';seal=R/'GCT_ROOT_GATE_COMPARISON_15.seal.json'
assert not any(p.exists() for p in (out,diff,seal))
out.write_text(final)
diff.write_text(''.join(difflib.unified_diff(old.splitlines(True),final.splitlines(True),fromfile=str(source),tofile=str(out))))
out.chmod(0o444);diff.chmod(0o444)
record={'sealed_at_utc':datetime.now(timezone.utc).isoformat(),'phase':'derived full final root comparison, no central admission','source_drafts':[{ 'path':str(D/n),'sha256':h} for n,h in inputs.items()],'final_path':str(out),'final_sha256':digest(out),'bytes':out.stat().st_size,'true_diff_path':str(diff),'true_diff_sha256':digest(diff),'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed','historical_files_unchanged':True,'new_independent_uniform_credit':False,'program_sha256':digest(Path(__file__))}
seal.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');seal.chmod(0o444)
for n,h in inputs.items():assert digest(D/n)==h
print(json.dumps(record,ensure_ascii=False))
