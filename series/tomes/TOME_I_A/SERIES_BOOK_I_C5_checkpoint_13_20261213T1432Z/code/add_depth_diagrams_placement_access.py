#!/usr/bin/env python3
"""Append new access events, keeping all prior readers and frozen reviews intact."""
import csv, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
base=Path('SERIES_BOOK_I/TOME_I_A'); target=base/'records/SOURCE_ACCESS.tsv'
with target.open() as f:
    reader=csv.DictReader(f,delimiter='\t'); fields=reader.fieldnames; rows=list(reader)
original={r['source_key']:dict(r) for r in rows}; added=[]
now=datetime.now(timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'
def add(key,authors,title,locator,path,scope,caveat,access):
    if key in original:return
    digest=hashlib.sha256(Path(path).read_bytes()).hexdigest() if not path.startswith('https:') else ''
    row=dict(zip(fields,[key,authors,title,locator,access,path,digest,scope,caveat,who,now]))
    rows.append(row);added.append(row)
add('Hatcher-relative-depth','Allen Hatcher','Algebraic Topology',
 'Relative homotopy definitions/compression criterion, Theorem 4.3 and printed proof, Example 4.4; pp.343–346; held text lines 22830–23055',
 'inputs/TOME_I_A/library/C2_Hatcher2002/C2_Hatcher2002.txt',
 'Relative long exact sequence, cone shift, naturality and basepoint change read in full at these locations',
 'Two final pointed-set exactness steps are explicitly left to the reader; no new whole-book or scan audit',
 'read supplied book text')
add('Balagopalan2014-depth-construction','Sonia Balagopalan','Some Results on Vertex-Minimal Triangulations of Manifolds, PhD thesis, NUI Maynooth, March 2014',
 'Section 4.2, particularly printed pp.34–36 / PDF pp.38–40, construction of the six-vertex RP2',
 'https://mural.maynoothuniversity.ie/id/eprint/5024/1/SoBPhDThesisFinal.pdf',
 'Text of Section 4.2 read; antipodal icosahedron construction, facet constraints, edge incidence and minimality discussion inspected',
 'The prose lists eight facets and forces the complementary pair; the literal ten-facet list is taken from inspected 2018 slides. Search screenshots were not visually accessible, so no figure-image inspection is claimed. This supplements, not rewrites, the earlier access event.',
 'read primary thesis PDF text')
add('Hamm-Le1990-depth-metadata','Helmut A. Hamm; Lê Dũng Tráng','Rectified homotopical depth and Grothendieck conjectures',
 'The Grothendieck Festschrift II, pp.311–351; publisher abstract/metadata; Example 3.1.3 and Theorem 3.1.4 locators only from inspected SGA2 annotation',
 'https://link.springer.com/chapter/10.1007/978-0-8176-4575-5_7',
 'Publisher title, authors, pages, abstract and subscription boundary inspected; correction and example attribution checked in SGA2',
 'Full chapter not inspected (paywalled). No claim that the present torsion criterion is identical to its unavailable theorem.',
 'metadata and access boundary only; full text uninspected')
add('IllusieII-standard-resolutions','Luc Illusie','Complexe cotangent et déformations II, Chapter VI',
 'VI 6.1.1–6.1.5, printed pp.56–59, held corrected French lines 8082–8312',
 'inputs/reference/latex_sources/illusie-cotangent-complex-editions/tex/volume-II-francais-corrige.tex',
 'Entire standard simplicial/cosimplicial resolution, evaluation contraction, levelwise-injective discussion and functoriality at these places read',
 'Held AI-prepared French transcription of human text; no fresh scan collation. Module variants of 6.1.5 are left to reader in source. No fully unbounded theorem appears here.',
 'read supplied local human-work transcription')
add('IllusieII-publisher-access','Luc Illusie','Complexe cotangent et déformations II',
 'LNM 283, 1972; publisher listing of VI Cohomologie de diagrammes pp.1–179 and subscription preview; author publication page',
 'https://link.springer.com/book/10.1007/BFb0059573',
 'Publisher bibliographic record and access boundary read; author page https://www.imo.universite-paris-saclay.fr/~luc.illusie/ read and contains errata, not an openly linked full volume',
 'Tier (b) denotes publisher access with named held passages inspected. It does not say the human work was unread, and does not promote AI working-edition publication to human authorship.',
 'metadata/access inspection; mathematical text inspected through held corpus')
add('Stacks-product-totalizations-diagrams','The Stacks Project Authors','The Stacks Project, double complexes',
 'Section 12.26 / Tag 0E1P, Lemmas 12.26.3–4; local homology.tex lines 6930–7078',
 'inputs/TOME_I_A/stacks/homology.tex',
 'Full statements and proofs of product-total positive-horizontal good right resolution and negative-horizontal exact resolution read; compared to columnwise quasi-isomorphism lemma',
 'Different directions and extra cokernel exactness are retained. These are adjacent human foundations, not asserted to literally state the current arbitrary-vertical columnwise lemma.',
 'read local pinned source and open tag')
add('Boyer-Galicki2005-depth-nearby','Charles P. Boyer; Krzysztof Galicki','Sasakian geometry, hypersurface singularities, and Einstein metrics',
 'Rend. Circ. Mat. Palermo (2), Suppl.75 (2005), 57–87; Example 71 pp.81–82 and adjacent Orlik/Randell paragraph; PDF indexed lines 1086–1106',
 'https://dml.cz/bitstream/handle/10338.dmlcz/701743/WSGP_24-2004-1_4.pdf',
 'Primary scan text of exact Example 71 read: L(m,...,m,k), torsion order and 5D L(3,3,3,k) table with its printed k>5 condition; adjacent general algorithm attribution inspected',
 'No page-image collation or recursive Orlik/Randell proof audit. This does not state the all-N elementary-2 local-group formula. No mathematical claim is taken from search-only AI pages.',
 'read primary journal PDF text')
assert all(next(r for r in rows if r['source_key']==k)==v for k,v in original.items())
with target.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
(base/'records/DEPTH_DIAGRAMS_PLACEMENT_ACCESS_ADDENDUM.json').write_text(json.dumps({'recorded_at':now,'reader':who,'prior_events_preserved':len(original),'total_events':len(rows),'added':added},indent=2,ensure_ascii=False)+'\n')
print(f'Added {len(added)} scoped events; total {len(rows)}; all prior events unchanged')
