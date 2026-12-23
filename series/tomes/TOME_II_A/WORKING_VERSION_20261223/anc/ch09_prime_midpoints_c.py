# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: lem-p3b-midpoints, prop-p3b-midpoints: for each odd prime l<=47 and each orbit of supports, a sequence of midpoints whose edge sets exhaust the nonzero vertices; writes midpoint_sequences.txt. At l=47 three orbits reach the node cap of this search; ch09_prime_midpoints_hard_orbits_c.py completes them.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_midpoints_c.py    Needs: a C compiler (cc, gcc or clang)
# The C program below is run by this Python file: it writes the C source to a temporary folder, compiles it with the first
# C compiler found (cc, gcc or clang, with -O2) and runs it in the current folder, once for each argument list given on the
# command line (default: no arguments).
import os, shutil, subprocess, sys, tempfile
C_SOURCE = r"""/* Successive midpoint matchings (Lemma lem-p3b-midpoints, Prop. prop-p3b-midpoints): fresh implementation.
   For each odd prime l<=47 and each multiplicative orbit of nonempty supports D (classes {a,-a}),
   search for a sequence of midpoints t whose edge sets R_t(V) remove all of V0=(Z/l)\{0}.
   Every found sequence is re-checked by a second, separate routine. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int L, M, INV2;
static int cls[64];          /* classes in current support */
static int ncls;
static u64 pairmask[64][32]; static u64 nbr[64]; /* pairmask[t][k] = bits of {t+delta_k, t-delta_k} */
static int seq[64], seqlen, bestseq[64], bestlen;
/* failure memo: open addressing with generation stamps */
#define HBITS 24
#define HSIZE (1u<<HBITS)
static u64 hkey[HSIZE]; static uint32_t hgen[HSIZE]; static uint32_t gen=1;
static long long nodes; static int capped; 
#define NODECAP 400000000LL
static int memo_has(u64 v){ uint32_t h=(uint32_t)((v*0x9E3779B97F4A7C15ULL)>>(64-HBITS));
  while(hgen[h]==gen){ if(hkey[h]==v) return 1; h=(h+1)&(HSIZE-1);} return 0; }
static long long memo_count=0;
static void memo_put(u64 v){ if(memo_count>(long long)(HSIZE*0.85)) return; memo_count++; uint32_t h=(uint32_t)((v*0x9E3779B97F4A7C15ULL)>>(64-HBITS));
  while(hgen[h]==gen){ if(hkey[h]==v) return; h=(h+1)&(HSIZE-1);} hgen[h]=gen; hkey[h]=v; }
static int dfs(u64 V){
  nodes++;
  if(V==0) return 1;
  if(memo_has(V)) return 0;
  /* necessary condition: the removed pairs form a perfect matching of V with differences in D,
     so every connected component of the difference graph on V has even size */
  { u64 left=V;
    while(left){
      u64 comp=left&(-left), frontier=comp;
      while(frontier){
        u64 nf=0, f=frontier;
        while(f){ int i=__builtin_ctzll(f); f&=f-1; nf|=nbr[i]; }
        nf&=V&~comp; comp|=nf; frontier=nf;
      }
      if(__builtin_popcountll(comp)&1){ memo_put(V); return 0; }
      left&=~comp;
    }
  }
  if(nodes>NODECAP){ capped=1; return 0; }
  u64 Rs[64]; int ts[64], cnt[64], n=0;
  for(int t=0;t<L;t++){
    u64 R=0;
    for(int k=0;k<ncls;k++){ u64 p=pairmask[t][k]; if(p && (p&V)==p) R|=p; }
    if(R){ Rs[n]=R; ts[n]=t; cnt[n]=__builtin_popcountll(R); n++; }
  }
  /* insertion sort: larger removal first, ties by t */
  for(int a=1;a<n;a++){ u64 r=Rs[a]; int tt=ts[a], c=cnt[a], b=a-1;
    while(b>=0 && (cnt[b]<c)){ Rs[b+1]=Rs[b]; ts[b+1]=ts[b]; cnt[b+1]=cnt[b]; b--; }
    Rs[b+1]=r; ts[b+1]=tt; cnt[b+1]=c; }
  for(int a=0;a<n;a++){ seq[seqlen++]=ts[a]; if(dfs(V&~Rs[a])) return 1; if(capped) return 0; seqlen--; }
  memo_put(V); return 0;
}
static int recheck(int mask,const int *s,int n){
  /* independent: rebuild signed support and pairs from scratch */
  int inD[64]={0};
  for(int a=1;a<=M;a++) if(mask>>(a-1)&1){ inD[a]=1; inD[L-a]=1; }
  int inV[64]={0}; for(int i=1;i<L;i++) inV[i]=1;
  for(int st=0;st<n;st++){
    int t=s[st], removed[64]={0}, any=0;
    for(int i=1;i<L;i++){ int j=((2*t-i)%L+L)%L; int d=((2*(i-t))%L+L)%L;
      if(inV[i] && j!=0 && inV[j] && j!=i && inD[d]){ removed[i]=1; any=1; } }
    if(!any) return 0;
    for(int i=1;i<L;i++) if(removed[i]) inV[i]=0;
  }
  for(int i=1;i<L;i++) if(inV[i]) return 0;
  /* deleting the last midpoint must fail */
  return 1;
}
int main(int argc,char**argv){
  int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47};
  setvbuf(stdout,NULL,_IONBF,0);
  FILE *out=fopen("midpoint_sequences.txt","w");
  for(int pi=0;pi<14;pi++){
    L=primes[pi]; M=(L-1)/2; INV2=(L+1)/2;
    u64 nmask=(1ULL<<M);
    unsigned char *seen=calloc(nmask,1);
    long long orbits=0, covered=0, okre=0; long long maxnodes=0;
    for(u64 mask=1; mask<nmask; mask++){
      if(seen[mask]) continue;
      long long osize=0;
      for(int u=1;u<L;u++){
        u64 mm=0;
        for(int a=1;a<=M;a++) if(mask>>(a-1)&1){ int b=(u*a)%L; if(b>M) b=L-b; mm|=1ULL<<(b-1); }
        if(!seen[mm]){ seen[mm]=1; osize++; }
      }
      ncls=0; for(int a=1;a<=M;a++) if(mask>>(a-1)&1) cls[ncls++]=a;
      for(int t=0;t<L;t++) for(int k=0;k<ncls;k++){
        int delta=(cls[k]*INV2)%L; int i=(t+delta)%L, j=((t-delta)%L+L)%L;
        pairmask[t][k]= (i==0||j==0)?0: ((1ULL<<i)|(1ULL<<j));
      }
      for(int i=0;i<L;i++){ nbr[i]=0; for(int k=0;k<ncls;k++){ int a=cls[k]; int j1=(i+a)%L, j2=((i-a)%L+L)%L;
          if(j1) nbr[i]|=1ULL<<j1; if(j2) nbr[i]|=1ULL<<j2; } }
      u64 V0=0; for(int i=1;i<L;i++) V0|=1ULL<<i;
      gen++; if(gen==0){ memset(hgen,0,sizeof hgen); gen=1; }
      seqlen=0; nodes=0; capped=0; memo_count=0;
      int ok=dfs(V0);
      if(nodes>maxnodes) maxnodes=nodes;
      if(ok){ orbits++; covered+=osize;
        int r=recheck((int)mask,seq,seqlen);
        int rlast=(seqlen>0)?recheck((int)mask,seq,seqlen-1):0;
        if(r && !rlast) okre++;
        fprintf(out,"%d %llu",L,(unsigned long long)mask); for(int k=0;k<seqlen;k++) fprintf(out," %d",seq[k]); fprintf(out,"\n");
      } else { printf("l=%d mask=%llu: %s\n",L,(unsigned long long)mask, capped?"node cap reached":"NO completed matching"); fflush(stdout);} 
    }
    printf("l=%d: orbits with a completed matching %lld, supports covered %lld of %llu, rechecked %lld, max dfs nodes %lld\n",
           L,orbits,covered,(unsigned long long)(nmask-1),okre,maxnodes);
    fflush(stdout); free(seen);
  }
  fclose(out); return 0;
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
    runs = [a.split() for a in sys.argv[1:]] or [[]]
    for args in runs:
        print("## run with arguments:", " ".join(args) or "(none)", flush=True)
        subprocess.run([exe] + args, check=True)
if __name__ == "__main__":
    main()
