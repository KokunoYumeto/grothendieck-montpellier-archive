#include <array>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>
using U=uint64_t;
std::vector<std::array<int,4>> F;
int prod[64][64];
std::unordered_set<U> seen;
std::vector<U> queue;
U close(U mask){
 bool changed=true;
 while(changed){
  changed=false;
  U a=mask;
  while(a){int i=__builtin_ctzll(a);a&=a-1;
   U b=mask;
   while(b){int j=__builtin_ctzll(b);b&=b-1;U bit=U(1)<<prod[i][j];
    if(!(mask&bit)){mask|=bit;changed=true;if(__builtin_popcountll(mask)>8)return 0;}
   }
  }
 }
 return mask;
}
int main(){
 for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int a=0;a<4;a++)for(int b=0;b<4;b++)F.push_back({x,y,a,b});
 for(int i=0;i<64;i++)for(int j=0;j<64;j++){
  std::array<int,4> t;for(int k=0;k<4;k++)t[k]=F[j][F[i][k]];
  for(int q=0;q<64;q++)if(t==F[q])prod[i][j]=q;
 }
 U initial=0;
 for(int i=0;i<64;i++)if(F[i]==std::array<int,4>{0,0,0,0}||F[i]==std::array<int,4>{1,1,1,1}||F[i]==std::array<int,4>{0,1,2,3})initial|=U(1)<<i;
 queue.push_back(initial);seen.insert(initial);
 for(size_t p=0;p<queue.size();p++){
  U a=queue[p];
  for(int i=0;i<64;i++)if(!(a&(U(1)<<i))){
   U z=close(a|(U(1)<<i));if(z&&seen.insert(z).second)queue.push_back(z);
  }
 }
 std::cerr<<"closed monoids "<<queue.size()<<"\n";
 for(U m:queue)std::cout<<m<<"\n";
}
