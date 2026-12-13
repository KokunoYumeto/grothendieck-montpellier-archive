"""Prospective, exact-scope restoration after the second executor loss.

Historical ledgers are read only. Reconstructed current records have their
actual creation time; preserved independent records retain their old seals.
"""
from pathlib import Path
import csv, json, re, hashlib, datetime, shutil, difflib

R=Path(__file__).resolve().parents[1]
REC=R/'records/C2_INTEGRATION'
S=Path('/tmp/series_book_i_c2/recovery/selected_sources')
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2; /root/integrate_tome_a'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def save(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def copy_exact(src,dst,expected=None):
    if expected:assert sha(src)==expected,(src,sha(src),expected)
    if dst.exists():assert dst.read_bytes()==src.read_bytes(),dst
    else:shutil.copyfile(src,dst)
def statement(file,label):
    s=(R/'chapters'/file).read_text()
    for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|example|remark)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',s,re.S):
        if m[2]==label:return m[3].strip()
    raise AssertionError(label)

af,old=read(R/'records/ADJUDICATIONS.tsv');oldmap={x['row_id']:x for x in old}
_,ads=read(REC/'C2_ADJUDICATIONS.tsv');admap={x['row_id']:x for x in ads}
hf,h0=read(R/'records/HUMAN_ENTRY_CENSUS.tsv');hmap={x['row_id']:x for x in h0}
_,hs=read(REC/'C2_HUMAN_ENTRY_CENSUS.tsv');hm={x['row_id']:x for x in hs}
def add_ad(row):
    assert row['row_id'] not in oldmap
    if row['row_id'] in admap:return
    assert set(row)==set(af),(set(row)^set(af))
    ads.append(row);admap[row['row_id']]=row
def add_h(row):
    if row['row_id'] not in hm:hs.append(row);hm[row['row_id']]=row
def decision(rid,cluster,label,file,proof,review,credit,human,relation,status='proved'):
    return dict(row_id=rid,cluster=cluster,mathematical_status=status,checked_scope=statement(file,label),relation_to_input=relation,proof_record=proof,comparison_record=review,credited_to=credit,human_source_placement=human,remaining_admission_work='Exact occurrence mathematical gates passed. Whole-volume provenance, final builds and complete new-PDF visual review remain open.',who=WHO,human_expert_review='none recorded',formal_certificate='none',printed_label=label,recorded_at=NOW,event_id='C2:RESTORED:'+rid,proof_sha256=sha(R/proof),comparison_sha256=sha(R/review))

# Explicit direct answer to the recovered pro-Tor request.
f=R/'chapters/01_local_algebra.tex';s=f.read_text()
cor=r'''\begin{corollary}[The direct positive-Tor reduction]\label{cor:deligne-direct-prozero}
Let $A\to B$ be a homomorphism of Noetherian rings, let $\aI\subset A$
be an ideal, and let $M$ be a finite $B$-module. For every $p>0$ and
every $r\geq1$ there is $s\geq r$ such that the map
\[
 \Tor_p^A(A/\aI^s,M)\longrightarrow\Tor_p^A(A/\aI^r,M)
\]
induced by the quotient $A/\aI^s\to A/\aI^r$ is zero. In particular
this holds for the local Noetherian setting and the reduction $M=B$
in Deligne's letter.
\end{corollary}
\begin{proof}
Set $N=A$ in Theorem~\ref{theorem-deligne-tor}. For $p>0$ the source
pro-system is zero, since $A$ is free over itself. The target is
therefore pro-zero, which means exactly the quantified vanishing
of the stated quotient-induced transition maps. This also follows
from the comparison of systems (1) and (4) in the Stacks Project,
Remark~51.21.9, Tag~0GA5: use its $P\to A$ for the present $A\to B$
and its finite coefficient module for $M$. Positive homology of
system (1), concentrated in degree zero, vanishes. Neither argument
asserts that the individual Tor groups vanish. The example below
shows why the transition maps are indispensable.
\end{proof}

'''
if r'\label{cor:deligne-direct-prozero}' not in s:
    assert s.count(r'\paragraph{The transition maps matter.}')==1
    f.write_text(s.replace(r'\paragraph{The transition maps matter.}',cor+r'\paragraph{The transition maps matter.}'))

