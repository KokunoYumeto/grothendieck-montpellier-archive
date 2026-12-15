"""Prepare the eight literal column-action problems from fresh B618/B619 data.

Source-exposed: the original B622 proof and column-CSP producer have been
read. No historical column tuple or cup certificate is used as input.
"""
from pathlib import Path
import gzip
import json

HERE = Path(__file__).parent
BASE = HERE.parent


def main():
    definitions = json.loads((BASE/'c6_squarezero_literal/eight_triangle_neutral.json').read_text())
    with gzip.open(BASE/'c6_six_row_census/contracted_algebras.jsonl.gz','rt') as f:
        algebras = {a['index']:a for a in map(json.loads,f)}
    problems = []
    for r in definitions:
        a = algebras[r['source_index']]
        weights = [0]*3
        for i,j in enumerate(r['intrinsic_triangle_vertices']):
            weights[j] = r['faithful_W_dimensions'][i]
        fixed = [1+sum(weights[j]*a['characters'][j][i] for j in range(3)) for i in range(6)]
        assert fixed[0] == 6 and all(0 <= n <= 6 for n in fixed)
        problem = {'source_index':r['source_index'],'contracted_table':r['contracted_table'],
                   'required_fixed_points':fixed,'ideal_coefficients':r['ideal_vector']}
        problems.append(problem)
        with (HERE/f"columns_{r['source_index']}.input").open('w') as f:
            for row in r['contracted_table']:
                f.write(' '.join(map(str,row))+'\n')
            f.write(' '.join(map(str,fixed))+'\n')
            f.write(' '.join(map(str,r['ideal_vector']))+'\n')
    (HERE/'column_problems.json').write_text(json.dumps(problems,indent=2)+'\n')
    print(json.dumps({'problems':len(problems),'source_indices':[p['source_index'] for p in problems]}))


if __name__ == '__main__':
    main()
