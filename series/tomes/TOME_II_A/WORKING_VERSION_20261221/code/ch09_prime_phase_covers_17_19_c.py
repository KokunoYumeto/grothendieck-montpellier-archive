# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the exhaustive phase-cover searches of degrees 17 and 19.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_phase_covers_17_19_c.py 17 ; python3 ch09_prime_phase_covers_17_19_c.py 19    Needs: a C compiler (cc, gcc or clang)
# The C program below is run by this Python file: it writes the C source to a temporary folder, compiles it with the first
# C compiler found (cc, gcc or clang, with -O2) and runs it in the current folder, once for each argument list given on the
# command line (default: 17 | 19).
import os, shutil, subprocess, sys, tempfile
C_SOURCE = r"""/* Exhaustive phase-cover searches of lem-p3b-prime-seventeen-cover and lem-p3b-prime-nineteen-cover.
   GF(2^N) with the printed modulus; rows L_{c,r}(t) = zeta^{c t^2} (zeta^{2rt} + zeta^{-2rt}), 1<=r,t<=m.
   State: row space W (RREF), start W = span(e_1). Find first phase c with no row in W; none -> obstruction;
   rank = m-1 -> reject; else branch on all m rows of phase c (all branches kept). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
static int N, ELL, M; static u32 MOD;
static u32 *LOG, *EXP; static u32 Q;   /* Q = 2^N - 1 */
static u32 pmul(u32 a,u32 b){ u32 r=0; while(b){ if(b&1) r^=a; b>>=1; a<<=1; if(a>>N&1) a^=MOD; } return r; }
static inline u32 fmul(u32 a,u32 b){ if(!a||!b) return 0; u32 e=LOG[a]+LOG[b]; if(e>=Q) e-=Q; return EXP[e]; }
static inline u32 finv(u32 a){ return EXP[(Q-LOG[a])%Q]; }
static u32 ppow(u32 a,unsigned long long e){ u32 r=1; while(e){ if(e&1) r=pmul(r,a); a=pmul(a,a); e>>=1; } return r; }
static u32 ROW[32][16][16]; /* ROW[c][r][t] */
static long long states_by_dim[20], first_unhit[40]; static long long obstructions=0, rejects=0;
static int rep(int x){ x%=ELL; if(x<0) x+=ELL; return x<=M? x: ELL-x; }
static void reduce(u32 *v, u32 W[][16], int *piv, int rk){
  for(int i=0;i<rk;i++){ u32 f=v[piv[i]]; if(f){ for(int t=0;t<M;t++) v[t]^=fmul(f,W[i][t]); } }
}
static int iszero(u32 *v){ for(int t=0;t<M;t++) if(v[t]) return 0; return 1; }
static void search(u32 W[][16], int *piv, int rk){
  states_by_dim[rk]++;
  int c;
  for(c=0;c<ELL;c++){
    int hit=0;
    for(int r=1;r<=M && !hit;r++){ u32 v[16]; memcpy(v,ROW[c][r],sizeof v); reduce(v,W,piv,rk); if(iszero(v)) hit=1; }
    if(!hit) break;
  }
  if(c==ELL){ obstructions++; return; }
  first_unhit[c]++;
  if(rk==M-1){ rejects++; return; }
  for(int r=1;r<=M;r++){
    u32 NW[16][16]; int np[16]; u32 v[16];
    memcpy(v,ROW[c][r],sizeof v); reduce(v,W,piv,rk);
    int p=0; while(!v[p]) p++;
    u32 iv=finv(v[p]); for(int t=0;t<M;t++) v[t]=fmul(iv,v[t]);
    int k=0, placed=0;
    for(int i=0;i<rk;i++){
      if(!placed && p<piv[i]){ memcpy(NW[k],v,sizeof v); np[k]=p; k++; placed=1; }
      u32 f=W[i][p]; for(int t=0;t<M;t++) NW[k][t]=W[i][t]^fmul(f,v[t]); np[k]=piv[i]; k++;
    }
    if(!placed){ memcpy(NW[k],v,sizeof v); np[k]=p; k++; }
    search(NW,np,rk+1);
  }
}
int main(int argc,char**argv){
  ELL=atoi(argv[1]); M=(ELL-1)/2;
  u32 zeta;
  if(ELL==17){ N=8; MOD=0x11d; }
  else { N=18; MOD=0x7ffff; }
  Q=(1u<<N)-1;
  LOG=calloc(Q+1,sizeof(u32)); EXP=calloc(Q+1,sizeof(u32));
  /* find the first generator among encodings 2.. by the order criterion */
  u32 primes17[]={3,5,17}, primes19[]={3,7,19,73}; u32 *pr= ELL==17? primes17: primes19; int npr= ELL==17? 3: 4;
  u32 g=0;
  for(u32 a=2;a<=1024 && !g;a++){ int ok=1; for(int i=0;i<npr;i++) if(ppow(a,Q/pr[i])==1){ ok=0; break; } if(ok) g=a; }
  /* build tables and check the orbit covers every nonzero element exactly once */
  { u32 x=1; char *seen=calloc(Q+1,1); for(u32 e=0;e<Q;e++){ if(seen[x]){ printf("generator orbit repeats\n"); return 1; } seen[x]=1; EXP[e]=x; LOG[x]=e; x=pmul(x,g); }
    if(x!=1){ printf("orbit does not close\n"); return 1; } free(seen); }
  int invok=1; for(u32 a=1;a<=Q;a++) if(pmul(a,finv(a))!=1) invok=0;
  if(ELL==17){ u32 alpha=2; zeta=ppow(alpha,15); } else zeta=2;
  int ordok = ppow(zeta,ELL)==1 && zeta!=1;
  printf("l=%d: GF(2^%d) modulus 0x%x, first generator encoding %u, all inverses checked %d, zeta encoding %u, zeta^l=1 and zeta!=1: %d\n",ELL,N,MOD,g,invok,zeta,ordok);
  u32 zp[64]; for(int e=0;e<ELL;e++) zp[e]=ppow(zeta,e);
  for(int c=0;c<ELL;c++) for(int r=1;r<=M;r++) for(int t=1;t<=M;t++){
    int e1=((c*t*t)%ELL), e2=(2*r*t)%ELL, e3=((-2*r*t)%ELL+ELL)%ELL;
    ROW[c][r][t-1]=pmul(zp[e1], zp[e2]^zp[e3]);
  }
  /* index permutation identities L_{c,r}(a t) = L_{c a^2, r a}(t), indices up to sign */
  long long inst=0, good=0;
  for(int a=1;a<ELL;a++) for(int c=0;c<ELL;c++) for(int r=1;r<=M;r++) for(int t=1;t<=M;t++){
    inst++; int ca=(int)(((long long)c*a*a)%ELL); int ra=rep(r*a); int at=rep(a*t);
    if(ROW[c][r][at-1]==ROW[ca][ra][t-1]) good++;
  }
  /* rank of each phase matrix */
  int rankok=1;
  for(int c=0;c<ELL;c++){ u32 W[16][16]; int piv[16]; int rk=0;
    for(int r=1;r<=M;r++){ u32 v[16]; memcpy(v,ROW[c][r],sizeof v); reduce(v,W,piv,rk); if(iszero(v)) continue;
      int p=0; while(!v[p]) p++; u32 iv=finv(v[p]); for(int t=0;t<M;t++) v[t]=fmul(iv,v[t]);
      u32 NW[16][16]; int np[16]; int k=0, placed=0;
      for(int i=0;i<rk;i++){ if(!placed && p<piv[i]){ memcpy(NW[k],v,sizeof v); np[k]=p; k++; placed=1; }
        u32 f=W[i][p]; for(int t=0;t<M;t++) NW[k][t]=W[i][t]^fmul(f,v[t]); np[k]=piv[i]; k++; }
      if(!placed){ memcpy(NW[k],v,sizeof v); np[k]=p; k++; }
      memcpy(W,NW,sizeof NW); memcpy(piv,np,sizeof np); rk++; }
    if(rk!=M) rankok=0; }
  printf("index-permutation identities %lld of %lld hold; every phase matrix has rank %d: %d\n",good,inst,M,rankok);
  u32 W0[16][16]; int p0[16]; memset(W0,0,sizeof W0); W0[0][0]=1; p0[0]=0;
  search(W0,p0,1);
  long long tot=0; printf("states by dim:"); for(int d=1;d<M;d++){ printf(" %lld",states_by_dim[d]); tot+=states_by_dim[d]; } printf("  total %lld\n",tot);
  printf("first unhit phase counts:"); for(int c=0;c<ELL;c++) printf(" %lld",first_unhit[c]); printf("\nobstructions %lld, rejected at rank %d: %lld\n",obstructions,M-1,rejects);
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
    runs = [a.split() for a in sys.argv[1:]] or [['17'], ['19']]
    for args in runs:
        print("## run with arguments:", " ".join(args) or "(none)", flush=True)
        subprocess.run([exe] + args, check=True)
if __name__ == "__main__":
    main()
