"""Integrate the fully reviewed low-central section and its exact scoped registers."""
from pathlib import Path
from datetime import datetime, timezone
import collections, csv, hashlib, json, re, shutil

A=Path(__file__).resolve().parents[1]
P=A/'records/C5_workers/a_fresh/lowcentral/monograph_proposal'
N=A/'records/C5_workers/a_b_obstruction_fresh/nonwriter_lowcentral_monograph_01'
R=A/'records/C5_root/lowcentral_integration_01'
X=Path('/workspace/library-files/SERIES_BOOK_III_C5_auxiliary/tome_a_human_interfaces')
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)
sha=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load=lambda p: json.loads(Path(p).read_text())
def table(p):
    with Path(p).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def save_table(p,h,rows):
    with Path(p).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(rows)

assert not R.exists()
assert sha(P/'LOWCENTRAL_MONOGRAPH_SEAL_01.json')=='ea7865250fdac201b9608659655576d41672db2c93df92ce3163e0fd59968cf1'
seal=load(P/'LOWCENTRAL_MONOGRAPH_SEAL_01.json')
for x in seal['files']:
    assert (P/x['path']).stat().st_size==x['bytes'] and sha(P/x['path'])==x['sha256']
assert sha(N/'REVIEW_SEAL.json')=='ef2dd9197bf1783b559e8364dbf6e7666e66b6ede0f2ed2223c5dd1fa30fd4ac'
assert sha(N/'REVIEW_RECEIPT.json')=='49ec8732214cf974a13880d48ace0b16c02433735b5a35117b3fbc4abdc70889'
review=load(N/'REVIEW_RECEIPT.json'); assert review['mathematical_gaps_identified']==0
candidate=(P/'LOWCENTRAL_SECTION_PROPOSAL.tex').read_text()
assert len(candidate.splitlines())==633
ops=load(N/'EDITORIAL_INSERTION_PROPOSAL.json')
assert sha(P/'LOWCENTRAL_SECTION_PROPOSAL.tex')==ops['candidate_sha256']
for op in ops['operations']:
    assert candidate.count(op['anchor'])==1 and sha(op['insertion_path'])==op['insertion_sha256']
    insertion='\n'.join(x for x in Path(op['insertion_path']).read_text().splitlines() if not x.startswith('%'))
    candidate=candidate.replace(op['anchor'],op['anchor']+'\n\n'+insertion+'\n',1)
antecedent=r'''The cubic Lie direction is classical.  Drinfel'd states Ihara's
odd-degree construction and gives another proof in
\cite[Proposition~6.3 and the following remarks, p.~859]{C5ADrinfeld1991}.
Its degree-three term is
$3([X,[X,Y]]+[Y,[X,Y]])$; the same page records vanishing in degree
four for the characteristic-zero graded Lie algebra.  The integral
coordinates and the actual profinite images used here are established
by the arguments below.
'''
anchor='The subscript distinguishes this coordinate from the Bockstein\noperator used earlier.'
assert candidate.count(anchor)==1
candidate=candidate.replace(anchor,anchor+'\n\n'+antecedent,1)
assert candidate.count('\\begin{proof}')==5
labels=re.findall(r'\\label\{([^}]+)\}',candidate)
assert len(labels)==len(set(labels))
old_sources='\n'.join(p.read_text() for p in (A/'chapters').glob('*.tex'))
assert not set(labels)&set(re.findall(r'\\label\{([^}]+)\}',old_sources))
all_known_labels=set(labels)|set(re.findall(r'\\label\{([^}]+)\}',old_sources))
refs=set(re.findall(r'\\(?:eqref|ref|pageref)\{([^}]+)\}',candidate))
assert refs<=all_known_labels,sorted(refs-all_known_labels)

