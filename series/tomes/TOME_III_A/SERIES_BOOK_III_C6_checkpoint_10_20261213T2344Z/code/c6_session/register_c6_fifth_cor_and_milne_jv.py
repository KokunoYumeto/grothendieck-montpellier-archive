from pathlib import Path
from datetime import datetime, timezone
import csv, json, re, collections, shutil

B=Path('SERIES_BOOK_III_C6'); A=B/'TOME_III_A'; W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '
def load(name):
    with (A/name).open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t'); return rd.fieldnames,list(rd)
def save(name,head,rows):
    with (A/name).open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=head,delimiter='\t');wr.writeheader();wr.writerows(rows)

ih,inv=load('INVENTORY.tsv'); before={r['row_id']:r['source_statement'] for r in inv}
assert collections.Counter(r['status'] for r in inv)=={'proved':270,'known, cited':27,'':10263}
row=next(r for r in inv if r['row_id']=='A-120692b4655fb0b3cec5'); assert not row['status']
label='cor-aq-fifth-cm-no-factorization'; rel='chapters/01az_fifth_cm_sign.tex'
assert not (A/rel).exists()
proof=(W/'C6_fifth_cm_no_factorization_source.tex').read_text()
assert len(proof.splitlines())==112
proof=proof[proof.index('\\subsection'):]
proof=proof.replace('\\subsection{The fifth CM sign: the smaller dependency proof}',
    '\\section{The fifth CM character does not determine the cubic sign}\n\\label{sec:c6five-no-factor}')
proof=proof.replace('\\begin{corollary}[The fifth CM sign does not factor]',
    '\\begin{corollary}[The fifth CM sign does not factor;\n'+
    '\\href{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html\\#e-vol-i-a-tower-papers-cor-aq-fifth-cm-no-factorization}{results library 101.117}]')
proof=proof.replace('\\begin{proof}','\\begin{proof}\n\\proofanchor{cor-aq-fifth-cm-no-factorization:proof}',1)
for num,name in [(1,'abelian'),(2,'dihedral'),(3,'exclusion')]:
    pat=r'\\\[([^\[]*?)\\tag\{'+str(num)+r'\}\s*\\\]'
    match=re.search(pat,proof,re.S); assert match, (num,pat)
    proof=proof[:match.start()]+'\\begin{equation}\\label{eq:c6five-sign-'+name+'}\n'+match.group(1).strip()+'\n\\end{equation}'+proof[match.end():]
proof=proof.replace('the nonabelian group in (2)',r'the nonabelian group in \eqref{eq:c6five-sign-dihedral}')
proof=proof.replace('(1) and (3)',r'\eqref{eq:c6five-sign-abelian} and \eqref{eq:c6five-sign-exclusion}')
proof=proof[:proof.index('\\paragraph{Source and dependency scope.}')]+r'''
\paragraph{Method and dependencies.}
The kernel obstruction is the method of the received arithmetic-quotient
manuscript \cite{C5AArithmeticQuotient2026}. Its source proof obtains
the exclusion from the full fifth-CM intersection theorem. The proof
above establishes that exclusion directly from the abelian CM upper
field and the dihedral splitting field. It consequently needs neither
finite-division lower containment. The covering and marked Tate
comparison retain the classical credits and complete proof of
Lemma~\ref{lem-aq-five-cover-character}. The character \(\kappa\)
is exactly the previously fixed positive-root cubic sign.
'''
stmt=re.search(r'\\begin\{corollary\}.*?\\end\{corollary\}',proof,re.S).group()

eh,events=load('CHECK_EVENTS.tsv'); cor_events=[]
for suffix,who,scope in [
 ('SOURCE','cubic_tame_fresh','Read the complete immutable native cell, indexed1345 statement and full proof, and standalone8303–8802. Derived the full actual Tate-kernel obstruction from the rank-one CM upper field and the complete D8 field exclusion. Read source before deriving this proof: source-aware, not independent target-unseen. The full native conjunction is retained, with strictly fewer established dependencies than the source proof. No finite computation or Yelton input is used by the corollary.'),
 ('ROOT','root','Read the full immutable native statement and complete indexed1345 proof, full112-line source-aware proof, and the existing exact positive-root κ definition in01aj. Re-derived the simultaneous commutative CM image, L5 contained in K5ab, every D8 subfield/intersection step, the nonabelian base-change obstruction and the exact actual Tate kernel. All hypotheses and the full nonfactorization conclusion agree. Source-aware complete check; no independent-main or computation credit.')
]:
    cid='C6-A-FIFTH-SIGN-'+suffix;assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id=label,date=now,who=actor+who,type='targeted proof check',
        outcome='PASS: whole native nonfactorization corollary',scope=scope,
        record=rel+'; records/work_in_progress/C6_fifth_cm_no_factorization_source.tex',check_id=cid)
    events.append(e);cor_events.append(e)
