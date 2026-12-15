from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,shutil,collections

B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';W=A/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat();rel='chapters/01av_gentle_frames.tex'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(n):
    with (A/n).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
    with (A/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
expected={
    W/'C6_gentle_harmonic_canonical_proposal.tex':'e6277e75abec1b9d5ef59e98d8841a65e80da26b9f68ae44e8165778a7c24fbe',
    W/'C6_gentle_harmonic_mod16.tex':'242e0ad6cb653a8db6dc60737043a227f915be85ee0c0b4b515cb049d6c9b1c4',
    W/'C6_gentle_harmonic_canonical_comparison.md':'7fb6b34f0f0f47b9ec1f8eb98dbbbb1ccdefc765f280449b703fb97b5e90f63b',
}
for p,h in expected.items():assert sha(p)==h,p
ih,inv=load('INVENTORY.tsv');by={r['row_id']:r for r in inv}
raw={r['row_id']:r['source_statement'] for r in inv}
native={
    'A-66d2d1c73c9fd63f2fd8':('lem:eighth-two-normalized-gentle','152.190'),
    'A-7f71594cb04642fecb5e':('prop:c6gentle-frame-homomorphisms','152.168'),
}
pending='A-3821949800be4d92b09e'
assert all(not by[r]['status'] for r in list(native)+[pending])
proposal=(W/'C6_gentle_harmonic_canonical_proposal.tex').read_text()
# Only the completed supporting/native lemma scopes are printed now.
# The entire main theorem remains in useful WIP until its required
# separate target-unseen whole-statement proof is supplied.
start=proposal.index(r'\begin{theorem}[Eighth-root compatibility')
gate=proposal.index(r'\subsection{The separate Schreier-kernel question}')
tail=proposal[gate:proposal.index('The preceding gentle theorem uses',gate)]
src=proposal[:start]+tail
src=src.replace('% Proposed insertion only. The complete 606-line source-aware note is preserved.\n% No independent procedure is claimed by this canonical synthesis.\n','',1)
src=src.replace(r'\section{The gentle harmonic frame and its eighth-root residue}',r'\section{The two gentle frames and their dyadic congruences}',1)
src=src.replace(r'\subsection{The frame coordinate and the complete gentle residue}',r'\subsection{The frame coordinate and the two norm-one targets}',1)
src=re.sub(r'\\paragraph\{([^{}]*)\}',lambda m:r'\par\medskip\noindent\textbf{'+m[1]+r'}\enspace',src)
newlabels=re.findall(r'\\label\{([^{}]+)\}',src)
assert len(newlabels)==len(set(newlabels))
oldlabels=set()
for p in (A/'chapters').glob('*.tex'):
    oldlabels.update(re.findall(r'\\label\{([^{}]+)\}',p.read_text()))
assert not oldlabels&set(newlabels)
assert not (A/rel).exists();(A/rel).write_text(src)
body=A/'TOME_BODY.tex';s=body.read_text();marker=r'\input{chapters/01au_harmonic_formal_obstruction.tex}'
assert s.count(marker)==1;body.write_text(s.replace(marker,marker+'\n'+r'\input{'+rel+'}',1))
statements={}
for m in re.finditer(r'\\begin\{(lemma|proposition|theorem)\}.*?\\end\{\1\}',src,re.S):
    for label in re.findall(r'\\label\{([^{}]+)\}',m.group()):
        statements[label]=m.group()
labels=['prop:c6gentle-signed-frame','lem:eighth-two-normalized-gentle','prop:c6gentle-frame-homomorphisms']
eh,events=load('CHECK_EVENTS.tsv');new=[]
def event(suffix,actor,scope):
    cid='C6-A-GENTLE-FRAMES-'+suffix
    assert not any(e['check_id']==cid for e in events)
    e=dict(statement_id='; '.join(labels),date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type='targeted proof check',outcome='PASS for both whole native lemmas and the complete supporting signed construction',
           scope=scope,record=rel+'; records/work_in_progress/C6_gentle_harmonic_mod16.tex; records/work_in_progress/C6_gentle_harmonic_canonical_comparison.md',check_id=cid)
    events.append(e);new.append(e)
event('SOURCE','inspect_attachments',
      'The original frame definition in H17 def:rho360–363, preceding/following frame proofs, and the explicit marking comparison in gentle variant prop-qc-published-cm-parity1681–1685 were read. Full indexed LIBRARY_UNITS record316 native152.190 and294 native152.168 proofs were compared. The original November eighth_two_compatibility.tex was unavailable. The606-line source-aware proof reconstructs actual gentle modular/signed braid and matrix interfaces; the502-line synthesis retains all distinct methods, including both cubic level-four proofs.')
event('ROOT','root',
      'Root read every line of the606-line derivation, all502 final synthesis lines, the complete comparison including its added152.168 clauses, complete indexed proofs294/316/332 and H17 source334–384. Re-derived modular invertibility/purity, signed central-degree elimination and the alternative square/cube central tests, D uniqueness from the braid relation, both exact centralizations, class-two f/beta calculations, mod16 shear, frame additivity/parity, both ordered homomorphism laws, integral centralizer rings and both cubic level-four proofs. Finite matrix entries were checked algebraically; no new program rerun is claimed. Existing universal q16/program evidence retains its original scope.')
event('COMPARISON','root and inspect_attachments',
      'Native152.190 uses the original diagonal frame coordinate, and152.168 includes BOTH full integral T and W on M0. The cleaned Ihara contextual prelude does not identify a gentle Schreier kernel. The exact additional kernel inclusion is proved necessary and sufficient. The AI source norm expression is corrected by distinguishing trace-one Rcal=UL, determinant a²+ab+b², from Eisenstein R=-Rcal, determinant a²-ab+b². This is not a human erratum. Parent’s initial factor-two hint was rejected before synthesis; H17 defines the undoubled frame coordinate. Native source cells remain unchanged. No whole-main independent procedure is claimed.')
for rid,(lab,num) in native.items():
    r=by[rid];r.update(statement=statements[lab],printed_label=lab,status='proved',
        place='Chapter1; '+rel+'; pending scheduled CP08 pagination.',
        credited_to='Received H17/GT_AFTER_H17 AI frame constructions; human Herfort–Ribes and Harbater–Schneps inputs at exact cited scopes; current complete gentle reconstruction and direct integral cubic alternative.',
        reason='Every clause of the native lemma is proved on its original gentle domain, with the original frame definition and actual signed representations.',
        origin='Received AI result and method; complete current source-aware reconstruction.',
        statement_faithfulness='Literal native statement and full indexed proof compared. Frame coordinate is recovered from H17 verbatim; source_statement bytes are unchanged.',
        formal_or_ai_check='Two source-aware same-model readings and full algebraic re-derivations; earlier universal finite computation is used only at its recorded scope. No blind independent procedure or human review.',
        human_expert_review='No human expert manuscript review claimed.',
        processing_state='Whole native lemma integrated immediately after completed checks.',
        publication_boundary='No equality of the gentle frame and Schreier/Ihara coordinates, no enlarged full-GT scalar theorem, and no new actual division field claim.')
    c=json.loads(r['checks']);c.setdefault('this_run',[]).extend(new);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
lab=labels[0];sid='C6:TOME_III_A:'+lab;aid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20]
assert aid not in by
r={k:'' for k in ih}
r.update(row_id=aid,source='ours',source_locator=rel,source_id=sid,id_namespace='C6',kind='proposition',
    statement=statements[lab],source_statement=statements[lab],printed_label=lab,status='proved',
    place='Chapter1; '+rel+'; pending scheduled CP08 pagination.',
    checks=json.dumps({'this_run':new},ensure_ascii=False,separators=(',',':')),
    credited_to='Herfort–Ribes full profinite torsion/centralizers; Harbater–Schneps gentle braid scope; received H17 frames; current source-aware signed construction and matrix derivation.',
    reason='Load-bearing actual gentle signed-action interface, proved in full before applying either native lemma.',
    origin='Current supporting deduction with explicit source/method credits.',
    statement_faithfulness='Actual signed B3 action and two designated pure frames, with continuous unique normalized D; no projective ambiguity is suppressed.',
    formal_or_ai_check='Full source-aware derivation and root re-derivation; no new independent main theorem credited.',
    human_expert_review='No human expert manuscript review claimed.',processing_state='Integrated supporting proposition.',
    inherited_check_count='0',source_classification_as_received=json.dumps({'kind':'proposition','source':'current C6 supporting deduction'}),
    publication_boundary='Gentle multiplier-one domain only; existing full-GT deeper comparisons retain their original hypotheses.')