now=datetime.now(timezone.utc).isoformat()
R.mkdir(parents=True)
dest=A/'chapters/01c_low_central_quotients.tex'; assert not dest.exists()
changed_names=['TOME_BODY.tex','frontmatter.tex','abstract.tex','chapters/00_new_findings.tex',
               'chapters/01_arithmetic_quotient.tex','TOME_references.bib','INVENTORY.tsv',
               'CHECK_EVENTS.tsv','PROVENANCE.tsv','LITERATURE.tsv','NOTATION.md','REPORT.md',
               'NEW_FINDINGS.md','DECISIVE_STEPS.md','PROGRESS_LEDGER.md']
before={n:sha(A/n) for n in changed_names}
for n in changed_names:
    if n=='INVENTORY.tsv': continue
    b=R/'before'/n; b.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(A/n,b)
ih,inventory=table(A/'INVENTORY.tsv'); assert len(ih)==22 and len(inventory)==10432
assert before['INVENTORY.tsv']==load(A/'records/C5_root/attempt9_promotion/PROMOTION.json')['inventory_after_sha256']
old_decided=[dict(r) for r in inventory if r['status']]; assert len(old_decided)==10
save_table(R/'DECIDED_ROWS_BEFORE.tsv',ih,old_decided)
ph,proposed=table(P/'INVENTORY_PROPOSED.tsv'); assert ph==ih and len(proposed)==4
eh,events=table(A/'CHECK_EVENTS.tsv'); assert len(events)==42
new_events=[]
def event(label,kind,who,date,scope,record,tag,outcome='PASS at the stated scope; no human expert or proof-assistant certification'):
    e=dict(statement_id=label,date=date,who=who,type=kind,outcome=outcome,scope=scope,record=record,
           check_id='C5-A-LOWCENTRAL-'+tag+'-'+label)
    assert set(e)==set(eh)
    new_events.append(e); return e

full_read_inputs=[
 P/'LOWCENTRAL_SECTION_PROPOSAL.tex',P/'EXACT_METHOD_COMPARISON.md',
 P/'NOTATION_AND_INTEGRATION.md',P/'INVENTORY_PROPOSED.tsv',P/'PROVENANCE_PROPOSED.tsv',
 P/'LITERATURE_PROPOSED.tsv',P/'LOWCENTRAL_HUMAN_REFERENCES.bib',
 P/'ABSTRACT_ADDITION_PROPOSED.tex',P/'NEW_FINDINGS_ADDITION_PROPOSED.tex',
 N/'NONWRITER_REVIEW.tex',N/'PAIR_PRODUCT_WEIGHT_COMPONENT.tex',
 N/'MAGNUS_METHOD_CITATION_PROPOSAL.tex',N/'MAGNUS_METHOD_REFERENCE_PROPOSAL.bib',
 A/'records/C5_workers/a_fresh/lowcentral/LOWCENTRAL_DERIVATION_01.tex',
 A/'records/C5_workers/a_fresh/lowcentral/lowcentral_exact_controls.py',
 A/'records/C5_workers/a_b_obstruction_fresh/nonwriter_a_fresh_lowcentral_01/NONWRITER_REVIEW.tex',
 A/'records/C5_workers/a_source_map/b0_fresh_lowcentral_review/COMPLETE_NONWRITER_REVIEW.md']
