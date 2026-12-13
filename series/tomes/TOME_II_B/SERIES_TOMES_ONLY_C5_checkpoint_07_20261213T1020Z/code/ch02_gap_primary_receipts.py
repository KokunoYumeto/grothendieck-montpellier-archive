#!/usr/bin/env python3
"""Save exact, proposal-only primary receipts; no source copies or master writes."""
from pathlib import Path
import hashlib,json,csv
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1]; D=R/'records'; W=R.parent
sha=lambda p:hashlib.sha256((W/p).read_bytes()).hexdigest()
S=[
 dict(id='CH02-GAP-SGA7-XII',author='Pierre Deligne',title='Quadriques, SGA7 Exposé XII',url='',path='source/latex_sources/SGA7_FR/current/expose_XII_body.tex',locator='§§3.1–3.3, Theorem3.3(i)–(iii), supplied source folios75–77; lines303–386',scope='Supplied French primary LaTeX opened in full for §3.3 and its local proof. No scan or entire preceding ExposéXI proof audit.',statement='Smooth quadric of dimension n, with ℓ invertible: odd cohomology vanishes; outside the middle, even cohomology has the stated integral generator; in even dimension the two generator components give an integral rank-two middle basis with parity-dependent pairing and hyperplane-annihilated difference.',limit='Étale integral statement; source folio numbers are not represented as checked published pagination. Parts(i)–(ii) explicitly refer to XI1.6/2.6. For the actual integral Betti cell assertion, use the separately opened Nash passage.',key='BCE-DeligneSGA7XII'),
 dict(id='CH02-GAP-NASH-QUADRIC',author='Oliver Nash',title='K-theory, LQEL manifolds and Severi varieties',url='https://msp.org/gt/2014/18-3/gt-v18-n3-p01-s.pdf',path='tmp_sources/nash2014_quadrics.pdf',locator='Appendix opening, pp1254–1255',scope='Exact CW-cell statement, adjacent K-theory deduction and homogeneous-space description opened; title, journal, pages, date and DOI checked on first page.',statement='A nonsingular complex quadric has only even-dimensional CW cells, one in each even dimension except two in the middle when its complex dimension is even.',limit='Classical cell decomposition is stated in this author paper; this is not a new complete audit of a foundational cell-decomposition proof. Integral Betti torsion-freeness follows from the cellular chain complex. No affine-paving assertion is needed or claimed from this passage.',key='BCE-Nash2014'),
 dict(id='CH02-GAP-STACKS-0FV9',author='The Stacks Project Authors',title='Chow Homology and Chern Classes, excess intersection',url='https://stacks.math.columbia.edu/tag/0FV9',path='tmp_sources/stacks_0FV9.html',locator='Lemma42.59.10, Tag0FV9, entire statement and proof',scope='Full primary HTML theorem and proof opened on5December2026, including conormal-kernel description. Fetched directly after repeated web-render opening errors.',statement='For an lci cartesian square with the stated Gysin existence, the restricted Gysin operation equals the top Chern class of the dual excess conormal kernel composed with the base-changed Gysin map.',limit='Self-intersection is the explicit self-base-change deduction written in the companion note, not a quotation of a separately numbered printed formula. This tag is not the integral blowup direct-sum theorem.',key='BCE-Stacks0FV9'),
 dict(id='CH02-GAP-KOLLAR-CHOW',author='János Kollár',title='Families of varieties of general type',url='https://web.math.princeton.edu/~kollar/book/modbook20170720.pdf',path='tmp_sources/kollar2017_families.pdf',locator='Author version20July2017, §3.19–3.21, pp118–119; Definition3.21, equation(3.21.2), p119',scope='Exact projectivity statement and adjoining field-of-definition/seminormal-base qualifications read; frontmatter checked. Not a full audit of original Kollár1996I.3 proofs.',statement='For projective X/S with a chosen relatively ample line bundle, Chow spaces of fixed cycle dimension and degree are projective over S. A finite union over bounded degree is therefore of finite type.',limit='The geometric-cycle parameter conclusion is the input used. Universal Chow-family functor statements require the printed Cayley–Chow field-of-definition and seminormal-base qualifications; do not silently assert a universal flat Hilbert family, particularly in positive characteristic.',key='BCE-KollarFamilies2017')]
