#!/usr/bin/env python3
"""Prepare and freeze one bounded provenance packet; never update a registry.

Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A;
/root/power_series_isolated. Source placement, not a mathematical review.
"""
from pathlib import Path
import csv
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

B = Path('/workspace/scratch/318630248380')
T = B / 'SERIES_BOOK_I/TOME_I_A'
R = T / 'records'
W = B / 'work/provenance_monodromy_variants_01'
D = W / 'packet_draft'
P = 'HUMAN_MONODROMY_VARIANTS_01'
CREDIT = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/power_series_isolated'

def now():
    return datetime.now(timezone.utc).isoformat()

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def js(p):
    return json.loads(Path(p).read_text())

def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')

def table(p, rows, fields):
    with Path(p).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        out.writeheader()
        out.writerows(rows)

# Each entry describes the whole available formulation. A candidate tier on a
# held entry is explicitly not an approved placement.
CONFIG = {
'C-SA13-143': ('a', ['GROTH34_8','ILLUSIE1994_11_15','STACKS09EE'],
 r'\(1\to I\to G_K\to G_k\to1\), with the strict-henselian fraction-field identification.',
 'Grothendieck, cote 34 scan 8; Illusie1994 §1.1, printed p.11.',
 'Illusie states the absolute exact sequence; the manuscript also identifies the strict-henselian fraction field. Stacks09EE is a finite-extension wild/tame component, not an exact citation for the whole absolute sequence.'),
'C-SA13-144': ('a', ['GROTH34_9','ILLUSIE1994_11_15','STACKS09EE'],
 r'\(P\) is pro-\(p\), and \(I/P\simeq\prod_{\ell\ne p}\mathbf Z_\ell(1)\).',
 'Grothendieck, cote 34 scan 9; Illusie1994 §1.1, printed p.11.',
 r'The manuscript change from “toute” to “parfois” remains an authorial revision. Arbitrary representations of \(I\) and representations of \(G_K\) remain distinct. Stacks09EE supplies the finite-extension component.'),
'C-SA13-182': ('a', ['GROTH34_31','ILLUSIE1994_11_15'],
 r'The cyclotomic-infinity hypothesis implies quasi-unipotence on \(I\) for a representation of the whole \(G_K\).',
 'Grothendieck, cote 34 scan 31 Proposition 6.2; Illusie1994 Theorem 1.2, printed p.12.',
 'The hypothesis concerning all finite residue-field extensions is retained. The Serre–Tate1968 Appendix credit is preserved as the source Illusie cites; that appendix was not independently opened here.'),
'C-SA13-183': ('a', ['GROTH34_31','ILLUSIE1994_11_15','MILNECM_613'],
 r'Under the preceding residue-field hypothesis, an essentially abelian representation of \(G_K\) has finite inertia image.',
 'Grothendieck, cote 34 scan 31 Corollary 6.3; Illusie1994 §§1.2,1.5 as mechanism.',
 r'The manuscript states the whole corollary. Illusie gives the conjugacy mechanism for \(N\). MilneCM Corollary 6.13 is the narrower abelian-variety case over a finite residue field, not the whole representation-theoretic assertion.'),
'C-SA13-184': ('a', ['GROTH34_34','GROTH34_35','ILLUSIE1994_11_15'],
 r'Geometric quasi-unipotence for \(H^i\) and \(H_c^i\) of separated finite-type schemes over the henselian fraction field.',
 'Grothendieck, cote 34 scans34–35 Conjecture 7.1; Illusie1994 §§1.3–1.4, printed p.12.',
 'The manuscript is conjectural; Illusie states the later theorem. These are historical variants, not a retroactive alteration of the manuscript. The incomplete historical-locator tail keeps whole-entry approval on hold.'),
'C-SA13-193': ('a', ['GROTH34_46','MILNELEC_241','ILLUSIE1994_11_15'],
 r'\(H^i\simeq(H_c^{2n-i})^\vee(-n)\), with the inertia-compatible twist for \(\ell\ne p\).',
 'Grothendieck, cote 34 scan 46 §9.1; Milne, Lectures on Étale Cohomology Theorem 24.1, printed pp.144–145.',
 r'The complementary degree \(2n-i\) is explicitly inserted in the manuscript formula. Its final same-degree prose is preserved as a reading/normalization warning, not silently quoted as a theorem in that literal form.'),
'C-SA13-197': ('a', ['GROTH34_50'],
 r'Finite normalization descent has an \(H^1\) term from the cosimplicial \(H^0\) system, followed by the kernel on the normalized double overlap; the correction has finite Galois image.',
 'Grothendieck, cote 34 scan 50 §9.7: displayed exact sequence, marginal subquotient explanation, and preceding degree-zero observation.',
 r'The inspected passage states the exact sequence and explains its finite-image correction through \(H^0\). The broad SGA4 descent-family lead is preserved without inventing a precise uninspected theorem locator. Illusie1.4 is contextual only.'),
'C-SA13-198': ('d', ['GROTH34_51','GROTH34_75','GROTH34_76','GROTH34_77','GROTH34_78','GROTH34_81','GROTH34_82','SGA7I_35_37_REREAD'],
 r'The \(H^1\) reduction through normalization, a generic curve, and a valuation with the required inertia image.',
 'Grothendieck, cote 34 scan 51 unfinished Proposition 9.8 and scans75–78,81–82; SGA7 I, Exposé I Theorem 3.5 as curve endpoint.',
 'The whole repaired chain is assembled from separate passages. The generic parameter extension may be transcendental. No unrestricted valuation claim, geometric compatibility, or newly repaired proof is approved in this packet; C-SA13-227 remains excluded.'),
'C-SA13-213': ('a', ['GROTH34_67','SGA7IX_512_515_REREAD'],
 r'For \(\ell\ne p\), potential good reduction, finite inertia image, and rational inertia semisimplicity are equivalent.',
 'Grothendieck, cote 34 scan 67; SGA7 I, Exposé IX Proposition 5.14(a), printed p.390, proof pp.390–391.',
 'The published exact locator is 5.14(a), rather than only the inherited 5.12–5.13 source family. Preserve the latter as Barsotti–Tate context and the Serre–Tate Theorem2 lead as not independently read.'),
'C-SA13-214': ('d', ['GROTH34_67','SGA7IX_512_515_REREAD','KATZ1981_21','KATZ1981_21_CONSTRUCTION','BC2009_836_837'],
 r'Good reduction need not give semisimple \(p\)-adic inertia; the inherited construction specifies \(q=1+5\) over \(W(\overline{\mathbf F}_5)\).',
 'SGA7 I, Exposé IX Proposition 5.14(b) and proof, pp.390–391; Katz1981 Theorem 2.1, pp.148–153; Brinon–Conrad2009 Theorem 8.3.6 and Remark 8.3.7, pp.120–121.',
 r'Published counterexample existence is tier(a); the exact \(q=1+5\) construction is a separate reviewer assembly. Katz supplies deformation and extension coordinates. The Brinon–Conrad examples are over \(\mathbf Q_p\), not the exact large residue-field trait. Algebraization and the exact Kummer/logarithm calculation are not newly verified here.'),
'C-SA13-215': ('a', ['GROTH34_67','GROTH34_68','SGA7IX_512_515_REREAD','BC2009_7113'],
 r'Semisimple \(p\)-adic inertia suffices for potential good reduction, with the mixed-characteristic hypothesis inherited from \(p\ne\operatorname{char}K\).',
 'SGA7 I, Exposé IX Proposition 5.14(b) and Corollary 5.15, printed pp.390–392; manuscript cote 34 scans67–68.',
 'The earlier tentative formulation and the revised affirmative statement are bound separately. Brinon–Conrad7.1.13 is an integral Barsotti–Tate criterion, not itself the semisimplicity criterion.'),
'C-SA13-223': ('a', ['GROTH34_75','GROTH34_76','GROTH34_77','GROTH34_78'],
 r'A generic complete-intersection curve over the parameter function field yields the stated surjections on geometric and arithmetic fundamental groups.',
 'Grothendieck, cote 34 scans75–78, especially Lemma 3.2, its diagram, finite-cover Bertini argument, and §3.3.',
 'The parameter extension is not replaced by a finite extension. Geometric normality, connectedness, and compatible base points remain part of the exact formulation. The broad SGA1/Milne source-family pointers are not promoted to a newly inspected identical theorem.'),
'C-SA13-224': ('a', ['GROTH34_78','SGA7II_INTRO_231'],
 r'The maximal prime-to-\(p\) quotient of \(\pi_1\) of a connected finite-type scheme over a separably closed field is topologically finitely generated.',
 'Grothendieck, cote 34 scan 78 Remark 3.4, with its reduction argument.',
 'The inherited SGA7II pointer is sharpened to SGA7 I, Exposé II by Michèle Raynaud, introduction and Theorem 2.3.1, pp.25–28. Its finite-presentation theorem carries surface/resolution hypotheses and is contextual, not the unrestricted target statement.'),
'C-SA13-228': ('a', ['GROTH34_81','GROTH34_82','GROTH34_101','SGA7I_35_37_REREAD'],
 r'The draft bounds \(2\) and \(3\) for \(H^1\), and the published general bound \(2\), remain separate variants.',
 'Grothendieck, cote 34 scans81–82 and101; SGA7 I, Exposé I Theorem 3.5 and Remarks3.6–3.7, printed pp.12–13.',
 r'The merged alias C-SA13-823 and occurrence_statuses are retained. Remark 3.7 is an explicit human statement for all finite-type \(H^1\), although no proof is printed there. The unresolved \(H^2\)/\(H^1\) reading warning is not erased or treated as covered by that statement.'),
'SA13-219': ('d', ['GROTH34_46','GROTH34_50','GROTH34_51','GROTH34_75','GROTH34_76','GROTH34_77','GROTH34_78','GROTH34_81','GROTH34_82','SGA7I_35_37_REREAD'],
 r'The compound descent and generic-curve reduction for \(H^1\), including the required inertia-image condition and distinct nilpotence variants.',
 'Grothendieck, cote 34 scans46–51,75–78,81–82; published curve endpoint in SGA7 I, Exposé I3.5–3.7.',
 'The linked claims remain distinct occurrences. Existing C-SA13-227 adjudication is context only and is not copied into the other claims. The full compound repaired argument is not stated as one theorem in the inspected sources.'),
'SA13-224': ('d', ['GROTH34_67','GROTH34_68','SGA7IX_512_515_REREAD','KATZ1981_21','KATZ1981_21_CONSTRUCTION','BC2009_836_837','BC2009_7113'],
 r'Potential good reduction and inertia semisimplicity, with the \(\ell\ne p\) equivalence, the \(\ell=p\) sufficiency/nonnecessity distinction, and the explicit \(q=1+5\) reconstruction.',
 'SGA7 I, Exposé IX5.14(a,b) and 5.15, pp.390–392; Katz1981 Theorem 2.1 and extension construction, pp.148–153; manuscript scans67–68.',
 r'The published criteria and counterexample existence are human results. The specified \(q=1+5\) example is inherited reviewer assembly; no inspected human text was found stating that complete construction. Its proof, algebraization step, and Kummer/logarithm calculation remain attributed to the inherited reconstruction, without a new mathematical verdict.'),
'SA13-484': ('a', ['GROTH34_47','GROTH34_48','GROTH34_49','GROTH34_50','GROTH34_98','GROTH34_99','GROTH34_100','GROTH34_101','SGA7I_38','ILLUSIE1994_211_214_REREAD'],
 r'The conditional passage from resolution, normal crossings, and purity to monodromy, compact support, and the stated low-degree cases.',
 'Grothendieck, cote 34 scans47–50 and98–101; SGA7 I, Exposé I Remark 3.8, printed p.13; Illusie1994 §§2.1.1–2.1.4, pp.14–16, for the complex geometric mechanism.',
 'The manuscript states the conditional route. Its characteristic distinction and low-degree cases remain visible. The inherited later-alterations comment is contextual and not evidence that unrestricted resolution is proved; no alterations theorem was inspected for that comment.'),
}

