#!/usr/bin/env python3
"""Root read-only replay, exact term comparison and complete HW audits."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
from collections import Counter, defaultdict
from math import factorial
from hashlib import sha256
import ast, difflib, json, os, re, subprocess, sys

B=Path(__file__).resolve().parents[1]
ROOT=B.parents[1]
P=B/'records/independent/GCT_TAIL_DETECTION_SECOND_REVIEW_16'
OUT=B/'records/GCT16_FINAL_PACKET_ROOT_VERIFICATION_01.json'

def digest(p): return sha256(Path(p).read_bytes()).hexdigest()
def canonical(mon): return tuple(sorted(tuple(v) for v in mon))

def main():
    assert not OUT.exists()
    started=datetime.now(timezone.utc).isoformat()
    bindings={}
    def bind(p,wanted=None):
        p=Path(p); actual=digest(p)
        if wanted is not None: assert actual==wanted,(str(p),wanted,actual)
        bindings[str(p)]={'sha256':actual,'bytes':p.stat().st_size}
    freeze=json.loads((P/'FINAL_FREEZE.json').read_text())
    bind(P/'FINAL_FREEZE.json','c6ec06c4d38e4d17f02ebb0f907133c76443a903157ed7d670131187631f3a9d')
    bind(P/'SHA256SUMS',freeze['manifest_sha256'])
    for name,wanted in freeze['payload_sha256'].items(): bind(P/name,wanted)
    sources=json.loads((P/'SOURCE_HASHES.json').read_text())
    assert len(sources)==27
    for source in sources:
        bind(source['path'],source['sha256'])
        assert Path(source['path']).stat().st_size==source['bytes']
    replay=[]
    for program,output in [('INITIAL_CHECKS.py','INITIAL_CALCULATIONS.json'),('FINAL_CHECKS.py','FINAL_RESULTS.json')]:
        begin=datetime.now(timezone.utc).isoformat()
        proc=subprocess.run([sys.executable,str(P/program)],capture_output=True,check=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
        assert not proc.stderr,proc.stderr
        assert proc.stdout==(P/output).read_bytes(),output
        replay.append({'program':program,'output':output,'began_at_utc':begin,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'byte_exact':True,'output_sha256':sha256(proc.stdout).hexdigest()})
    initial=json.loads((P/'INITIAL_CALCULATIONS.json').read_text())
    final=json.loads((P/'FINAL_RESULTS.json').read_text())
    own=json.loads((B/'records/GCT_TAIL_CANDIDATE_ROOT_CONTROLS_01.json').read_text())
    for name in ['GCT_TAIL_CANDIDATE_ROOT_CONTROLS_01.json','GCT_TAIL_ODD_PROJECTION_ROOT_01.json','GCT16_FOUR_ROW_ROOT_CONTROLS_01.json','GCT_TAIL_ROOT_PRECOMPARISON_01.md','GCT_TAIL_FIRST_PACKET_ROOT_VERIFICATION_01.json']:
        bind(B/'records'/name)
    own_terms={tuple(row['alpha']):row for row in own['alternant_terms']}
    term_count=0
    for row in initial['ambient']['weyl_contributions']:
        other=own_terms[tuple(row['weight'])]
        assert other['sign']==row['sign']
        assert other['weight_coefficient']==int(row['weight_multiplicity'])
        lookup={tuple(t['cycles']):t for t in other['cycle_terms']}
        for term in row['terms']:
            other_term=lookup[tuple(term['cycle_partition'])]
            assert other_term['z']==term['denominator']
            assert Fraction(other_term['term'])*row['sign']==Fraction(term['signed_contribution'])
            term_count+=1
    assert term_count==1344
    assert initial['ambient']['multiplicity']==own['ambient_multiplicity']==17948594672198410475317
    wf=initial['provided_witness_filters']
    assert all(wf['all_conditions'].values()) and len(wf['all_conditions'])==29
    assert wf['N_par']==own['values']['Npar']==2020
    assert [wf['T_terms'][str(j)]['minimum'] for j in (2,3,4)]==[own['values']['T_minimizers'][str(j)][0] for j in (2,3,4)]
    assert {str(x['q']):x['value'] for x in wf['old_envelope_terms']}==own['values']['H5_table']
    assert {str(x['q']):x['value'] for x in wf['tail_envelope_terms']}==own['values']['H_tail_table']

    # Extract the older root definition and its original helpers, not the new reviewer code.
    old=B/'code/verify_gct_tail_candidate_root_01.py'
    tree=ast.parse(old.read_text()); nodes=[]; active=False
    for node in tree.body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets): active=True
        if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets): break
        if active: nodes.append(node)
    env=dict(globals()); exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'),env)
    for p in [old,env['geom'],env['elim']]: bind(p)
    summaries=[]; raising_entries=0
    controls=[('binary',c) for c in initial['support_controls']]+[('four',c) for c in final['four_line_controls']]
    for kind,c in controls:
        n,d=c['n'],c['d']; s=c.get('s',c.get('padding_degree')); tail=tuple(c['lambda'][1:])
        result=env['control'](n,d,tail,s)
        rb=[canonical(f[1:] for f in mon) for mon in result['basis']]
        if kind=='binary':
            cb=[canonical((i,0,0) for i in mon) for mon in c['domain_monomials']]
        else: cb=[canonical(mon) for mon in c['domain_basis']]
        assert set(rb)==set(cb) and len(rb)==len(cb)
        cindices={mon:i for i,mon in enumerate(cb)}
        columns=c['highest_weight_kernel_columns']
        fresh_vectors=[[Fraction(columns[cindices[mon]][j]) for mon in rb] for j in range(c['multiplicity'])]
        own_vectors=[[Fraction(v) for v in vector] for vector in result['kernels']]
        assert env['en']['rref_kernel'](fresh_vectors+own_vectors,len(rb))[0]==result['HW_dimension']==c['multiplicity']
        assert result['restriction_rank']==c['restricted_rank']
        if kind=='four':
            expected={}
            for col,mon in enumerate(cb):
                for factor,count in Counter(mon).items():
                    for op in range(3):
                        if factor[op]:
                            v=list(factor);v[op]-=1
                            if op: v[op-1]+=1
                            nxt=list(mon);nxt.remove(factor);nxt.append(tuple(v))
                            key=(op,canonical(nxt),col)
                            expected[key]=expected.get(key,0)+count*factor[op]
            row_labels=[]
            for target in c['raising_targets']:
                row_labels.extend((target['operator'],canonical(mon)) for mon in target['basis'])
            actual={(row_labels[i][0],row_labels[i][1],j):int(Fraction(v)) for i,j,v in c['raising_matrix']['entries']}
            assert actual==expected
            raising_entries+=len(actual)
            restriction={j:Fraction(v) for i,j,v in c['restriction_matrix']['entries']}
            own_diagonal={mon:Fraction(result['restriction_factors'][j]) for j,mon in enumerate(rb)}
            assert all(restriction.get(j,Fraction(0))==own_diagonal[mon] for j,mon in enumerate(cb))
        summaries.append({'kind':kind,'n':n,'d':d,'lambda':c['lambda'],'s':s,'weight_dimension':len(rb),'HW_dimension':c['multiplicity'],'restriction_rank':c['restricted_rank'],'entire_kernel_spaces_equal':True})

    odd=json.loads((B/'records/GCT_TAIL_ODD_PROJECTION_ROOT_01.json').read_text())
    own_odd={(c['dim'],c['s']):c for c in odd['controls']}
    odd_summary=[]
    for c in final['odd_tensor_controls']:
        other=own_odd[(c['width'],c['s'])]
        cb=[(tuple(a),tuple(b)) for a,b in c['domain_basis']]
        ob=[(tuple(a),tuple(b)) for a,b in other['source_basis']]
        assert set(cb)==set(ob)
        folded=defaultdict(Fraction)
        for i,j,v in c['matrix']['entries']:
            op,a,b=c['row_basis'][i]; pair=tuple(sorted((tuple(a),tuple(b))))
            folded[(op,pair,cb[j])]+=Fraction(v)/2
        expected={}
        for i,j,v in other['nonzero_entries']:
            op,a,b=other['target_basis'][i]
            expected[(op,(tuple(a),tuple(b)),ob[j])]=Fraction(v)
        assert dict(folded)==expected
        assert c['rank']==other['rank']
        odd_summary.append({'s':c['s'],'source_dimension':len(cb),'rank':c['rank'],'quotient_nonzero_entries':len(expected),'ordered_to_symmetric_conversion':'Fold the two ordered rows and divide by2, including diagonal rows; all coefficients then agree.'})

    a=(P/'INITIAL.md').read_text(); b=(P/'FINAL.md').read_text(); diff=(P/'INITIAL_TO_FINAL.diff').read_text()
    assert ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='INITIAL.md',tofile='FINAL.md'))==diff
    parser=B/'code/verify_picard_qfactorial_first_packet_root_01.py'
    node=next(n for n in ast.parse(parser.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='apply_unified')
    ns={'re':re};exec(compile(ast.Module(body=[node],type_ignores=[]),str(parser),'exec'),ns)
    applied,counts=ns['apply_unified'](a,diff);assert applied==b;bind(parser)
    for name,wanted in freeze['payload_sha256'].items(): bind(P/name,wanted)
    bind(Path(__file__))
    record={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
      'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B','reasoning_effort':'not exposed; not inferred',
      'status':'PASS of reviewer16 FINAL audit; POST comparison required separately before central admission',
      'bindings':bindings,'distinct_binding_count':len(bindings),'source_binding_count':27,'replays':replay,
      'exact_weyl_cycle_terms_compared_to_preexisting_root':term_count,'full_weight_kernel_comparisons':summaries,
      'four_row_raising_nonzero_entries_compared':raising_entries,'odd_tensor_comparisons':odd_summary,
      'diff':dict(counts,regenerated_exactly=True,applied_exactly=True),
      'exposure':'Root precomparison and six earlier full kernels preceded first candidate FINAL; two new reviewer16-selected full kernels were recomputed before its FINAL and code were opened. The present twelve-case comparison is post-exposure and reuses older root definitions, with all existing frozen author files left unchanged.',
      'scope_limits':['Whole HW spaces, not whole isotypic modules.', 'Original large human certificates for the canonical(5,6) seed remain explicitly imported.', 'The unrestricted second clause of Kadish-Landsberg Theorem1.3 is not a premise; a new exact counter-check is recorded separately.'],
      'central_registers_modified':False,'strict_movement_added':0}
    with OUT.open('x') as stream: json.dump(record,stream,ensure_ascii=False,indent=2);stream.write('\n')
    OUT.chmod(0o444)
    print(json.dumps({'record':str(OUT),'sha256':digest(OUT),'bindings':len(bindings),'full_kernels':len(summaries),'cycle_terms':term_count,'status':'PASS'}))

if __name__=='__main__': main()