rawroot=Path('/tmp/series_book_i_c2/recovery/telegram004_sources')
raw={}
for n in ['O08_C-SA23-ega-060_FULL.raw','MP-SA23-044_FULL.raw']:
    p=rawroot/n;data=json.loads(p.read_text().strip().rstrip(','))
    raw[data['id']]={'file':str(p),'bytes':p.stat().st_size,'sha256':sha(p),'historical_date':data.get('date',data.get('present_status_date',''))}
review=REC/'TELEGRAM004_DISTINCT_BINDING_AFTER_CP03.md'
review.write_text(f'''# Complete-record binding after the second executor loss

Actual current review and derivative creation: {NOW}. Reader: {WHO}.

Both complete raw records were read, including all review/history fields.
The records remain outside the deliverable. Their exact SHA-256 values and
original dates are in the companion JSON. Earlier 4000-character prefixes
did not justify whole-record admission; the new full records remove that
specific access boundary. No missing old C2 event row is invented.

## C-SA23-ega-060

The complete raw statement is the local Noetherian A→B, finite B-module M
equivalence of A-flatness and topological formal projectivity, with the
maximal-ideal topologies. It does not assert discrete Ext vanishing.
Chapter 07's proposition-deligne-strict proves that exact equivalence and
the stronger prescribed free quotient conclusion. Both complete methods
were reread: the continuous-Ext/pro-Tor method and direct formal-projective
lifting → free quotients → ideal-tensor flatness method. In the converse,
flatness constructs prescribed free quotients by a nilpotent finite flag;
the quotients give lifting and a cofinal strict system. Arbitrary coefficient
modules and uniform later open quotients are retained. The printed EGA
0_IV,19.2.2 credit correctly identifies the Yoneda extension criterion.
No extra mathematical assertion appears in the recovered record's suffix.
The existing three stronger occurrences retain tier(d). This fourth old
occurrence is only the human equivalence, tier(a); it joins the same printed
proposition without pretending that Deligne stated all the stronger bounds.

## MP-SA23-044

The original request asks for direct pro-vanishing in the N=A, M=B reduction,
with explicit transitions; its date and historical incompleteness remain
history. The complete modern scope uses any ideal and a finite module over
the Noetherian target. Chapter 01's full two-Koszul-filtration proof was read,
including its finite-degree filtration bounds, coefficient transitions,
cofinal ideals, and canonical quotient-induced edge maps. Setting N=A makes
the positive-degree source zero; this is pro-zero, not just a zero inverse
limit. The new corollary spells out every quantified transition. The existing
k[t], M=k example verifies that individual Tor groups may remain nonzero.

The official Stacks page https://stacks.math.columbia.edu/tag/0GA5 was opened
and read during this current review, all mathematical text, especially
systems(1)/(4) and the paragraph for a Noetherian map P→A. It states the
exact relative comparison needed for positive homology; taking a module in
degree zero yields this corollary, even for a nonlocal Noetherian map. Thus
the corollary is known-and-cited, tier(a). This bounded primary reading does
not recheck all recursively cited dependencies or confer independent proof
credit. No new Deligne scan was viewed.

## Check boundaries

The established isolated full proofs and their actual historical comparisons
are reused at their exact scopes; their bytes, hashes, dates and exposure
boundaries are unchanged. The current action is a distinct source-aware
scope/proof check and prospective occurrence binding. It is not a new blind
reconstruction, a formal certificate, a human review, or a complete-tome gate.
''')
save(REC/'TELEGRAM004_DISTINCT_BINDING_AFTER_CP03.json',{'at':NOW,'reader':WHO,'raw_records':raw,'review_sha256':sha(review),'printed_proofs':{str(x.relative_to(R)):sha(x) for x in [R/'chapters/07_lifting.tex',f]},'historical_records_unchanged':True,'two_prospective_occurrences':True})
o='E:DOSSIER_EGA_SGA:C-SA23-ega-060';m='E:DOSSIER_EGA_SGA:MP-SA23-044'
op='records/independent/DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_FINAL_PROOF_V2.md'
mp='records/independent/DELIGNE_PRO_TOR_ISOLATED_LATEX_NORMALIZED_PROOF.md'
rv=str(review.relative_to(R))
add_ad(decision(o,'DELIGNE_FORMAL_PROJECTIVITY_AND_PRESCRIBED_STRICT_QUOTIENTS','proposition-deligne-strict','07_lifting.tex',op,rv,'Pierre Deligne, letter of 17 October 1966, scans064–065; Grothendieck–Dieudonné, EGA0_IV19.2.1–5 and19.7.1.1; exact source readers and historical AI proof/model credits retained in the existing canonical records. Current complete-record scope review: '+WHO,'Tier(a) for this exact older equivalence only; the printed stronger free-quotient conclusion retains its separate tier(d) placements.','Full Telegram004 JSON recovered and read; exact older equivalence is a clause of the independently proved printed proposition. Added strict bounds are not attributed to this old record.','known-and-cited'))
add_ad(decision(m,'C2 direct Deligne positive pro-Tor','cor:deligne-direct-prozero','01_local_algebra.tex',mp,rv,'Pierre Deligne, letter of17October1966, scan065 direct reduction request; The Stacks Project Authors, Remark51.21.9 Tag0GA5 systems(1)/(4), gives the known general relative comparison. Full two-filtration reconstruction and inherited original AI credits remain in the canonical pro-Tor records. Current specialization and direct proof: '+WHO,'Tier(a): immediate positive-homology specialization of the exact human relative pro-comparison, Stacks0GA5(4).','Whole recovered question/history read. The original N=A,M=B request is answered by the explicitly quantified transition-zero corollary; historical unresolved status/date preserved in the source.','known-and-cited'))
ho=dict(hmap['PAPER:a2e9a6c5a208:proposition-deligne-strict'])
ho.update(row_id=o,whole_entry_tier='a',placement_status='C2 complete recovered record individually placed; equivalence only',checked_scope='Local Noetherian A→B, finite B-module M with maximal-ideal topologies: A-flatness iff topological formal projectivity.',whole_statement_search='Exact human equivalence in Deligne064–065; full recovered record adds no further assertion. Stronger prescribed free quotients belong to separately placed canonical variants.',evidence=ho['evidence']+'; '+rv,root_approval_record='Telegram004 authorized recovery; current exact-scope review '+rv,printed_label='proposition-deligne-strict')
add_h(ho)
comp={'C2MPStacks0GA5':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, Remark51.21.9 (Tag0GA5).','locator':'Systems(1) and(4); paragraph for a Noetherian ring map P→A, displayed current page lines21–54.','actual_reader':WHO,'actual_scope_read':'Entire displayed mathematical remark read; relative comparison specialized to a finite module in degree zero.','access_boundary':'Actual C2 primary-page reading at this recorded review time; recursively cited prerequisites not all reopened.'}}
add_h(dict(row_id=m,whole_entry_tier='a',placement_status='C2 known-and-cited exact corollary',checked_scope=statement('01_local_algebra.tex','cor:deligne-direct-prozero'),human_source_keys='C2MPStacks0GA5',human_exact_locations=comp['C2MPStacks0GA5']['locator'],human_component_tiers=json.dumps(comp),whole_statement_search='An exact human relative comparison is explicitly located; no novelty claim.',evidence=rv,original_reader=WHO,root_approval_record=rv,printed_label='cor:deligne-direct-prozero'))
save(REC/'UNIT_MANIFEST_DELIGNE_DIRECT_RECOVERED.json',[['cor:deligne-direct-prozero','01_local_algebra.tex',['C2 direct Deligne positive pro-Tor'],[m]]])

# Exact preserved finite-projective proof/check bodies, plus a new full binding.
exact=Path('/tmp/series_book_i_c2/recovery/root_exact')
for base,ext in [('FINITE_PROJECTIVE_LIMIT_INITIAL','md'),('FINITE_PROJECTIVE_LIMIT_FINAL','md'),('FINITE_PROJECTIVE_LIMIT_SOURCE_LOG','md'),('FINITE_PROJECTIVE_LIMIT_SECTION','tex')]:
    copy_exact(exact/(base+'_EXACT.'+ext),REC/(base+'.'+ext))
copy_exact(Path('/workspace/scratch/c9c294c96e0c/recovery/FINITE_PROJECTIVE_LIMIT_DISTINCT_REVIEW.md'),REC/'FINITE_PROJECTIVE_LIMIT_DISTINCT_REVIEW.md','664b3befd9268db640d511d66c5c62b342bc5a0fe8df067395f8b31d4ce97823')
initial=(REC/'FINITE_PROJECTIVE_LIMIT_INITIAL.md').read_text();final=(REC/'FINITE_PROJECTIVE_LIMIT_FINAL.md').read_text()
diff=''.join(difflib.unified_diff(initial.splitlines(True),final.splitlines(True),fromfile='INITIAL',tofile='FINAL'))
(REC/'FINITE_PROJECTIVE_LIMIT_INITIAL_FINAL.diff').write_text(diff)
copy_exact(REC/'FINITE_PROJECTIVE_LIMIT_SECTION.tex',R/'chapters/01_projective_limits.tex','e3931167e3ea2a3a36a06a33ab2604e3fc8aec212d578e08f5d1ac23099f6547')
tome=R/'TOME.tex';t=tome.read_text()
if r'\input{chapters/01_projective_limits.tex}' not in t:t=t.replace(r'\input{chapters/01_presentations.tex}',r'\input{chapters/01_presentations.tex}'+'\n'+r'\input{chapters/01_projective_limits.tex}')
tome.write_text(t)
rid='PAPER:ed6ecf963383:thm:24-projective-limit';label='c2projlim:main'
fr=REC/'FINITE_PROJECTIVE_LIMIT_CURRENT_BINDING.md'
fr.write_text(f'''# Exact finite-projective occurrence binding

Actual binding {NOW}, by {WHO}. The exact recovered ed6 source statement
at lines728–739 was read and compared with the new complete section. All four
hypotheses agree: surjective ring transitions with locally nilpotent kernels,
finite projective first module, finite flat modules at every level, and the
stated compatible base-change isomorphisms. Both conclusions agree. The source
explicitly credits Stacks0D4B. The canonical module theorem is distinct from
the later formal-sheaf equivalence, which is not admitted by this binding.

The exact INITIAL, FINAL, source log and LaTeX recovered from root's immutable
native note have their original bytes. The actual INITIAL–FINAL unified diff
was regenerated from those two complete bodies. The separately read and
verified distinct review remains timestamped06:49:52; no repeated blind proof
is asserted now. Both complete methods remain in print: compatible idempotent
matrices, including the finite-flat nil-kernel proof without finite
presentation, and the global henselian projective lift. The symbolic matrix
and negative-control evidence belongs to the preserved review, not a new run.

Only PAPER:ed6ecf963383:thm:24-projective-limit is admitted. D11-51037's broader
whole record, MP-D11-3028 and D11-51036 are not inferred from a shared topic.
''')
add_ad(decision(rid,'C2 known finite projective inverse limits',label,'01_projective_limits.tex','records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_FINAL.md',str(fr.relative_to(R)),'The Stacks Project Authors, Lemma15.13.4 Tag0D4B (exact known statement); supporting Tags0CT7,0D4A,0D48,0BC6. Fresh statement-only reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root, sealed06:39:05; distinct complete review by '+WHO+'. Both valid proof methods retained.','Tier(a): exact human statement, Stacks0D4B.','Exact current ed6 statement and all four hypotheses read and compared; no formal-sheaf equivalence or broader old dossier record is silently bound.','known-and-cited'))
pc={'C2FiniteProjectiveStacks':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, Lemma15.13.4 (Tag0D4B).','locator':'0D4B exact theorem; supporting0CT7,0D4A,0D48,0BC6.','actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; distinct reviewer /root/integrate_tome_a','actual_scope_read':'Root source log preserves its seven exact primary readings; distinct reviewer reopened0D4B,0CT7,0D4A,0D48,0BC6 and checked both full methods.','access_boundary':'Actual source log and native-preserved distinct review; no recursive complete-Stacks reading.'}}
add_h(dict(row_id=rid,whole_entry_tier='a',placement_status='C2 exact known theorem individually placed',checked_scope=statement('01_projective_limits.tex',label),human_source_keys='C2FiniteProjectiveStacks',human_exact_locations=pc['C2FiniteProjectiveStacks']['locator'],human_component_tiers=json.dumps(pc),whole_statement_search='Exact primary human theorem found and read; no novelty claim.',evidence='records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_SOURCE_LOG.md; records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_DISTINCT_REVIEW.md',original_reader=pc['C2FiniteProjectiveStacks']['actual_reader'],root_approval_record=str(fr.relative_to(R)),printed_label=label))
save(REC/'UNIT_MANIFEST_FINITE_PROJECTIVE_LIMIT.json',[[label,'01_projective_limits.tex',['C2 known finite projective inverse limits'],[rid]]])

# Original Q27 context is now available, and is compared, not guessed from a title.
orig=S/'83465f79741e__VOL_III_D_SCHEMES_18_derived_adjoints.tex';cur=S/'d62d89e1cccd__paper.tex'
bodies=[]
for p in [orig,cur]:
    text=p.read_text();bodies.append(text[text.index(r'\section{Diagram cohomology and the two total topoi}'):text.index(r'\section*{Method and availability}')])
assert bodies[0]==bodies[1]
qr=REC/'Q27_E_ALIAS_DISTINCT_BINDING_AFTER_CP03.md'
qr.write_text(f'''# Recovered original Q27 context: distinct binding

Actual check {NOW}, {WHO}. Original conventions and theorem lines90–192
were read. They explicitly permit unital noncommutative rings, use left
modules and flatness against right modules, and give precisely general(L)
and(H), without(F). All three extra conclusions and the comma coefficients
match the full current printed theorem, not the earlier commutative core.
The entire mathematical section body from the first named section to Method
and availability was compared byte for byte: {len(bodies[0].encode())} bytes,
SHA256 {hashlib.sha256(bodies[0].encode()).hexdigest()}. Root's independently
recorded slightly larger extraction window is also identical; the different
lengths are extraction boundaries, not different mathematics.

The original file SHA is {sha(orig)}; current source SHA {sha(cur)}.
The fresh full noncommutative Q27 FINAL and its complete distinct review are
already preserved under Q27_FULL and Q27_FULL_DISTINCT_REVIEW. The recovered
E occurrence now has the same complete context and proof as that current
paper. This prospectively removes only the old-context access blocker. Earlier
records truthfully saying the context was unavailable remain unchanged.
It supplies no additional independently executed proof, no extra method and
no automatic admission of any other diagram/nerve occurrence.
''')
qe='E:VOL_III_D_SCHEMES:theorem-derived';base=admap['PAPER:d62d89e1cccd:theorem-derived'];qrow=dict(base)
qrow.update(row_id=qe,relation_to_input='Exact original source conventions and whole mathematical body now read/compared, as recorded in '+str(qr.relative_to(R))+'. All noncommutative and extra clauses coincide.',comparison_record=str(qr.relative_to(R)),comparison_sha256=sha(qr),recorded_at=NOW,event_id='C2:Q27_E_CONTEXT_RECOVERED',remaining_admission_work='Exact original occurrence context and complete theorem gates passed; whole-tome and final-PDF gates remain open.')
add_ad(qrow)
qh=dict(hm['PAPER:d62d89e1cccd:theorem-derived']);qh.update(row_id=qe,evidence=qh['evidence']+'; '+str(qr.relative_to(R)),root_approval_record=str(qr.relative_to(R)));add_h(qh)
qm=REC/'UNIT_MANIFEST_Q27_FULL_CURRENT.json';qu=json.loads(qm.read_text())
if qe not in qu[0][3]:qu[0][3].append(qe)
save(qm,qu)

write(REC/'C2_ADJUDICATIONS.tsv',af,ads);write(REC/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,hs)
extra=REC/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';ex=json.loads(extra.read_text()) if extra.exists() else {'sources':{}}
ex['sources'].update(comp);ex['sources'].update(pc);save(extra,ex)
ef=['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids']
events=[]
def event(label,date,typ,outcome,evidence,scope,independence):events.append(dict(statement_id=label,date=date,who=WHO,type=typ,outcome=outcome,scope=scope,evidence=evidence,independence=independence,linked_statement_ids=label))
event('proposition-deligne-strict',NOW,'complete recovered record and full proof scope check','PASS exact older equivalence; new fourth binding',rv,'Older formal-projectivity equivalence only; stronger printed free-quotient bounds retain separate placements.','Source-aware; original isolated proof and dated review unchanged.')
event('cor:deligne-direct-prozero',NOW,'complete recovered question, direct proof and human source check','PASS explicit quotient-induced positive-Tor pro-zero corollary',rv,'Any Noetherian map, finite target module, every fixed positive degree and exact later transition.','Source-aware direct specialization; no new blind full theorem credit.')
event('c2projlim:main','2026-12-11T06:39:05+00:00','preserved statement-only reconstruction FINAL','PASS exact finite-projective theorem','records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_FINAL.md; records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_SOURCE_LOG.md','Four hypotheses and both canonical conclusions.','Original sealed execution recovered exactly from native text; timestamp is not a new execution after restoration.')
events[-1]['who']='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root'
event('c2projlim:main','2026-12-11T06:49:52+00:00','preserved distinct source-aware full proof review','PASS both complete methods','records/C2_INTEGRATION/FINITE_PROJECTIVE_LIMIT_DISTINCT_REVIEW.md','Finite-flat nil-kernel lemma, compatible idempotents and henselian global lift.','Original native-preserved review; no repeated independent reconstruction claimed.')
event('c2projlim:main',NOW,'exact current occurrence binding','PASS only PAPER ed6 projective-limit',str(fr.relative_to(R)),'Exact source hypotheses and both conclusions; broader formal-sheaf entries excluded.','Source-aware scope binding.')
event('thm:c2q27:derived-lower-shriek',NOW,'recovered original context and full-body comparison','PASS exact E alias with noncommutative conventions',str(qr.relative_to(R)),'Full current theorem and its original E-context, including all extra clauses.','New source-aware binding; full fresh independent proof was already executed and preserved.')
write(REC/'RESTORED_ADDITIONS_CHECK_EVENTS.tsv',ef,events)
save(REC/'RECOVERY_AFTER_CP03/CHECKED_ADDITIONS_RECEIPT.json',{'at':NOW,'added_occurrences':[o,m,rid,qe],'new_units':['cor:deligne-direct-prozero','c2projlim:main'],'historical_ledgers_immutable':True,'new_build_or_visual_pass':False,'raw_source_bodies_in_project':False})
print(json.dumps({'at':NOW,'prospective_additions':4,'new_units':2}))
