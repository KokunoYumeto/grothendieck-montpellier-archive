// Complete zero-seven monoids with zero0 and identity1, up to isomorphism.
// GPT-6 Astra (OpenAI), ChatGPT Pro mode; source-exposed reconstruction.
// Adapted openly from the current checked B629 zero-six search. The old
// c_verify_zero7.cpp has also been read; no old tables or counts are inputs.
// No corner, group, algebra, action, or homology filter is imposed.
#include <algorithm>
#include <array>
#include <chrono>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

constexpr int N=7;
using Table=array<int,N*N>;
struct Perm { array<int,N> p,inv; };
vector<Perm> perms;
unsigned long long nodes=0,leaves=0,forced=0,contradictions=0,lexcuts=0,labelled=0;
ofstream out;
auto started=chrono::steady_clock::now();

bool propagate(Table& t){
  bool changed=true;
  while(changed){
    changed=false;
    for(int a=2;a<N;a++)for(int b=2;b<N;b++)for(int c=2;c<N;c++){
      int ab=t[N*a+b],bc=t[N*b+c];
      if(ab<0||bc<0)continue;
      int l=N*ab+c,r=N*a+bc;
      if(l==r)continue;
      if(t[l]>=0&&t[r]>=0){if(t[l]!=t[r])return false;}
      else if(t[l]>=0){t[r]=t[l];forced++;changed=true;}
      else if(t[r]>=0){t[l]=t[r];forced++;changed=true;}
    }
  }
  return true;
}

bool can_be_canonical(const Table& t){
  for(const auto& g:perms){
    bool decided=false;
    for(int a=2;a<N&&!decided;a++)for(int b=2;b<N;b++){
      int original=t[N*a+b],image=t[N*g.inv[a]+g.inv[b]];
      if(original<0||image<0){decided=true;break;}
      image=g.p[image];
      if(original>image)return false;
      if(original<image){decided=true;break;}
    }
  }
  return true;
}

void emit(const Table& t){
  for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int c=0;c<N;c++)
    if(t[N*t[N*a+b]+c]!=t[N*a+t[N*b+c]])abort();
  int aut=0;
  for(const auto& g:perms){
    bool same=true;
    for(int a=2;a<N&&same;a++)for(int b=2;b<N;b++)
      if(g.p[t[N*a+b]]!=t[N*g.p[a]+g.p[b]]){same=false;break;}
    aut+=same;
  }
  if(aut==0||perms.size()%aut)abort();
  labelled+=perms.size()/aut;
  for(int x:t)out<<x;
  out<<'\t'<<perms.size()/aut<<'\t'<<aut<<'\n';
  leaves++;
}

void search(Table t){
  nodes++;
  if(nodes%1000000==0)
    cerr<<"nodes="<<nodes<<" iso_classes="<<leaves<<" seconds="
        <<chrono::duration<double>(chrono::steady_clock::now()-started).count()<<"\n";
  if(!propagate(t)){contradictions++;return;}
  if(!can_be_canonical(t)){lexcuts++;return;}
  int next=-1;
  for(int a=2;a<N&&next<0;a++)for(int b=2;b<N;b++)
    if(t[N*a+b]<0){next=N*a+b;break;}
  if(next<0){emit(t);return;}
  for(int value=0;value<N;value++){
    Table child=t;child[next]=value;search(child);
  }
}

int main(int argc,char**argv){
  if(argc!=2){cerr<<"usage: enumerate_zero_seven OUTPUT.tsv\n";return 2;}
  array<int,5> p={2,3,4,5,6};
  do{
    Perm g;g.p={0,1,p[0],p[1],p[2],p[3],p[4]};
    for(int i=0;i<N;i++)g.inv[g.p[i]]=i;
    perms.push_back(g);
  }while(next_permutation(p.begin(),p.end()));
  Table t;t.fill(-1);
  for(int a=0;a<N;a++){t[a]=0;t[N*a]=0;t[N+a]=a;t[N*a+1]=a;}
  out.open(argv[1]);
  out<<"table\tlabelled_count\tautomorphism_order\n";
  search(t);out.close();
  cout<<"{\"complete\":true,\"fixed_zero\":0,\"fixed_identity\":1,"
      <<"\"permutations\":"<<perms.size()<<",\"nodes\":"<<nodes
      <<",\"isomorphism_classes\":"<<leaves<<",\"labelled_tables\":"<<labelled
      <<",\"forced_products\":"<<forced<<",\"associativity_rejections\":"<<contradictions
      <<",\"partial_lex_rejections\":"<<lexcuts<<",\"seconds\":"
      <<chrono::duration<double>(chrono::steady_clock::now()-started).count()<<"}\n";
}
