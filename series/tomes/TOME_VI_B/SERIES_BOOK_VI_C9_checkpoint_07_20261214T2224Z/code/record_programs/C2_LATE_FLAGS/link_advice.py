"""SA32, end of XII. See LINK_ADVICE.md. Run in the unarchived C2 workspace root."""
from pathlib import Path
import re, csv, json
from itertools import product
base=Path(__file__).resolve().parent
def get(path):
 with Path(path).open() as f: return list(csv.DictReader(f,delimiter='\t'))
def put(name,columns,rows):
 with (base/name).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(columns.split())
  w.writerows(rows)
index={r['eid']:r for r in get('input/B/index/ENTRIES_TOME.tsv') if r['eid'].startswith('E:SA32:B-')}
book={r['source_id']:r for r in get('b/INVENTORY.tsv') if r['source_id'] in index}
keys={}
for e,r in index.items():
 if 'B-item-' in e:
  for k in re.findall(r'"(K157-3-[0-9]+#[0-9]+)"',r['text']):keys.setdefault(k,[]).append(e)
special='prop:corrected-axiom-dependencies thm:link32-pushout prop:pog41-point par:sa45-cut par:sa42-return'
tail={
 80: 'Definition 3 and Proposition 20. Apply the relative common-base comparison to the integral. Keep the forward implication separate.',
 90: 'Forward smooth and two-open gluing. Theorem 4 and Corollaries 1–3 require no reverse test here.',
 91: 'Proposition 20 uses relative Loc(3 bis) over a common base. The actual margin is ms.263, printed p.171, note 134.',
 92: 'XII, Proposition 6, gives cube to single square. The argument for the converse needs additional work. The wording on p.265 reverses the earlier reference.',
 93: 'Distinguish Brown’s path factorization, XII’s cylinder and XVI, Lemma 3.2.1 on gluing. Retain stability for acyclic cofibrations under pushout.',
 94: 'The constant terminal target yields the three asphericity tests. Arbitrary maps of covers have additional content.',
 95: 'Retain literal XV in note 137 while pointing to XVI, §3.2.1 for the semantic match. Distinguish note 136. Use the full four assumptions.',
 96: 'Corollary 2 groups both middle components together. Pages 1–16 concern Appendix I. The gluing question begins at 17.',
 97: 'Four-object sphere requires the terminal pushout of representables only. Its two parallel arrows obstruct the stronger product test. Its suspension gives degree three.',
 98: 'Weak terminality of both factors and actual product give the terminal pushout by the complete bipartite graph. The converse fails.',
 99: 'The norm differential, and the degree-two example over the integers, disprove the two-term truncation.',
 100:'Under the classical definition the inclusion into the generated cosieve has a right adjoint. Cite Thomason, Definition 4.1, p.313. Correct the index locator. The paper is editorial background.',
 101:'The path example is on ms.103 and the first Proposition 11 on ms.107 uses the drawing on 104. A secure semantic match leaves the handwritten number unsettled.',
 102:'Corollary 4 on ms.149 has the reversible single-square hypothesis. Its converse fails for ordinary weak equivalences.',
 103:'The four-object replacement and two successive extensions give a three-sphere. The replacement need not share the product hypothesis.',
 104:'The connected-comma argument yields surjectivity on the corresponding fundamental groups. It uses ordinary finality.',
 105:'Closed Dwyer means the opposite version. For the fork the two extra comma categories are points. For the square there are two intervals and three points.',
 106:'The finite version follows the earlier double extension and avoids relying on the unrestricted properness claim.',
 107:'Corollary 4 is named explicitly in par:sa46-onepoint. Keep the 9 to 4 correction as history tied to B-03127 and retain the reverse premise.',
 108:'The endpoint is now read. Loc(6) means a,b. Compare (6c) separately. The first cube gives (6′a) by a and (6′b) by c. The second gives (6′b) by b and (6′a) by c. The crossing comparison holds in all degrees, independently of reverse detection.'
}
tail[183]=tail[80]
tail[184]=tail[91]
tail[185]=tail[95]
tail[186]=tail[108]
rows=[]
for n in sorted(tail):
 e='E:SA32:B-link-%04d'%n
 r=index[e]
 k=re.findall(r'K157-3-[0-9]+#[0-9]+',r['text'])
 assert len(k)==1 and len(keys[k[0]])==1
 a=keys[k[0]][0]
 t=book[a]
 labs=t['printed_components'].replace(';','').split()
 if n==100:labs+=['sec:excision-clauses-dwyer']
 if n==107:labs=['par:sa46-onepoint','prop:pog41-point']
 if n in (108,186):labs=special.split()
 for lab in labs:
  assert sum(ch.read_text().count('\\label{'+lab+'}') for ch in Path('b/chapters').glob('*.tex'))==1,lab
 rows.append([book[e]['row_id'],e,k[0],t['row_id'],a,r['statement_at'].rsplit('/',1)[-1],index[a]['statement_at'].rsplit('/',1)[-1],'; '.join(labs),tail[n]])
assert len(rows)==24 and len(set(r[3] for r in rows))==20
put('LINK_ADVICE.tsv','link_row link_source key item_row item_source source_link source_item printed_components proposed_scope',rows)
put('LINK_FLAG.tsv','cote page_file line transcription_has likely_reading why how_sure',[
['157-4','157-4_scan294.tex','23',r'et $\mathrm{Loc}(6b)$',r'et $\mathrm{Loc}(6c)$','XVI, ms.18, Proposition 3.1, PDF 294, footer 293. The letter appears retraced. For Q the tuple is (1,i₁,1,j₁). With j₁ weak, the unknown i₁ is a branch. Clause c tests exactly this branch, whereas b concludes only that the identity is weak. Retain b for Q′ on line 25.','certain in context, likely visually']])
truth=[]
for i,j in product([False,True],repeat=2):
 row=[int(i),int(j)]
 calls=[]
 for v0,v1,v2,v3 in [(True,i,True,j),(i,True,j,True)]:
  a=not (v0 and v1 and v2) or v3
  b=not (v1 and v2 and v3) or v0
  c=not (v0 and v3) or v1 and v2
  calls+=[a,b,c]
 fwd=not i or j
 rev=not j or i
 assert calls==[fwd,True,rev,True,rev,fwd]
 truth.append(row+list(map(int,[*calls,fwd,rev])))
put('LINK_CUBES.tsv','i1 j1 Q_a Q_b Q_c Qprime_a Qprime_b Qprime_c forward reverse',truth)
