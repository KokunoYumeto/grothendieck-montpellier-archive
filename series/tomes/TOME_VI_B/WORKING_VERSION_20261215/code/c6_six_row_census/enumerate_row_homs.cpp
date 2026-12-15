// Source-exposed fresh reconstruction of the S13 homomorphism CSP.
// Exhausts all unital zero-preserving maps; exact Q mask ranks are input.
// No expected number of solutions is used as a gate or stopping condition.
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <algorithm>
using namespace std;
using Domains = array<uint16_t,7>;
int target_[13][13], swap_[13], source_[7][7], types_[8192], sid_;
long long calls_=0, leaves_=0, retained_=0, triangular_=0, dual_=0;
ofstream out_;
int first(uint16_t x) { return __builtin_ctz((unsigned)x); }
int count(uint16_t x) { return __builtin_popcount((unsigned)x); }
bool propagate(Domains& d) {
    bool changed=true;
    while(changed) {
        changed=false;
        for(int a=0;a<7;a++) for(int b=0;b<7;b++) {
            int c=source_[a][b]; uint16_t aa=0,bb=0,cc=0;
            for(uint16_t xx=d[a];xx;xx&=xx-1) {
                int x=first(xx);
                for(uint16_t yy=d[b];yy;yy&=yy-1) {
                    int y=first(yy); if(a==b && x!=y) continue;
                    int z=target_[x][y];
                    if(!(d[c]>>z&1) || (a==c && x!=z) || (b==c && y!=z)) continue;
                    aa|=1<<x;bb|=1<<y;cc|=1<<z;
                }
            }
            if(!aa||!bb||!cc) return false;
            auto old=d; d[a]&=aa;d[b]&=bb;d[c]&=cc;
            if(!d[a]||!d[b]||!d[c]) return false;
            changed|=old[a]!=d[a]||old[b]!=d[b]||old[c]!=d[c];
        }
    }
    return true;
}
void search(Domains d) {
    calls_++; if(!propagate(d)) return;
    int at=-1, size=14;
    for(int i=0;i<7;i++) if(count(d[i])>1 && count(d[i])<size) {at=i;size=count(d[i]);}
    if(at<0) {
        leaves_++; array<int,7> f,g; int mask=0;
        for(int i=0;i<7;i++) {f[i]=first(d[i]);g[i]=swap_[f[i]];mask|=d[i];}
        if(!types_[mask] || g<f) return;
        for(int a=0;a<7;a++) for(int b=0;b<7;b++)
            assert(f[source_[a][b]]==target_[f[a]][f[b]]);
        retained_++; if(types_[mask]==3) triangular_++; else dual_++;
        out_<<sid_<<' '<<types_[mask]; for(int x:f) out_<<' '<<x; out_<<'\n';
        return;
    }
    for(uint16_t xx=d[at];xx;xx&=xx-1) {auto e=d;e[at]=1<<first(xx);search(e);}
}
int main(int argc,char**argv) {
    assert(argc==4); ifstream input(argv[1]);out_.open(argv[2]);assert(input&&out_);
    auto start=chrono::steady_clock::now();int n;input>>n;
    for(auto& row:target_) for(int& x:row) input>>x;
    for(int& x:swap_) input>>x;
    for(int& x:types_) input>>x;
    for(int i=0;i<n;i++) {
        input>>sid_;for(auto& row:source_)for(int& x:row)input>>x;assert(input);
        Domains d;d.fill((1<<13)-1);d[0]=1<<1;d[6]=1;search(d);
        if(i%2000==0) cerr<<"sources "<<i<<" calls "<<calls_<<" rows "<<retained_<<'\n';
    }
    double seconds=chrono::duration<double>(chrono::steady_clock::now()-start).count();
    ofstream summary(argv[3]);summary<<"{\n\"complete\":true,\"source_records\":"<<n
        <<",\"search_nodes\":"<<calls_<<",\"unital_zero_preserving_homomorphisms\":"<<leaves_
        <<",\"nonsemisimple_literal_rows_mod_target_swap\":"<<retained_
        <<",\"dual_rows\":"<<dual_<<",\"full_triangular_rows\":"<<triangular_
        <<",\"seconds\":"<<seconds<<"\n}\n";
    cerr<<"complete sources "<<n<<" triangular "<<triangular_<<" dual "<<dual_<<" seconds "<<seconds<<'\n';
}
