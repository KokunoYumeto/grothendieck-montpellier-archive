#!/usr/bin/env python3
"""Create a new presentation/application proposal; never apply master mutations.

This program reads the actual source-integrated pending argument. It does not
claim a final build, pagination, theorem admission or a successful main proof.
Earlier frozen packets and statements are retained verbatim in the new annexes.
"""
from __future__ import annotations
import csv, hashlib, io, json, re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PREFIX='CH03_GLOBAL_PENDING_FOLLOWON_'
BASE='records/CH03_CONSOLIDATED_'
ENV=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|remark|example|correction|proposal)\}(.*?)\\end\{\1\}',re.S)
OPEN={'thm:ch03-surface-integral-degree','cor:ch03-surface-pg-zero-albanese','thm:ch03-surface-chow-relation','cor:ch03-surface-tate-consequences'}
KNOWN={'lem:ch03-surface-nested'}
OBSTRUCTION={'lem:ch03-surface-arrow','lem:ch03-surface-trace-surjectivity','prop:ch03-surface-quot-theory','lem:ch03-surface-fixed-map','lem:ch03-surface-rank-one-family','lem:ch03-surface-point-obstruction','lem:ch03-surface-relative-pullback','lem:ch03-surface-low-excess'}
MARKED={'lem:ch03-surface-marked-recursion','prop:ch03-surface-chow-universality'}
MASTER=['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']
R_INTEGRATION='records/CH03_PENDING_SURFACE_ARGUMENT_INTEGRATION.json'
R_OBS=['records/CH03_BLIND_SURFACE_OBSTRUCTION_ROOT_READ.json','records/CH03_BLIND_SURFACE_PRIMARY_AUDIT_ROOT_READ.json','records/CH03_SURFACE_FAMILY_METHOD_INTEGRATION_RECEIPT_2026-12-05.json']
R_MARKED=['records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json']
R_GLOBAL=['records/CH03_SURFACE_GLOBAL_CANDIDATE_ROOT_COMPARISON.json','records/CH03_ROOT_CONSOLIDATION_ANNEX_REVIEW_POST14.json','records/derivations/ch03_surface_third_blind_final_hash_receipt_2026-12-05.json','records/derivations/ch03_surface_third_exposed_final_manifest_2026-12-05.json']

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def obj(p):return json.loads((ROOT/p).read_text())
def tab(p):
    with (ROOT/p).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def refs(names):return compact([{'path':x,'sha256':sha(ROOT/x)} for x in names])
def norm(s):return re.sub(r'\s+',' ',s).strip()
def graph(start='TOME.tex'):
    paths=[]
    def rec(n):
        p=ROOT/n
        if p in paths:return
        paths.append(p)
        s=re.sub(r'(?m)^\s*%.*$','',p.read_text())
        for n in re.findall(r'\\(?:input|include)\{([^}]+)\}',s):
            q=ROOT/(n if n.endswith('.tex') else n+'.tex')
            if q.exists():rec(q.relative_to(ROOT))
    rec(start);return paths

LOCAL_LIMITS={
'lem:ch03-surface-arrow':'Finite presentation and base flatness; actual derived arrow maps and arbitrary-base descent, not a tangent K-class alone.',
'lem:ch03-surface-trace-surjectivity':'The pg=0 case and the ample inequality K c1(Q0)>r K^2 are separate. The trace-dual condition is annihilation by a section, not support alone.',
'prop:ch03-surface-quot-theory':'Only the two declared surface settings. Actual determinant fiber and obstruction morphism, not virtual rank alone; global Chow conclusion remains OPEN.',
'lem:ch03-surface-fixed-map':'Map to the actual fixed cotangent complex; no equality with the invariant restricted classical cotangent complex is assumed.',
'lem:ch03-surface-rank-one-family':'Finitely presented base-flat torsion quotients; finite-flat residual scheme and arbitrary base change. No arbitrary-base removal of hypotheses from a noetherian duality theorem.',
'lem:ch03-surface-point-obstruction':'Correct derived shifts and ideal sign; actual point obstruction bundle and smooth compatible obstruction theory are essential.',
'lem:ch03-surface-relative-pullback':'Actual compatible relative determinant triangle, not equality of K-classes; unrestricted rank-one arrow-Quot theory is the target.',
'lem:ch03-surface-low-excess':'Actual tensor/composition morphism of theories gives the Euler factor over a possibly singular divisor scheme.',
'lem:ch03-surface-canonical-sign':'Auxiliary pg=q=1 and ample K; empty coefficient1 and canonical coefficient-s for unspecified integer s>0; no substitution s=1.',
'prop:ch03-surface-auxiliary-fiber':'Actual low Picard support and high smooth fiber restriction for the four ordered pairs; all operational insertions and generic multiplicities retained.',
'lem:ch03-surface-nested':'Known EGL nested geometry and pushdown; v1 sign error in the dual Chern ratio is corrected. No new project-owned theorem or full published-paper audit claimed.',
'lem:ch03-surface-marked-recursion':'Finite polynomial in the named line, tangent, ideal and derived-dual classes, structural projections and two fixed output factors. No arbitrary output-changing maps or bundle classes.',
'prop:ch03-surface-chow-universality':'A prescribed formal graph rule selects c_* for the specified fiber expression; no uniqueness on a single surface and no nonzero total coefficient inferred.',
'lem:ch03-surface-characteristic-vector':'Minimal surface with 1<=K0^2<=8, pg=q=0 and the stated characteristic unimodular lattice. Exact integral reflections and line lifting retained.',
'lem:ch03-surface-positive-pairing':'The prescribed blowups and negative orthogonal alpha; effective P, m_P>=0, alpha P!=0. No nefness assumption on the blown-up canonical class.'}

