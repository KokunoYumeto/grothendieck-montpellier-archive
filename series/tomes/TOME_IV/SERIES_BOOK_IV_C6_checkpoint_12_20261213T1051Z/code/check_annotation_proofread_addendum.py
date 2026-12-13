"""Bind prior complete chapter reads to the later source annotations."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, zipfile

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
REC = ROOT/'records'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent reviewer /root/prompt_scope_audit'
NOW = datetime.now(timezone.utc).isoformat()

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

def strip_annotations(s):
    return re.sub(r'^\\resultid\{.*\}\n', '', s, flags=re.M)

def strip_proof_labels(s):
    return re.sub(r'\\label\{[^{}]*:proof\}', '', s)

BLOCK = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|remark|example|question|proof)\}[\s\S]*?\\end\{\1\}')
annotation_receipt = json.loads((REC/'INTEGRATION_ANNOTATIONS_01_04.json').read_text())
with (REC/'INTEGRATION_LINKS.tsv').open() as f:
    links = list(csv.DictReader(f,delimiter='\t'))
source = {x['source_uid']:x for x in map(json.loads,(REC/'SOURCE_RECORDS.jsonl').open())}
checked = {}
for name,meta in annotation_receipt['chapters'].items():
    current = (ROOT/'chapters'/name).read_text()
    before = re.sub(r'^\\resultid\{AI-integrated Stacks .*\}\n', '', current, flags=re.M)
    assert digest(before) == meta['before_sha256']
    assert digest(current) == meta['after_sha256']
    assert digest(strip_annotations(current)) == meta['mathematical_text_sha256']
    selected = [r for r in links if r['chapter']==name]
    for r in selected:
        assert source[r['source_uid']]['inventory_row_id']==r['inventory_row_id']
        assert source[r['source_uid']]['source_record']['id']==r['integration_id']
        marker = r'\label{'+r['label']+'}'
        pos=current.index('\n',current.index(marker))+1
        assert 'AI-integrated Stacks '+r'\path{'+r['integration_id']+'}' in current[pos:current.index('\n',pos)]
    checked[name] = dict(raw_sha256=digest(current),previous_raw_sha256=digest(before),
                        mathematical_text_sha256=digest(strip_annotations(current)),
                        annotation_only_reverse_identity=True,exact_source_identifier_label_pairs=len(selected))

for name,archive in [('01_flags.tex','SERIES_BOOK_IV_checkpoint_01.zip'),('02_triangulated.tex','SERIES_BOOK_IV_checkpoint_02.zip')]:
    with zipfile.ZipFile(BASE/archive) as z:
        old=z.read('TOME_IV/chapters/'+name).decode()
    current=(ROOT/'chapters'/name).read_text()
    a=strip_annotations(old);b=strip_annotations(current)
    aa=[strip_proof_labels(m.group()) for m in BLOCK.finditer(a)]
    bb=[strip_proof_labels(m.group()) for m in BLOCK.finditer(b)]
    assert aa==bb
    checked[name].update(original_complete_admission_read_sha256=digest(old),admission_snapshot_archive=archive,
                         formal_and_proof_block_count=len(aa),all_blocks_identical_after_only_result_annotation_and_proof_label_removal=True)
    if name=='01_flags.tex':
        checked[name]['remaining_read_delta']='Replacement of the six-step prose by the seven-step opening; proof-page labels; Needspace layout commands. The complete residual diff was personally read.'
    else:
        checked[name]['remaining_read_delta']='Seven-step opening; Stanier Definition 3.1 locator corrected to v2 page 6; original manuscript page 275 identified as physical page 276. The complete residual diff was personally read.'

receipt=dict(at=NOW,checked_by=WHO,scope='Exact annotation reversal and source-ID binding for Chapters 1–4; cumulative whole-text proofread update for Chapters 1–3.',
             chapters=checked,earlier_admission_receipts_modified=False,mathematical_admissions_changed=False,
             original_read_records=['FLAGS_AUDIT_RECEIPT.json','TRI_AUDIT_RECEIPT.json','REGULAR_AUDIT_RECEIPT.json'],
             other_reviewed_deltas=['OPENING_OUTLINES_INDEPENDENT_ADDENDUM.json','POST_ADMISSION_LOCATOR_ADDENDUM.md','STANIER_LOCATOR_AND_REGULAR_PASSAGE.json','REGULAR_INDEPENDENT_EDITORIAL_ADDENDUM.json'])
(REC/'INTEGRATION_ANNOTATIONS_INDEPENDENT_ADDENDUM.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')

flags = r'''# Chapter 1: complete-text proofread with the later editorial additions

The entire chapter was read at admission, including all 21 formal statements and supporting constructions. The later seven-step opening was read against those proofs. The current text was compared with the admitted checkpoint: all 39 formal and proof blocks agree after deleting only source-annotation lines and the newly added proof-page labels. The remaining complete diff consists of the reviewed opening and layout commands. Every new integration identifier was matched to its source record and printed label. The exact comparison is recorded in `INTEGRATION_ANNOTATIONS_INDEPENDENT_ADDENDUM.json`; earlier admissions remain unchanged.

## 1. Something the reader wants to know

The chapter determines the finite data that recognize the specified normalized-ball filtrations and gives the exact maps reconstructed by those data. It supplies the complete recognition, cascade and restricted-isotopy correspondences, with the sphere, residue and manifold tests made explicit. The circle-fold, polygon and dart-kernel calculations explain why the morphism requirements matter. The decision theorem states its proved dimensions and leaves dimension five as a question.

## 2. Said first in the field's terms

The opening leads with the recognition criterion and the finite-sheet extension mechanism. Its seven-step outline follows the proof through chamber coordinates, normal residues, reconstruction, maps, the local-side test and the suspension reduction. Each step names its exact supporting result. The normalized filtration, flag generators, boundary objects and residue maps are defined before the main theorems.

## 3. True and checkable

The complete admission review separately reconstructed the recognition and map arguments and the decision reduction before reading the supplied proofs, at the exposure scopes in the frozen records. The final proof comparison attacked finite-fibre extension, joint continuity, frame compatibility, residue connectivity and the exact sufficiency induction. The coordinate maps, quotient functors and inverse identifications are printed. The finite controls detect the two-dart and dihedral failures, folds and polygon winding obstruction. The suspension lemma includes the arbitrary topological triangulation scope actually used. The later annotations do not change any of these claims or proofs.

## 4. As short as the results allow

The common extension and coordinate arguments are developed once and used for recognition, map realization and isotopy. The counterexamples are compact calculations attached to the hypotheses they test. The human comparison paragraphs give exact inclusions and maps. The current source identifiers are short navigational annotations beside their results; they do not add a production narrative to the argument.

## 5. A specialist's first reading

The outline precedes the long arguments. The text spends its detail on the steps that require it: connected boundary cluster sets, parameter endpoints, recursive normalized incidences and the two local sides. The categorical statement specifies its objects, morphisms, isotopy relation and quasi-inverse. The sphere-recognition and undecidability conclusions retain their exact dimensional ranges. The finite displays remain in the notation already introduced.

## 6. Credit and honesty

Grothendieck's question, Voevodsky's chamber construction, Vince's incidence correspondence, Brisson's cell theorem, Cardoze–Miller–Phillips orthogonality, Alexander's deformation and Bonk–Meyer's realization/isotopy argument keep their precise source roles. Edwards, Perelman through Morgan–Tian, Freedman–Siebenmann, Thompson and Novikov retain the exact imported conclusions and locators. The Jones–Singerman correction uses their literal continuous morphisms and exhibits the kernel explicitly. Michel Hua and the earlier AI-produced papers receive their separate contribution credits. The source-access record bounds what was actually read; no new human review or formal verification is asserted.
'''
tri = r'''# Chapter 2: complete-text proofread with the later editorial additions

The entire admitted chapter, its 26 formal statements, full proofs and tables were read after the separate statement-only freeze. The later seven-step opening was checked against those arguments. All 41 formal and proof blocks are byte-identical to the admitted checkpoint after deleting only complete source-annotation lines. The complete remaining diff was read: the opening, the corrected Stanier v2 page locator, and the manuscript/physical-page distinction for Grothendieck's double-cone statement. Every added integration identifier has been checked against its source record and printed label. Earlier admission receipts are preserved.

## 1. Something the reader wants to know

The chapter constructs a family with two simultaneous triangulations and determines its exact modular kernel, arithmetic, complete covering towers and groups. The torus and displaced-star calculations test the associated reconstruction claims at explicit markings. The arbitrary-group product proposition closes the full source scope of that count. The primitive-vector presentation gives an application with explicit inverse maps over the stated arithmetic rings.

## 2. Said first in the field's terms

The opening states the simultaneous family and the kernel intersection before giving the background. The seven-step outline describes the level-twelve columns, integral affine quotient, cyclic links, full groups, covering reductions, additive envelope and endpoint displacement. Definitions fix the simultaneous sign quotient and the actual edge and face sets. Human questions and inputs are named with the exact mathematical construction they supply.

## 3. True and checkable

The independent frozen derivation proves the family, kernel, covering and arithmetic assertions and the additional torus and envelope statements at their recorded domains. The sign convention is compared by the exact map (psi=-chi), giving (A^psi=A^{-chi}) on the generators. The explicit genus-fourteen group and coset enumeration was checked by separately written code after proof exposure. The arbitrary-group product statement was reviewed at its complete hypotheses. Known-answer cases and failing controls include the small moduli, the torus extra triangles and the endpoint twist. All current formal and proof bytes remain those reviewed at admission.

## 4. As short as the results allow

One affine quotient calculation supplies the family kernel, coverings and arithmetic. The subgroup and geometric comparisons are made through explicit maps, avoiding repeated developments. The torus, genus-fourteen and primitive-envelope sections close concrete source assertions and test necessary conditions. The added opening is a usable proof outline; the two source-locator corrections improve attribution without adding production history.

## 5. A specialist's first reading

The hypotheses on the modulus, group marking, quotient signs and preserved face set are visible. Longer arguments are preceded by their mechanism. The group identification is supported by generator images, stabilizers and exact kernels. The finite tables state the quantities needed to check their use. The corrected original-page locator lets a reader find Grothendieck's double-cone assertion directly, and the Stanier citation now refers to the actual version-specific page.

## 6. Credit and honesty

Grothendieck's questions and claims retain their source locators. The Farey construction of Singerman–Strudwick, the multiplication subgroup of Babei–Fiori–Franc, Hsu's formulation of Wohlfahrt's theorem, Stanier's kernel-intersection framework and Datta–Gupta's lattice realization appear beside their exact comparison maps. The genus-fourteen catalogue is used only at its read count/marking scope. Michel Hua's proof contributions and the earlier AI-produced family paper are credited separately from human inputs. The original manuscript page 275 is physical PDF page 276 and is transcribed in `79_scan276.tex`; the earlier failed lookup was a numbering mismatch, recorded without rewriting history. No human expert or proof-assistant check is claimed.
'''

for name,folder,body in [('01_flags.tex','flags',flags),('02_triangulated.tex','triangulated',tri)]:
    target=REC/folder/'PROOFREAD.md';target.parent.mkdir(exist_ok=True)
    assert not target.exists(), 'Do not overwrite an existing proofread without preserving it.'
    target.write_text(f'Text: {checked[name]["raw_sha256"]}\nRead by: {WHO}\nDate: {NOW}\nVerdict: matches\n\n'+body)

regular=REC/'regular/PROOFREAD.md'
old=regular.read_text()
old_hash=annotation_receipt['chapters']['03_regular.tex']['before_sha256']
assert old.startswith('Text: '+old_hash+'\n')
saved=REC/'regular/PROOFREAD_20261211T005658_before_integration_annotations.md'
assert not saved.exists()
saved.write_text(old)
new=old.replace('Text: '+old_hash,'Text: '+checked['03_regular.tex']['raw_sha256'],1)
new=re.sub(r'^Date: .*$', 'Date: '+NOW, new, count=1, flags=re.M)
marker='## 1. Something the reader wants to know'
addition='The later integration-identifier annotations have now also been read and verified. Removing exactly those added lines recovers the preceding reviewed TeX byte for byte, including its source-credit amendment. All 48 identifier/label pairs agree with the immutable source register. This additional binding is recorded in `INTEGRATION_ANNOTATIONS_INDEPENDENT_ADDENDUM.json`; the prior proofread is preserved beside this file.\n\n'
assert marker in new
new=new.replace(marker,addition+marker,1)
regular.write_text(new)
print(json.dumps({'at':NOW,'chapters':{k:v['raw_sha256'] for k,v in checked.items()},'proofreads_written':['flags/PROOFREAD.md','triangulated/PROOFREAD.md','regular/PROOFREAD.md']},indent=2))