FORMULATION_FIELDS = {'his_statement','his_words','modern_statement','statement','reconstruction','literature_fate','present_status','fate','page_status','status_on_pages','source_status','occurrence_statuses','aliases','additional_computation_audits','our_results'}

def formulations(obj, path=''):
    for k, v in obj.items():
        q = f'{path}.{k}' if path else k
        if k in FORMULATION_FIELDS and v not in ('', [], None):
            yield q, v
        elif isinstance(v, dict):
            yield from formulations(v, q)

def source_catalog():
    return [
      {'key':'GROTH34','author':'Alexander Grothendieck, as attributed by the supplied manuscript transcription','work':'Montpellier archive, cote 34','access_tier':'a','delivery':'Supplied his_french/34 per-scan TeX; manuscript content through a transcription witness','scope':'The 23 exact scans logged individually. Original manuscript scan images were not collated here. Author wording, deletions, insertions, uncertain readings, and reviewer-normalized statements are different witnesses.'},
      {'key':'ILLUSIE1994','author':'Luc Illusie; exposition explicitly credits Grothendieck for local monodromy','work':'Autour du théorème de monodromie locale, Astérisque223 (1994), pp.9–57','access_tier':'a','url':'https://www.numdam.org/article/AST_1994__223__9_0.pdf','scope':'Local text1–417, original PDF printed pp. 11–16 visually checked; title/introduction read in local extraction. §§1.1–1.5 state the arithmetic/geometric results and logarithm mechanism; §§2.1.1–2.1.4 explain the complex geometric route. The rest of the article was not read as a whole.'},
      {'key':'SGA7I','author':'Pierre Deligne, summarizing Grothendieck’s exposés','work':'SGA7 I, Exposé I','access_tier':'a','url':'https://library.slmath.org/nonmsri/sga/sga/pdf/sga7-1.pdf','scope':'Supplied French source, header1–70; lines420–480, Theorem 3.5, Remarks3.6–3.8 and collateral opening of4. Theorem 3.5 proof read; Remark 3.7 is a stated result without proof. Original PDF not opened in this task.'},
      {'key':'SGA7IX','author':'Alexander Grothendieck; Proposition 5.14 is explicitly credited there as communicated by Jean-Pierre Serre','work':'SGA7 I, Exposé IX','access_tier':'a','url':'https://library.slmath.org/nonmsri/sga/sga/pdf/sga7-1.pdf','scope':'Supplied French source, header1–70; lines1691–1785, definitions5.12, Proposition5.13, Proposition 5.14(a,b), Corollary 5.15 and proofs, pp.386–392. Bibliography[28] checked; Serre’s cited IV A2.4 was not itself opened.'},
      {'key':'SGA7II','author':'Michèle Raynaud; the surface construction is credited in the source to J.-P. Murre','work':'SGA7 I, Exposé II, Propriétés de finitude du groupe fondamental','access_tier':'a','scope':'Lines1–105, printed pp. 25–29, introduction and Theorem 2.3.1 with initial proof reductions. This is Exposé II in volume I; it is not an invented citation to volume II. Finite presentation is kept distinct from the target finite generation.'},
      {'key':'MILNELEC','author':'James S. Milne','work':'Lectures on Étale Cohomology, version2.21 (2013)','access_tier':'a','url':'https://www.jmilne.org/math/CourseNotes/LEC.pdf','scope':'Supplied MilneEC text lines18320–18490, Theorem 24.1 with surrounding discussion. Web PDF header/conventions retrieved. Screenshot tool delivered text placeholders only; direct PDF download returned406. No original-page visual verification claimed.'},
      {'key':'MILNECM','author':'James S. Milne','work':'Complex Multiplication, supplied text','access_tier':'a','scope':'Lines9090–9145, Corollary 6.13 and complete proof. Its hypotheses are narrower than C-SA13-183.'},
      {'key':'KATZ1981','author':'Nicholas M. Katz; Theorem 2.1 credits Serre–Tate deformation theory','work':'Serre–Tate local moduli (1981)','access_tier':'a','url':'https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf','scope':'Supplied text lines780–1255; complete Theorem 2.1 and extension-coordinate construction through parts(1),(2),(4), printed pp. 148–153; beginning only of the symmetry proof. No complete original-page visual collation.'},
      {'key':'BC2009','author':'Olivier Brinon and Brian Conrad','work':'CMI Summer School Notes on p-adic Hodge Theory, preliminary version (2009)','access_tier':'a','url':'https://math.stanford.edu/~conrad/papers/notes.pdf','scope':'Supplied text lines7134–7147 (Theorem7.1.13 and clarification) and8715–8820 (Theorem 8.3.6, Remark 8.3.7, proof opening). Search snippets include Example1.3.3 and Kummer references; these are not complete additional proofs.'},
      {'key':'STACKS09EE','author':'The Stacks Project authors','work':'Lemma15.114.5, tag09EE','access_tier':'a','url':'https://stacks.math.columbia.edu/tag/09EE','scope':'Official web output lines23–64: complete finite-extension lemma statement and first part of proof, not remainder of proof. Used only at this finite-extension scope.'},
      {'key':'SerreTate1968','author':'Jean-Pierre Serre and John Tate','work':'Good reduction of abelian varieties (1968), Theorem2 and Appendix, inherited leads','access_tier':None,'url':'https://annals.math.princeton.edu/1968/88-3/p05','scope':'Catalogue metadata and Illusie’s explicit citation inspected. The named original mathematical passages were not independently opened; preserve their bibliographic credit without assigning tier(b).'},
      {'key':'SERRE1968_IV_A24','author':'Jean-Pierre Serre','work':'Abelian l-adic representations and elliptic curves (1968), IV A2.4','access_tier':None,'scope':'Work title verified in SGA7 IX bibliography[28]; the existence assertion and citation are read in5.14 proof. The cited book passage itself was not opened.'},
      {'key':'SGA4_SGA1_MILNE_FAMILIES','author':'Inherited human source families, retained under their original credits','access_tier':None,'scope':'Broad SGA4 descent and SGA1 generic-hyperplane leads have no precise newly matched theorem here. Supplied catalogue/file discovery and bounded SGA1 string searches were performed; no theorem was inferred from a failed search. Milne sections3,31 and P4_Illusie2021 remain inherited contextual leads, not newly inspected passages.'},
    ]

