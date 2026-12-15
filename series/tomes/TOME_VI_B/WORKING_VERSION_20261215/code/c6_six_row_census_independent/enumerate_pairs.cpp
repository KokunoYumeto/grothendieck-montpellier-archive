// Exhaustive actual zero-monoid / rational triangular-module enumeration.
// GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
// Input: row_actions.txt, generated directly from all 27 transformations.
// 0 is absorbing, 1 is identity; the five other labels are free.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

using Mask = uint8_t;
using Domains = std::array<Mask,49>;
using Table = std::array<uint8_t,49>;
using Labels = std::array<int,7>;
constexpr int SZ=7;
int hsize, zero_action, identity_action, swap_action;
std::vector<std::array<int,3>> matrix;
std::vector<std::vector<int>> hmul;
std::vector<Labels> permutations[3];
std::unordered_set<std::string> seen;
std::ofstream output;
uint64_t profiles[3]={}, starts[3]={}, nodes[3]={}, complete[3]={}, unique_pairs[3]={};
int units=1;
bool all_monoids=false;
Labels actions;
auto begun=std::chrono::steady_clock::now();

inline int at(int i,int j){return 7*i+j;}
inline int single(Mask m){return std::countr_zero(unsigned(m));}
inline bool singleton(Mask m){return m && !(m&(m-1));}

bool restrict_to(Domains& d,int cell,Mask value,bool& changed){
    value &= d[cell];
    if(!value) return false;
    if(value!=d[cell]) {d[cell]=value;changed=true;}
    return true;
}

bool propagate(Domains& d){
    bool changed=true;
    while(changed){
        changed=false;
        for(int i=2;i<7;++i) for(int j=2;j<7;++j) for(int k=2;k<7;++k){
            Mask x=d[at(i,j)], y=d[at(j,k)];
            Mask left=0,right=0;
            for(int q=0;q<7;++q){
                if(x&(1<<q)) left |= d[at(q,k)];
                if(y&(1<<q)) right |= d[at(i,q)];
            }
            if(!(left&right)) return false;
            Mask newx=0,newy=0;
            for(int q=0;q<7;++q){
                if((x&(1<<q)) && (d[at(q,k)]&right)) newx|=1<<q;
                if((y&(1<<q)) && (d[at(i,q)]&left)) newy|=1<<q;
            }
            if(!restrict_to(d,at(i,j),newx,changed) ||
               !restrict_to(d,at(j,k),newy,changed)) return false;
            x=d[at(i,j)];y=d[at(j,k)];
            if(singleton(x) && !restrict_to(d,at(single(x),k),right,changed)) return false;
            if(singleton(y) && !restrict_to(d,at(i,single(y)),left,changed)) return false;
        }
    }
    return true;
}

std::array<int,21> module_key(const Labels& acts){
    std::array<int,21> ans{};
    std::array<int,7> delta{},b{};
    int pivot=-1;
    for(int i=0;i<7;++i){
        auto m=matrix[acts[i]];
        ans[i]=m[0];ans[7+i]=m[2];b[i]=m[1];delta[i]=m[2]-m[0];
        if(pivot<0 && delta[i]) pivot=i;
    }
    if(pivot<0) throw std::runtime_error("Image has equal characters");
    int divisor=0,sign=0;
    for(int i=0;i<7;++i){
        ans[14+i]=b[i]*delta[pivot]-b[pivot]*delta[i];
        divisor=std::gcd(divisor,std::abs(ans[14+i]));
        if(!sign && ans[14+i]) sign=ans[14+i]>0?1:-1;
    }
    if(!divisor) throw std::runtime_error("Image is split");
    for(int i=0;i<7;++i) ans[14+i]=sign*ans[14+i]/divisor;
    return ans;
}