row.update(statement=stmt,printed_label=label,status='proved',place='Chapter1; '+rel+'; post-CP10-capture source, awaiting next scheduled pagination.',
    credited_to='Received arithmetic-quotient AI authors: actual-kernel obstruction. C6 cubic_tame_fresh and root: complete source-aware proof with the smaller CM/dihedral dependency set. Classical covering and Abel–Jacobi inputs retain their cited credits in01ay.',
    reason='The full native factorization is excluded by the actual Tate kernel and a proved field exclusion, without depending on the pending main theorem.',
    origin='Same received kernel method, with a smaller proved dependency set; no distinct independent method or external novelty claim.',
    statement_faithfulness='Full original nonfactorization on Hcyc, with the identical positive-root cubic κ and full Ω5. Immutable source_statement unchanged.',
    formal_or_ai_check='Two complete source-aware same-model proof checks; no numerical test or separate main-theorem procedure claimed.',
    human_expert_review='No human expert manuscript review claimed.',
    processing_state='Whole native corollary checked and printed immediately after CP10 source capture.',
    publication_boundary='No surjectivity of Ω5 or finite J5[3]/J5[8] lower field is required or asserted here.')
checks=json.loads(row['checks']);checks.setdefault('this_run',[]).extend(cor_events);row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
assert all(before[r['row_id']]==r['source_statement'] for r in inv)

# Print the fully checked bounded source repairs without the WIP administration.
note=(W/'C6_Milne_JV2021_bounded_repairs.md').read_text()
assert len(note.splitlines())==311
repair=note[note.index('## 1. The base-changed Picard group'):]
repair=repair.replace('Root supplied this witness and obstruction; this reader\nre-derived them. No independent-discovery or computational-test\ncredit is claimed. ',
    'Two source-aware readers re-derived this witness and obstruction. ')
repair=repair.replace('Root suggested the example; this reader checked the\ntyping and the complete quotient-pair argument.',
    'Both source-aware readers checked the typing and the complete quotient-pair argument.')
repair=repair.replace('This note made no canonical or register edits,\nno native decision, and no claim concerning Proposition 9.9.',
    'Proposition 9.9 was not assessed in this bounded check.')