root_review={'recorded_at_utc':now,'identity':WHO,'kind':'Consolidation of actual complete reads and current source-aware mathematical review; not a backdated access log',
 'fully_read_files':[{'path':str(p.relative_to(A)),'bytes':p.stat().st_size,'lines':len(p.read_text().splitlines()),'sha256':sha(p)} for p in full_read_inputs],
 'a_fresh_initial_proof_and_code_read_scope':'All 474 proof lines and all 319 program lines were actually read in the preceding context, before 14:19:48 UTC. Their completed nonwriter replay was separately read; root does not claim another execution of that program.',
 'current_monograph_scope':'All 633 candidate lines, both complete additions, all cited proposal tables and the named full review texts were personally read. The pair-law insertion is the original alternative local weight argument, with no new result.',
 'mathematical_verdict':'PASS: integral generation and unit-coefficient independence, both cubic-weight arguments, exact Schreier depth and arithmetic detector, both full pentagon methods, all-prime relative vanishing, kernel equality and compact-image comparison.',
 'source_reads':[
  {'source':'Lazard1954','pdf_sha256':sha(X/'Lazard1954_nilpotents.pdf'),'actual_full_text_printed_pages':[105,106,107,109,110],'actual_image_printed_pages':[105,106,110],'scope':'Bounded earlier reading; printed107 image rendered but not viewed; no full-article or contiguous105–111 claim by root.'},
  {'source':'Artin1947','receipt':'records/C5_root/structural_and_lowcentral_review_01/ROOT_REVIEW_RECEIPT.json','scope':'Earlier complete text and actual image of printed113, equations14–15; no new whole-paper claim.'},
  {'source':'Magnus1937','pdf_sha256':sha(X/'magnus_1937_higher_commutators.pdf'),'actual_full_image_printed_pages':[106,111],'images':[{'path':str(X/n),'sha256':sha(X/n)} for n in ['magnus_article_page_02.png','magnus_article_page_07.png']],'scope':'TheoremsI–II statements and definitions on106, power-series definitions and TheoremIII statement on111; no complete proofs or whole-article reading.'},
  {'source':'Drinfeld1991','pdf_sha256':sha(X/'drinfeld_1991_quasitriangular.pdf'),'actual_full_image_printed_pages':[859],'images':[{'path':str(X/n),'sha256':sha(X/n)} for n in ['drinfeld_pair_15_full.png','root_drinfeld_1991_first_page.png']],'scope':'Printed859 complete proposition6.3, its proof and adjacent remarks. Printed858 visible, not credited as a full reading. Title/author/journal/year metadata and introduction on829 displayed; no complete article or original Ihara reading.'}],
 'origin_access_repair':'The ten previously decided current rows mixed tier descriptions into origin. Origin is normalized to ours; separate HUMAN_ACCESS_TIERS.tsv retains all nine prior tier(d) printed classifications. Received classifications and every unassessed row remain unchanged.',
 'pending_or_excluded':'No exact whole native all-depth occurrence is closed; no full B_rel vanishing; no chapter/tome admission; compilation and visual acceptance remain separate.',
 'new_independent_reconstruction_credit':0,'human_expert_review':False}
(R/'ROOT_REVIEW.json').write_text(json.dumps(root_review,indent=2)+'\n')
dest.write_text(candidate)
(A/'TOME_BODY.tex').write_text((A/'TOME_BODY.tex').read_text()+'\\input{chapters/01c_low_central_quotients.tex}\n')
front=(A/'frontmatter.tex').read_text()
old='and the Kronecker--Weber theorem through Milne}'
assert front.count(old)==1
front=front.replace(old,'the Kronecker--Weber theorem through Milne,\\\\\nMagnus coefficients, Lazard Lie rings and Artin substitutions}')
(A/'frontmatter.tex').write_text(front)
for target,addition in [('abstract.tex','ABSTRACT_ADDITION_PROPOSED.tex'),('chapters/00_new_findings.tex','NEW_FINDINGS_ADDITION_PROPOSED.tex')]:
    with (A/target).open('a') as f:f.write('\n'+(P/addition).read_text())

