"""Integrate three individually reviewed Chapter3 proof blocks, without chapter admission."""
from pathlib import Path
import datetime,hashlib,json,re,shutil
R=Path(__file__).resolve().parents[1]
receipt=R/'records/CH03_POST09_FRAGMENT_INTEGRATION.json'
assert not receipt.exists()
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
H=R/'records/HISTORY_CH03_BEFORE_POST09_FRAGMENTS';H.mkdir(exist_ok=False)
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
for name in ['TOME_references.bib','chapters/03_chow_relations.tex','chapters/03_moretti_incidence.tex','chapters/03_quot_coefficient.tex']:
    dest=H/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/name,dest)
src=R/'records/derivations/ch03_super_kummer_extension_proposed.tex'
dst=R/'chapters/03_super_kummer_extension.tex'
assert not dst.exists()
t=src.read_text()
t=t.replace('% Separate proposed fragment; not yet inserted into the chapter.\n% Full provenance: CH03_SUPER_KUMMER_EXTENSION_BIVARIANT_PRIMARY.json.\n','')
t=t.replace('isometry of their full rational K3 lattices by Witt extension.','isometry of their full rational K3 lattices by Witt extension;\nsee the precise equivalence following\n\\citet[Theorem~0.2, author p.~2]{CH03-Huybrechts2019Isogenous}.')
t=t.replace('After shrinking, $h$ remains relatively ample.','For clarity, impose the finitely many line-bundle classes on the\nrelative Picard spaces over the level cover and take the component\nthrough $S\prime$. Local Torelli identifies its analytic germ with the\nintersection of the corresponding period hyperplanes, which is smooth.\nA smooth algebraic neighbourhood in that component gives the required\nbase and family. After shrinking, $h$ remains relatively ample.')
t=t.replace('through $S\\prime$','through $S\'$')
dst.write_text(t)
p=R/'chapters/03_moretti_incidence.tex'
p.write_text(p.read_text().replace('CH03-HuybrechtsK32016','CH03-HuybrechtsK3Lectures2016'))
p=R/'chapters/03_chow_relations.tex';t=p.read_text()
assert '\\input{chapters/03_super_kummer_extension}' not in t
t=t.replace('\\input{chapters/03_incidence_repair}', '\\input{chapters/03_incidence_repair}\n\\input{chapters/03_super_kummer_extension}\n\\input{chapters/03_moretti_incidence}')
t=t.replace('\\input{chapters/03_higher_modified_diagonals}', '\\input{chapters/03_higher_modified_diagonals}\n\\input{chapters/03_quot_coefficient}')
p.write_text(t)
frags=['records/research/CH03_SUPER_KUMMER_EXTENSION_REFERENCES_PROPOSED.bib','records/CH03_MORETTI_REFERENCES_PROPOSED.bib']
bib=(R/'TOME_references.bib').read_text();oldkeys=set(re.findall(r'@\w+\s*\{\s*([^,]+),',bib));newentries=[];added=[]
for name in frags:
    fragment=(R/name).read_text()
    chunks=re.split(r'(?=^@\w+\s*\{)',fragment,flags=re.M)
    for chunk in chunks:
        if not chunk.strip():continue
        key=re.match(r'@\w+\s*\{\s*([^,]+),',chunk).group(1)
        if key=='CH03-HuybrechtsK32016':continue
        assert key not in oldkeys and key not in added,key
        assert 'verified:' in chunk.lower(),key
        if key=='CH03-HuybrechtsK3Lectures2016':
            chunk=chunk.replace('Not a full-book proof audit.', 'Also opened Chapter13 Theorem1.1 and its local proof, Corollaries1.4--1.5, author pp.259--263, for rational-curve generation and the Picard-rank-one divisor consequence. Not a full-book proof audit.')
        newentries.append(chunk.strip());added.append(key)