repair=repair.replace('## Effect on the fifth-cover proof',r'\subsection*{Effect on the fifth-cover proof}')
repair=re.sub(r'^## (\d+)\. (.+)$',lambda m:'\\subsection*{'+m.group(2)+'}\n\\label{err:milne-jv-'+m.group(1)+'}',repair,flags=re.M)
assert not re.search(r'^#',repair,re.M)
intro=r'''

\section*{Nine bounded corrections in Milne's Jacobian notes}
The version is the fifty-page author text of 12 June 2021,
\emph{Jacobian Varieties}, updating the 1986 chapter
\cite{C6AMilneJV2021}. Printed and PDF pagination agree.
The following nine locators were checked by two same-model,
source-aware readers, who each viewed the actual source pages
3, 5, 8 and 28. One reader additionally read the complete
abelian-cover argument on pp.~30--32. The complete printed
proof of Theorem~2.5 was read; its classical Abel and Jacobi
inputs remain accepted. No whole-paper audit, blind independent
erratum procedure or human expert review is claimed.
The formula, type and hypothesis repairs below preserve the
ordinary Jacobian comparison used in this chapter.

'''
fh,findings=load('SOURCE_FINDINGS.tsv');assert len(findings)==48
descriptions=[
 ('BASECHANGE','p3, first paragraph, final sentence',r'Pic^0(C) maps to J(k\prime) for an extension k\prime/k with C(k\prime) nonempty.',
  'Missing base change in the domain',
  'The representing functor at Spec(kprime) is Pic0(C_kprime), since the Picard group of a field is zero. The unchanged curve does not supply all extension-field line bundles.',
  r'Pic^0(C_{k\prime}) is isomorphic to J(k\prime) under the stated point hypothesis.'),
 ('DESCENT-TWIST','p5, Proposition1.9 proof, inverse formula after the cocycle',r'φσ composed with φσinverse equals φid, without a σ twist.',
  'Ill-typed omitted descent twist',
  'φσ has source σJprime and target Jprime. The cocycle requires φσ composed with σφσinverse; the reverse composition is likewise the identity after twisting.',
  'Insert the σ twist in the inverse map; its two compositions are the appropriate identities.'),
 ('FUNCTOR-ARGUMENT','p5, Proposition1.9 proof, functor chain for arbitrary T',r'The chain for arbitrary T ends with J(kprime)^G = J(k).',
  'Functor argument replaced by the base field',
  'Descent of morphisms identifies Mor_k(T,J) with the G-invariant Mor_kprime(T_kprime,J_kprime). The field-point formula is only T=Spec(k).',
  'Use P_C^0(T) → P_C^0(T_kprime)^G ≅ J(T_kprime)^G = J(T).'),
 ('PAIRING-C','p8, displayed Poincare pairing',r'The second homology factor is H1(C(Z),Z).',
  'Typographic coefficient-field letter',
  'The complex analytic curve and period lattice are used throughout the paragraph; the second factor must be the same complex curve as the first.',
  'Replace C(Z) by C(C) in the second homology factor.'),
 ('DIFFERENTIAL','p8, note after the exponential diagram before Theorem2.5',r'Vdual=H0(C,Ω)^dual is identified with T_PC, and de is equated with dfP.',
  'False dimension identification and missing evaluation map',
  'These spaces have dimensions g and1. Dual evaluation gives iota_P:T_PC→Vdual; the complete invariant-differential and path-integration calculation is printed in the appendix.',
  '(de)_0 composed with iota_P equals (dfP)_P. At every Q use the translated differential; integration gives e(integralγ)=fP(Q).'),
 ('COMMUTATIVE','p28, Example8.2, final universal-property sentence',r'Every regular map into an arbitrary algebraic group factors, up to translation, through some generalized Jacobian.',
  'Missing commutative-target hypothesis; explicit counterexample',
  'For P1 minus infinity take f(t)=[[1,t],[t,1+t²]] in SL2. f(0)=I, whereas f(1)f(2)=[[3,7],[5,12]] and f(2)f(1)=[[3,5],[7,12]]. A translated homomorphic image of a commutative generalized Jacobian containing I is itself a commutative subgroup, a contradiction.',
  'Require the algebraic-group target to be commutative. The classical existence theorem in that corrected scope is cited, not newly reconstructed.'),
 ('COMPOSITION','p28, Example8.2, same final sentence',r'The source writes f_m composed with φ.',
  'Reversed composition order',
  'The types are f_m:C minus S→J_m and φ:J_m→G; only φ composed with f_m has the required source and target.',
  'After normalization at P0, write f=t_f(P0) composed with φ composed with f_m; retain the separate commutative-target repair.'),
 ('GENERALIZED-BASE','p28, Example8.2, definition of J_m(K)',r'K is not introduced, and J_m(K) is described by line bundles on the unchanged C_m.',
  'Undeclared field / missing base change',
  'The paragraph has algebraically closed base k and a smooth k-point outside the modulus. Theorem8.1 applies to that base field; an extension interpretation requires both K/k and C_m base-changed to K.',
  'At the paragraph base field use J_m(k)=Pic0(C_m). For an introduced K/k use Pic0((C_m)_K), with the existing rational point providing the section.'),
 ('GRASSMANN','p28, Grassmann functor definition immediately after Example8.2',r'The source of the rank-n quotient is O_T tensor_k E for E locally free on S.',
  'Incorrect base ring for relative pullback; functor changes',
  'At S=T=Spec(k[u]), E=O_S,n=1 the correct source R has one quotient-pair class. The printed R tensor_k R=R[v] has distinct rank-one quotient pairs v→0 and v→1: an equivalence is forced to be identity on1, then would equate0 and1.',
  'Use f*E = O_T tensor_{f^-1 O_S} f^-1 E. This restores the standard Grassmann functor; its correct representability is not disputed.')
]
for short,locator,claim,kind,evidence,corrected in descriptions:
    fid='C6-A-MILNE-JV-'+short;assert not any(r['finding_id']==fid for r in findings)
    findings.append(dict(finding_id=fid,source='James S. Milne; C6AMilneJV2021',
        version='12June2021 author PDF,50pages,532382bytes,SHA25636c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486',
        locator=locator,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=corrected,
        unaffected_results='The corrected ordinary Jacobian functor, analytic Theorem2.5 and abelian-cover comparison used in01ay retain their conclusions. Generalized-Jacobian and Grassmann assertions are used only with the separately stated repairs; no whole-source audit.',
        check_events='C6-A-MILNE-JV-ROOT; C6-A-MILNE-JV-SOURCE',
        check_scope='Two source-aware same-model readers; both actually viewed pp3,5,8,28 and re-derived all nine bounded repairs/counterexamples. Complete repair in99_source_findings.tex; no independent-discovery, computation or human-review claim.'))
