#!/usr/bin/env python3
"""Additive clarification of six frozen Picard human-access proposals.

No original proposal, source, proof, history, central register or verdict is edited.
The supplied mathematical statements and proofs are identified by their old hashes.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import os

ROOT = Path(__file__).resolve().parents[3]
B = ROOT / 'SERIES_BOOK_I/TOME_I_B'
R = B / 'records'
PREFIX = 'HUMAN_PICARD_01_PROOF_SCOPE_QUALIFICATION_01'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p): return str(p.relative_to(ROOT))
def now(): return datetime.now(timezone.utc).isoformat()
def read(p): return json.loads(p.read_text())
def bind(p): return {'path': rel(p), 'sha256': sha(p), 'bytes': p.stat().st_size}
def new(p, value):
    raw = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=False, indent=2)+'\n').encode()
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o444)
    with os.fdopen(fd, 'wb') as f: f.write(raw)
    return bind(p)

COMMON_IMPORTS = [
    {'name': 'Finite Cohen normalization', 'scope': r'For a complete Noetherian local domain \(R\), a complete regular local subring \(C\subset R\) with the same residue field and \(R\) finite over \(C\).',
     'locator': 'EGA, 0_IV, Theorem 19.8.8(ii), original PDF 110–112, printed 111–113.',
     'inspected': 'The entire printed theorem and proof were read in the original text; PDF 111–112 were also visually checked. Surrounding 19.8.2–19.8.7 were read at PDF 109–110.',
     'recursive_boundary': 'Earlier Cohen-lifting, dimension and topological finite-generation theorems cited inside this proof were not all recursively reread.'},
    {'name': 'Formal power-series zero sets', 'scope': r'The zero set of nonzero \(f\in V[[T_1,\ldots,T_r]]\) on \(\mathfrak m_V^r\), for a genuine complete discrete valuation ring \(V\), is closed and nowhere dense.',
     'locator': 'Grothendieck, cote 100, original PDF 039, lower half.',
     'inspected': 'The manuscript asserts that this is immediate; it does not print the multivariable argument. The one-variable human proofs in Butler and Conrad were separately read for the forthcoming source supplement.',
     'recursive_boundary': 'Butler treats a complete nonarchimedean field and credits Cassels; Conrad treats the narrower rational-adic field. Their application to a translated and scaled formal series and induction in the number of variables are additional explanatory steps, not text printed in this manuscript.'},
    {'name': 'Baire category theorem', 'scope': r'The complete metric space \(\mathfrak m_V^r\) is not a countable union of closed nowhere dense subsets.',
     'locator': 'The category argument used by the handwritten section-space construction, cote 100, PDF 039.',
     'inspected': 'The manuscript route and the supplied local uses were read. No separate original proof of the Baire category theorem was inspected in this bounded audit.',
     'recursive_boundary': 'This is an explicitly named standard import, not an inspected original proof receipt.'},
]

CASES = [
    ('thm-p05b-curve-algebraization', 'a', [31,33,35,37,39],
     'Human theorem stated at the three-condition scope; a substantial handwritten route is present, but the whole supplied proof is not thereby independently checked.',
     r'The manuscript states algebraization, algebraization after a proper surjective cover, and the normalized one-dimensional curve test. It discusses the easy direction and curve descent, constructs countable polarization loci, then uses finite covering, reduced components and a nilpotent step.',
     r'The supplied equivalence between algebraization and the proper-cover condition explicitly imports the earlier AI ProperDescent proposition. That imported proof was not read in this audit. The manuscript route does not constitute a newly verified proof of arbitrary proper-cover descent. Its nilpotent argument is sketched, and canceled passages are excluded.',
     'Access tier (a) is recommended because the exact human theorem is openly stated, under Human provenance first, points 3 and 5. No current mathematical verdict follows.'),
    ('prop-p05b-closed-algebraicity', 'a', [4,21],
     'Exact universal closed-locus assertion with a characteristic qualification; sketch and references, not a complete printed proof at this scope.',
     r'The original notes state the universal closed subscheme representing algebraicity of the full \(p\)-divisible homomorphism and the characteristic-\(p\) neighborhood assertion. PDF 004 points to the published Proposition 1.2 by analogy; PDF 021 contains the universal formulation and brief supporting notes.',
     r'The published 1966 Proposition 1.2 is a different global criterion and cannot replace a proof of the universal closed subscheme for every test scheme. The supplied proof adds bounded-degree and Hilbert arguments and imports local algebraicity and specialization from earlier AI ProperDescent work, not reread here.',
     'Access tier (a) is recommended for the human statement. Its absent full manuscript proof remains explicit; no current mathematical verdict follows.'),
    ('lem-p05b-countable-closed-cover', 'a', [37,39],
     'Original human proposition with a compressed proof route at the exact complete-local scope.',
     r'The manuscript reduces to a complete local domain, uses a finite map from a formal power-series base, and considers sections parametrized by \(\mathfrak m_V^r\). Avoiding countably many closed nowhere dense zero sets produces a one-dimensional point outside all proper closed loci. Contraposition and the finite irreducible components give the finite-cover conclusion.',
     r'The original route imports finite Cohen normalization and Baire category, and calls the zero-set fact immediate. EGA 0_IV 19.8.8(ii) and its proof have now been inspected. In equal characteristic and positive dimension, writing \(k[[x_0,\ldots,x_r]]=k[[x_0]][[x_1,\ldots,x_r]]\) supplies a genuine complete discrete valuation ring; dimension zero is a separate trivial case. The displayed manuscript route is not the same text as the supplied proof.',
     'Access tier (a) is recommended, with the standard imports and their inspection status listed explicitly. This is source-aware proof-route comparison, not an independent proof credit.'),
    ('cor-p05b-paraabelian-curves', 'a', [43],
     'Human extension asserted in the top note; no full proof of the torsor-to-scheme descent is printed there.',
     r'The top note extends the abelian closed-fibre conclusion to the principal-homogeneous-space form, without requiring a chosen origin. This is the human statement used for the supplied para-abelian curve criterion.',
     r'The target adds a temporary origin after finite étale extension, Laurent–Schröer group structure, formal Hom comparison and scheme effectivity. These human components have their separate receipts, while the curve criterion still imports the earlier AI proper-descent argument. The lower canceled or provisional descent remarks on PDF 043 are not evidence of a completed theorem.',
     'Access tier (a) is recommended for the openly stated human extension; the current supplied argument is not independently accepted.'),
    ('prop-p10-components', 'd', [35,37],
     'A reduced-base component lemma is stated, with a gluing sketch. This does not exactly cover the target’s unrestricted nonreduced base.',
     r'The component lemma on PDF 035 expressly assumes that \(S\) is reduced. The supplied proposition instead permits a general complete Noetherian local \(R\), and its proper formal scheme need not be flat. The following nilpotent lemma has marginal proper/smooth wording and a deformation argument on PDF 037; it is not a clearly stated general nonflat nilpotent-thickening theorem at the target scope.',
     r'The supplied argument adds nilpotent restoration and, even over a reduced base split by \(I\cap J=0\), restores the possibly nonzero square-zero kernel \(I\mathcal O\cap J\mathcal O\) lost by closed gluing. That exact joining step is absent from the manuscript sketch. Separate human GAGA, pushout and deformation inputs are credited, without a new correctness verdict on their assembly.',
     'Recommend (d) for the complete target because the exact scope is assembled from the reduced-base statement and additional nilpotent/nonflat steps. Preserve the old frozen (a) as an unapproved historical proposal; the change is a scope correction, not a time-based downgrade.'),
    ('lem-p10-countable-cover', 'a', [37,39],
     'The same human proposition and original proof route cover this second exact occurrence.',
     r'The target again concerns a countable closed family over a complete Noetherian local base whose union contains every point with closure of dimension at most one. The manuscript proposition at PDF 037 and the avoidance route at PDF 039 supply the human whole-statement credit.',
     r'The supplied paper 10 proof uses an alternative induction by height-one prime avoidance inside a complete maximal ideal. It is not falsely described as the finite-Cohen-normalization text of the manuscript. The two raw statement hashes and proof hashes remain distinct; their shared human method is a provenance grouping only.',
     'Access tier (a) is recommended. The common manuscript imports are explicitly listed; no independent mathematical acceptance is added.'),
]

def build():
    oldpath=R/'HUMAN_PICARD_01_ENTRY_MAP.json'; old=read(oldpath)
    assert sha(oldpath)=='fa1ee2a1a1d951a3d53acd0db9ac196e3eceec79b319cd8cf8c3560434b0d0ad'
    bylabel={e['case_key']:e for e in old['entries']}
    moment=now(); rows=[]
    for label,tier,pages,kind,route,gaps,reason in CASES:
        e=bylabel[label]
        assert e['whole_entry_tier_proposed']=='a'
        rows.append({'row_id':e['row_id'],'statement_label':label,
            'raw_statement_sha256':e['raw_text_sha256'],'whole_file_sha256':e['whole_file_sha256'],
            'source_locators':e['source_locators'],'proof_bindings':e['proof_bindings'],
            'frozen_original_proposed_tier':'a','operative_tier_recommendation':tier,
            'whole_human_statement_exact_scope':tier=='a',
            'original_pdf_pages_revisited':pages,'human_proof_form':kind,
            'human_route_and_scope_latex':route,'unfilled_or_uninspected_steps_latex':gaps,
            'recommendation_reason':reason,
            'standard_imports':COMMON_IMPORTS if 'countable' in label else [],
            'root_approval':False,'independent_reconstruction':False,
            'mathematical_status':'review unfinished; no new verdict','printed':False})
    archive=ROOT/'work/tome_b_picard_provenance/primary/Groth_Archive_cote100.pdf'
    ega=ROOT/'work/ega_lifting_review/EGA_IV1.pdf'
    images=[ROOT/f'work/tome_b_picard_provenance/visual/Groth_Archive_cote100_pdf{n:03d}.png' for n in [4,21,31,33,35,37,39,41,43]]
    images += [ROOT/f'work/tome_b_picard_provenance/visual/EGA_IV1_pdf{n:03d}.png' for n in [111,112]]
    images += [ROOT/'work/tome_b_picard_provenance/visual/Groth_cote100_pdf035_lower_detail.png', ROOT/'work/tome_b_picard_provenance/visual/Groth_cote100_pdf035_main_detail.png']
    source_readings=[
      {**bind(archive),'primary_url':'https://grothendieck.umontpellier.fr/100.pdf','actual_visual_read_pdf_pages':[4,21,31,33,35,37,39,41,43],
       'canceled_passages_used_as_theorems':False,'complete_whole_manuscript_read':False},
      {**bind(ega),'primary_url':'https://www.numdam.org/item/PMIHES_1964__20__5_0.pdf','actual_text_read_pdf_pages':[109,110,111,112],
       'actual_visual_read_pdf_pages':[111,112],'exact_locator':'0_IV 19.8.8 and complete proof; PDF 110–112, printed 111–113. Surrounding 19.8.2–19.8.7 at PDF 109–110.',
       'capture_reused_without_source_copy':True,'recursive_all_references_read':False},
    ]
    obj={'packet':PREFIX,'recorded_at_utc':moment,'reader':WHO,
         'purpose':'Additive proof-form and exact-scope qualification; original proposal bytes retained.',
         'governing_user_rule':{'path':'upload/12_SERIES_BOOK_I_PROMPT.md','sha256':sha(ROOT/'upload/12_SERIES_BOOK_I_PROMPT.md'),
          'locator':'Human provenance first, points 3 and 5, lines 345 and 352.',
          'application':'A human text openly stating the exact result is tier (a) even without a printed proof. Assertion-only access never supplies a current mathematical verdict. Tier (d) remains appropriate when the exact target scope is assembled rather than stated in one inspected human source.'},
         'base_entry_map':bind(oldpath),'base_freeze':bind(R/'HUMAN_PICARD_01_FREEZE.json'),
         'reading_confirmed_as_of_utc':moment,
         'clock_boundary':'This is an actual confirmation clock; no start or end times are invented for the individual readings.',
         'entries':rows,'sources':source_readings,'visual_artifact_bindings':[bind(p) for p in images],
         'latex_check':{'parsed_double_backslashes_in_old_checked_scope_latex':sum('\\\\' in e['checked_scope_latex'] for e in old['entries']),
          'presentation_transformation_applied':False,'explanation':'Parsed strings contain single LaTeX delimiters. JSON transport escaping is not an extra mathematical backslash.'},
         'counts':{'qualified_exact_occurrences':6,'operative_tier_a_recommendations':5,'operative_tier_d_recommendations':1,
                   'approvals_added':0,'mathematical_verdicts_added':0,'independent_credits_added':0,'printed_statements':0},
         'whole_volume_human_phase_complete':False,'central_status_mutations':0,'original_files_modified':0}
    outputs=[new(R/(PREFIX+'.json'),obj)]
    text=['# Picard: human access, proof form and exact scope','',f'Recorded at {moment}. Reader: {WHO}.','',
          'This additive note preserves all six original proposed labels and all raw statement/proof hashes. Under the user’s explicit human-provenance rule, an openly stated human result retains access tier (a) even when its proof is omitted. The present note supplies no mathematical verdict or independent credit.','',
          '| Exact occurrence | Operative recommendation | Proof form |','|---|---|---|']
    text.extend(f"| `{e['row_id']}` | ({e['operative_tier_recommendation']}) | {e['human_proof_form']} |" for e in rows)
    for e in rows:
        text.extend(['',f"## {e['statement_label']}",'',e['human_route_and_scope_latex'],'',e['unfilled_or_uninspected_steps_latex'],'',e['recommendation_reason']])
    text.extend(['','## Common imports for the two countable-cover occurrences',''])
    for item in COMMON_IMPORTS:
        text.extend([f"### {item['name']}",'',item['scope']+' '+item['locator'],'',item['inspected'],'',item['recursive_boundary'],''])
    text.extend(['## Reading and preservation bounds','',
       'The original cote 100 pages 004, 021, 031, 033, 035, 037, 039, 041 and 043 were visually reread; the two component-lemma details on page 035 were enlarged for inspection. EGA PDF 109–112 was read in text, with PDF 111–112 also visually checked. Source and image hashes, the original raw target hashes and the real confirmation clock are in the adjoining JSON. No canceled passage is used as a theorem.','',
       'No central register, original proof, receipt, inventory, report or approval is changed. The whole Picard volume human phase remains unfinished. No presentation correction was applied: parsed LaTeX delimiters in the old packet contain single backslashes.',''])
    outputs.append(new(R/(PREFIX+'.md'),('\n'.join(text)).encode()))
    freeze={'packet':PREFIX,'frozen_at_utc':now(),'outputs':outputs,'code':bind(Path(__file__)),
            'inherited_immutable_inputs':[bind(oldpath),bind(R/'HUMAN_PICARD_01_FREEZE.json')],
            'source_bindings':[bind(archive),bind(ega)],'counts':obj['counts'],
            'verify_command':'python SERIES_BOOK_I/TOME_I_B/code/picard_human_proof_scope_qualification_01.py --verify-frozen'}
    out=new(R/(PREFIX+'_FREEZE.json'),freeze);os.chmod(Path(__file__),0o444)
    print(json.dumps({'freeze':out,'outputs':outputs,'counts':obj['counts']},ensure_ascii=False,indent=2))

def verify():
    p=R/(PREFIX+'_FREEZE.json');f=read(p)
    for b in f['outputs']+[f['code']]+f['inherited_immutable_inputs']+f['source_bindings']:
        assert sha(ROOT/b['path'])==b['sha256'],b['path']
    d=read(R/(PREFIX+'.json'))
    assert len(d['entries'])==6 and not d['central_status_mutations']
    assert d['latex_check']['parsed_double_backslashes_in_old_checked_scope_latex']==0
    for e in d['entries']:
        assert not e['root_approval'] and not e['independent_reconstruction'] and not e['printed']
    print(json.dumps({'verified_at_utc':now(),'freeze_sha256':sha(p),'counts':d['counts'],'mutations':0},indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--verify-frozen',action='store_true');args=parser.parse_args()
    verify() if args.verify_frozen else build()
