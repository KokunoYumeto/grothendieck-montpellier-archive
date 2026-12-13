#!/usr/bin/env python3
"""Append scoped nerve human readings and retain named peer readers."""
import csv, hashlib, json
from pathlib import Path
from datetime import datetime, timezone

B=Path('SERIES_BOOK_I/TOME_I_A');R=B/'records'
NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources'
target=R/'SOURCE_ACCESS.tsv'
with target.open() as f:
    reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
original={r['source_key']:dict(r) for r in rows}
added=[];extra={}
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def add(key,authors,title,locator,path,scope,caveat,access='read named passages',who=WHO,when=NOW):
    row=dict(zip(fields,[key,authors,title,locator,access,path,digest(path) if Path(path).is_file() else '',scope,caveat,who,when]))
    if key not in original:rows.append(row);added.append(row)
    return row

peer_path=R/'NERVE_DEFECTS_ROOT_SOURCE_RECEIPTS_REVISION_02.json'
peer=json.loads(peer_path.read_text())
assert digest(peer_path)=='7f5934152bbbb8160610f9edb69e96d16d15004ed52663a4fe4277bc5f0726f5'
for p in peer['records']:
    key='nerve-root-'+p['source_key']
    path=p.get('local_path',p['primary_url'])
    add(key,p['human_author'],p['title'],p['exact_locator'],path,p['scope_actually_read'],
        'Imported named reading witness from receipt revision 02; root actual reader preserved. Original receipt retained. GPS title correction changes no PDF bytes, locator or reading. No fresh reopening by /root/sources.',
        'Actual reading by named root; receipt imported by /root/sources',p['who'],p['recorded_at'])
    extra[key]={'tier':'a','primary_url':p['primary_url'],'web_refs':p.get('web_refs',[]),'reading_receipt':str(peer_path),'reading_receipt_sha256':digest(peer_path)}

stacks=[
('Stacks-adapted-resolutions-nerve','05T7','Lemma 13.15.4',
 'Complete statement and proof of bounded-above resolution by an epimorphically generating class read.',
 'Earlier exact-category background not recursively audited.','turn824963316view0'),
('Stacks-derived-computing-class-nerve','06XN','Lemma 13.14.15',
 'Complete adapted-class existence/computing criterion and printed proof read; its bounded-above direction is used.',
 'Earlier localization and derived-functor definitions remain cited.','turn824963316view1'),
('Stacks-flat-kernels-nerve','03EY','Lemma 18.28.10',
 'Complete statement and proof for the kernel in a short exact sequence with flat middle and quotient read.',
 'Supporting Lemma 18.28.9 was not recursively newly read.','turn341621688view0'),
('Stacks-split-standard-nerve','08ND','Lemma 14.34.3',
 'Complete statement and proof of the extra contraction of the standard simplicial resolution read.',
 'All upstream 14.33.4–5 arguments were not freshly read.','turn341621688view1'),
('Stacks-K-projective-nerve','09KM','Lemma 22.20.2',
 'Complete property-(P) homotopical-projectivity statement and printed proof read.',
 'Earlier triangle and admissible-filtration lemmas remain cited.','turn233251603view0'),
('Stacks-K-flat-nerve','0BYZ','Lemma 22.33.8, especially its proof',
 'Entire statement and proof read; the proof explicitly establishes base K-flatness for property-(P) modules over a K-flat base algebra.',
 'Earlier closure properties in More on Algebra were not recursively all read. The displayed main statement is base change, while the needed assertion is a proved step.','turn612937728view0')
]
for key,tag,loc,scope,caveat,ref in stacks:
    add(key,'The Stacks Project Authors','The Stacks Project',loc+'; Tag '+tag,
        'https://stacks.math.columbia.edu/tag/'+tag,scope,caveat,'read open primary statement and proof')
    extra[key]={'tier':'a','primary_url':'https://stacks.math.columbia.edu/tag/'+tag,'web_refs':[ref]}

ill='inputs/reference/latex_sources/illusie-cotangent-complex-editions/tex/volume-II-francais-corrige.tex'
illd='inputs/reference/latex_sources/illusie-cotangent-complex-editions/tex/volume-II-francais-diplomatique.tex'
book='inputs/TOME_I_A/library/C2_Hatcher2002/C2_Hatcher2002.txt'
illread=[
('IllusieII-derived-left-adjoints-nerve','VI 6.6.1–6.6.2.1, printed pp.70–74, corrected French lines 9260–9545',
 'Full left-adjoint construction, induced-input formula, Proposition 6.6.2 and complete printed proof, and following exact-input remark read.',
 'The existence and standard-bar formula are directly human antecedents. The final derived-Hom detail is left to reader; no arbitrary-unbounded assertion.'),
('IllusieII-induced-assertion-nerve','VI 8.2.2 p.91; VI 8.3.1(iii) and 8.3.2 p.97; Proposition 8.3.3 p.98, corrected lines 11124–11156 and 11671–11849',
 'Exact one-sided definition, good/cartesian setup, both induced-nerve claims and proof-analogy notice read.',
 'The overbroad induced comparison is the exact human assertion corrected by the checked counterexamples, not a supporting theorem for the false conclusion.'),
('IllusieII-coinduced-argument-nerve','VI 8.3.2 proof and 8.3.4–8.3.6, printed pp.98–105, corrected lines 11814–12416',
 'Complete printed coinduced proof read, including coefficient functor, sup comparison, contraction and base-change identification; final closing sentence on p.105 read.',
 'Source leaves routine compatibility calculations implicit and refers to earlier 3.9.3; the induced argument is only said analogous.'),
]
for key,loc,scope,caveat in illread:
    add(key,'Luc Illusie','Complexe cotangent et déformations II, Chapter VI',loc,ill,scope,
        caveat+' Held AI-prepared transcription of human work; no new original-print collation.','read held corrected French transcription')
    extra[key]={'tier':'b','primary_url':'https://doi.org/10.1007/BFb0059574'}
