"""Write explicit human-adjudicated dispositions of the parent's final guards."""
from pathlib import Path
import json,csv
R=Path('/workspace/scratch/11746215f628/final_work/reports')
own={'156-3','156-4','156-5','149','148','142'}
decisions={}
def add(ids,kind,reason,action='retain translation'):
 for sid in ids.split():decisions[sid]=(kind,reason,action)
add('156-3_scan002-U0018','verbal-sign expansion','The phrase dans une même ligne is verbal. Both = and barred-m alternatives mean same; mathematical brace/index alternatives elsewhere on the line are untouched.')
add('156-3_scan013-D0007 156-3_scan013-U0010','prose translation','The alternative ou b is the conjunction or followed by b, not an operator name. The alternatives a,b and a<b and the final full stop are unchanged.')
add('156-3_scan023-U0005','verbal-sign expansion','In L est même séparé the first = alternative is even. The second alternative is a genuine left arrow and remains $\\Leftarrow$ inside the same uncertainty.')
add('156-3_scan026-D0005 156-3_scan026-U0003','prose translation','After Card T=1, elt and él are abbreviated words for element, not powers or named invariants. Both now read singular element; the a alternative, number 1, all equalities and indices remain exactly as transcribed.','corrected second English alternative elements to element')
add('156-4_scan034-U0031','prose translation','st/sont are two readings of the French verb are. The conservative mode tracker reaches this prose after adjacent dollar delimiters in the source; no mathematical token is changed.')
add('156-4_scan034-U0032','prose translation','alors/ils le are prose alternatives then/they are so. The conservative mode flag arises from adjacent source dollar delimiters, not mathematical content.')
add('156-4_scan034-U0033','prose translation','eux is the pronoun themselves in entre eux. It is prose following the adjacent source dollar delimiters.')
add('156-4_scan067-U0018','prose translation','The source explicitly offers the quantifier symbol forall or the written abbreviation tt. The symbol stays forall; the abbreviated word becomes every.')
add('156-4_scan074-D0024','verbal-sign expansion','et de barred-m means and likewise. The rest of the deleted derivation, including every inequality, equality, bar and uncertainty, is unchanged.')
add('156-4_scan085-U0008','verbal-sign expansion','The phrase qui revient au même means amounts to the same. Both written-sign alternatives expand to same; the surrounding displayed inequalities are untouched.')
add('156-5_scan021-D0023 156-5_scan021-U0028','prose translation','The third alternative ends with the written conjunction ou, translated or. All unions, primed/unprimed A alternatives, membership and inclusion signs are unchanged.')
add('156-5_scan033-U0016','prose translation','The alternatives are the symbols F, A, and the French article la. Only the article is translated to the; neither symbol is changed.')
for sid,word in [
 ('149_scan029-U0007','even'),('149_scan031-U0014','same'),
 ('149_scan055-U0004','same'),('149_scan057-U0011','same'),
 ('149_scan058-U0002','same'),('149_scan059-U0005','even'),
 ('149_scan060-U0002','same'),('149_scan060-U0003','same'),
 ('149_scan060-U0005','same'),('149_scan060-U0006','even'),
 ('149_scan060-U0007','same'),('149_scan061-U0001','even'),
 ('149_scan077-U0011','likewise')]:
 add(sid,'verbal-sign expansion','Both the = and barred-m readings denote the French word même in this sentence. The contextual English is '+word+' in both alternatives; genuine equations elsewhere on the line are unchanged.')
add('149_scan060-D0001 149_scan060-U0004','prose translation','In point fixe ... tilde x, the alternative en is the preposition at, not a variable or operator. The alternative x remains x.')
add('149_scan091-D0002 149_scan091-U0003','prose translation','The deleted material under the isomorphism symbol offers de or d. The full preposition becomes of; the bare d alternative and isomorphism symbol remain unchanged.')
add('148_scan002-D0003 148_scan002-U0004','prose translation','bijec. is a deleted descriptive abbreviation in the aligned prose definition of a subgroup, written out as bijective. It is not the name of a mathematical object.')
add('148_scan049-D0001 148_scan049-U0002','prose translation','The deleted est between X and connected is the verb is. The object X and equivalence symbol are unchanged.')
add('148_scan063-U0002','prose translation','The deleted alternatives after graphe are the symbol Gamma and the adjective top. The symbol remains Gamma; the adjective is written out as topological.')
add('142_scan050-D0005 142_scan050-U0019','prose translation','The deleted de after the formula is the French preposition of. It is not an index or variable; the formula preceding it is unchanged.')
add('142_scan090-U0006','prose translation','The source offers forall or the abbreviated word tt before étale covering. The quantifier remains forall; tt is every.')
add('142_scan093-D0002 142_scan093-U0001','prose translation','The deleted underbrace label esp/espace is the noun space in two readings, not an object identifier. The quotient Pi_0/Pi_0 prime is unchanged.')
add('142_scan093-U0011','prose translation','The word abbreviation pr means for before x prime in E_0. Its alternative forall remains the same symbol.')
add('148_scan026-U0001','actual math same','The uncertain full stop remains exactly a full stop. It changes mode only because the French oriented abbreviation is written out as the prose word oriented; no mathematical mark content changes.')

