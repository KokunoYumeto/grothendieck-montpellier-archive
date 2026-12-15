"""Reproduce the already recorded trace-alternative insertion into a new file.

Saved after the original one-off integration. Its hash check verifies the exact
historical result. It never mutates the current chapter or an older receipt.
"""
from pathlib import Path
import argparse
import hashlib

R=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
assert not args.output.exists()
before=(R/'records/HISTORY_CH03_KS_BEFORE_TRACE_ALTERNATIVE/03_conditional_kuga_satake.tex').read_text()
alternative=(R/'records/derivations/ch03_ks_trace_descent_alternative.tex').read_text()
alternative='\n'.join(line for line in alternative.splitlines() if not line.startswith('%')).strip()+'\n\n'
marker=r'\begin{remark}[An additional prescribed Hodge normalization]'
assert before.count(marker)==1
result=before.replace(marker,alternative+marker)
digest=hashlib.sha256(result.encode()).hexdigest()
assert digest=='e9b221971a0756c5c87369746437cb70274f15c7e66e804d970ef537b91ba98f', digest
args.output.write_text(result)
print(digest)