# Two previously observed layout issues are repaired without changing a statement or formula.
f61=(A/'chapters/01_arithmetic_quotient.tex').read_text()
heading='\\subsection{A crossed homomorphism on the multiplier-one-modulo-three subgroup}'
assert f61.count(heading)==1
f61=f61.replace(heading,'\\subsection{A crossed homomorphism}')
eq='\\mathcal T_H(g)\\bmod3\n =\\gamma_7(e(g))+\\gamma_7(e^j(g))\n =\\gamma_7(\\lambda_g).'
assert f61.count(eq)==1
f61=f61.replace(eq,'\\begin{aligned}\n \\mathcal T_H(g)\\bmod3\n &=\\gamma_7(e(g))+\\gamma_7(e^j(g))\\\\\n &=\\gamma_7(\\lambda_g).\n\\end{aligned}')
(A/'chapters/01_arithmetic_quotient.tex').write_text(f61)
bib=(A/'TOME_references.bib').read_text()+'\n'+(P/'LOWCENTRAL_HUMAN_REFERENCES.bib').read_text()+'\n'+(N/'MAGNUS_METHOD_REFERENCE_PROPOSAL.bib').read_text()
bib+=r'''
@article{C5ADrinfeld1991,
  author = {Drinfel'd, V. G.},
  title = {On quasitriangular quasi-Hopf algebras and on a group closely connected with {$\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$}},
  journal = {Leningrad Mathematical Journal},
  volume = {2},
  number = {4},
  pages = {829--860},
  year = {1991},
  url = {https://www.lamfa.u-picardie.fr/marin/docs/drinfeld.pdf},
  note = {Proposition 6.3, its proof and following remarks, p. 859: the characteristic-zero cubic direction and degree-four vanishing. Ihara's antecedent is credited through this text; his original proof was not read}
}
'''
bib=re.sub(r'(?m)^(\s*title\s*=\s*)\{(.+)\},\s*$',lambda m:m[1]+'{{'+m[2]+'}},',bib)
keys=re.findall(r'@\w+\{([^,]+),',bib); assert len(keys)==len(set(keys))==14
(A/'TOME_references.bib').write_text(bib)

author1='records/C5_workers/a_b_obstruction_fresh/freeze_low_central_02/FREEZE_MANIFEST.json'
author2='records/C5_workers/a_fresh/lowcentral/LOWCENTRAL_FREEZE_MANIFEST.json'
replay='records/C5_workers/a_b_obstruction_fresh/nonwriter_a_fresh_lowcentral_01/REPLAY_RECEIPT.json'
author2_id=load(A/author2)['identity']
for row in proposed:
    label=row['source_id']; known=row['status']=='known'
    envs=[m.group(0) for m in re.finditer(r'\\begin\{(lemma|theorem)\}(.*?)\\end\{\1\}',candidate,re.S) if '\\label{'+label+'}' in m.group(0)]
    assert len(envs)==1
    checks=[]
    if known:
        checks.append(event(label,'used and rechecked in this run',WHO,now,
          'Exact classical import checked against its bounded personally opened primary locator and the full proposed convention transport. No new proof or novelty credit.',
          str((R/'ROOT_REVIEW.json').relative_to(A)),'HUMAN'))
    else:
        checks.append(event(label,'independent re-proof',author2_id,load(A/author2)['frozen_at_utc'],
          'One qualified statement-led connected procedure C5-A-LOWCENTRAL-FRESH-P1. Prior thematic exposure is preserved; target proof/code remained closed until its freeze. Multiple labels do not multiply procedure counts.',author2,'FRESH2'))
        if label.startswith('thm:'):
            a1=load(A/author1)
            checks.append(event(label,'independent re-proof',a1['identity'],a1['frozen_at_utc'],
              'The first two low-central freezes are one connected reconstruction, with the second extending the first to class five. The full collected method is preserved. No full relative-factor conclusion.',author1,'FRESH1'))
        rep=load(A/replay)
        checks.append(event(label,'computation or formal certificate',rep['execution_identity'],rep['completed_at_utc'],
          'Actual isolated replay:121 assertions and11 negative controls, including homogeneous Artin coefficient matrices and integral graded readouts. Finite controls are not proof-assistant certification or an enumeration of GT.',replay,'REPLAY'))
    checks.append(event(label,'targeted proof check',review['identity'],review['completed_at_utc'],
       'Full source-aware nonwriter reading of all633 candidate lines; exact scope accepted. Pair-law alternative and Magnus attribution subsequently incorporated as the reviewed insertions.',str((N/'REVIEW_RECEIPT.json').relative_to(A)),'NONWRITER'))
    checks.append(event(label,'targeted proof check',WHO,now,
       'Complete root reading and mathematical check of the candidate, both insertions, prior derivations/code and exact method comparison. No additional independent procedure.',str((R/'ROOT_REVIEW.json').relative_to(A)),'ROOT'))
    row.update(source='literature' if known else 'paper',source_id=('HUMAN:' if known else 'C5:TOME_III_A:')+label,
      id_namespace='C5 exact classical imports' if known else 'C5 auxiliary checked statements',
      statement=envs[0],printed_label=label,place='Chapter1, Section1.3; '+label+'; new compiled page binding pending',
      origin='known' if known else 'ours',
      checks=json.dumps({'inherited_recorded_events':[],'inherited_other_check_metadata':[],'this_run':checks},separators=(',',':')),
      statement_faithfulness='Exact complete LaTeX environment in chapters/01c_low_central_quotients.tex; all printed hypotheses retained.',
      formal_or_ai_check='Qualified statement-led derivations and source-aware root/nonwriter reviews at their exact recorded scopes; bounded finite controls; no proof assistant.' if not known else 'Bounded primary-source and convention check by named AI readers; classical human origin retained.',
      human_expert_review='none recorded',processing_state='incorporated with complete checked proof at the displayed scope',
      publication_boundary='Current partial tome; compiled numbering, both PDF promotions and whole-tome gates are separately recorded.')
    if not known: row['source_locator']='chapters/01c_low_central_quotients.tex; '+label
    row['reason']={
      'lem:aq-lower-central-lie-ring':'Classical N-series graded Lie-ring construction used to justify the integral graded commutator operations; no new-result claim.',
      'lem:aq-artin-braid-action':'Classical Artin inverse-generator action; the exact convention and required braid relations are stated. Faithfulness is unused.',
      'lem:aq-degree-four-pentagon-rigidity':'Exact homogeneous fourth-layer rigidity follows from the pentagon alone over the profinite integers; no all-depth native occurrence is discharged.',
      'thm:aq-low-central-relative-vanishing':'The exact class-four/class-five relative factors and actual kernel equality are proved. The broader received pronilpotent or full-relative assertions remain unassessed.'}[label]