bool triangular(const Labels& acts){
    for(int i=0;i<7;++i) for(int j=0;j<7;++j){
        auto a=matrix[acts[i]], b=matrix[acts[j]];
        if((a[2]-a[0])*b[1] != (b[2]-b[0])*a[1]) return true;
    }
    return false;
}

void accept(const Domains& d){
    Table t{};
    for(int p=0;p<49;++p) t[p]=single(d[p]);
    // Independent final check; propagation alone is not the acceptance test.
    for(int i=0;i<7;++i) for(int j=0;j<7;++j) for(int k=0;k<7;++k)
        if(t[at(t[at(i,j)],k)]!=t[at(i,t[at(j,k)])])
            throw std::runtime_error("Nonassociative completed table");
    ++complete[units];
    std::string best_table(25,char(127)), best_module(21,char(127));
    Table canonical{};
    Labels canonical_actions{};
    std::array<int,21> canonical_module{};
    for(const Labels& p:permutations[units]){
        Labels inverse{},aa{};
        for(int i=0;i<7;++i) {inverse[p[i]]=i;aa[i]=actions[p[i]];}
        std::string code;code.reserve(25);
        for(int i=2;i<7;++i) for(int j=2;j<7;++j)
            code.push_back(char(inverse[t[at(p[i],p[j])]]));
        if(code>best_table) continue;
        auto mk=all_monoids ? std::array<int,21>{} : module_key(aa);
        std::string mc;mc.reserve(21);
        for(int x:mk) mc.push_back(char(x+32));
        if(code==best_table && mc>=best_module) continue;
        best_table=code;best_module=mc;canonical_actions=aa;canonical_module=mk;
        for(int i=0;i<7;++i) for(int j=0;j<7;++j)
            canonical[at(i,j)]=inverse[t[at(p[i],p[j])]];
    }
    if(!seen.insert(best_table+best_module).second) return;
    ++unique_pairs[units];
    output << "{\"units\":" << units << ",\"table\":[";
    for(int i=0;i<49;++i) output << (i?",":"") << int(canonical[i]);
    if(all_monoids){output << "]}\n";return;}
    output << "],\"actions\":[";
    for(int i=0;i<7;++i) output << (i?",":"") << canonical_actions[i];
    output << "],\"module_key\":[";
    for(int i=0;i<21;++i) output << (i?",":"") << canonical_module[i];
    output << "]}\n";
}

void search(Domains d){
    ++nodes[units];
    if(!propagate(d)) return;
    int choice=-1,score=100;
    for(int i=2;i<7;++i) for(int j=2;j<7;++j){
        int n=std::popcount(unsigned(d[at(i,j)]));
        if(n<=1) continue;
        int s=2*n+(i!=j);
        if(s<score) {score=s;choice=at(i,j);}
    }
    if(choice<0) {accept(d);return;}
    Mask options=d[choice];
    for(int value=0;value<7;++value) if(options&(1<<value)){
        Domains child=d;child[choice]=1<<value;search(child);
    }
}

bool initial_domains(Domains& d){
    Mask nonunits=units==1 ? Mask(125) : Mask(121); // {0,2..6}, or {0,3..6}
    for(int i=0;i<7;++i) for(int j=0;j<7;++j){
        if(i==0 || j==0) d[at(i,j)]=1;
        else if(i==1) d[at(i,j)]=1<<j;
        else if(j==1) d[at(i,j)]=1<<i;
        else {
            Mask m=0;
            int wanted=hmul[actions[i]][actions[j]];
            for(int q=0;q<7;++q) if(all_monoids || actions[q]==wanted) m|=1<<q;
            if(units==1 || (i>=3 && j>=3)) m &= nonunits;
            d[at(i,j)]=m;
            if(!m) return false;
        }
    }
    return true;
}

std::vector<std::array<int,4>> involutions(){
    std::vector<std::array<int,4>> ans;
    std::array<int,4> p={0,1,2,3};
    do {
        bool valid=true;
        for(int i=0;i<4;++i) valid &= p[p[i]]==i;
        if(valid) ans.push_back(p);
    } while(std::next_permutation(p.begin(),p.end()));
    return ans;
}