def prepare():
    D.mkdir(exist_ok=True)
    selected = js(R / f'{P}_SELECTED_RAW_RECORDS.json')['selected_records']
    parsed = js(W / 'parsed_available_records.json')
    byid = {x['row_id']:x for x in parsed}
    assert len(selected) == len(parsed) == len(CONFIG) == 17
    census = js(W / 'final_selected_census.json')
    assert len(census['selected_rows']) == 17
    assert all(not x['whole_entry_tier'] for x in census['selected_rows'])
    rows, bindings, credits = [], [], []
    for src in selected:
        raw = src['record']; rid = raw['row_id']; short = rid.rsplit(':',1)[1]
        rec = byid[rid]; a = rec['complete_available_fields']
        assert hashlib.sha256(raw['raw_text'].encode()).hexdigest() == raw['raw_text_sha256']
        tier, keys, scope, loc, note = CONFIG[short]
        keys = [f'GROTH34_{int(k.rsplit("_",1)[1]):03d}' if k.startswith('GROTH34_') else k for k in keys]
        complete = rec['complete_record']
        row = {'row_id':rid,'printed_statement_id':'','whole_entry_tier':tier if complete else '',
               'candidate_tier_for_available_scope':tier,'placement_status':'eligible for root source-placement review' if complete else 'HOLD: authoritative record tail unavailable',
               'approval_eligible':complete,'checked_scope':scope,'human_source_keys':'; '.join(keys),
               'human_component_tiers':json.dumps({k:'a' for k in keys},ensure_ascii=False),
               'human_exact_locations':loc,'source_relation_and_limits':note,
               'raw_text_sha256':raw['raw_text_sha256'],'available_raw_characters':len(raw['raw_text']),
               'raw_complete':complete,'missing_tail':json.dumps(rec['incomplete_tail'],ensure_ascii=False) if not complete else '',
               'historical_checks':'All visible inherited check/review fields preserved verbatim; imported historical_check_ids empty; exact-token INPUT_CHECKS search returned no linked rows.',
               'whole_statement_search':'Input credits → supplied manuscript/books → supplied human library → bounded official open followups. No whole source found for the specific reviewer assembly where tier(d) is proposed.',
               'original_reader':CREDIT,'new_mathematical_verdict':'none','new_mathematical_check':'none',
               'merged_aliases':json.dumps(a.get('aliases',[]),ensure_ascii=False)}
        rows.append(row)
        for field,value in formulations(a):
            text = value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,sort_keys=True)
            variant_keys=keys
            variant_note=note
            if field.startswith('his_'):
                role='author-wording witness through supplied transcription'
                variant_keys=[k for k in keys if k.startswith('GROTH34_')]
                variant_note='Exact author-wording witness at the inherited manuscript locator; later publications are contextual and do not replace this wording.'
            elif field=='reconstruction': role='inherited reviewer reconstruction; not attributed verbatim to the human author'
            elif field in ('page_status','status_on_pages','present_status','fate','literature_fate') or field.startswith('current_review'): role='historical claim/status; preserved without current verdict propagation'
            else: role='inherited formulation or variant; exact raw value retained'
            bindings.append({'row_id':rid,'printed_statement_id':'','variant_field':field,'variant_role':role,
                'variant_text_verbatim':text,'variant_sha256':hashlib.sha256(text.encode()).hexdigest(),
                'raw_text_sha256':raw['raw_text_sha256'],'human_source_keys':'; '.join(variant_keys),
                'source_relation_and_limits':variant_note,'whole_entry_approval_hold':not complete,'current_math_action':'none'})
        if not complete:
            tail=json.dumps(rec['incomplete_tail'],ensure_ascii=False)
            bindings.append({'row_id':rid,'printed_statement_id':'','variant_field':'UNAVAILABLE_RECORD_TAIL','variant_role':'incomplete source boundary, not a reconstructed value',
                'variant_text_verbatim':tail,'variant_sha256':hashlib.sha256(tail.encode()).hexdigest(),'raw_text_sha256':raw['raw_text_sha256'],
                'human_source_keys':'','source_relation_and_limits':'No absent formulation, locator, actor or credit is inferred. Full provenance approval withheld.',
                'whole_entry_approval_hold':True,'current_math_action':'none'})
        credits.append({'row_id':rid,'printed_statement_id':'','source_cache_jsonl_line':src['source_jsonl_line'],
            'original_import_record_verbatim':raw,'complete_available_raw_fields_verbatim':a,
            'incomplete_tail_verbatim':rec['incomplete_tail'],'record_complete':complete,
            'new_work_credit':CREDIT,'new_work_kind':'human-source placement only',
            'historical_actor_policy':'Keep exact inherited authorship, review_shard, computation_base, source_provenance, index_provenance, origin_review, current_review, aliases and checks. No unnamed historical model, effort, reviewer or expert is invented.',
            'human_expert_review':'No new human expert review recorded; this placement is AI source collation.'})
    eligible=[x for x in rows if x['approval_eligible']]
    assert len(eligible)==9 and sum(x['whole_entry_tier']=='a' for x in eligible)==8 and sum(x['whole_entry_tier']=='d' for x in eligible)==1
    assert sum(not x['raw_complete'] for x in rows)==8
    assert all(x['printed_statement_id']=='' for x in rows)
    assert 'E:DOSSIER_EGA_SGA:C-SA13-227' not in {x['row_id'] for x in rows}
    selection=js(R/f'{P}_SELECTION.json')
    assert selection['exclusions']['overlap']==[]
    assert 'C-SA13-823' in json.dumps(credits,ensure_ascii=False)
    payload={'packet':P,'prepared_utc':now(),'credit':CREDIT,'task_type':'source-aware human provenance placement; not independent proof, referee review or new mathematical test',
      'selected_count':17,'eligible_count':9,'held_count':8,'eligible_tiers':{'a':8,'b':0,'c':0,'d':1},
      'entries':rows,'current_mathematical_progress':0,'whole_entry_approval_authority':'root; this packet proposes placements only'}
    dump(D/f'{P}_ENTRY_MAP.json',payload)
    table(D/f'{P}_ENTRY_MAP.tsv',rows,list(rows[0]))
    table(D/f'{P}_VARIANT_BINDINGS.tsv',bindings,list(bindings[0]))
    dump(D/f'{P}_CREDIT_BINDINGS.json',{'packet':P,'credit':CREDIT,'all_inherited_values_are_verbatim_not_new_math_prose':True,'bindings':credits})
    witnesses=js(W/'input_witnesses.json')
    dump(D/f'{P}_INPUT_WITNESSES.json',{'index_and_cleaned_discovery':witnesses,'historical_check_search':js(W/'input_check_matches.json'),'last_selected_census_read':census})
    reads=js(W/'actual_source_reads.json')
    known_source_keys={x['key'] for x in reads}|{'STACKS09EE'}
    assert all(k in known_source_keys for r in rows for k in r['human_source_keys'].split('; '))
    assert all(sha(x['path'])==x['file_sha256'] for x in reads)
    receipts={'packet':P,'registered_utc':now(),'credit':CREDIT,'source_selection_preceded_new_human_reading':True,
      'source_catalog':source_catalog(),'actual_local_and_visual_reads':reads,
      'earlier_new_task_accesses':[
        {'boundary':'All17 selected raw strings and original index rows read in full as available. Nine end as complete JSON objects after removing the line delimiter comma; eight are exactly4000-character prefixes. Complete reading of a prefix is not reading of the missing record.', 'timing':'Selection frozen05:27:01.813204; post-selection bounded raw rereads and index/clean witness search recorded05:28:49.508465; all available selected statements read before further source mapping.'},
        {'boundary':'Supplied SGA7 I Exposé I and Exposé IX headers, lines1–70 each; exact source titles and author credits.', 'read_interval_utc':['2026-12-10T05:28:49.508465+00:00','2026-12-10T05:29:42.123584+00:00'],'exact_read_time':None},
        {'boundary':'Root VALUATION_INERTIA_ROOT_HUMAN_READING_01.md read in full. Its earlier Illusie reading is attributed to /root, not to this worker. Its original composition time is undated; no mtime substituted.', 'path':str(R/'VALUATION_INERTIA_ROOT_HUMAN_READING_01.md'),'sha256':sha(R/'VALUATION_INERTIA_ROOT_HUMAN_READING_01.md'),'read_interval_utc':['2026-12-10T05:27:01.813204+00:00','2026-12-10T05:29:36.400325+00:00'],'exact_read_time':None},
        {'boundary':'HUMAN_SOURCE_CENSUS.md lines1–125, workflow metadata only; upload/12_SERIES_BOOK_I_PROMPT.md lines270–365, exact human-source access rules. Neither is a new mathematical source.'},
        {'boundary':'Selected CATALOGUE.tsv rows for Illusie1994, SerreTate1968, SGA7I, SGA4, Katz1981, SGA1, SGA7II, BrinonConrad2009, MilneCM, Milne2008, MilneEC and SA12_Milne2013; file-name probes in their supplied directories. Catalogue metadata alone has no mathematical access tier.'}],
      'search_exposure_limits':[
        'Bounded rg searches exposed selected matching lines in Illusie1994, SGA7 I/IX, Katz1981, Brinon–Conrad2009, MilneEC and MilneCM. Some combined search output was truncated; no full chapter is credited from those snippets.',
        'The first combined retrieval of SGA7 IX5.12–5.15, SGA7 I3.5–3.7 and Illusie2.1.1–2.1.4 at05:30:01 was cut by the model context limit. Complete later rereads have separate actual timestamps and supersede that access claim without erasing the failed delivery.',
        'SGA1 source filename probes and exact phrase searches produced no matched mathematical passage. SGA4 supplied library text was discovered but no precise cohomological-descent theorem was read. These remain inherited family leads.',
        'No broad web search or AI/Hexagon result was used. Online source actions opened only exact primary/author URLs after local source inspection.'],
      'web_access':[
        {'url':'https://www.numdam.org/article/AST_1994__223__9_0.pdf','tool_ref':'turn364620079view0','boundary':'Returned text lines0–100 only in initial open; later local original-PDF visual reading is recorded separately.','read_interval_utc':['2026-12-10T05:32:51.680124+00:00','2026-12-10T05:34:28+00:00']},
        {'url':'https://stacks.math.columbia.edu/tag/09EE','tool_ref':'turn364620079view1','boundary':'Returned lines0–64; complete lemma statement23–39, proof only42–64.','read_interval_utc':['2026-12-10T05:32:51.680124+00:00','2026-12-10T05:34:28+00:00']},
        {'url':'https://www.jmilne.org/math/CourseNotes/LEC.pdf','tool_ref':'turn364620079view2','boundary':'Returned text lines0–97: title, bibliography, contents and conventions. Mathematical Theorem 24.1 read in supplied local text.','read_interval_utc':['2026-12-10T05:32:51.680124+00:00','2026-12-10T05:34:28+00:00']},
        {'tool_refs':['turn569454019view0','turn569454019view1','turn569454019view2','turn569454019view3'],'actual_call_utc':'2026-12-10T05:34:28+00:00','boundary':'Screenshot requests for Illusie printed pp. 11–13 and Milne p.144 returned only text placeholders in the available tool payload. Not credited as visual exposure.'}],
      'pdf_downloads':[js(W/'primary_pdf_download.json'),js(W/'milne_pdf_download.json')],
      'external_recovery_worker_boundary':'/root/sources reported documentary searches of PRO_SOURCES/ARCHIVE metadata; one relevant archive exceeded the connector size limit. Public repository metadata discovery continued. No full missing record was supplied before this draft. These are that worker’s accesses, not this worker’s. Any recovery must have a separate receipt.',
      'source_map_is_not_a_proof':True,'new_mathematical_tests':0}
    dump(D/f'{P}_SOURCE_RECEIPTS.json',receipts)
    preserved={str(R/f'{P}_SELECTION.json'):sha(R/f'{P}_SELECTION.json'),str(R/f'{P}_SELECTED_RAW_RECORDS.json'):sha(R/f'{P}_SELECTED_RAW_RECORDS.json'),str(R/f'{P}_SELECTION_RECEIPT.json'):sha(R/f'{P}_SELECTION_RECEIPT.json')}
    assert preserved[str(R/f'{P}_SELECTION.json')]=='b8d43e7fe1b45f6e9348def09aaa9f72ecbf7367c7974bc8e4a5864fcfd21d4d'
    assert preserved[str(R/f'{P}_SELECTED_RAW_RECORDS.json')]=='04f46f13549df2f1a65b6901f02bc4f836e1cff24ff8be454db5681ffa231f45'
    assert preserved[str(R/f'{P}_SELECTION_RECEIPT.json')]=='e74b4074eda5382706883f46d549057b2a1d9ba236e31ccaeed4c29a1915edf4'
    validation={'packet':P,'validated_utc':now(),'credit':CREDIT,'selected_exact_occurrences':17,'unique_exact_occurrences':len({x['row_id'] for x in rows}),
      'eligible_exact_occurrences':9,'eligible_tier_counts':{'a':8,'b':0,'c':0,'d':1},'held_exact_occurrences':8,
      'printed_statement_ids_all_empty':True,'all_available_raw_hashes_match':True,'all_available_formulations_bound':True,'variant_binding_rows':len(bindings),
      'all_inherited_credits_and_checks_retained_verbatim':True,'all_bound_source_keys_resolve':True,'all_read_source_file_hashes_still_match':True,'merged_C_SA13_823_retained_without_extra_occurrence':True,
      'current_selected_census_unplaced_count':17,'current_census_snapshot':census,'NETWORKS_VARIANTS_04_overlap':[],
      'C_SA13_227_excluded':True,'tier_c_used':False,'tier_b_assigned_from_metadata_alone':False,
      'no_entry_provenance_rests_on_AI_material':True,'AI_source_rows_are_witnesses_not_human_sources':True,
      'full_record_approval_blocked_for_every_missing_tail':True,'new_mathematical_check_count':0,'new_mathematical_verdict_count':0,'new_strict_progress':0,
      'central_registry_mutations':0,'uploads':0,'new_archives':0,'prior_selection_hashes_preserved':preserved,
      'remaining_limits':['Eight missing authoritative tails; original dossier not materialized.','No cleaned/integration witness for the17 exact IDs.','Inherited exact reconstruction retains unreviewed algebraization and Kummer/logarithm steps.','Some manuscript readings remain uncertain, especially the degree reading near scan 81.','Broad SGA1/SGA4/Milne sections3,31 and P4_Illusie2021 leads are retained without invented pinpoint verification.']}
    dump(D/f'{P}_VALIDATION.json',validation)
    md = [f'# {P}: exact human-source placement map', '', f'Credit: {CREDIT}.', '',
      f'Prepared: {payload["prepared_utc"]}. **This is source-aware provenance work, not an independent proof or a new mathematical review.**', '',
      '## Result and approval boundary', '',
      'The frozen selection contains 17 exact occurrences. Nine complete imported records are eligible for root source-placement review: eight tier(a), one tier(d). Eight 4000-character prefixes remain held because their missing tails can contain formulations, locators or credits. Candidate source components for held entries do not approve those whole entries. No tier(b) or tier(c) is assigned.', '',
      'The selection, available raw records and selection receipt are preserved unchanged. The supplied original index repeats the same prefixes; no exact-ID cleaned or integration witness was found. Every available raw value, inherited actor/source credit and prior check is carried in CREDIT_BINDINGS; VARIANT_BINDINGS records each formulation and the incomplete boundary. Historical check fields are not current verdicts. Printed statement IDs are empty.', '',
      '## Exact mapping', '',
      '| Exact occurrence | Whole-entry proposal | Human locus | Relation and boundary |',
      '|---|---|---|---|']
    for r in rows:
        proposal=r['whole_entry_tier'] if r['approval_eligible'] else f'HOLD (available-scope candidate {r["candidate_tier_for_available_scope"]})'
        md.append('| '+r['row_id']+' | '+proposal+' | '+r['human_exact_locations'].replace('|','\\|')+' | '+r['source_relation_and_limits'].replace('|','\\|')+' |')
    md += ['', '## Source distinctions retained', '',
      r'1. Grothendieck’s arithmetic theorem concerns representations of \(G_K\) under the cyclotomic hypothesis. The manuscript correction about arbitrary inertia representations remains visible. The whole essentially-abelian corollary is already a human statement in scan 31; it is not labelled new because the supplied reviewer also gives a short reconstruction.', '',
      r'2. SGA7 I, Exposé IX5.14(a) directly states the \(\ell\ne p\) equivalence. Its 5.14(b) states the \(\ell=p\) sufficiency and nonnecessity, and 5.15 proves a more precise splitting criterion. The human source credits Serre’s communication and cites his book for counterexample existence. The specific \(q=1+5\) construction remains the inherited reviewers’ assembly; Katz supplies the deformation/extension mechanism, and Brinon–Conrad supplies related crystalline examples. None of those readings is claimed to contain that complete chosen example.', '',
      r'3. The generic-curve statements retain the parameter function field and exact geometric hypotheses. The source chain does not justify replacing that field by an unspecified finite extension. This packet does not settle the compatibility of the geometric reduction with a chosen valuation, and it does not transfer the separately adjudicated C-SA13-227 decision to the selected occurrences.', '',
      r'4. SGA7 I, Exposé I Remark 3.7 explicitly states echelon \(2\) for \(H^1\) of every finite-type scheme in its setting. That is an accessible human statement even though the remark supplies no proof. Draft bounds \(2\) and \(3\), the merged C-SA13-823 occurrence, and the uncertain \(H^2\)/\(H^1\) reading remain separately bound. A stronger later theorem does not erase the earlier wording.', '',
      r'5. Finite generation and finite presentation of the prime-to-\(p\) fundamental group are not interchangeable. The whole target is stated in manuscript Remark 3.4. The inherited SGA7II lead resolves to Michèle Raynaud’s Exposé II in SGA7 I; its finite-presentation theorem has extra hypotheses. The conditional resolution route in SA13-484 is also preserved as conditional; the inherited alterations comment supplies no proof of unrestricted resolution.', '',
      '## Actual reading and access', '',
      'SOURCE_RECEIPTS records every exact local passage, source file hash, reader and time boundary. Twenty-three manuscript transcription files were read completely. Published source passages include SGA7 I3.5–3.8, IX5.12–5.15, II introduction/2.3.1; Illusie §§1.1–1.5 and2.1.1–2.1.4; Milne24.1 and CM6.13; Katz2.1 and the extension construction; and Brinon–Conrad7.1.13,8.3.6–8.3.7. Complete theorem statements count as accessible human sources even when their proofs were not read or not printed. The receipt distinguishes complete proof passages from partial proofs and collateral snippets.', '',
      'The worker directly inspected original Numdam PDF images for Illusie printed pp. 11–16 after noticing the damaged extracted formulas. The screenshot web tool first returned placeholders; those are explicitly not counted as visual reads. Milne’s direct download failed with HTTP 406, so only the supplied text and the returned web header/conventions are credited. No original manuscript-image collation is claimed. Root’s older Illusie reading remains attributed to root with its undated original composition boundary, not recast as this worker’s access.', '',
      '## Self-review and remaining work', '',
      'The validation confirms 17 distinct IDs, nine eligible placements, eight holds, no overlap with NETWORKS_VARIANTS_04, C-SA13-227 excluded, all printed labels empty, preserved frozen hashes, and every available formulation/credit copied. The last selected census snapshot still marks all 17 unplaced. An exact-token historical INPUT_CHECKS search returned no linked rows; visible in-record prior reviews and checks remain preserved regardless.', '',
      'There are no new mathematical tests, verdicts, proof-completion claims, adjudication events or strict-progress increments. No central registry, older event, or frozen artifact is changed. Tier(d) here records an inherited assembly and inspected components, not a new verification of the assembly. The explicit example’s algebraization and exact Kummer/logarithm reasoning are not newly certified. Broad human-source-family leads remain credited but unverified at a precise passage where none was read.', '',
      'A future recovery must match the frozen prefixes and provide its own access receipt before any of the eight held whole entries can be approved. It must be additive; this packet is not to be rewritten. No upload or archive is created.', '']
    (D/f'{P}_ENTRY_MAP.md').write_text('\n'.join(md))
    print(json.dumps({'draft_directory':str(D),'eligible':9,'held':8,'tiers':payload['eligible_tiers'],'variant_rows':len(bindings),'prepared_utc':payload['prepared_utc']},indent=2))

