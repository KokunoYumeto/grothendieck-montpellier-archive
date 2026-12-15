// Exhaustive associative lifts of eight literal action images with <=2 extras.
// Every unspecified product ranges over its entire profile fibre, including
// outside elements over constant and identity profiles.  No finite-type or
// homological assertion is used in this enumeration.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using Mask=uint32_t;
struct Domains { std::array<Mask,22*22> d{}; };
int H[20][20], prof[22], n, image;
std::vector<int> extras, outside;
std::vector<std::array<int,3>> triples;
std::vector<std::array<int,22>> relabelings;
std::set<std::string> canonical_tables;
std::ofstream output;
uint64_t nodes=0,labelled=0,classes=0;
inline Mask bit(int a){return Mask(1)<<a;}
inline Mask& cell(Domains& d,int a,int b){return d.d[a*22+b];}
inline Mask cell(const Domains& d,int a,int b){return d.d[a*22+b];}
bool restrict_to(Mask& d,Mask allowed,bool& changed){
  Mask e=d&allowed;
  if(!e)return false;
  if(e!=d){d=e;changed=true;}
  return true;
}
bool propagate(Domains& d){
  bool changed=true;
  while(changed){
    changed=false;
    for(auto [a,b,c]:triples){
      Mask left=0,right=0;
      for(Mask m=cell(d,a,b);m;m&=m-1)left|=cell(d,std::countr_zero(m),c);
      for(Mask m=cell(d,b,c);m;m&=m-1)right|=cell(d,a,std::countr_zero(m));
      if(!(left&right))return false;
      Mask permitted=0;
      for(Mask m=cell(d,a,b);m;m&=m-1){int x=std::countr_zero(m);if(cell(d,x,c)&right)permitted|=bit(x);}
      if(!restrict_to(cell(d,a,b),permitted,changed))return false;
      permitted=0;
      for(Mask m=cell(d,b,c);m;m&=m-1){int x=std::countr_zero(m);if(cell(d,a,x)&left)permitted|=bit(x);}
      if(!restrict_to(cell(d,b,c),permitted,changed))return false;
      if(std::popcount(cell(d,a,b))==1)
        if(!restrict_to(cell(d,std::countr_zero(cell(d,a,b)),c),right,changed))return false;
      if(std::popcount(cell(d,b,c))==1)
        if(!restrict_to(cell(d,a,std::countr_zero(cell(d,b,c))),left,changed))return false;
    }
  }
  return true;
}
void emit(const Domains& d){
  int T[22][22];
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)T[a][b]=std::countr_zero(cell(d,a,b));
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)
    if(T[T[a][b]][c]!=T[a][T[b][c]])throw std::runtime_error("associativity");
  labelled++;
  std::string best;
  bool first=true;
  for(const auto& p:relabelings){
    std::string key(outside.size()*outside.size(),'\0');
    for(int a:outside)for(int b:outside)
      key[(p[a]-17)*outside.size()+p[b]-17]=char(p[T[a][b]]);
    if(first||key<best){best=key;first=false;}
  }
  if(!canonical_tables.insert(best).second)return;
  classes++;
  output<<"{\"image\":"<<image<<",\"extras\":[";
  for(size_t i=0;i<extras.size();i++){if(i)output<<',';output<<extras[i];}
  output<<"],\"outside_products\":[";
  for(size_t i=0;i<best.size();i++){if(i)output<<',';output<<int(static_cast<unsigned char>(best[i]));}
  output<<"]}\n";
}
void search(Domains d){
  nodes++;
  if(!propagate(d))return;
  int chosen=-1,best=99;
  for(int a:outside)for(int b:outside){
    int size=std::popcount(cell(d,a,b));
    if(size>1&&size<best){best=size;chosen=a*22+b;}
  }
  if(chosen<0){emit(d);return;}
  for(Mask m=d.d[chosen];m;m&=m-1){
    Domains next=d;next.d[chosen]=bit(std::countr_zero(m));search(next);
  }
}
void scope(){
  n=20+extras.size();
  for(int a=0;a<20;a++)prof[a]=a;
  for(size_t i=0;i<extras.size();i++)prof[20+i]=extras[i];
  outside.clear();for(int a=17;a<n;a++)outside.push_back(a);
  triples.clear();for(int a:outside)for(int b:outside)for(int c:outside)triples.push_back({a,b,c});
  std::vector<std::vector<int>> groups;
  for(int p=0;p<20;p++){
    std::vector<int> group;for(int a:outside)if(prof[a]==p)group.push_back(a);
    if(group.size()>1)groups.push_back(group);
  }
  std::array<int,22> p{};for(int a=0;a<n;a++)p[a]=a;
  relabelings.clear();
  std::function<void(size_t)> build=[&](size_t k){
    if(k==groups.size()){relabelings.push_back(p);return;}
    auto values=groups[k];
    do {for(size_t i=0;i<values.size();i++)p[groups[k][i]]=values[i];build(k+1);}
    while(std::next_permutation(values.begin(),values.end()));
  };
  build(0);
  Domains d;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){
    if(a==0)cell(d,a,b)=bit(b);
    else if(b==0)cell(d,a,b)=bit(a);
    else if((a>=1&&a<=16)||(b>=1&&b<=16))cell(d,a,b)=bit(H[prof[a]][prof[b]]);
    else for(int c=0;c<n;c++)if(prof[c]==H[prof[a]][prof[b]])cell(d,a,b)|=bit(c);
  }
  canonical_tables.clear();search(d);
}
int main(int argc,char**argv){
  if(argc!=3){std::cerr<<"input.txt output.jsonl\n";return 2;}
  std::ifstream input(argv[1]);output.open(argv[2]);
  for(image=0;image<8;image++){
    for(auto& row:H)for(int& x:row)input>>x;
    if(!input)throw std::runtime_error("incomplete input");
    for(int count=0;count<=2;count++){
      nodes=labelled=classes=0;
      if(count==0){extras={};scope();}
      if(count==1)for(int a=0;a<20;a++){extras={a};scope();}
      if(count==2)for(int a=0;a<20;a++)for(int b=a;b<20;b++){extras={a,b};scope();}
      std::cout<<image<<' '<<20+count<<' '<<classes<<' '<<labelled<<' '<<nodes<<std::endl;
    }
  }
}
