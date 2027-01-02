# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: prop-p3b-prime-degree23-phase-cover: the exhaustive search over GF(2^11), in the two tie-break orders.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_phase_cover_23_c.py 0 ; python3 ch09_prime_phase_cover_23_c.py 1    Needs: a C compiler (cc, gcc or clang)
# The C program below is run by this Python file: it writes the C source to a temporary folder, compiles it with the first
# C compiler found (cc, gcc or clang, with -O2) and runs it in the current folder, once for each argument list given on the
# command line (default: 0 | 1).
import os, shutil, subprocess, sys, tempfile
C_SOURCE = r"""/* Exhaustive search of prop-p3b-prime-degree23-phase-cover over GF(2^11), g = 0xae3, zeta = X.
   Families: 23 phases c (rows L_{c,r}(t) = zeta^{c t^2}(zeta^{rt}+zeta^{-rt}), 1<=r,t<=11) and the coordinate rows.
   Start R = span(e_1, L_{0,1}); branch on distinct normalized remainders of a family with fewest remainders
   (ties: lowest family index in the order given by argv[1]); at rank 9 intersect projective remainder sets. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned short u16;
#define N 11
#define Q 2047
#define NF 24
#define K 11
static u16 LOG[2048], EXP[4096];
static u16 pmul(u16 a,u16 b){ unsigned r=0, x=a; while(b){ if(b&1) r^=x; b>>=1; x<<=1; if(x>>N&1) x^=0xae3; } return (u16)r; }
static inline u16 fmul(u16 a,u16 b){ if(!a||!b) return 0; return EXP[LOG[a]+LOG[b]]; }
static inline u16 finv(u16 a){ return EXP[Q-LOG[a]]; }
static u16 FAM[NF][K][K];   /* FAM[f][row][t] */
static long long by_rank[12]; static long long failures=0, closed9=0;
static int ORDERMODE;
/* state: R in RREF (rows with pivots), and for each family: satisfied flag, list of distinct normalized remainders */
typedef struct { int nrem; u16 rem[K][K]; } famrem;
static void normalize(u16 *v){ int p=0; while(p<K && !v[p]) p++; if(p==K) return; u16 iv=finv(v[p]); for(int t=0;t<K;t++) v[t]=fmul(iv,v[t]); }
static int iszero(const u16 *v){ for(int t=0;t<K;t++) if(v[t]) return 0; return 1; }
static int lead(const u16 *v){ int p=0; while(p<K && !v[p]) p++; return p; }
/* given parent remainders (normalized, zeros at old pivots) and the new normalized row v (pivot p),
   compute child family remainders; return 1 and fill out; sat flag set if any remainder becomes zero */
static void child_rems(famrem *par, int *sat_par, const u16 *v, int p, famrem *out, int *sat){
  for(int f=0;f<NF;f++){
    sat[f]=sat_par[f]; out[f].nrem=0;
    if(sat[f]) continue;
    for(int i=0;i<par[f].nrem;i++){
      u16 w[K]; const u16 *pw=par[f].rem[i]; u16 c=pw[p];
      for(int t=0;t<K;t++) w[t]=pw[t]^fmul(c,v[t]);
      if(iszero(w)){ sat[f]=1; out[f].nrem=0; break; }
      normalize(w);
      int dup=0; for(int j=0;j<out[f].nrem;j++) if(!memcmp(out[f].rem[j],w,sizeof w)){ dup=1; break; }
      if(!dup){ memcpy(out[f].rem[out[f].nrem],w,sizeof w); out[f].nrem++; }
    }
  }
}
static int ORDER[NF];
static void search(famrem *fr, int *sat, int rank){
  by_rank[rank]++;
  int anyleft=0; for(int f=0;f<NF;f++) if(!sat[f]) anyleft=1;
  if(!anyleft){ failures++; return; }
  if(rank==9){
    /* intersect projective sets of remainders over unsatisfied families */
    int first=-1; for(int k=0;k<NF;k++){ int f=ORDER[k]; if(!sat[f]){ first=f; break; } }
    int common=0;
    for(int i=0;i<fr[first].nrem && !common;i++){
      int inall=1;
      for(int f=0;f<NF && inall;f++){ if(sat[f]||f==first) continue;
        int found=0; for(int j=0;j<fr[f].nrem;j++) if(!memcmp(fr[f].rem[j],fr[first].rem[i],sizeof(u16)*K)){ found=1; break; }
        if(!found) inall=0; }
      if(inall) common=1;
    }
    if(common) failures++; else closed9++;
    return;
  }
  int best=-1, bestn=99;
  for(int k=0;k<NF;k++){ int f=ORDER[k]; if(sat[f]) continue; if(fr[f].nrem<bestn){ bestn=fr[f].nrem; best=f; } }
  for(int i=0;i<fr[best].nrem;i++){
    u16 v[K]; memcpy(v,fr[best].rem[i],sizeof v); int p=lead(v);
    famrem ch[NF]; int cs[NF];
    child_rems(fr,sat,v,p,ch,cs);
    search(ch,cs,rank+1);
  }
}
int main(int argc,char**argv){
  ORDERMODE=atoi(argv[1]);
  /* exact multiplication tables from a generator found by order test */
  u16 g=0; for(u16 a=2;a<2048 && !g;a++){ unsigned r=1,x=a; int e; unsigned ok=1;
      /* order 2047 = 23*89: a^89 != 1 and a^23 != 1 */
      unsigned y=1; for(e=0;e<89;e++) y=pmul(y,a); if(y==1) ok=0; y=1; for(e=0;e<23;e++) y=pmul(y,a); if(y==1) ok=0;
      if(ok) g=a; (void)r; (void)x; }
  { unsigned x=1; char seen[2048]={0}; for(int e=0;e<Q;e++){ if(seen[x]){ printf("orbit repeats\n"); return 1;} seen[x]=1; EXP[e]=x; EXP[e+Q]=x; LOG[x]=e; x=pmul(x,g); } if(x!=1){ printf("no close\n"); return 1; } }
  int invok=1; for(int a=1;a<2048;a++){ u16 i=1; for(int e=0;e<2046;e++) i=pmul(i,a); if(pmul(i,a)!=1 || i!=finv(a)) invok=0; }
  /* g * g^* = Phi_23 over F_2 */
  unsigned long long gg=0, a1=0xae3, b1=0; /* g^* = X^11+X^10+X^6+X^5+X^4+X^2+1 */
  b1=(1u<<11)|(1u<<10)|(1u<<6)|(1u<<5)|(1u<<4)|(1u<<2)|1u;
  for(int i=0;i<12;i++) if(b1>>i&1) gg^=a1<<i;
  int ggok = gg==((1ULL<<23)-1);
  u16 zp[23]; zp[0]=1; for(int e=1;e<23;e++) zp[e]=pmul(zp[e-1],2);
  int distinct=1; for(int i=0;i<23;i++) for(int j=i+1;j<23;j++) if(zp[i]==zp[j]) distinct=0;
  int z23 = pmul(zp[22],2)==1;
  for(int c=0;c<23;c++) for(int r=1;r<=K;r++) for(int t=1;t<=K;t++){
    int e1=(c*t*t)%23, e2=(r*t)%23, e3=(23-(r*t)%23)%23;
    FAM[c][r-1][t-1]=pmul(zp[e1], zp[e2]^zp[e3]); }
  for(int r=0;r<K;r++) for(int t=0;t<K;t++) FAM[23][r][t]= (r==t);
  /* phase-zero cosine matrix squares to the identity */
  int sqok=1; for(int r=0;r<K;r++) for(int s=0;s<K;s++){ u16 acc=0; for(int t=0;t<K;t++) acc^=pmul(FAM[0][r][t],FAM[0][t][s]); if(acc!=(r==s)) sqok=0; }
  /* rank of each family matrix */
  int rankok=1;
  for(int f=0;f<NF;f++){ u16 Mx[K][K]; memcpy(Mx,FAM[f],sizeof Mx); int rk=0;
    for(int col=0;col<K;col++){ int p=-1; for(int i=rk;i<K;i++) if(Mx[i][col]){ p=i; break; } if(p<0) continue;
      u16 tmp[K]; memcpy(tmp,Mx[p],sizeof tmp); memcpy(Mx[p],Mx[rk],sizeof tmp); memcpy(Mx[rk],tmp,sizeof tmp);
      u16 iv=finv(Mx[rk][col]); for(int i=0;i<K;i++) if(i!=rk && Mx[i][col]){ u16 fct=fmul(Mx[i][col],iv); for(int t=0;t<K;t++) Mx[i][t]^=fmul(fct,Mx[rk][t]); } rk++; }
    if(rk!=K) rankok=0; }
  printf("generator %u; inverses as a^2046 checked %d; g g* = Phi_23 %d; 23 distinct powers %d, zeta^23=1 %d; cosine matrix squares to I %d; all 24 family matrices rank 11 %d\n",g,invok,ggok,distinct,z23,sqok,rankok);
  for(int k=0;k<NF;k++) ORDER[k]= ORDERMODE==0? k : (k==0? 23 : k-1);
  /* start: R = span(e_1, L_{0,1}) in RREF: e_1 = (1,0,...), L_{0,1} reduced: zero its first entry and normalize */
  u16 r1[K]={0}; r1[0]=1; u16 r2[K]; memcpy(r2,FAM[0][0],sizeof r2); r2[0]=0; normalize(r2); int p2=lead(r2);
  /* initial remainders of every family row modulo span(e_1, r2) */
  famrem fr[NF]; int sat[NF];
  for(int f=0;f<NF;f++){ sat[f]=0; fr[f].nrem=0;
    for(int i=0;i<K;i++){ u16 w[K]; memcpy(w,FAM[f][i],sizeof w);
      w[0]=0; /* reduce by e_1 */
      if(w[p2]){ u16 c=w[p2]; for(int t=0;t<K;t++) w[t]^=fmul(c,r2[t]); }
      /* r2 has w[0]=0 so e_1 reduction stays valid */
      if(iszero(w)){ sat[f]=1; fr[f].nrem=0; break; }
      normalize(w);
      int dup=0; for(int j=0;j<fr[f].nrem;j++) if(!memcmp(fr[f].rem[j],w,sizeof w)){ dup=1; break; }
      if(!dup){ memcpy(fr[f].rem[fr[f].nrem],w,sizeof w); fr[f].nrem++; } } }
  int nsat=0; for(int f=0;f<NF;f++) nsat+=sat[f];
  printf("start: rank 2, families already satisfied %d\n",nsat);
  search(fr,sat,2);
  long long tot=0; printf("states by rank:"); for(int r=2;r<=9;r++){ printf(" %lld",by_rank[r]); tot+=by_rank[r]; }
  printf("\ntotal %lld; rank-9 states closed by the intersection test %lld; failures %lld\n",tot,closed9,failures);
  return 0;
}
"""
def main():
    cc = next((c for c in ("cc", "gcc", "clang") if shutil.which(c)), None)
    if cc is None:
        sys.exit("no C compiler found (cc, gcc or clang)")
    d = tempfile.mkdtemp()
    src, exe = os.path.join(d, "prog.c"), os.path.join(d, "prog.exe" if os.name == "nt" else "prog")
    with open(src, "w", encoding="utf-8") as f:
        f.write(C_SOURCE)
    subprocess.run([cc, "-O2", "-o", exe, src, "-lm"], check=True)
    runs = [a.split() for a in sys.argv[1:]] or [['0'], ['1']]
    for args in runs:
        print("## run with arguments:", " ".join(args) or "(none)", flush=True)
        subprocess.run([exe] + args, check=True)
if __name__ == "__main__":
    main()