def freeze():
    files=sorted(D.glob(P+'_*'))
    assert len(files)==8, [x.name for x in files]
    assert not (R/f'{P}_FREEZE.json').exists()
    for p in files:
        assert not (R/p.name).exists(), p.name
    # Frozen selection must still match; never accept a changed parent input.
    v=js(D/f'{P}_VALIDATION.json')
    for p,h in v['prior_selection_hashes_preserved'].items():
        assert sha(p)==h
    start=now()
    outputs=[]
    for p in files:
        dest=R/p.name
        with dest.open('xb') as f: f.write(p.read_bytes())
        dest.chmod(0o444)
        outputs.append({'path':str(dest),'sha256':sha(dest),'bytes':dest.stat().st_size})
    script=Path(__file__).resolve()
    freeze={'packet':P,'credit':CREDIT,'freeze_started_utc':start,'frozen_utc':now(),'scope':'17 exact source-placement mappings: nine eligible, eight held; no mathematical review or registry mutation',
      'eligible_tier_counts':{'a':8,'b':0,'c':0,'d':1},'held_count':8,'new_mathematical_checks':0,'new_strict_progress':0,
      'files':outputs,'registrar_code':{'path':str(script),'sha256':sha(script)},'input_selection_hashes':v['prior_selection_hashes_preserved'],
      'immutability':'All final packet files and this freeze are new and read-only. A recovery/correction needs a separate additive receipt. No existing artifact was rewritten.'}
    fp=R/f'{P}_FREEZE.json'
    with fp.open('x') as f: f.write(json.dumps(freeze,indent=2,ensure_ascii=False)+'\n')
    fp.chmod(0o444);script.chmod(0o444)
    print(json.dumps({'frozen_utc':freeze['frozen_utc'],'freeze_path':str(fp),'freeze_sha256':sha(fp),'files':outputs,'code_sha256':sha(script)},indent=2))

if __name__=='__main__':
    if sys.argv[1:]==['--prepare']: prepare()
    elif sys.argv[1:]==['--freeze']: freeze()
    else: raise SystemExit('Use --prepare, inspect the draft, then --freeze. Neither mode updates a registry.')