for x in S:x['sha256']=sha(x['path']);x['original_in_deliverable']=False
receipt=dict(created_utc=datetime.now(timezone.utc).isoformat(),reviewer='/root/inventory',sources=S,mathematical_admissions=0,source_files_copied_into_deliverable=0)
(D/'CH02_GAP_PRIMARY_RECEIPTS.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
note=r'''# Chapter 2: four exact classical-input closures

These are opened primary-input receipts and proposed citations. They create no mathematical admission or new validation event. Originals and downloaded PDFs remain outside the deliverable tree.

## Quadric cohomology

The supplied French SGA7 Exposé XII was used directly: Deligne, §3.3, Theorem3.3, source folios75–77, with its entire local proof. For a smooth quadric and an invertible prime, the middle two-generator pairing is integral and unimodular; for dimension6 the two generator self-pairings vanish, their cross-pairing is one, and their difference is killed by the hyperplane class. Parts(i)–(ii) import earlier ExposéXI results. The source pagination is the transcription's folio marking, not an assertion that a scanned printed volume was viewed.

The actual Betti cellular assertion used in the chapter is explicitly stated by Nash2014, Appendix, pp1254–1255. The even-cell chain complex has zero differentials and free groups, so it gives the required integral torsion-freeness and ranks. This primary passage states the cell decomposition; it is not represented as a fresh complete proof audit of that classical decomposition.

## Regular self-intersection, including codimension3

Stacks Tag0FV9, Lemma42.59.10, was opened with its full proof. Apply its cartesian square with both maps into Y equal to a regular closed immersion i:X→Y. Since a closed immersion is a monomorphism, X×_Y X=X and the base-changed immersion is id_X. Its conormal complex is zero, so the excess conormal kernel is I/I² and its dual is N_{X/Y}. The excess formula is therefore res(i!)=c_r(N_{X/Y}) on X. Compatibility of the bivariant operation with proper pushforward gives

i! i_*(α)=c_r(N_{X/Y})∩α.

This applies to the codimension3 planes as well as divisors. No rank-one Cartier citation is substituted for it. Tag0FVA, the next blowup excess lemma, is not cited as a Chow direct-sum theorem.

## Bounded degree cycles

Kollár's author book dated20July2017, Definition3.21 and(3.21.2), p119, explicitly states projectivity of each fixed-dimension/fixed-degree Chow space. For fixed X and a fixed ample polarization, finitely many degrees give a finite union of projective parameter spaces. This is the bounded-effective-cycle input used in the chapter. The preceding discussion distinguishes Cayley–Chow families, seminormal bases and fields of definition; no universal flat family is inferred in positive characteristic. The cited older1996 book proofs were not freshly opened.

## Exact receipts

The companion JSON pins every used original by SHA256 and records the actual opening scope. The proposed bibliography deliberately gives no unverified publication year or published page span for the supplied SGA7 transcription. The chapter may cite its verified author, exposé, theorem and source folios directly. Nash's published metadata and Kollár's exact author-version date were checked on their opened first pages.
'''
(D/'CH02_GAP_PRIMARY_CLOSURE.md').write_text(note)
(D/'CH02_GAP_REFERENCES_PROPOSED.bib').write_text(r'''@misc{BCE-DeligneSGA7XII,
 author={Deligne, Pierre},
 title={Quadriques: {SGA} 7, Exposé {XII}},
 note={Supplied French LaTeX source, Theorem 3.3, source folios 75--77; local proof opened. Source pagination, not a claim of viewing the original scan.}
}
@article{BCE-Nash2014,
 author={Nash, Oliver},
 title={{K}-theory, {LQEL} manifolds and Severi varieties},
 journal={Geometry \& Topology}, volume={18}, number={3}, pages={1245--1260}, year={2014},
 doi={10.2140/gt.2014.18.1245},
 url={https://msp.org/gt/2014/18-3/gt-v18-n3-p01-s.pdf},
 note={Appendix opening, pp.1254--1255, exact complex-quadric CW-cell statement.}
}
@misc{BCE-Stacks0FV9,
 author={{The Stacks Project Authors}},
 title={Chow Homology and Chern Classes: Lemma 42.59.10, Tag {0FV9}},
 year={2026}, url={https://stacks.math.columbia.edu/tag/0FV9},
 note={Accessed 5 December 2026; excess intersection, full statement and proof opened.}
}
@misc{BCE-KollarFamilies2017,
 author={Kollár, János},
 title={Families of varieties of general type}, year={2017},
 url={https://web.math.princeton.edu/~kollar/book/modbook20170720.pdf},
 note={Author manuscript dated 20 July 2017; Definition 3.21 and equation (3.21.2), p.119, with §§3.19--3.21 qualifications.}
}
''')
fields=['identifier','authors','title','date','where_used','how_used','url','verification']
with (D/'CH02_GAP_LITERATURE_PROPOSED.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader()
 for x in S:w.writerow(dict(identifier=x['key'],authors=x['author'],title=x['title'],date={'CH02-GAP-SGA7-XII':'supplied source; publication metadata not inferred','CH02-GAP-NASH-QUADRIC':'2014','CH02-GAP-STACKS-0FV9':'accessed2026-12-05','CH02-GAP-KOLLAR-CHOW':'2017-07-20 author version'}[x['id']],where_used='Chapter2 classical prerequisite',how_used=x['locator']+'; '+x['statement'],url=x['url'],verification=x['scope']+' SHA256 '+x['sha256']+'. Limit: '+x['limit']))
print(json.dumps({'created_utc':receipt['created_utc'],'sources':len(S),'receipt_sha256':hashlib.sha256((D/'CH02_GAP_PRIMARY_RECEIPTS.json').read_bytes()).hexdigest()},indent=2))
