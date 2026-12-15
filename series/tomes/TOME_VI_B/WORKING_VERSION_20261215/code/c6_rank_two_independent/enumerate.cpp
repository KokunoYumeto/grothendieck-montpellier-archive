// Independent definition-based fibre enumeration for B-00572.
// GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B, 2026-12-13.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Mask=uint32_t;
using Domains=std::array<Mask,22*22>;
constexpr int stride=22;
static inline int cell(int a,int b){return a*stride+b;}
static inline bool singleton(Mask x){return x && !(x&(x-1));}
static inline int first(Mask x){return __builtin_ctz(x);}

struct Search {
    int number,n;
    std::array<int,22> profile{};
    std::array<std::array<int,20>,20> h{};
    std::vector<int> active;
    std::vector<int> variable_cells;
    uint64_t nodes=0,solutions=0,contradictions=0;
    std::ofstream &out;

    Search(int index,const std::array<std::array<int,20>,20>& table,
           const std::vector<int>& extras,std::ofstream& stream)
      :number(index),n(20+extras.size()),h(table),out(stream) {
        std::iota(profile.begin(),profile.begin()+20,0);
        for(size_t j=0;j<extras.size();++j)profile[20+j]=extras[j];
        for(int a=17;a<n;++a)active.push_back(a);
    }

    bool restrict_to(Domains& d,int index,Mask keep,bool& changed){
        Mask value=d[index]&keep;
        if(!value)return false;
        if(value!=d[index]){d[index]=value;changed=true;}
        return true;
    }

    bool propagate(Domains& d){
        bool changed=true;
        while(changed){
            changed=false;
            for(int a:active)for(int b:active)for(int c:active){
                Mask u=d[cell(a,b)],v=d[cell(b,c)],left=0,right=0;
                for(Mask z=u;z;z&=z-1)left|=d[cell(first(z),c)];
                for(Mask z=v;z;z&=z-1)right|=d[cell(a,first(z))];
                if(!(left&right))return false;
                Mask nu=0,nv=0;
                for(Mask z=u;z;z&=z-1){int p=first(z);
                    if(d[cell(p,c)]&right)nu|=Mask(1)<<p;}
                for(Mask z=v;z;z&=z-1){int q=first(z);
                    if(d[cell(a,q)]&left)nv|=Mask(1)<<q;}
                if(!restrict_to(d,cell(a,b),nu,changed))return false;
                if(!restrict_to(d,cell(b,c),nv,changed))return false;
                // Old left/right sets are supersets after pruning; using
                // them here is sound and the next pass sharpens them.
                u=d[cell(a,b)]; v=d[cell(b,c)];
                if(singleton(u) &&
                   !restrict_to(d,cell(first(u),c),right,changed))return false;
                if(singleton(v) &&
                   !restrict_to(d,cell(a,first(v)),left,changed))return false;
                if(singleton(u)&&singleton(v)){
                    int x=cell(first(u),c),y=cell(a,first(v));
                    Mask common=d[x]&d[y];
                    if(!restrict_to(d,x,common,changed))return false;
                    if(!restrict_to(d,y,common,changed))return false;
                }
            }
        }
        return true;
    }

    void finish(const Domains& d){
        for(int a:active)for(int b:active)for(int c:active){
            int ab=first(d[cell(a,b)]),bc=first(d[cell(b,c)]);
            if(d[cell(ab,c)]!=d[cell(a,bc)])
                throw std::runtime_error("completed nonassociative table");
        }
        ++solutions;
        out<<number<<' '<<n;
        for(int a=20;a<n;++a)out<<' '<<profile[a];
        for(int a:active)for(int b:active)out<<' '<<first(d[cell(a,b)]);
        out<<'\n';
    }

    void visit(Domains d){
        ++nodes;
        if(!propagate(d)){++contradictions;return;}
        int selected=-1,best=99;
        for(int index:variable_cells){int count=__builtin_popcount(d[index]);
            if(count>1&&count<best){best=count;selected=index;}}
        if(selected<0){finish(d);return;}
        Mask choices=d[selected];
        for(Mask z=choices;z;z&=z-1){
            Domains child=d; child[selected]=Mask(1)<<first(z);visit(child);
        }
    }

    void run(){
        Domains d{};
        std::array<Mask,20> fibres{};
        for(int a=0;a<n;++a)fibres[profile[a]]|=Mask(1)<<a;
        for(int a=0;a<n;++a)for(int b=0;b<n;++b){
            int result=h[profile[a]][profile[b]];
            if(a==0)d[cell(a,b)]=Mask(1)<<b;
            else if(b==0)d[cell(a,b)]=Mask(1)<<a;
            else if((a>=1&&a<=16)||(b>=1&&b<=16))
                d[cell(a,b)]=Mask(1)<<result;
            else d[cell(a,b)]=fibres[result];
            if(!singleton(d[cell(a,b)]))variable_cells.push_back(cell(a,b));
        }
        visit(d);
    }
};

int main(int argc,char** argv){
    if(argc!=4){std::cerr<<"input tables output tables output counts\n";return 2;}
    std::ifstream in(argv[1]);
    std::ofstream out(argv[2]),counts(argv[3]);
    int number_of_tables;in>>number_of_tables;
    counts<<"image,extra_count,profile1,profile2,solutions,nodes,contradictions\n";
    for(int index=1;index<=number_of_tables;++index){
        std::array<std::array<int,20>,20> h{};
        for(auto& row:h)for(int& x:row)in>>x;
        uint64_t total=0;
        auto run=[&](const std::vector<int>& extras){
            Search s(index,h,extras,out);s.run();total+=s.solutions;
            counts<<index<<','<<extras.size()<<',';
            if(extras.size()>0)counts<<extras[0];
            counts<<',';
            if(extras.size()>1)counts<<extras[1];
            counts<<','<<s.solutions<<','<<s.nodes<<','<<s.contradictions<<'\n';
        };
        run({});
        for(int p=0;p<20;++p)run({p});
        for(int p=0;p<20;++p)for(int q=p;q<20;++q)run({p,q});
        out.flush();counts.flush();
        std::cerr<<"H"<<index<<" complete: "<<total<<" labelled tables\n";
    }
}