assert not {r['row_id'] for r in proposed}&{r['row_id'] for r in inventory}
origin_changes=[]
old_labels=set()
for r in inventory:
    if r['status']:
        origin_changes.append({'row_id':r['row_id'],'before':r['origin'],'after':'ours'})
        r['origin']='ours'
        if r['printed_label']!='not printed': old_labels.add(r['printed_label'])
for label in sorted(old_labels):
    metadata_event=event(label,'targeted proof check',WHO,now,
       'Attribution-field correction only: origin is ours; existing tier(d) access classification is preserved separately in HUMAN_ACCESS_TIERS.tsv. No new proof, independent procedure or mathematical movement.',
       str((R/'ROOT_REVIEW.json').relative_to(A)),'ORIGIN','METADATA CORRECTED; mathematical status unchanged')
    for r in inventory:
        if r['printed_label']==label:
            old_checks=json.loads(r['checks']);old_checks['this_run'].append(metadata_event)
            r['checks']=json.dumps(old_checks,separators=(',',':'))
prior_by_id={r['row_id']:r for r in old_decided}
assert all(all(r[k]==prior_by_id[r['row_id']][k] for k in ih if k not in ['origin','checks']) for r in inventory if r['status'])
inventory+=proposed
assert dict(collections.Counter(r['status'] for r in inventory))=={'':10422,'proved':12,'known':2}
save_table(A/'INVENTORY.tsv',ih,inventory)
save_table(A/'CHECK_EVENTS.tsv',eh,events+new_events)

vh,prov=table(A/'PROVENANCE.tsv'); qh,more=table(P/'PROVENANCE_PROPOSED.tsv'); assert vh==qh and len(vh)==9
titles={'C5ALazard1954':'Sur les groupes nilpotents et les anneaux de Lie (1954)',
        'C5AArtin1947':'Theory of Braids (1947)'}
for r in more:
    if r['sources']: r['sources']=titles[r['sources']]
    r['read']='a_fresh: '+r['read']
    r['checked_by']=WHO+'; source-aware exposition review by theta_explicit_fresh; bounded primary reading by a_fresh as stated'
    r['checked_at']=now
