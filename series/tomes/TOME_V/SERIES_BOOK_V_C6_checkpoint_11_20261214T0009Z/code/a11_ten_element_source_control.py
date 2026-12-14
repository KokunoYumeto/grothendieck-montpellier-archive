"""Replay only the inherited complete SA21-A11 ten_element certificate.

The formula and every lattice operation were proved symbolically first.
This wrapper was written after the source function and both written
reconstructions were read; it is not an unexposed implementation.
"""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
from pathlib import Path


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--executor', default='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root/boundary_connectivity')
    parser.add_argument('--output')
    args=parser.parse_args()
    project=Path(__file__).resolve().parents[1]
    source=project/'code/sa21_check_supports.py'
    original=project.parent.parent/'inputs/TOME_V/stratified/returns/RESEARCH_SA21/RESEARCH_SA21/code/check_supports.py'
    assert source.read_bytes()==original.read_bytes()
    started=datetime.now(timezone.utc).isoformat()
    tree=ast.parse(source.read_text())
    node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='ten_element')
    assert (node.lineno,node.end_lineno)==(73,108)
    namespace={'product':product}
    exec(compile(ast.Module(body=[node],type_ignores=[]),'exact_inherited_A11_only','exec'),namespace)
    certificate=namespace['ten_element']()
    expected_covers={('0','ap'),('ap','a'),('0','b'),('0','c'),('a','B'),('a','C'),('b','A'),('b','C'),('c','A'),('c','B'),('A','Ap'),('Ap','1'),('B','1'),('C','1')}
    assert set(map(tuple,certificate['covers']))==expected_covers
    assert len(certificate['labels'])==10 and len(certificate['covers'])==14
    assert certificate['pairs_checked']==100 and certificate['triples_checked']==1000
    assert certificate['orthomodular'] is False
    assert certificate['witness']==['ap','a']
    assert ('c','C') not in expected_covers
    labels=certificate['labels']
    assert labels['c'] & ~labels['C']
    full={m for m in range(16) if bool(m&1)==bool(m&2)}|{1,14}
    assert full==set(labels.values())
    guarded_three={m for m in full if m.bit_count()==3}
    outside_exceptions={m for m in range(16) if m.bit_count()==3 and bool(m&1)==bool(m&2)}|{1,14}
    wrong_second_letter={m for m in range(16) if m&3==3 or m&6==0 or m in {1,14}}
    assert guarded_three=={7,11,14}
    assert outside_exceptions=={1,7,11,14}
    assert wrong_second_letter=={0,1,3,7,8,9,11,14,15}
    assert 12 not in wrong_second_letter and 3 in wrong_second_letter
    completed=datetime.now(timezone.utc).isoformat()
    result=dict(result='PASS',executor=args.executor,started_at=started,completed_at=completed,
        attribution='Exact inherited check_supports.py ten_element73--108; current source-exposed wrapper validates the full cover list and separates three different literal scopes.',
        source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),original_byte_identity=True,
        program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        counts=dict(elements=10,covers=14,pairs=100,triples=1000),certificate=certificate,
        conditional_readings=dict(three_subset_guard_all_disjuncts=sorted(guarded_three),three_subset_boolean_part_then_exceptions=sorted(outside_exceptions),ordinary_powerset_but_j_and_ip_out=sorted(wrong_second_letter)),
        excluded='Original main, imports, graph census, every other function and witness. No glyph meaning or human final diagram assertion is inferred from computation.')
    output=Path(args.output) if args.output else project/'records/work_in_progress/a11_ten_element_source_control_results.json'
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['result','started_at','completed_at','program_sha256','counts','conditional_readings']},indent=2))


if __name__=='__main__':
    main()
