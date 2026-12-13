"""Exact negative controls for two tempting but invalid proof steps."""
from pathlib import Path
import sympy as s,json
x,y,t=s.symbols('x y t')
p=x*y;q=s.diff(p,x)+s.diff(p,y)
a=[-2+t,-1+t,1+t,2+t]
B=s.Matrix(4,4,lambda i,j:0 if i==j else sum(a)-a[i]-a[j])
block=s.factor(B.det())
scalar=s.expand(s.diff(s.prod(t+r for r in [-2,-1,0,1,2]),t))
result={
 'degree_two_edge_control':{'p':str(p),'D_a_p':str(q),'a':[1,1],'v':[1,-1],'p_a_plus_t_v':str(s.expand(p.subs({x:1+t,y:1-t}))),'D_a_p_a_plus_t_v':str(s.expand(q.subs({x:1+t,y:1-t}))),'edge_p_dimension':0,'edge_derivative_dimension':1},
 'nonhyperbolic_higher_pencil_control':{'d':5,'Theta':'h','R_diagonal':[-2,-1,0,1,2],'exterior_degree':3,'one_unpaired_pair_index':2,'block_determinant':str(block),'block_t_squared_roots':[str((5+s.sqrt(73))/6),str((5-s.sqrt(73))/6)],'scalar_polynomial_without_positive_factor':str(scalar),'scalar_cone_boundary':str(s.sqrt((15+s.sqrt(145))/10)),'largest_real_block_root':str(s.sqrt((5+s.sqrt(73))/6)),'nonreal_block_roots_exist':True,'is_counterexample_to_S2':False}}
print(json.dumps(result,indent=2))
Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_postfreeze_exact_obstruction_controls_2026-12-05.json').write_text(json.dumps(result,indent=2)+'\n')
