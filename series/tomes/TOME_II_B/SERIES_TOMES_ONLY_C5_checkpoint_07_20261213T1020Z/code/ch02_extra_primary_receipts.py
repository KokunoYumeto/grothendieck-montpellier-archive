#!/usr/bin/env python3
"""Save bounded source-opening receipts; no inventory or chapter admission."""
import csv, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
R=Path(__file__).resolve().parents[1]
W=R.parent
def digest(rel):
    p=W/rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ''
sources=[
 dict(id='CH02-EXTRA-WALKER-DOLD-THOM',citation_key='BCE-Walker2007',
      path='tmp_sources/walker2007.pdf',url='https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4A44146CE680F4F3C857048FDEDD9F48/S0010437X07002278a.pdf/the-morphic-abel-jacobi-map.pdf',
      locator='Definition 2.1, p.912; equation (2.4) and Proposition 2.5, p.914; Proposition 2.8, p.915; Definition 3.1 and Proposition 3.3, pp.915–917; Theorem 4.21 and its entire local proof, p.924; Theorem 4.22 and local proof, pp.925–926.',
      opening='Fresh text reading by inventory; Theorem 4.21 printed p.924 rendered and visually inspected. This extends, and does not replace, the prior worker receipt for pp.915–917 and 925–934.',
      limit='Theorem 4.21 displays L_q H_q, but Proposition 2.5 and the end of its own proof give L_0 H_q. The Chapter2 use H_1(A)=L_0 H_1(A) has the correct cycle index. No fresh full Friedlander1991 proof audit.'),
 dict(id='CH02-EXTRA-MILNOR-LEFSCHETZ',citation_key='BCE-Milnor1963',
      path='tmp_sources/milnor1963_morse_stanford.pdf',url='https://math.stanford.edu/~ralph/math215b/Milnor.pdf',
      locator='Section 7, end of Theorem 7.2 proof and Corollary 7.3 with its proof, printed pp.40–41.',
      opening='Fresh page-image reading by inventory, in addition to the bivariant worker receipt. Integral relative-homology conclusion and its exact range inspected.',
      limit='For a complex projective variety of dimension k and hyperplane containing its singular locus, homology isomorphism below k−1 and surjection in degree k−1. Used for smooth Q^6 in degree4. Not a full-book audit.'),
 dict(id='CH02-EXTRA-JIANG-BLOWUP',citation_key='BCE-Jiang2023',
      path='tmp_sources/jiang2023_projectivizations.pdf',url='https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3DA5197C99935D82CCB4E359214AF439/S1474748021000451a.pdf/div-class-title-on-the-chow-theory-of-projectivizations-div.pdf',
      locator='Conventions §1.2, p.1468; Theorem2.4(1)–(3) with local proof, pp.1470–1471; §2.3 and Theorem2.8(1)–(3), p.1472; Corollary3.10, p.1484.',
      opening='Opened published primary PDF; read the stated passages, including the projective-bundle inverse calculation and the local deduction following Theorem2.8. No audit of every proof in the paper.',
      limit='Integral Chow groups over a field; lci center of codimension r≥2. For smooth projective varieties all displayed push–pull/Chern operators are correspondences. The cited Fulton source for this direct sum is Proposition6.7(e), not the separate Theorem6.7. Original Fulton book not freshly opened.'),
 dict(id='CH02-EXTRA-STACKS-BLOWUP-GEOMETRY',citation_key='BCE-StacksBlowupGeometry',path='',
      url='https://stacks.math.columbia.edu/tag/02OS ; https://stacks.math.columbia.edu/tag/0FUT',
      locator='Lemma31.33.4 (02OS), entire statement/proof; Lemma37.17.3 (0FUT), entire statement/proof.',
      opening='Fresh official HTML reading by inventory on 5 December2026.',
      limit='Blowup is an isomorphism off its center; exceptional Cartier divisor. For smooth center in a smooth scheme, exceptional projective conormal bundle and O_E(1)=O(-E)|_E. This is not a Chow direct-sum theorem.'),
]
for s in sources:s['sha256']=digest(s['path']) if s['path'] else ''
payload=dict(created_utc=datetime.now(timezone.utc).isoformat(),worker='/root/inventory',
             source_files_inside_deliverable=False,mathematical_admissions=0,sources=sources,
             unresolved=[dict(id='CH02-EXTRA-BLOCH-SRINIVAS-1983',
               bibliographic_source='Author Srinivas publication list and IAS institutional catalogue: American Journal of Mathematics105(5) (1983),1235–1253, DOI10.2307/2374341.',
               attempted_urls=['https://repository.ias.ac.in/58969/','https://www.jstor.org/stable/pdf/2374341.pdf'],
               result='IAS catalogue explicitly says full text unavailable. JSTOR PDF URL returned HTML, not a readable PDF. Original Proposition1 has not been opened in this pass; no statement/proof verification or SHA256 claimed.')])
