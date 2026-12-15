// GPT-6 Astra Pro. Definition-only B764 residue, 2026-12-14.
// H={t0,t1,t2,1,a}; F={f}; T left-zero, t0,t1 duplicate reset pair.
// Tf=fT=0 in the literal contracted algebra; quotient is a one-arrow algebra.
// No target/producer proof or code was opened.
#include <array>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <vector>
using namespace std;
using Z=uint64_t;
const Z P=2305843009213693951ULL;
Z add(Z a,Z b){Z c=a+b;return c>=P?c-P:c;}
Z neg(Z a){return a?P-a:0;}
Z mul(Z a,Z b){return (__uint128_t)a*b%P;}
Z power(Z a,Z n){Z r=1;for(;n;n>>=1,a=mul(a,a))if(n&1)r=mul(r,a);return r;}
Z val(int a){return a>=0?Z(a):P-Z(-a);}
using Matrix=vector<vector<Z>>;
struct Reduction {int rank; vector<int> piv; Matrix a;};
Reduction reduce(Matrix a,int n){
 int r=0;vector<int> piv;
 for(int c=0;c<n && r<(int)a.size();++c){
  int j=r;while(j<(int)a.size()&&!a[j][c])++j;if(j==(int)a.size())continue;
  swap(a[r],a[j]);Z inv=power(a[r][c],P-2);assert(mul(a[r][c],inv)==1);
  for(int k=c;k<n;++k)a[r][k]=mul(a[r][k],inv);
  for(int i=0;i<(int)a.size();++i)if(i!=r&&a[i][c]){
   Z q=a[i][c];for(int k=c;k<n;++k)a[i][k]=add(a[i][k],neg(mul(q,a[r][k])));
  }
  piv.push_back(c);++r;
 }
 return {r,piv,a};
}
vector<Z> one_kernel(const Reduction&r,int n){
 vector<bool> isp(n);for(int c:r.piv)isp[c]=true;
 int f=0;while(f<n&&isp[f])++f;if(f==n)return{};
 vector<Z>x(n);x[f]=1;for(int i=0;i<r.rank;++i)x[r.piv[i]]=neg(r.a[i][f]);return x;
}
template<size_t N> using Map=array<int,N>;
template<size_t N> Map<N> compose(const Map<N>&a,const Map<N>&b){Map<N>r;for(int i=0;i<N;++i)r[i]=a[b[i]];return r;}
vector<Map<3>> alpha_maps(){vector<Map<3>>v;for(int a=0;a<3;++a)for(int b=0;b<3;++b)for(int c=0;c<3;++c)if((a==2)==(b==2))v.push_back({a,b,c});return v;}
vector<Map<4>> state_maps(int d){vector<Map<4>>v;if(d==2){for(int a=0;a<4;++a)for(int b=0;b<4;++b)v.push_back({0,1,a,b});}else for(int a=0;a<4;++a)v.push_back({0,1,2,a});return v;}
Map<5> row_map(const Map<3>&a,int extra){int u=a[0]==2, v=a[2]==2;return {u,v,2+u,2+v,extra};}