prov+=more
for label in ['lem:aq-degree-four-pentagon-rigidity','thm:aq-low-central-relative-vanishing']:
    prov.append(dict(statement=label,role='idea',names='Wilhelm Magnus',sources='Über Beziehungen zwischen höheren Kommutatoren (1937)',
     locators='Section2, equations(8)–(9) and TheoremIII, printed111',new_and_whose='The bounded integral profinite coordinate proof and actual GT conclusions are the present AI derivations, not attributed to Magnus.',
     read='Root actually viewed and read printed106 and111; theta_explicit_fresh earlier bounded reading remains separately recorded. No complete source proof or whole article claimed.',checked_by=WHO,checked_at=now))
prov.append(dict(statement='thm:aq-low-central-relative-vanishing',role='idea',names="Yasutaka Ihara; V. G. Drinfel'd",sources='On quasitriangular quasi-Hopf algebras and on a group closely connected with Gal(Qbar/Q) (1991)',
 locators='Proposition6.3, proof and following remarks, printed859; Ihara antecedent accessed through Drinfel\'d',
 new_and_whose='Classical characteristic-zero cubic direction and fourth-degree vanishing are credited; the integral actual-image proofs are separately supplied here.',
 read='Root actually read the full printed859 image, and title/author/journal metadata on829. Original Ihara proof and complete article not read.',checked_by=WHO,checked_at=now))
assert all(r['role'] in ['rests_on','question','completes','uses','idea','new'] for r in prov)
assert all('C5A' not in r[k] and 'GPT-' not in r[k] for r in more for k in ['names','sources','locators'])
save_table(A/'PROVENANCE.tsv',vh,prov)
lh,lit=table(A/'LITERATURE.tsv'); qh,morelit=table(P/'LITERATURE_PROPOSED.tsv'); assert qh==lh
for r in morelit:r['verification']='Personal reading by a_fresh: '+r['verification']
lit+=morelit
lit.append(dict(identifier='C5AMagnus1937',authors='Wilhelm Magnus',title='Über Beziehungen zwischen höheren Kommutatoren',date='1937',where_used='Integral commutator-coordinate method in Section1.3',how_used='Classical noncommutative-series method; the finite-degree profinite argument is supplied explicitly.',verification='Root actual images106,111; earlier theta_explicit_fresh/source-map scopes separately recorded; no whole-article or full-theorem-proof reading.',locator='Section2, equations(8)–(9), TheoremIII, printed111; statementsI–II, printed106',url='https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0177/LOG_0013.pdf'))
lit.append(dict(identifier='C5ADrinfeld1991',authors="V. G. Drinfel'd",title='On quasitriangular quasi-Hopf algebras and on a group closely connected with Gal(Qbar/Q)',date='1991',where_used='Classical characteristic-zero antecedent of the cubic direction and fourth-degree vanishing',how_used='Ihara construction credited through the personally opened Drinfel\'d statement and its proof; no full profinite relative conclusion attributed.',verification='Root complete printed859 image reading; title/journal metadata on829; no full article or original Ihara proof.',locator='Proposition6.3, its proof and following remarks, printed859',url='https://www.lamfa.u-picardie.fr/marin/docs/drinfeld.pdf'))
assert len(lit)==14 and len({r['identifier'] for r in lit})==14
save_table(A/'LITERATURE.tsv',lh,lit)
tier_rows=[dict(statement_id=l,tier='d',scope='Existing compound explicit statement; prior recorded classification retained',evidence='records/C5_root/structural_integration_01/REGISTRY_BINDING.json',recorded_at=now) for l in sorted(old_labels)]
tier_rows += [dict(statement_id=r['printed_label'],tier='a' if r['status']=='known' else 'd',scope='Directly opened human classical statement' if r['status']=='known' else 'Compound explicit integral derivation from named human interfaces; no external novelty inferred',evidence='records/C5_root/lowcentral_integration_01/ROOT_REVIEW.json',recorded_at=now) for r in proposed]
assert len(tier_rows)==13
save_table(A/'HUMAN_ACCESS_TIERS.tsv',['statement_id','tier','scope','evidence','recorded_at'],tier_rows)
(R/'ORIGIN_FIELD_CORRECTION.json').write_text(json.dumps({'at_utc':now,'changes':origin_changes,'separate_tier_counts':dict(collections.Counter(r['tier'] for r in tier_rows)),'no_mathematical_movement':True},indent=2)+'\n')

