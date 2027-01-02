# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the three orbits at l=47 that reach the node cap above, by randomized restarts.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_midpoints_hard_orbits_c.py    Needs: a C compiler (cc, gcc or clang)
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
static long long nodes; static int capped; static int MODE=0; static unsigned long long rs=88172;
static unsigned long long rng(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }

static long long NODECAP=20000000LL;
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
  /* randomized order: shuffle, then optionally sort by removal size */
  for(int a=n-1;a>0;a--){ int b=(int)(rng()%(unsigned)(a+1)); u64 tr=Rs[a]; Rs[a]=Rs[b]; Rs[b]=tr; int tt=ts[a]; ts[a]=ts[b]; ts[b]=tt; int tc=cnt[a]; cnt[a]=cnt[b]; cnt[b]=tc; }
  if(MODE==2) goto nosort;
  if(MODE==1){ for(int a=1;a<n;a++){ u64 r=Rs[a]; int tt=ts[a], c=cnt[a], b=a-1;
    while(b>=0 && (cnt[b]>c)){ Rs[b+1]=Rs[b]; ts[b+1]=ts[b]; cnt[b+1]=cnt[b]; b--; }
    Rs[b+1]=r; ts[b+1]=tt; cnt[b+1]=c; } goto nosort; }
  for(int a=1;a<n;a++){ u64 r=Rs[a]; int tt=ts[a], c=cnt[a], b=a-1;
    while(b>=0 && (cnt[b]<c)){ Rs[b+1]=Rs[b]; ts[b+1]=ts[b]; cnt[b+1]=cnt[b]; b--; }
    Rs[b+1]=r; ts[b+1]=tt; cnt[b+1]=c; }
  nosort:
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
  setvbuf(stdout,NULL,_IONBF,0);
  L=47; M=(L-1)/2; INV2=(L+1)/2;
  int masks[3]={48,416,1029};
  for(int mi=0;mi<3;mi++){
    int mask=masks[mi];
    ncls=0; for(int a=1;a<=M;a++) if(mask>>(a-1)&1) cls[ncls++]=a;
    for(int t=0;t<L;t++) for(int k=0;k<ncls;k++){
      int delta=(cls[k]*INV2)%L; int i=(t+delta)%L, j=((t-delta)%L+L)%L;
      pairmask[t][k]=(i==0||j==0)?0:((1ULL<<i)|(1ULL<<j)); }
    for(int i=0;i<L;i++){ nbr[i]=0; for(int k=0;k<ncls;k++){ int a=cls[k]; int j1=(i+a)%L, j2=((i-a)%L+L)%L;
        if(j1) nbr[i]|=1ULL<<j1; if(j2) nbr[i]|=1ULL<<j2; } }
    u64 V0=0; for(int i=1;i<L;i++) V0|=1ULL<<i;
    int found=0; long long attempts=0;
    for(int att=0; att<3000 && !found; att++){
      MODE=att%3; rs=88172ULL+att*7919ULL;
      gen++; if(gen==0){ memset(hgen,0,sizeof hgen); gen=1; }
      seqlen=0; nodes=0; capped=0; memo_count=0;
      attempts++;
      if(dfs(V0)){ found=1;
        int r=recheck(mask,seq,seqlen);
        printf("l=47 mask=%d: completed after %lld attempts (mode %d, %lld nodes), recheck %d, midpoints:",mask,attempts,MODE,nodes,r);
        for(int k=0;k<seqlen;k++) printf(" %d",seq[k]); printf("\n");
      }
    }
    if(!found) printf("l=47 mask=%d: not completed in %lld attempts\n",mask,attempts);
  }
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
    runs = [a.split() for a in sys.argv[1:]] or [[]]
    for args in runs:
        print("## run with arguments:", " ".join(args) or "(none)", flush=True)
        subprocess.run([exe] + args, check=True)
if __name__ == "__main__":
    main()