for suffix,who,scope in [
 ('ROOT','root','Read the bounded original passages and actual primary images3,5,8,28; read Theorem2.5 and full printed proof/contextpp7–8, Proposition9.1/full printed proof/Lemmas9.2–9.5/Cor9.6 pp30–32 and actual images30–32. Read all311 lines of the peer repair note. Re-derived all nine repairs, including the dual-evaluation/path derivative, the noncommuting SL2 counterexample and inequivalent Grassmann quotient pairs. Classical inputs accepted; no whole50-page audit or independent discovery claim.'),
 ('SOURCE','inspect_attachments','Read full extracted pp2–8, Theorem8.1 statement/contextp27, full Example8.2 and Grassmann definitionp28; actual page images3,5,8,28 individually viewed. Re-derived every reported correction and both explicit counterexamples. Read complete Theorem2.5 printed proof. Root additional pp30–32 reading is not transferred to this reader. Source-aware report-led check, with classical dependencies accepted; no numerical or independent-main claim.')
]:
    cid='C6-A-MILNE-JV-'+suffix;assert not any(e['check_id']==cid for e in events)
    events.append(dict(statement_id='Nine bounded MilneJV2021 source findings',date=now,who=actor+who,
        type='targeted proof check',outcome='PASS: all nine literal locators and complete bounded repairs',scope=scope,
        record='chapters/99_source_findings.tex; records/work_in_progress/C6_Milne_JV2021_bounded_repairs.md',check_id=cid))

ph,prov=load('PROVENANCE.tsv')
prov.append(dict(statement=label,role='new',names='Received arithmetic-quotient AI authors; C6 cubic_tame_fresh and root',sources='C5AArithmeticQuotient2026',locators='Native101.117;indexed1345;standalone8777–8801;current01az',new_and_whose='Same actual Tate-kernel obstruction, proved using the smaller CM/dihedral dependency set. Classical inputs retain01ay credits.',read='Whole native/source statement and proof read before the two complete source-aware checks; no target-unseen credit.',checked_by=actor+'root and cubic_tame_fresh',checked_at=now))
prov.append(dict(statement='Nine bounded MilneJV2021 source findings',role='new',names='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 root and inspect_attachments',sources='C6AMilneJV2021',locators='pp3,5,8,28 at the nine exact SOURCE_FINDINGS locators',new_and_whose='Nine bounded formula, typing and hypothesis repairs, with complete explicit witnesses where needed. No claim of historical priority.',read='Actual reading and page-image scopes are exactly those in the two check events; both full proof and correction scopes retained.',checked_by=actor+'root and inspect_attachments',checked_at=now))
th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
tiers.append(dict(statement_id=label,tier='d',scope='Whole native received-AI compound corollary reconstructed from established classical components; same kernel method, smaller dependencies. No exact human whole-corollary or external novelty claim.',evidence=rel+'; C6-A-FIFTH-SIGN-ROOT/SOURCE',recorded_at=now))
tiers.append(dict(statement_id='Nine bounded MilneJV2021 source findings',tier='a',scope='Open primary author PDF actually inspected at every stated locator by two readers; complete printed bounded repairs and exact read scopes. No whole source or all-dependency reading claimed.',evidence='C6AMilneJV2021; C6-A-MILNE-JV-ROOT/SOURCE',recorded_at=now))
lh,links=load('LIBRARY_LINKS.tsv');assert not any(r['eid']==row['source_id'] for r in links)
links.append(dict(eid=row['source_id'],library_number='101.117',tome='TOME_III_A',label=label,theorem_number='',page=''))
bh,lit=load('LITERATURE.tsv'); milne=next(r for r in lit if r['identifier']=='C6AMilneJV2021')
milne['where_used']=milne['where_used'].replace('bounded source findings under checking','nine checked bounded findings in99_source_findings')
milne['verification']+=' | Nine bounded repairs checked by root and inspect_attachments, with actual images3,5,8,28 viewed by both. Peer complete reading scopepp2–8,p27statement/context,p28; root extra fullpp30–32 scope remains distinct. Complete note311lines and all repairs read by root. Theorem2.5 unchanged after the explicit dual-evaluation repair.'
milne['locator']+=' | Nine exact bounded source-finding locators onpp3,5,8,28'