with (A/'NOTATION.md').open('a') as f:
    f.write('\n\n## Low-central notation — '+now+'\n\n'+(P/'NOTATION_AND_INTEGRATION.md').read_text().split('## Exact notation\n\n',1)[1].split('## Numbered statements',1)[0])
summary=('The complete low-central section is integrated with two classical human imports (Lazard and Artin) and two proved scoped results: integral degree-four pentagon rigidity, and relative vanishing in actual nilpotency classes four and five with kernel equality. Both complete class-five methods and both local cubic-weight arguments are retained. The noncommutative-series method is credited to Magnus; the characteristic-zero cubic antecedent is credited to Ihara through Drinfel\'d. No broader native all-depth occurrence or full relative quotient is closed.\n\n')
counts='The canonical inventory has 10,436 rows: 12 proved, 2 known and 10,422 unassessed. There are 13 numbered source statements (11 ours, 2 classical imports), with one additional previously decided introductory alias. Current source-level tier counts are (a) 2, (b) 0, (c) 0, (d) 11. The unassessed corpus has no new tier classification. '
with (A/'REPORT.md').open('a') as f:
    f.write('\n\n## '+now+': complete checked low-central section integrated\n\n'+summary+counts+'Origin and source-access tier are now separated for all currently decided rows; historical received classifications are preserved. The semantic proposal corrections and prior values are retained. Exact compiled numbers/pages and PDF acceptance remain pending a new build; the previously promoted PDFs are still the28-page attempt9 editions.\n')
for name in ['NEW_FINDINGS.md','DECISIVE_STEPS.md']:
    with (A/name).open('a') as f:f.write('\n\n## '+now+': integrated low-central proofs\n\n'+summary)
with (A/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## '+now+': checked low-central section integration\n\n'+summary+counts+'This is section integration under clause(b), not two native all-depth gap closures. The origin/tier correction, title/citation changes, compilation and visual review add no mathematical movement. The next timed review remains unchanged.\n')
receipt={'at_utc':now,'identity':WHO,'candidate_seal_sha256':sha(P/'LOWCENTRAL_MONOGRAPH_SEAL_01.json'),
 'nonwriter_review_seal_sha256':sha(N/'REVIEW_SEAL.json'),'root_review_sha256':sha(R/'ROOT_REVIEW.json'),
 'canonical_source':str(dest.relative_to(A)),'canonical_source_sha256':sha(dest),'source_lines':len(candidate.splitlines()),
 'new_known_imports':2,'new_proved_scoped_results':2,'new_exact_native_closures':0,'native_all_depth_claim_not_promoted':True,
 'inventory_rows':len(inventory),'status_counts':dict(collections.Counter(r['status'] for r in inventory)),
 'check_events_added':len(new_events),'check_events_total':len(events+new_events),'metadata_only_event_rows':9,
 'provenance_rows':len(prov),'literature_rows':len(lit),'source_tier_counts':dict(collections.Counter(r['tier'] for r in tier_rows)),
 'all_prior_received_fields_and_unassessed_rows_unchanged':True,'prior_decided_fields_changed':['origin','checks (metadata-only event appended)'],
 'two_connected_lowcentral_reconstructions_not_clause_or_control_counts':True,
 'before_hashes':before,'after_hashes':{n:sha(A/n) for n in changed_names},
 'all_author_payloads_unchanged':all(sha(P/x['path'])==x['sha256'] for x in seal['files']),
 'build_and_page_bindings_pending':True,'chapter_admission':False,'whole_tome_complete':False}
(R/'INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'at_utc':now,'receipt_sha256':sha(R/'INTEGRATION.json'),'source_sha256':sha(dest),'source_lines':len(candidate.splitlines()),'inventory_rows':len(inventory),'events':len(events+new_events),'provenance_rows':len(prov),'literature_rows':len(lit)},indent=2))
