// GPT-6 Astra Pro. Definition-only residual B764 enumeration, 2026-12-14.
// Scope: H has six elements, its minimal ideal is the left-zero set
// {0,1,2}, and its action on the five rows has exactly two reset pairs:
// rows 0,1 of that ideal induce (A0,B0), row 2 induces (A1,B1).
// No original target/producer code was consulted.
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
long long tables=0,arrow_tables=0,source_tables=0,state_actions=0,tor2_one=0,row_actions=0,h2_one=0,core_zero=0,rank_one=0,rank2_candidates=0;
int printed=0;
int main(){
 auto am=alpha_maps();
 array<Map<3>,6> alpha;
 alpha[0]={0,0,0};alpha[1]={1,1,1};alpha[2]={2,2,2};alpha[3]={0,1,2};
 array<array<int,6>,6> t;
 for(int i=0;i<6;++i)for(int j=0;j<6;++j)t[i][j]=(i<3?i:(i==3?j:(j==3?i:0)));
 for(auto aa:am)for(auto ab:am){
  alpha[4]=aa;alpha[5]=ab;
  for(int h=4;h<6;++h)for(int i=0;i<3;++i)t[h][i]=alpha[h][i];
  array<vector<int>,4> opts;bool possible=true;
  for(int i=0;i<2;++i)for(int j=0;j<2;++j){auto a=compose(alpha[i+4],alpha[j+4]);for(int k=0;k<6;++k)if(alpha[k]==a)opts[2*i+j].push_back(k);if(opts[2*i+j].empty())possible=false;}
  if(!possible)continue;
  for(int p:opts[0])for(int q:opts[1])for(int r:opts[2])for(int s:opts[3]){
   t[4][4]=p;t[4][5]=q;t[5][4]=r;t[5][5]=s;
   bool assoc=true;for(int i=0;i<6&&assoc;++i)for(int j=0;j<6&&assoc;++j)for(int k=0;k<6;++k)if(t[t[i][j]][k]!=t[i][t[j][k]]){assoc=false;break;}
   if(!assoc)continue;++tables;
   int b[3][3];int tr[3]={0,0,0};for(int i=0;i<3;++i)for(int j=0;j<3;++j){b[i][j]=t[i+3][j+3]>=3?t[i+3][j+3]-3:-1;if(b[i][j]==j)++tr[i];}
   Matrix trace(3,vector<Z>(3));for(int i=0;i<3;++i)for(int j=0;j<3;++j)trace[i][j]=b[i][j]<0?0:tr[b[i][j]];
   auto rt=reduce(trace,3);if(rt.rank!=2)continue;
   Matrix cent;for(int j=0;j<3;++j)for(int k=0;k<3;++k){vector<Z>v(3);for(int i=0;i<3;++i)v[i]=val((b[i][j]==k)-(b[j][i]==k));cent.push_back(v);}
   if(reduce(cent,3).rank!=2)continue;++arrow_tables;
   auto z=one_kernel(rt,3);int pivot=0;while(!z[pivot])++pivot;Z zi=power(z[pivot],P-2);assert(mul(z[pivot],zi)==1);
   array<Z,3> left{},right{};
   for(int h=0;h<3;++h){Z l=0,rh=0;for(int i=0;i<3;++i){if(b[h][i]==pivot)l=add(l,z[i]);if(b[i][h]==pivot)rh=add(rh,z[i]);}left[h]=mul(l,zi);right[h]=mul(rh,zi);}
   assert(left[0]==1&&right[0]==1&&left!=right);
   for(int h=0;h<3;++h){assert(left[h]==0||left[h]==1||left[h]==P-1);assert(right[h]==0||right[h]==1||right[h]==P-1);for(int k=0;k<3;++k){Z l=0,rh=0;for(int i=0;i<3;++i){if(b[h][i]==k)l=add(l,z[i]);if(b[i][h]==k)rh=add(rh,z[i]);}assert(l==mul(left[h],z[k]));assert(rh==mul(right[h],z[k]));}}
   for(int i=0;i<3;++i)for(int j=0;j<3;++j){assert(mul(left[i],left[j])==(b[i][j]<0?0:left[b[i][j]]));assert(mul(right[i],right[j])==(b[i][j]<0?0:right[b[i][j]]));}
   for(int k=0;k<3;++k){Z zz=0;for(int i=0;i<3;++i)for(int j=0;j<3;++j)if(b[i][j]==k)zz=add(zz,mul(z[i],z[j]));assert(zz==0);}
   array<Z,3> eta={1,val((aa[0]==0)-(aa[1]==0)),val((ab[0]==0)-(ab[1]==0))};
   if(eta!=right)continue;++source_tables;
   int sep=0;while(sep<3&&left[sep]==right[sep])++sep;if(sep==3)return 5;
   array<Map<5>,6> rows;
   rows[0]=rows[1]={0,0,2,2,2};rows[2]={1,1,3,3,3};rows[3]={0,1,2,3,4};
   vector<array<Map<5>,6>> row_options;
   for(int ea=2;ea<5;++ea)for(int eb=2;eb<5;++eb){rows[4]=row_map(aa,ea);rows[5]=row_map(ab,eb);bool ok=true;for(int i=0;i<6&&ok;++i)for(int j=0;j<6;++j)if(compose(rows[i],rows[j])!=rows[t[i][j]]){ok=false;break;}if(ok)row_options.push_back(rows);}
   if(row_options.empty())continue;
   for(int d:{2,3}){
    auto sms=state_maps(d);int patterns=d==2?64:27;
    for(int pattern=0;pattern<patterns;++pattern){
     array<Map<4>,6> states;states[3]={0,1,2,3};int code=pattern;
     for(int i=0;i<3;++i){if(d==2){int a=code%4;code/=4;states[i]={0,1,a%2,a/2};}else{int a=code%3;code/=3;states[i]={0,1,2,a};}}
     vector<Map<4>> acts[2];for(int h=4;h<6;++h)for(auto a:sms){bool ok=true;for(int i=0;i<3;++i)if(compose(states[i],a)!=states[alpha[h][i]]){ok=false;break;}if(ok)acts[h-4].push_back(a);}
     for(auto sa:acts[0])for(auto sb:acts[1]){
      states[4]=sa;states[5]=sb;bool ok=true;for(int i=0;i<6&&ok;++i)for(int j=0;j<6;++j)if(compose(states[j],states[i])!=states[t[i][j]]){ok=false;break;}
      if(!ok)continue;++state_actions;
      int n=4-d;array<Matrix,3>w;
      for(int h=0;h<3;++h){w[h]=Matrix(n,vector<Z>(n));for(int i=0;i<n;++i){int image=states[h+3][d+i];if(image>=d)w[h][i][image-d]=1;}}
      Matrix rz(n,vector<Z>(n)),pt(n,vector<Z>(n));Z diff=add(left[sep],neg(right[sep]));Z inv=power(diff,P-2);assert(mul(diff,inv)==1);
      for(int i=0;i<n;++i)for(int j=0;j<n;++j){for(int h=0;h<3;++h)rz[i][j]=add(rz[i][j],mul(z[h],w[h][i][j]));pt[i][j]=mul(add(w[sep][i][j],neg(i==j?right[sep]:0)),inv);}
      int tor=reduce(pt,n).rank-reduce(rz,n).rank;if(tor!=1)continue;++tor2_one;
      for(const auto& rr:row_options){
       ++row_actions;Matrix eq;
       for(int h:{0,1,2,4,5})for(int u=0;u<3;++u)for(int v=0;v<4;++v){
        vector<Z>line(12);int su=states[h][u+1];if(su)line[(su-1)*4+v]=1;
        int rv=rr[h][v+1], rb=rr[h][0];if(rv)line[u*4+rv-1]=add(line[u*4+rv-1],P-1);if(rb)line[u*4+rb-1]=add(line[u*4+rb-1],1);eq.push_back(line);
       }
       auto reduced=reduce(eq,12);if(reduced.rank!=11)continue;++h2_one;
       auto l=one_kernel(reduced,12);bool core=false;for(int i=0;i<4;++i)core|=l[i]!=0;if(!core){++core_zero;continue;}
       bool rank2=false;for(int i=0;i<3;++i)for(int j=i+1;j<3;++j)for(int a=0;a<4;++a)for(int b=a+1;b<4;++b)if(mul(l[4*i+a],l[4*j+b])!=mul(l[4*i+b],l[4*j+a]))rank2=true;
       if(!rank2){++rank_one;continue;}++rank2_candidates;
       if(printed++<10){cout<<"candidate table ";for(auto ar:t)for(int x:ar)cout<<x;cout<<" rows ";for(auto ar:rr)for(int x:ar)cout<<x;cout<<" states ";for(auto ar:states)for(int x:ar)cout<<x;cout<<"\n";}
      }
     }
    }
   }
  }
 }
 cout<<"{\"associative_tables\":"<<tables<<",\"arrow_quotient_tables\":"<<arrow_tables<<",\"source_kernel_tables\":"<<source_tables<<",\"state_actions\":"<<state_actions<<",\"tor2_one\":"<<tor2_one<<",\"row_actions_tested\":"<<row_actions<<",\"h2_one\":"<<h2_one<<",\"core_zero\":"<<core_zero<<",\"rank_one_nonzero_core\":"<<rank_one<<",\"rank_at_least_two_with_nonzero_core\":"<<rank2_candidates<<"}\n";
}