void profile(){
    ++profiles[units];
    if(!all_monoids && !triangular(actions)) return;
    Domains d{};
    if(!initial_domains(d)) return;
    if(units==1){++starts[units];search(d);return;}
    static auto inv=involutions();
    for(auto left:inv) for(auto right:inv){
        bool valid=true;
        for(int i=0;i<4;++i){
            valid &= left[right[i]]==right[left[i]];
            if(!all_monoids){
                valid &= actions[3+left[i]]==hmul[actions[2]][actions[3+i]];
                valid &= actions[3+right[i]]==hmul[actions[3+i]][actions[2]];
            }
        }
        if(!valid) continue;
        Domains e=d;e[at(2,2)]=1<<1;
        for(int i=0;i<4;++i){e[at(2,3+i)]=1<<(3+left[i]);e[at(3+i,2)]=1<<(3+right[i]);}
        ++starts[units];search(e);
    }
}

void multisets(int label,int lower){
    if(label==7){profile();return;}
    for(int q=lower;q<hsize;++q){actions[label]=q;multisets(label+1,q);}
}

int main(int argc,char**argv){
    if(argc!=4 && argc!=5){std::cerr<<"Usage: enumerate_pairs row_actions.txt pairs.jsonl counts.json [--all-monoids]\n";return 2;}
    if(argc==5){
        if(std::string(argv[4])!="--all-monoids") throw std::runtime_error("Unknown option");
        all_monoids=true;
    }
    std::ifstream input(argv[1]);
    input>>hsize>>zero_action>>identity_action>>swap_action;
    if(hsize<=0 || hsize>100) throw std::runtime_error("Bad row-action input");
    matrix.resize(hsize);hmul.assign(hsize,std::vector<int>(hsize));
    for(auto& m:matrix) input>>m[0]>>m[1]>>m[2];
    for(auto& row:hmul) for(int& x:row) input>>x;
    if(!input) throw std::runtime_error("Incomplete row-action input");
    for(int u:{1,2}){
        Labels p={0,1,2,3,4,5,6};
        do {permutations[u].push_back(p);}while(std::next_permutation(p.begin()+(u==1?2:3),p.end()));
    }
    output.open(argv[2],std::ios::out|std::ios::trunc);
    if(!output) throw std::runtime_error("Cannot write pair output");
    actions[0]=zero_action;actions[1]=identity_action;
    if(all_monoids) for(int i=2;i<7;++i) actions[i]=identity_action;
    units=1;
    if(all_monoids) profile(); else multisets(2,0);
    output.flush();
    std::cerr<<"Trivial-unit branch: "<<unique_pairs[1]<<" pairs; "<<nodes[1]<<" nodes\n";
    units=2;
    if(all_monoids) profile();
    else for(int u:{identity_action,swap_action}){actions[2]=u;multisets(3,0);}
    output.close();
    double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-begun).count();
    std::ofstream counts(argv[3]);
    counts<<"{\"mode\":\""<<(all_monoids?"actual monoids without row gate":"rational augmentation pairs")
          <<"\",\"seconds\":"<<seconds<<",\"branches\":[";
    for(int u:{1,2}){
        if(u==2) counts<<",";
        counts<<"{\"units\":"<<u<<",\"action_multisets\":"<<profiles[u]
              <<",\"initial_tables\":"<<starts[u]<<",\"search_nodes\":"<<nodes[u]
              <<",\"completed_labelled_tables\":"<<complete[u]<<",\"rational_module_pairs\":"<<unique_pairs[u]<<"}";
    }
    counts<<"],\"total_pairs\":"<<seen.size()<<"}\n";
    std::cerr<<"Complete: "<<seen.size()<<" pairs in "<<seconds<<" seconds\n";
}