bool constant5(const Map<5>&a){for(int i=1;i<5;++i)if(a[i]!=a[0])return false;return true;}
bool corezero4(const Map<4>&a){for(int i=0;i<4;++i)if(a[i]!=0)return false;return true;}
long long tables=0,source_tables=0,row_actions=0,state_actions=0,tor2_one=0,instances=0,h2_one=0,core_zero=0,rank_one=0,rank_two=0;
int main(){
 auto am=alpha_maps();
 array<array<int,7>,7> t{};
 for(auto aa:am){
  if(compose(aa,aa)!=aa)continue;
  for(int target:{0,1}){
   // Indices t0,t1,t2,identity,a,f,zero. target=1 means af=f, fa=0.
   for(int i=0;i<7;++i)for(int j=0;j<7;++j)t[i][j]=6;
   for(int i=0;i<6;++i)t[3][i]=t[i][3]=i;
   for(int i=0;i<3;++i){for(int j=0;j<5;++j)t[i][j]=i;t[4][i]=aa[i];}
   t[4][4]=4;t[4][5]=target?5:6;t[5][4]=target?6:5;
   for(int i=0;i<7;++i)for(int j=0;j<7;++j)for(int k=0;k<7;++k)assert(t[t[i][j]][k]==t[i][t[j][k]]);
   ++tables;
   int eta=(aa[0]==0)-(aa[1]==0),source=1-target;
   if(eta!=source)continue;++source_tables;
   array<Map<5>,6> rows;
   rows[0]=rows[1]={0,0,2,2,2};rows[2]={1,1,3,3,3};rows[3]={0,1,2,3,4};
   vector<array<Map<5>,6>> row_options;
   for(int extra=2;extra<5;++extra){
    rows[4]=row_map(aa,extra);
    for(int fiber:{0,1}){
     int size=fiber?3:2,offset=fiber?2:0,count=1;for(int i=0;i<5;++i)count*=size;
     for(int code=0;code<count;++code){int v=code;for(int i=0;i<5;++i){rows[5][i]=offset+v%size;v/=size;}
      bool ok=true;for(int i=0;i<6&&ok;++i)for(int j=0;j<6;++j){auto c=compose(rows[i],rows[j]);if(t[i][j]==6?!constant5(c):c!=rows[t[i][j]]){ok=false;break;}}
      if(ok)row_options.push_back(rows);
     }
    }
   }
   row_actions+=row_options.size();if(row_options.empty())continue;
   for(int d:{2,3}){
    auto sms=state_maps(d);int patterns=d==2?64:27;
    for(int pattern=0;pattern<patterns;++pattern){
     array<Map<4>,6> states;states[3]={0,1,2,3};int code=pattern;
     for(int i=0;i<3;++i){if(d==2){int a=code%4;code/=4;states[i]={0,1,a%2,a/2};}else{int a=code%3;code/=3;states[i]={0,1,2,a};}}
     for(auto sa:sms)for(int f2=0;f2<4;++f2)for(int f3=0;f3<4;++f3){
      states[4]=sa;states[5]={0,0,f2,f3};
      bool ok=true;for(int i=0;i<6&&ok;++i)for(int j=0;j<6;++j){auto c=compose(states[j],states[i]);if(t[i][j]==6?!corezero4(c):c!=states[t[i][j]]){ok=false;break;}}
      if(!ok)continue;++state_actions;
      int n=4-d;Matrix wa(n,vector<Z>(n)),wf(n,vector<Z>(n)),pt(n,vector<Z>(n));
      for(int i=0;i<n;++i){int ia=states[4][d+i],iff=states[5][d+i];if(ia>=d)wa[i][ia-d]=1;if(iff>=d)wf[i][iff-d]=1;}
      for(int i=0;i<n;++i)for(int j=0;j<n;++j)pt[i][j]=target?wa[i][j]:add(i==j?1:0,neg(wa[i][j]));
      int tor=reduce(pt,n).rank-reduce(wf,n).rank;if(tor!=1)continue;++tor2_one;
      for(const auto& rr:row_options){
       ++instances;Matrix eq;
       for(int h:{0,1,2,4,5})for(int u=0;u<3;++u)for(int v=0;v<4;++v){
        vector<Z>line(12);int su=states[h][u+1],sb=states[h][0];
        if(su)line[(su-1)*4+v]=add(line[(su-1)*4+v],1);
        if(sb)line[(sb-1)*4+v]=add(line[(sb-1)*4+v],P-1);
        int rv=rr[h][v+1],rb=rr[h][0];if(rv)line[u*4+rv-1]=add(line[u*4+rv-1],P-1);if(rb)line[u*4+rb-1]=add(line[u*4+rb-1],1);eq.push_back(line);
       }
       auto reduced=reduce(eq,12);if(reduced.rank!=11)continue;++h2_one;
       auto l=one_kernel(reduced,12);bool core=false;for(int i=0;i<4;++i)core|=l[i]!=0;if(!core){++core_zero;continue;}
       bool rank2=false;for(int i=0;i<3;++i)for(int j=i+1;j<3;++j)for(int a=0;a<4;++a)for(int b=a+1;b<4;++b)if(mul(l[4*i+a],l[4*j+b])!=mul(l[4*i+b],l[4*j+a]))rank2=true;
       if(!rank2){++rank_one;continue;}++rank_two;
       if(rank_two<=10){cout<<"candidate alpha ";for(int x:aa)cout<<x;cout<<" target "<<target<<" rows ";for(auto ar:rr)for(int x:ar)cout<<x;cout<<" states ";for(auto ar:states)for(int x:ar)cout<<x;cout<<"\n";}
      }
     }
    }
   }
  }
 }
 cout<<"{\"arrow_tables\":"<<tables<<",\"source_kernel_tables\":"<<source_tables<<",\"row_actions\":"<<row_actions<<",\"state_actions\":"<<state_actions<<",\"tor2_one\":"<<tor2_one<<",\"instances_tested\":"<<instances<<",\"h2_one\":"<<h2_one<<",\"core_zero\":"<<core_zero<<",\"rank_one_nonzero_core\":"<<rank_one<<",\"rank_at_least_two_with_nonzero_core\":"<<rank_two<<"}\n";
}
