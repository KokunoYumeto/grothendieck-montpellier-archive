#!/usr/bin/env python3
"""Print the complete B933 proof and its two separately proved lemmas."""
import hashlib,json
from datetime import datetime,timezone
from c7_record_result import B,record_result,record_auxiliary

def main():
    draft=B/'work_notes/c7_b933_sixteen_three_linear_draft.tex'
    sha='20a224d9eb78610e07139a53e18b7cb2692a43a4e1224f484d93ccc512d2f83b'
    assert hashlib.sha256(draft.read_bytes()).hexdigest()==sha
    unit=json.loads((B/'work_notes/c7_b933_original_record_after_complete_save.json').read_text())
    packet=B/'work_notes/c7_b933_clean_statement_packet.json'
    assert hashlib.sha256(packet.read_bytes()).hexdigest()=='1956e02d6e6aec6fbc006a186bb33e1c794009ec67ca173e7ce1d15e8e89b1bf'
    assert json.loads(packet.read_text())['statement']==unit['statement']
    chapter='chapters/finmon_sixteen_chain_structural.tex'
    assert not (B/chapter).exists()
    text=draft.read_text()
    text+=r'''

\paragraph{Classical inputs and current verification.}
The actual comma-category comparisons use Quillen's Theorem A
\cite[\S1, p.~93]{Quillen1973}; the explicit nerve cochains use the
Alexander--Whitney product \cite[\S3.2, pp.~206--207]{Hatcher2002}.
The nonzero square in the rational cohomology of
\(\mathbb{CP}^{2}\) is \cite[Theorem~3.19, p.~220]{Hatcher2002}.
The exact previously recorded primary-page reading scopes apply.
Root read the entire 781-line first proof before opening the complete
original record, then read the whole new control program and report,
the 292-line separate endpoint check, the 254-line comparison, and
all 799 lines of the stable draft. No human expert review is recorded.
'''
    (B/chapter).write_text(text)
    checks=('Separate minimum25_reproof worker saved all781 lines of the first structural proof before original B933 exposure. Root read all781 lines before the complete original record and all its metadata; root read all242 control-code lines and all320 report lines, all292 independent endpoint-check lines, all254 comparison lines, and all799 stable draft lines. No mathematical defect found. Root did not rerun the fresh controls or read every raw literal-data byte. The original census and producers remain unopened and unreplayed. The separate endpoint check had seen an outline but kept the complete first proof and63-pair control closed; no stronger discovery-independence claim is made. Full-book build and visual checks occur at the next checkpoint.')
    credit=('Exact original assertion and reported historical census: AI FINMON archive. Complete new statement-first structural proof, two stronger proved lemmas, fresh definition controls, comparison and draft: GPT-6 Astra Pro (OpenAI), /root/minimum25_reproof. Separate last-branch and endpoint-stalk verification: /root/four_state_reproof. Complete proof/control/source/draft reading, classical source locators and printing: root, same model. Reasoning effort is not exposed; no human expert review or human-priority claim.')
    exposure=('Complete first proof saved2026-12-14T13:02:05.210050Z, SHA6ae2028e6277de2f782688bebf78cad48aa15b322a611632f6757a041eeab208, after fresh controls at12:55:15.685149Z and before worker original exposure13:03:06.387495Z. Separate endpoint check saved13:03:11Z with complete proof/control closed. Root complete review receipt13:22:19.607329Z records actual full readings. Original source reports1547 profiles,347 searched,1200 structural,6079140 tables,5974907 square primitives and104233 nonzero H3 outcomes; none of those historical producers or case certificates was opened or replayed.')
    control=('The new definition program work_notes/c7_b933_control/verify.py checks two literal15/19-arrow categories:170 products,770 associativity equations,356 boundary-square/cocycle equations and1100 cup-primitive equations, including10 nonzero cup-cochain entries. The thin3-object chain gives Betti(1,0,0). Omitting the monogenic average leaves an explicit four-simplex with deltaQ=4, cup=0 and residual4. The five-state affine control enumerates63 commuting effective actor pairs, classified26 fixed-pair,21 constant-restriction,16 fixed-point cases, and checks36 binary-map pairs. Three identity pairs are known cases. A false midpoint leaves displacement(1/2,-1/2,0), rejecting the affine criterion.')
    records='; '.join('work_notes/'+p for p in ['c7_b933_complete_statement_first.md','c7_b933_complete_statement_first_scope.json','c7_b933_control/verify.py','c7_b933_control/report.json','c7_b933_lr_five_state_independent_check.md','c7_b933_original_record_after_complete_save.json','c7_b933_full_original_comparison.md','c7_b933_sixteen_three_linear_draft.tex','c7_b933_root_complete_review.json','c7_b933_complete_manifest.json'])
    human=dict(human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',human_sources='Quillen1973; Hatcher2002; MacLaneAct27',human_loci='Quillen1973 section1 Theorem A p93 and Proposition2 p92; Hatcher2002 section3.2 pp206-207 and Theorem3.19 p220; previously recorded bar/module, relative cup, Rees, ordinary-act, small-corner and projective-cover inputs.',human_reading='Previously recorded primary-page readings apply; no new external full-source reading or original census replay is claimed. Every current first-proof, code/report, comparison and stable draft line listed in checks was read by root.')
    stamp=record_result(row_id='B-00933',chapter=chapter,label='thm:finmon-sixteen-three-linear',title='Three-object chains through sixteen arrows',environment='theorem',after='chapters/finmon_fifteen_chain_structural',checks=checks,credit=credit,
      reason='The complete positive16-arrow budget is resolved by actual singleton comma maps, projective covers, two-state comparisons, a monogenic-average cup primitive, an endpoint-stalk decomposition and explicit affine lifts for every residual LR profile. Each comparison is given on the original category or by its specified functor.',
      faithfulness='The full exact original three-object ordered-chain assertion through16 arrows, including identities and arbitrary nonempty forward hom-sets, is proved unchanged. The two separately proved cochain/stalk lemmas retain their own stronger scopes. The historical census is retained with exact unreplayed scope.',records=records,source_exposure=exposure,scope=unit['statement'],original_statement=unit['statement'],
      events=[('/root/minimum25_reproof','independent re-proof','Complete781-line statement-first proof saved before original exposure; all exact prerequisite scopes retained.'),('/root/four_state_reproof','targeted proof check','Separate292-line endpoint-stalk/five-state verification; outline exposed, complete proof and fresh control closed.'),('root','targeted proof check',checks),('/root/minimum25_reproof','computation or formal certificate',control)],literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],source_tier_basis='Complete statement-first structural proof, stronger explicit lemmas, separate endpoint verification, bounded definition controls and full original comparison.',**human)
    aux=dict(chapter=chapter,after='chapters/finmon_fifteen_chain_structural',parent_eid='E:FINMON:C:sixteen-three-linear',credit=credit,checks=checks,records=records,exposure=exposure,**human)
    record_auxiliary(label='lem:finmon-left-zero-initial-three-chain-cups',title='A small left-zero initial ideal',scope='For a three-object chain with initial monoid1+K or1+h+K, K a left-zero minimal ideal with trivial maximal group, and projective trivial right modules at the other two corners, every rational degree-two product vanishes, with no crossing-size bound. Explicit finite averages and Q(a,s,t)=d_s(a)g(s,t) prove the assertion.',**aux)
    record_auxiliary(label='lem:finmon-endpoint-stalk-squarezero-spanning',title='Endpoint-stalk square-zero spanning',scope='The exact printed endpoint augmentation-kernel decomposition and vanishing corner H2 yield connecting classes spanning H2; each endpoint-supported summand has square zero. The proof makes no unsupported assertion that all mixed products vanish.',**aux)
    for name,heading,body in [('DECISIVE_STEPS.md','C7 B933: the exact cochain and affine steps','The first decisive step averages the initial extra actor over its eventual finite monogenic cycle, preserving the already killed B/D terms, and verifies deltaQ=F cup F on every four-arrow type. The second splits the actual projective augmentation kernel into endpoint stalks and uses the resulting connecting cocycles only for their proved square-zero spanning statement. The residual five-state proof supplies an explicit affine lift in every commuting actor case. '+control),('HOW_THE_RUN_WORKED.md','C7 B933: replacing the unreplayed census with a full structural derivation','The separate worker treated the whole original scope from its statement and proved the residual cochain and affine assertions before opening the source. Another worker checked the endpoint argument with the full proof and control closed, after seeing an outline. Root read every proof, comparison, new control and report line, retained the stronger lemmas, and printed immediately after the source freeze ended. '+credit)]:
      with (B/name).open('a') as f:f.write('\n## '+heading+'\n\n'+body+'\n')
    p=B/'TOME.tex';text=p.read_text();anchor=r'\chapter*{New findings}';assert text.count(anchor)==1
    text=text.replace(anchor,anchor+r'''
\paragraph{Three-object chains through sixteen arrows.}
Theorem~\ref{thm:finmon-sixteen-three-linear} proves the complete
sixteen-arrow chain exclusion. The new cochain primitive in
Lemma~\ref{lem:finmon-left-zero-initial-three-chain-cups} and the endpoint
decomposition in Lemma~\ref{lem:finmon-endpoint-stalk-squarezero-spanning}
are proved at their stated stronger scopes. Literal controls detect
the failed unaveraged primitive and the failed affine midpoint.
''',1);p.write_text(text)
    receipt=dict(printed_at_utc=stamp,completed_at_utc=datetime.now(timezone.utc).isoformat(),chapter=chapter,chapter_sha256=hashlib.sha256((B/chapter).read_bytes()).hexdigest(),worker_draft_sha256=sha,exact_changes=['Append classical locators and exact root verification scope.'],checks=checks,control=control,original_source_fault_found=False,original_census_opened=False,original_census_replayed=False)
    (B/'records/c7_chain_sixteen_integration.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))

if __name__=='__main__':main()