key='IllusieII-induced-diplomatic-nerve'
add(key,'Luc Illusie','Complexe cotangent et déformations II, Chapter VI',
    'VI 8.3.3, printed p.98; diplomatic French lines 11845–11914',illd,
    'Complete statement and proof-analogy sentence compared with corrected lane; mathematical claims agree.',
    'Same edition project, not an independent facsimile. No original scan newly inspected.','read held diplomatic French transcription')
extra[key]={'tier':'b','primary_url':'https://doi.org/10.1007/BFb0059574'}
key='IllusieII-author-errata-nerve'
add(key,'Luc Illusie','Errata, Complexe cotangent et déformations II',
    'Complete one-page author sheet, entries for pp.246, 277, 279–281, 292',
    'https://www.imo.universite-paris-saclay.fr/~luc.illusie/Errsln283.pdf',
    'Entire sheet read. It concerns Chapter VIII and contains no VI 8.3.3 entry.',
    'Absence is asserted only for this actual sheet, not for every possible correction.','read author-hosted primary PDF text')
extra[key]={'tier':'a','primary_url':'https://www.imo.universite-paris-saclay.fr/~luc.illusie/Errsln283.pdf','web_refs':['turn351019528view0']}
for key,loc,scope,caveat in [
('Hatcher-cofibration-nerve','Propositions 0.17–0.18 pp.15–16; Example 0.10 p.12; held lines 762–767 and 943–1035',
 'Both full printed proofs and reduced-suspension example read; collapse of contractible cofibrations and homotopic attaching maps.',
 'The separately visible 0.19 statement was not read through its proof; it is not part of this full-proof receipt.'),
('Hatcher-chain-comparison-nerve','Corollary 2.25 p.126; Theorem 2.27 pp.128–130; finite-generation consequence p.130; held lines 7371–7387 and 7489–7660',
 'Exact statements, complete Theorem 2.27 proof including its final relative case, wedge argument and finite-generation consequence read.',
 'Held extracted book text; displayed diagrams are partially flattened, so no new facsimile collation.'),
('Hatcher-Mayer-Vietoris-nerve','Section 2.2, Mayer–Vietoris Sequences, pp.149–150; held lines 8863–8935',
 'Complete chain short exact sequence, connecting-map sign, reduced version, subcomplex version and sphere example read.',
 'The supporting excision subdivision and CW-neighborhood appendix are cited rather than recursively reread.')
]:
    add(key,'Allen Hatcher','Algebraic Topology',loc,book,scope,caveat,'read held human book text')
    extra[key]={'tier':'a','primary_url':'https://pi.math.cornell.edu/~hatcher/AT/AT.pdf'}
key='Chakhvashvili2025-nerve-comparison'
add(key,'Gaga Chakhvashvili','Beck–Chevalley Conditions in Simplicial Sets',
    'arXiv:2507.15341v3; Definition 1 and Remark 1; held main-4-2.tex lines 76–120; introduction and nearby Propositions 1–2 also read',
    'inputs/TOME_I_A/library/arXiv_2507.15341/main-4-2.tex',
    'Two-face lifting is equivalently surjectivity onto the indicated set-theoretic pullbacks. Exact definition and scope read.',
    'Nearest-literature comparison only, not induced-nerve derived exactness or a full-paper proof audit. arXiv version/title metadata verified.',
    'read held author TeX and primary arXiv metadata')
extra[key]={'tier':'a','primary_url':'https://arxiv.org/abs/2507.15341v3','web_refs':['turn233251603view1']}

assert all(next(r for r in rows if r['source_key']==k)==v for k,v in original.items())
with target.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
receipt={'recorded_at':NOW,'importer':WHO,'previous_events':len(original),'added_events':len(added),'total_events':len(rows),
    'peer_receipt':str(peer_path),'peer_receipt_sha256':digest(peer_path),'readers_preserved':True,
    'events':added,'component_metadata':extra,
    'boundary':'Access to named passages only. Peer readings retain the actual reader. No complete work, recursive dependency audit, human expert review or whole-entry approval is inferred.'}
(R/'NERVE_DEFECTS_SOURCE_ACCESS_ADDENDUM.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'added':len(added),'total':len(rows),'peer_readings':len(peer['records'])}))