audit=json.loads((R/'MATH_MARK_AUDIT.json').read_text())
rs=[]
for r in audit['candidates']:
 if r['page'].split('_')[0] not in own:continue
 sid=r['source_id'];kind,why,action=decisions[sid]
 en=r['English']
 if sid in {'156-3_scan026-D0005','156-3_scan026-U0003'}:
  en=en.replace(r'\mathrm{elements}',r'\mathrm{element}')
 rs.append(dict(source_id=sid,page=r['page'],French_line=r['French line'],English_line=r['English line'],decision=kind,reason=why,action=action,French=r['French'],English_at_audit=r['English'],English_final=en))
modes={r['source_id']:r for r in audit['mode_changes'] if r['source_id'].split('_')[0] in own}
for sid,r in modes.items():
 if sid not in {x['source_id'] for x in rs}:
  kind,why,action=decisions[sid]
  rs.append(dict(source_id=sid,page='148_scan026',French_line=13,English_line=13,decision=kind,reason=why,action=action,French=r['French'],English_at_audit=r['English'],English_final=r['English']))
assert len(rs)==44
assert {r['source_id'] for r in rs}==set(decisions)
for r in rs:r['mode_change']=r['source_id'] in modes
(R/'topology_MATH_MARK_DISPOSITIONS.json').write_text(json.dumps(rs,ensure_ascii=False,indent=2))
with (R/'topology_MATH_MARK_DISPOSITIONS.tsv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rs[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rs)

nnotes={
 ('156-3_scan026','element'):('prose abbreviation','elt/él describe one element after Card T=1; they are not object names or indices. Both current alternatives read singular element.','retain'),
 ('156-3_scan026','elements'):('prose abbreviation corrected','The second abbreviated reading él has no plural ending and follows 1; changed the English elements to singular element.','corrected to element'),
 ('156-3_scan033','and'):('prose conjunction','In {X et Y}, et is the written conjunction, translated and. The brace delimiters and the symbols X,Y are retained.','retain'),
 ('156-4_scan067','every'):('prose quantifier','tt is the word tout, offered as an alternative to forall; every translates the word, while forall remains unchanged.','retain'),
 ('156-4_scan069','disk.'):('author notation restored','E_{mathrm{disc.}} denotes E with the discrete topology in the Stone compactification sentence. disc. is an authorial index, not the English noun disc. Restored the exact source disc.; the spelling pass now protects font/operator arguments.','restored disc.'),
 ('156-5_scan021','or'):('prose conjunction','The last uncertainty alternative ends with the written conjunction ou; or translates it, without changing unions or relation symbols.','retain'),
 ('149_scan060','at'):('prose preposition','en is the alternative preposition in point fixe ... tilde x; at translates it. The x alternative remains x.','retain'),
 ('149_scan064','surjective'):('prose arrow label','surj is a descriptive label on the arrow E_K to E_S, written out as surjective; it is not the arrow’s name. The separate phi arrow is unchanged.','retain'),
 ('148_scan002','bijective'):('prose adjective','The deleted bijec. occurs in the aligned prose definition of a subgroup; bijective writes out that adjective.','retain'),
 ('148_scan063','topological'):('prose adjective','top. is the adjective after graph, in an alternative to Gamma. The Gamma alternative is unchanged.','retain'),
 ('142_scan090','every'):('prose quantifier','tt is the written word tout before étale covering, offered alongside forall; the symbol remains unchanged.','retain'),
 ('142_scan093','for'):('prose preposition','pr is the abbreviation pour before x prime in E_0; for translates it. The forall alternative remains unchanged.','retain'),
}
ns=[]
for r in json.loads((R/'NOTATION_ARGUMENT_CANDIDATES.json').read_text()):
 if r['page'].split('_')[0] not in own:continue
 kind,why,action=nnotes[(r['page'],r['English argument'])]
 ns.append(dict(**r,decision=kind,reason=why,action=action))
assert len(ns)==12
(R/'topology_NOTATION_DISPOSITIONS.json').write_text(json.dumps(ns,ensure_ascii=False,indent=2))
with (R/'topology_NOTATION_DISPOSITIONS.tsv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(ns[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(ns)
print('Adjudicated',len(rs),'unique math-mark IDs, including',len(modes),'mode changes; and',len(ns),'notation arguments.')