(R/'records/CH02_EXTRA_PRIMARY_RECEIPTS.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(R/'records/CH02_WALKER_DOLD_THOM_SOURCE_CORRECTION.md').write_text('''# Walker Theorem 4.21: the Lawson cycle index

Fresh opening: Walker (2007), printed p.924, including the entire local proof and a rendered page; Proposition2.5 on p.914 was also reopened. The relevant original remains outside the deliverable. Exact hash and URL: `CH02_EXTRA_PRIMARY_RECEIPTS.json`, entry `CH02-EXTRA-WALKER-DOLD-THOM`.

The displayed statement of Theorem4.21 has `L_q H_q(U)` where the Dold–Thom identification requires `L_0 H_q(U)`. The preceding Proposition2.5 gives the latter group, and the proof of Theorem4.21 ends with that same cycle index zero. Thus the repair is supported by the paper's own correct earlier statement and its local proof, rather than a theorem-number guess. The added conclusion in Theorem4.21 is compatibility with the countable mixed Hodge structures and functoriality.

The current manuscript uses `H_1(A,Z)=L_0 H_1(A)`, which is already correct. This receipt does not change it, does not claim a new mathematical discovery, and does not certify every cited foundation in Friedlander1991. It is separate from the already recorded left-exact/right-exact wording slip for the Jacobian functor.

No inventory admission or current validation event is created by this source correction.
''')
(R/'records/CH02_BLOWUP_REFERENCE_PROPOSED.bib').write_text('''@article{BCE-Jiang2023,
  author = {Jiang, Qingyuan},
  title = {On the {Chow} Theory of Projectivizations},
  journal = {Journal of the Institute of Mathematics of Jussieu},
  volume = {22}, number = {3}, year = {2023}, pages = {1465--1508},
  doi = {10.1017/S1474748021000451},
  note = {Theorems 2.4 and 2.8, pp. 1470--1472; integral coefficients. First published online 11 November 2021.}
}
''')
fields=['identifier','authors','title','date','where_used','how_used','url','verification']
with (R/'records/CH02_BLOWUP_LITERATURE_PROPOSED.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=fields,delimiter='\t');out.writeheader()
    out.writerow(dict(identifier='BCE-Jiang2023',authors='Jiang, Qingyuan',title='On the Chow theory of projectivizations',date='2023 (online2021)',where_used='Chapter2, eq:defect-blowup and integral correspondence inverses',how_used='Theorem2.8(2)–(3), p.1472; inverse projectors Theorem2.4(3), pp.1470–1471; integral motive statement Corollary3.10,p.1484.',url=sources[2]['url'],verification='Primary opened at exact scope in CH02_EXTRA_PRIMARY_RECEIPTS.json#CH02-EXTRA-JIANG-BLOWUP. SHA256 '+sources[2]['sha256']+'. No fresh original Fulton proof audit.'))
print(json.dumps({'sources':len(sources),'unresolved_originals':1,'records_only':True},indent=2))
