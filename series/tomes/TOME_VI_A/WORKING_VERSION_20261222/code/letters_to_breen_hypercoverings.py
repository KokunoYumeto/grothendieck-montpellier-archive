# Hypercoverings of bounded type on the finite spaces X_n with 2n+2 points: cohomology over the field with two elements.
# X_{-1} = empty, X_k = X_{k-1} u {+,-} (non-Hausdorff suspension). Open sets: ('x',k) = X_k and ('+',k), ('-',k) = X_{k-1} u {+-}.
# The hypercovering of type r of X_n built from the sets ('+',k), ('-',k), in its semi-simplicial form; H^q of its cochains with values in
# the constant sheaf, the separated presheaf (0 on the empty set) and the constant presheaf. Expected by Verdier: right in degrees
# <= r+1, <= r, <= r-1. Expected by the proposition on hypercoverings and steps: zero in degree n if n >= r+2, >= r+1, >= r.
import itertools,sys
def meet(a,b):
    if a==b: return a
    (s,k),(t,l)=a,b
    if k==l:
        if s=='x': return b
        if t=='x': return a
        return ('x',k-1)
    return a if k<l else b
def comps(V):                      # connected components, for the constant sheaf
    s,k=V
    if s!='x' or k>=1: return ['all']
    return ['+','-'] if k==0 else []
def basis(V,B):
    if B=='sheaf': return comps(V)
    if B=='separated': return [] if V==('x',-1) else ['all']
    return ['all']
def restr(c,V):                    # component c of the smaller set V' inside V: which component of V
    s,k=V
    return c if (s=='x' and k==0) else 'all'
def restr_name(c,Vsmall,V):
    if V==('x',0) and Vsmall!=('x',0): return Vsmall[0]          # {+} or {-} inside X_0
    return restr(c,V)
def simplices(n,r,m):
    """list of (dict face -> label, dict face -> open set, open set of the simplex)"""
    out=[({}, {})]
    for size in range(1,min(r,m)+2):
        for F in itertools.combinations(range(m+1),size):
            new=[]
            for lab,op in out:
                if size==1: W=('x',n)
                else:
                    W=None
                    for G in itertools.combinations(F,size-1): W=op[G] if W is None else meet(W,op[G])
                ch=([] if W[1]<0 else [('+',W[1]),('-',W[1])]) if W[0]=='x' else [W]   # the empty set has the empty covering
                for i,o in enumerate(ch): new.append(({**lab,F:i},{**op,F:o}))
            out=new
    res=[]
    for lab,op in out:
        W=None
        for F in op: W=op[F] if W is None else meet(W,op[F])
        res.append((lab,op,W))
    return res
def key(lab): return tuple(sorted(lab.items()))
def face(lab,i,m):
    keep=[j for j in range(m+1) if j!=i]; new={j:a for a,j in enumerate(keep)}
    return {tuple(new[j] for j in F):v for F,v in lab.items() if i not in F}
def rank(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def coh(n,r,B,q):
    dims={}; ranks={}
    idx={}; S={}
    for m in range(max(0,q-1),q+2):
        S[m]=simplices(n,r,m); idx[m]={}
        for lab,op,W in S[m]:
            for c in basis(W,B): idx[m][(key(lab),c)]=len(idx[m])
        dims[m]=len(idx[m])
    op_of={m:{key(l):W for l,o,W in S[m]} for m in S}
    for m in range(max(0,q-1),q+1):
        rows=[]
        for lab,op,W in S[m+1]:
            for c in basis(W,B):
                v=0
                for i in range(m+2):
                    k=key(face(lab,i,m+1)); V=op_of[m][k]; cc=restr_name(c,W,V)
                    v^=1<<idx[m][(k,cc)]
                rows.append(v)
        ranks[m]=rank(rows)
    return dims[q]-ranks[q]-(ranks[q-1] if q>=1 else 0)
ok=True
for n,r in [(1,0),(1,1),(1,2),(2,0),(2,1),(3,0),(3,1)]:
    for B,shift in (('sheaf',1),('separated',0),('constant',-1)):
        if n+1>3 and r>=2: continue
        h=coh(n,r,B,n); right=n<=r+shift; exp=1 if right else 0
        ok&=(h==exp); print('X_%d, type %d, %-9s  H^%d = %d   expected %d (%s)'%(n,r,B,n,h,exp,'Verdier' if right else 'proposition'),'' if h==exp else '  <<<<<<'); sys.stdout.flush()
print('all as expected' if ok else 'DIFFERENCE')