inv.append(r)
# Preserve the useful main-theorem checks, without deciding that main.
main_events=[]
for suffix,actor,scope in [
    ('SOURCE','inspect_attachments','Complete source-aware main152.206 assembly in the502-line proposal, including native indexed record332, all arithmetic field/kernel clauses, whole gentle frame identity and final full-GT discrepancy. No separate target-unseen procedure supplied by this check.'),
    ('ROOT','root','Root read the entire main statement and indexed proof332 and re-derived every clause of the source-aware502-line proposal from the verified gentle components and already proved Gaussian division field. The whole-main separate proof requirement remains outstanding; the native status stays blank, and this uncompleted main is retained in WIP.')
]:
    e=dict(statement_id='thm:eighth-two-compatibility',date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,
           type='targeted proof check',outcome='Source-aware whole proof checked; separate target-unseen main procedure outstanding',scope=scope,
           record='records/work_in_progress/C6_gentle_harmonic_canonical_proposal.tex',check_id='C6-A-GENTLE-EIGHTH-'+suffix)
    assert not any(x['check_id']==e['check_id'] for x in events)
    events.append(e);main_events.append(e)
c=json.loads(by[pending]['checks']);c.setdefault('this_run',[]).extend(main_events);by[pending]['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
assert all(raw[r['row_id']]==r['source_statement'] for r in inv if r['row_id'] in raw)
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,events)
lh,links=load('LIBRARY_LINKS.tsv')
for rid,(lab,num) in native.items():
    assert not any(x['eid']==by[rid]['source_id'] for x in links)
    links.append(dict(eid=by[rid]['source_id'],library_number=num,tome='TOME_III_A',label=lab,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
ph,prov=load('PROVENANCE.tsv');th,tiers=load('HUMAN_ACCESS_TIERS.tsv')
for lab in labels:
    prov.append(dict(statement=lab,role='Complete native/supporting gentle scope and distinct methods',
        names='Received H17/GT_AFTER_H17 AI authors; Herfort, Ribes, Harbater, Schneps; inspect_attachments and root',
        sources='C5AH17RelationIV2026; C5AArithmeticQuotientNov2026; C5AHerfortRibes1985; IVHS2000',
        locators='H17 def:rho and lem:rho; full indexed294/316; HR Theorems A–B p155/B-prime p159; HS Section1.3 Propositions3–4 author13–16.',
        new_and_whose='Complete gentle signed lift/D calculation; all native scopes; both central-exponent proofs and both cubic level-four methods retained. No duplicate universal q16 or full-GT proof.',
        read='Full606-line source-aware note, full502-line synthesis/comparison and exact native/H17 sources; primary HS readings separately C6-A-HS-SOURCE/ROOT.',
        checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',checked_at=now))
    tiers.append(dict(statement_id=lab,tier='d',scope='Current complete deduction from exactly cited human full profinite interfaces and received AI constructions. Human primary scopes are recorded separately; no new human expert or blind-independent proof.',
        evidence=rel+'; C6-A-GENTLE-FRAMES-SOURCE/ROOT/COMPARISON',recorded_at=now))
save('PROVENANCE.tsv',ph,prov);save('HUMAN_ACCESS_TIERS.tsv',th,tiers)
bh,lit=load('LITERATURE.tsv')
for r in lit:
    if r['identifier'] in {'C5AH17RelationIV2026','C5AArithmeticQuotientNov2026','C5AHerfortRibes1985','IVHS2000'}:
        r['where_used']+=' | '+rel+'.'
    if r['identifier']=='C5AH17RelationIV2026':
        r['verification']+=' | Current root/worker read334–384, including full frame proof, exact original def:rho360–363 and frame-parity proof. No global gentle Schreier identification is inferred from that source.'
save('LITERATURE.tsv',bh,lit)
note='\n## Gentle frames and full native modulo-sixteen lemma integrated — '+now+'\n\nNative152.168 and152.190 are proved on their original gentle domains, with one supporting signed-action proposition. The original H17 frame definition is printed verbatim. Both integral T/W homomorphisms, actual signed centralizers and dyadic level-four targets are proved; the cubic level retains both finite-centralizer and integral-abelianization methods. The full modulo16 lemma includes beta in gamma3F. An Ihara-kernel reinterpretation has the exact additional kernel-inclusion gate. The source-aware whole152.206 proof is retained with two actual proof checks, but its status remains blank pending a separate target-unseen main procedure. An attempted separate worker was exposed to a proof-outline by list_agents and is now correctly classified source-exposed. No native source cell changed.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md',A/'OPEN_DECISIONS.md']:
    with p.open('a') as f:f.write(note)
with (A/'DECISIVE_STEPS.md').open('a') as f:
    f.write(r'''

## C6: original gentle frame, signed lifts and both dyadic targets

The recovered definition \([\beta_h^{-1}]=(\rho_2^{\rm fr},\rho_2^{\rm fr})\) removes an editorial coordinate ambiguity without asserting equality with a gentle Schreier coordinate. Actual pure conjugators construct the braid lift before any matrix quotient. The degree map kills its central exponent; the distinct square/cube checks \(2e=0\), \(3e=0\) are also retained. The braid relation forces the lower-left matrix entry to be \(-1\), because the alternative would contradict surjectivity, and determines the unique upper-unipotent intertwiner. This proves both signed centralizations. The class-two three-cycle and interchange then give the full integral \(\beta_h\in\gamma_3F\) statement before reduction modulo16.

The cubic level-four condition has two complete methods: the three nonidentity elements of \(V_4\) fail to centralize \(UL\), while independently \((I-J)[A_h]=0\), \(\det(I-J)=3\), proves \(A_h\in F'\). The norm form must follow the actual basis: \(UL\) has trace one and determinant form \(a^2+ab+b^2\); the Eisenstein generator \(-UL\) has form \(a^2-ab+b^2\). The precise additional gate for the cleaned Ihara-kernel reading is \(\ker\rho_2^{\rm sch}\subseteq\ker\rho_2^{\rm fr}\). No factor two or full-GT-domain enlargement is inserted.
''')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(events),'links':len(links),'tiers':len(tiers),'provenance':len(prov),'chapter_lines':len(src.splitlines()),'pending_main_status':by[pending]['status']},indent=2))