(R/'TOME_references.bib').write_text(bib.rstrip()+'\n\n'+'\n\n'.join(newentries)+'\n')
record={'saved_utc':stamp,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B root','chapter3_admitted':False,'integrated':[{'path':n,'sha256':sha(R/n)} for n in ['chapters/03_super_kummer_extension.tex','chapters/03_moretti_incidence.tex','chapters/03_quot_coefficient.tex']],'review_scope':{'extension':'Root read complete proposed217-line fragment and complete frozen derivation, exact comparison portions and primary receipt; reran14positive/8negative controls unchanged in isolated tree. This is exposed comparison after the separate worker first derivation with its prior exposure disclosed.','moretti':'Root read all306lines after its own integral first attempt and separate-worker first derivation; both quadratic and I2/I3 methods retained; Hilbert-irreducibility degree-two completion is explicitly post-source.','quot':'Root read all245lines after its own definitions-first attempt and the separate-worker derivation;14positive/6negative exact checks already rerun; formula remains an explicit premise.'},'root_primary_openings_added':{'Nikulin1980':'Original cached EnglishPDF p122 Theorem1.12.2/Corollary1.12.3, full exact statement through web open/find; direct URL redirected and local download previously403; no full earlier proof claim.','HuybrechtsIsogenous':'arXiv1705.04063v4 physical/author pp2 and7, Theorems0.1/0.2, exact Witt equivalence and Cor1.4; complete worker proof readings remain separately recorded.','HuybrechtsLectures':'AuthorPDF complete pp107–108,116–117,133–134 and288; incidental289,303–304 also returned. Root exact Torelli/deformation/lattice inputs matched.'},'bibliography_keys_added':added,'bibliography_alias_consolidated':{'CH03-HuybrechtsK32016':'CH03-HuybrechtsK3Lectures2016'},'source_error':'Gu2611.27800v1p5: permutation graphs for the25th power lie in its square, the50th power. Type/ambient-product correction only.','master_inventory_or_events_changed':False,'next_gates':'Conditional KS, global Bloch/Quot, full Chapter3 source/admission/backlink/passage/notation/new-findings checks and dual builds.'}
receipt.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
def append(name,text):
    with (R/name).open('a') as f:f.write(text)
append('DECISIVE_STEPS.md','\n## '+stamp+' — special K3 fibres, integral incidence and local Quot coefficient\n\nThe special-fibre proof stands on specializing a fixed alternating correspondence on the fiftieth relative power before using source nilpotence. A positive-dimensional pointwise map to the symplectic sixfold supplies the special fourfold injection; the polarized adjoint and finite geometric series give a Chow retraction. Fixing an actual ample class may lower the generic transcendental rank from6to5; the scalar matrix determinant4r stays nonzero. Exact14positive/8negative controls include the wrong quadratic form, rank0, missing Lefschetz square and truncated nilpotent inverse.\n\nThe integral incidence argument stands on the complete quadratic identity and cancellation of all divisor-supported terms; both that method and the relative-square/cube method retain2N without division by2. The exact-degree-two arithmetic statement additionally uses geometrically integral double-cover Hilbert irreducibility. The local Quot coefficient stands on the exceptional-square pushforward and every length distribution, giving6per order; orthogonality is indispensable when replacing the full insertion by its incidence part. None of these controls validates a global virtual localization theorem by arithmetic alone.\n')
append('records/HOW_THE_RUN_WORKED.md','\n## '+stamp+' — post-checkpoint09 integrated proofs\n\nRoot integrated the separate extension, Moretti and conditional Quot fragments after full prose reading. The extension arose from the worker\'s earlier exposure to FF\'s short spreading sentence and Gu\'s fixed-relation method; those exposures remain explicit. Its repair avoids an unsupported common abelian family by specializing the fixed exterior relation first. Root added the precise Picard-component algebraization bridge and a locator for Witt extension, and consolidated the two bibliography keys for the same Huybrechts book. The two Moretti computations and both Quot methods remain printed. No master admission status changed.\n')
append('NEW_FINDINGS.md','\n## Chapter3 additions under chapter-admission review\n\nThe special-fibre super-Kummer proof at thm:ch03-super-kummer-rational-extension retains the quadratic-embedding and projectivity premises, with fixed-exterior specialization preceding pointwise Chow splitting. Its new repair is distinct from the original relative-abelian-family route. The precise ambient product for a permutation graph of S^25 is S^50, correcting Gu\'s p5 notation without refuting the theorem. The full integral incidence annihilator at prop:ch03-incidence-integral-annihilator retains2N and both methods; the exact-degree-two completion at known:ch03-moretti-quadratic-points is expressly a completion of the known theorem\'s displayed argument. The local coefficient at prop:ch03-quot-middle-six-twelve is proved under its displayed fixed/moving formula, and is not the global Bloch theorem. No novelty or priority claim is attached to their cited classical inputs.\n')
print(json.dumps({'integrated':[x['path'] for x in record['integrated']],'bibliography_keys_added':added,'receipt_sha256':sha(receipt)}))
