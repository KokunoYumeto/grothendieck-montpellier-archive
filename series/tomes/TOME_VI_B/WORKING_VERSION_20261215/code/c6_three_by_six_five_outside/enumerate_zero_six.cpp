// Exhaustive monoids on six labels with fixed zero0 and identity1.
// GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
// Source-exposed target: the old B629 common-annihilator lemma was read.
// No old census, generator, canonical table list, or certificate is input.
// All 16 remaining products are searched; only associativity implications
// and sound partial lexicographic pruning under permutations of2..5 are used.
#include <algorithm>
#include <array>
#include <chrono>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;

using Table=array<int,36>;
struct Perm { array<int,6> p,inv; };
vector<Perm> perms;
unsigned long long nodes=0,leaves=0,forced=0,contradictions=0,lexcuts=0;
ofstream out;
auto started=chrono::steady_clock::now();

bool propagate(Table& t){
  bool changed=true;
  while(changed){
    changed=false;
    for(int a=2;a<6;a++)for(int b=2;b<6;b++)for(int c=2;c<6;c++){
      int ab=t[6*a+b],bc=t[6*b+c];
      if(ab<0||bc<0)continue;
      int l=6*ab+c,r=6*a+bc;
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
    for(int a=2;a<6&&!decided;a++)for(int b=2;b<6;b++){
      int original=t[6*a+b],image=t[6*g.inv[a]+g.inv[b]];
      // An unknown earlier entry can reverse the comparison, so stop.
      if(original<0||image<0){decided=true;break;}
      image=g.p[image];
      if(original>image)return false;
      if(original<image){decided=true;break;}
    }
  }
  return true;
}

void search(Table t){
  nodes++;
  if(nodes%1000000==0)
    cerr<<"nodes="<<nodes<<" tables="<<leaves<<" seconds="
        <<chrono::duration<double>(chrono::steady_clock::now()-started).count()<<"\n";
  if(!propagate(t)){contradictions++;return;}
  if(!can_be_canonical(t)){lexcuts++;return;}
  int next=-1;
  for(int a=2;a<6&&next<0;a++)for(int b=2;b<6;b++)
    if(t[6*a+b]<0){next=6*a+b;break;}
  if(next<0){
    for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int c=0;c<6;c++)
      if(t[6*t[6*a+b]+c]!=t[6*a+t[6*b+c]])abort();
    for(int k=0;k<36;k++)out<<t[k]<<(k==35?'\n':' ');
    leaves++;return;
  }
  for(int value=0;value<6;value++){
    Table child=t;child[next]=value;search(child);
  }
}

int main(int argc,char**argv){
  if(argc!=2){cerr<<"usage: enumerate_zero_six OUTPUT.tsv\n";return 2;}
  array<int,4> p={2,3,4,5};
  do{
    Perm g;g.p={0,1,p[0],p[1],p[2],p[3]};
    for(int i=0;i<6;i++)g.inv[g.p[i]]=i;
    perms.push_back(g);
  }while(next_permutation(p.begin(),p.end()));
  Table t;t.fill(-1);
  for(int a=0;a<6;a++){t[a]=0;t[6*a]=0;t[6+a]=a;t[6*a+1]=a;}
  out.open(argv[1]);search(t);out.close();
  cout<<"{\"complete\":true,\"fixed_zero\":0,\"fixed_identity\":1,"
      <<"\"permutations\":"<<perms.size()<<",\"nodes\":"<<nodes
      <<",\"canonical_tables\":"<<leaves<<",\"forced_products\":"<<forced
      <<",\"associativity_rejections\":"<<contradictions
      <<",\"partial_lex_rejections\":"<<lexcuts<<",\"seconds\":"
      <<chrono::duration<double>(chrono::steady_clock::now()-started).count()<<"}\n";
}