def disposition(label):
    if label in OPEN:
        return 'OPEN in this tome; printed as a Proposed statement. Complete argument retained, but no successful independent statement-only main-theorem reproof and no global theorem admission.'
    if label in KNOWN:
        return 'Known, cited at the exact opened EGL scope, with the recorded convention/sign correction; retained local input, no project novelty claim.'
    if label in OBSTRUCTION:
        return 'Locally checked construction at its stated finite-presentation/base-flat hypotheses; separate statement-first auxiliary reconstruction and primary applicability audit retained. Its global application remains within the OPEN proposed argument.'
    if label in MARKED:
        return 'Locally checked marked-output/formal-graph consequence at the exact named-class and structural-projection scope; separate local reconstruction retained. No global coefficient nonvanishing or main theorem is inferred.'
    return 'Locally checked at the exact stated auxiliary or lattice/effectivity hypotheses, with exposed comparison and bounded controls retained; no reset to a blind global proof and no global admission.'

def main():
    frozen=obj('records/CH03_POST_CP14_DELTA_RECEIPT.json')
    for n,h in frozen['outputs'].items():assert sha(ROOT/n)==h,(n,'frozen delta changed')
    protected={n:sha(ROOT/n) for n in MASTER}
    for pattern in ['CH03_CONSOLIDATED_*','CH03_EDITORIAL_*','CH03_POST_CP14_DELTA_*','CH03_COMPLETE_*','CH03_TAILS_SUPPLEMENT_*']:
        for p in (ROOT/'records').glob(pattern):
            if p.is_file():protected[str(p.relative_to(ROOT))]=sha(p)
    integration=obj(R_INTEGRATION)
    oldfile=ROOT/integration['history_path']/'03_surface_zero_cycles.tex'
    assert sha(oldfile)==integration['before']['chapters/03_surface_zero_cycles.tex']
    p=ROOT/'chapters/03_surface_zero_cycles.tex';s=p.read_text();snapshot=sha(p)
    proof_re=re.compile(r'(\\begin\{proof\}(?:\[[^\n]*\])?)\n(.*?)\\end\{proof\}',re.S)
    oldproofs=list(proof_re.finditer(oldfile.read_text()));currentproofs=list(proof_re.finditer(s))
    stripped=[re.sub(r'(?m)^\\label\{proof:ch03-surface-[^}]+\}\n','',x[2]) for x in currentproofs]
    assert len(oldproofs)==len(currentproofs)==19 and [x[2] for x in oldproofs]==stripped
    proof_rows=[]
    for i,(before,after,plain) in enumerate(zip(oldproofs,currentproofs,stripped),1):
        anchor=re.search(r'\\label\{(proof:ch03-surface-[^}]+)\}',after[2])[1]
        proof_rows.append({'proof_order':i,'proof_anchor':anchor,'old_heading':before[1],'current_heading':after[1],'heading_changed':before[1]!=after[1],'old_mathematical_body_sha256':hashlib.sha256(before[2].encode()).hexdigest(),'current_body_without_new_anchor_sha256':hashlib.sha256(plain.encode()).hexdigest(),'body_exactly_equal':before[2]==plain})
    allpaths=graph();assert p in allpaths
    old=tab('records/CH03_POST_CP14_DELTA_GLOBAL_FORMAL_ENVIRONMENTS.tsv');oldmap={x['label']:x for x in old}
    frozenformal=tab(BASE+'FORMAL_ENVIRONMENTS.tsv');dest={x['label']:x['exact_inventory_destinations'] for x in frozenformal if x['label']}
    envs=[]
    for m in ENV.finditer(s):
        labels=re.findall(r'\\label\{([^}]+)\}',m[2]);labels=[x for x in labels if not x.startswith(('eq:','proof:'))]
        assert len(labels)==1
        lab=labels[0];assert lab in oldmap
        assert m[1]==('proposal' if lab in OPEN else oldmap[lab]['kind'])
        if lab in OPEN:assert 'Status: open in this tome.' in m[2]
        anchor=integration['proof_anchors'][lab];assert s.count('\\label{'+anchor+'}')==1
        evidence=[R_INTEGRATION]+(R_OBS if lab in OBSTRUCTION else R_MARKED if lab in MARKED else R_GLOBAL)
        if lab in KNOWN:evidence=[R_INTEGRATION,'records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json','records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json']
        envs.append({'formal_id':'GLOBAL-PENDING-'+str(len(envs)+1).zfill(2),'label':lab,'old_kind':oldmap[lab]['kind'],'current_kind':m[1],'old_statement_tex':oldmap[lab]['current_body_tex'],'current_statement_tex':m[2].strip(),'statement_comparison':'Explicit OPEN status and proposal heading; connectedness clarification is recorded separately if present.' if lab in OPEN else 'Same local mathematical statement; prior checks retained.','current_source_lines':f'{s[:m.start()].count(chr(10))+1}-{s[:m.end()].count(chr(10))+1}','current_source_sha256':snapshot,'proposed_mathematical_status':disposition(lab),'scope_limit':LOCAL_LIMITS.get(lab,'No global conclusion is certified by exposed no-defect audits or finite controls; q=0 remains required for pure-Tate power/Hilbert conclusions.'),'proof_anchor':anchor,'proof_body_preserved':True,'exact_prior_inventory_destinations':dest[lab],'evidence':refs(evidence),'actual_integration':'included in recursive source input; final build/layout/pages still separate','master_application':'not applied; requires exact root approval'})
    assert len(envs)==19 and sum(x['current_kind']=='proposal' for x in envs)==4
    findings=(ROOT/'records/CH03_GLOBAL_PENDING_FINDINGS_PROPOSED.tex').read_text()
    starts=list(re.finditer(r'^\\paragraph\{([^}]+)\}',findings,re.M));assert len(starts)==19
    frows=[]
    for i,m in enumerate(starts):
        block=findings[m.start():starts[i+1].start() if i+1<len(starts) else len(findings)].strip()
        result=re.search(r'\\ref\{([^}]+)\}',block)[1]
        anchor=re.search(r'\\pageref\{([^}]+)\}',block)[1]
        assert result==envs[i]['label'] and anchor==envs[i]['proof_anchor']
        frows.append({'finding_id':'GLOBAL-FIND-'+str(i+1).zfill(2),'label':result,'title':m[1],'proposed_tex':block,'root_accepted_action':'retain known input in formal/literature ledger; do not advertise as a new finding' if result in KNOWN else 'integrate as a distinct entry, with connectedness explicit in degree/Albanese summaries','status':disposition(result),'actual_entry_count':0 if result in KNOWN else 1,'proof_pageref':anchor,'publication_gate':'Root exact production/build verification; no invented page number'})
    clauses=[]
    envmap={x['label']:x for x in envs}
    for x in tab(BASE+'REMAINING_GATES.tsv')[:31]:
        label=x['draft_label'];e=envmap.get(label)
        if e:status=e['proposed_mathematical_status'];role='global OPEN proposal' if label in OPEN else 'retained checked local input/result'
        elif x['gate_id']=='INTEGRAL-CLOSURE':status='Known conditional torsion/divisibility upgrade is retained; applicability of the required global rational Chow conclusion remains OPEN.';role='conditional consequence within the open global argument'
        else:status='Exact calculation, insertion or case distinction retained in the complete proposed argument with its exposed audit. It does not independently establish the full global Chow relation/nonzero coefficient chain.';role='attached non-environment component of the OPEN global argument'
        clauses.append({'gate_id':x['gate_id'],'exact_clause':x['exact_clause'],'old_limit':x['exact_limit'],'old_record_json':compact(x),'current_role':role,'current_mathematical_status_proposed':status,'source_label':label,'current_line':next((s[:m.start()].count(chr(10))+1 for m in re.finditer(r'\\label\{'+re.escape(label)+r'\}',s)),''),'retention':'all original proof text, source checks and ownership retained; no clause silently removed','application':'proposal only'})
    assert len(clauses)==31
    out={};staged={}
    def save(name,data,fmt='tsv'):
        n='records/'+PREFIX+name+'.'+fmt;q=ROOT/n;assert not q.exists(),n
        if fmt=='tsv':
            fields=list(dict.fromkeys(k for row in data for k in row));stream=io.StringIO();w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data);text=stream.getvalue()
        elif fmt=='json':text=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
        else:text=data
        staged[q]=text;out[n]=hashlib.sha256(text.encode()).hexdigest()
    save('FORMAL_PROPOSALS',envs);save('FINDING_DECISIONS',frows);save('CLAUSE_PROPOSALS',clauses);save('PROOF_PRESERVATION',proof_rows)
    save('REPORT',f'''# Global surface argument: separate presentation follow-on

The current source input contains19 formal declarations: four explicitly OPEN
`proposal` environments and15 retained local lemmas/propositions. All19 proof
bodies are byte-identical to the previous83cd86d3... snapshot after removing
the19 new proof-anchor lines. Two optional proof headings were changed to
Proposed proof of Statement and are separately retained in the comparison;
they are not mathematical body text. This is a preservation check, not another
mathematical proof verification. The current source hash is `{snapshot}`.

Every global declaration remains a distinct obligation. Degree, Albanese,
the actual global two-output relation, and motivic consequences are OPEN in
this tome under the checking requirement. Three strict main attempts were
unsuccessful. Later exposed local audits found no concrete failed inference
in their inspected interfaces, but do not change those outcomes or establish
the complete global chain. The third exposed audit omits the external middle
coefficient calculation and newer family-method text; those have their own
separate prior receipts.

The15 local declarations keep their previously accepted mathematical scope.
They include eight actual obstruction/family constructions, two marked-output
and formal-graph results, four auxiliary/lattice/effectivity calculations,
and the known nested-Hilbert input. The31 clause table preserves every original
global/low-K-squared/rank-one/motivic subclaim, including the non-environment
formulas. It does not infer a missing equality or declare a checked local
result false merely because the main reproof gate remains open.

All19 proposed finding sentences have individual decisions. Root approved18
actual finding entries (four OPEN and14 local project calculations); the known
EGL nested-Hilbert statement stays in the formal/literature inventory instead
of being advertised as a project finding. Root also required connectedness
explicitly in the degree/Albanese summaries and the motivic proposed statement.
The full proposed19-entry fragment remains unchanged as the review history.

This packet observes source integration only. Final dual build, actual aux
numbers/pages, rendered review and exact master application are separate gates.
No master or prior frozen packet is changed by this generator.
''','md')
    receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root/inventory; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','root_decision':'OPEN_DECISIONS.md:D016 and parent message approving4 OPEN proposals plus15 retained local declarations','source_integration_receipt':R_INTEGRATION,'source_integration_receipt_sha256':sha(ROOT/R_INTEGRATION),'current_source_sha256':snapshot,'source_input_observed':True,'final_build_verified_by_this_script':False,'counts':{'formal_declarations':19,'global_open_proposals':4,'retained_local_declarations':15,'project_local_declarations':14,'known_input_declarations':1,'proof_anchors':19,'exact_proof_bodies_preserved':19,'clause_rows':31,'proposed_finding_decisions':19,'root_approved_actual_finding_entries':18,'strict_main_reproofs_succeeded':0,'strict_main_attempts_unsuccessful':3},'new_exposed_third_audit':refs(['records/derivations/ch03_surface_third_exposed_audit_report_2026-12-05.md','records/derivations/ch03_surface_third_exposed_primary_receipt_2026-12-05.md','records/derivations/ch03_surface_third_exposed_final_manifest_2026-12-05.json']),'protected_hashes_unchanged':protected,'outputs':out,'generator_sha256':sha(Path(__file__)),'no_master_mutation':True,'no_admission':True,'no_prior_packet_rewrite':True}
    save('RECEIPT',receipt,'json')
    assert sha(p)==snapshot,'Production changed during snapshot; rerun before exclusive writes'
    assert all(sha(ROOT/n)==h for n,h in protected.items())
    for q,text in staged.items():
        with q.open('x') as f:f.write(text)
    print(json.dumps({'receipt':'records/'+PREFIX+'RECEIPT.json','sha256':out['records/'+PREFIX+'RECEIPT.json'],'counts':receipt['counts']},indent=2))

if __name__=='__main__':main()