(A/rel).write_text(proof)
body=A/'TOME_BODY.tex';s=body.read_text();needle='\\input{chapters/01ay_fifth_cover.tex}';assert s.count(needle)==1
body.write_text(s.replace(needle,needle+'\n\\input{'+rel+'}'))
with (A/'chapters/99_source_findings.tex').open('a') as f:f.write(intro+repair+'\n')
# Keep the repaired interface beside its actual use, not only in the appendix.
p=A/'chapters/01ay_fifth_cover.tex';s=p.read_text()
needle='The specific covering, integral module and boundary arguments follow.';assert s.count(needle)==1
s=s.replace(needle,r'''In the period comparison, the differential is
\((de)_0\circ\operatorname{ev}_P^\vee=(dj)_P\), where
\(\operatorname{ev}_P^\vee:T_PC_5\to H^0(C_5,\Omega^1)^\vee\).
The one-dimensional tangent line must not be identified with the
two-dimensional dual space. The complete correction of the note on
Milne's p.~8, and the integration argument preserving Theorem~2.5,
are given in the source-findings appendix, paragraph~\ref{err:milne-jv-5}.
The specific covering, integral module and boundary arguments follow.''')
p.write_text(s)
for name,h,rs in [('INVENTORY.tsv',ih,inv),('CHECK_EVENTS.tsv',eh,events),('LIBRARY_LINKS.tsv',lh,links),('PROVENANCE.tsv',ph,prov),('HUMAN_ACCESS_TIERS.tsv',th,tiers),('LITERATURE.tsv',bh,lit),('SOURCE_FINDINGS.tsv',fh,findings)]:save(name,h,rs)
msg='\n## Fifth-sign corollary and bounded Milne repairs — '+now+'\n\nWhole native101.117 is proved and printed in01az. The actual full Tate kernel and the CM/dihedral exclusion already give the nonfactorization, without waiting for the fifth-CM main or its finite torsion lower fields. Two complete source-aware checks are recorded; the kernel method is retained with fewer dependencies, not called independent. Nine bounded corrections in the12June2021 Milne Jacobian notes are now registered and printed with full repairs and the two actual reading scopes; the dual-evaluation repair is also stated at its use in01ay. These source-credit/correction entries are not counted as new native decisions. The compiled CP10 snapshot at23:22:35.564343UTC predates these edits: its270proved/528checks/157links/48findings scope is preserved; current sources have271proved/532checks/158links/57findings. The main remains blank until its already running full synthesis is read.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(msg)
old='270proved,27known/cited,10263blank/unprocessed;528checks,253human-access,353provenance,157links,84literature'
new='271proved,27known/cited,10262blank/unprocessed;532checks,255human-access,355provenance,158links,84literature'
for p in [B/'README.md',B/'REPORT.md',A/'REPORT.md']:
    s=p.read_text();assert old in s;s=s.replace(old,new,1).replace('decided116whole native occurrences','decided117whole native occurrences',1);p.write_text(s)
target=A/'code/c6_session'/Path(__file__).name
if Path(__file__).resolve()!=target.resolve():shutil.copy2(__file__,target)
print(json.dumps(dict(at=now,counts=dict(collections.Counter(r['status'] for r in inv)),checks=len(events),links=len(links),provenance=len(prov),tiers=len(tiers),literature=len(lit),findings=len(findings),corollary_lines=len(proof.splitlines())),indent=2))
