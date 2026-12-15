// Exact F5 lower-rank certificates for two-sided bar differentials.
// Every reported zero H4 uses r(d2)+r(d3)=dim C2; positive F5 homology
// is only a diagnostic and is not asserted to imply rational homology.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Vec=std::vector<uint8_t>;
struct Pivot {Vec values;std::vector<int> support;};
struct Rank {
 int n,rank=0;std::vector<Pivot> pivots;std::vector<int> selected;
 explicit Rank(int size):n(size),pivots(size){}
 bool add(Vec v,int column){
  static const int inverse[5]={0,1,3,2,4};
  for(int j=0;j<n;j++)if(v[j]){
   int coefficient=v[j];
   if(pivots[j].values.empty()){
    Pivot p;p.values.resize(n);int inv=inverse[coefficient];
    for(int k=j;k<n;k++)if(v[k]){
     p.values[k]=(inv*v[k])%5;p.support.push_back(k);
    }
    pivots[j]=std::move(p);rank++;selected.push_back(column);return true;
   }
   const auto& p=pivots[j];
   for(int k:p.support)v[k]=(int(v[k])+25-coefficient*p.values[k])%5;
  }
  return false;
 }
};
static inline void increment(Vec& v,int index,int x){v[index]=(int(v[index])+25+x)%5;}

int main(int argc,char**argv){
 if(argc!=3){std::cerr<<"input output\n";return 2;}
 std::ifstream input(argv[1]);std::ofstream output(argv[2]);
 int count;input>>count;output<<"[\n";
 for(int current=0;current<count;current++){
  int number,n;input>>number>>n;int q=n-13;
  std::vector<std::vector<int>> table(n,std::vector<int>(n));
  for(auto& row:table)for(int& x:row)input>>x;
  std::vector<std::array<std::array<int,2>,2>> A(q);
  std::vector<std::array<std::array<int,3>,3>> B(q);
  for(int a=0;a<q;a++){
   for(auto& row:A[a])for(int& x:row)input>>x;
   for(auto& row:B[a])for(int& x:row)input>>x;
  }
  if(!input)throw std::runtime_error("incomplete input");
  const int c1=6*q,c2=6*q*q,c3=6*q*q*q;
  auto ix1=[&](int w,int a,int v){return (w*q+a)*2+v;};
  auto ix2=[&](int w,int a,int b,int v){return ((w*q+a)*q+b)*2+v;};
  Rank rank2(c1),rank3(c2);
  std::vector<std::vector<std::pair<int,int>>> sparse2(c2);
  for(int w=0;w<3;w++)for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int v=0;v<2;v++){
   int index=ix2(w,a,b,v);Vec column(c1);
   for(int j=0;j<3;j++)increment(column,ix1(j,b,v),B[a][j][w]);
   int ab=table[13+a][13+b];
   if(ab>=13)increment(column,ix1(w,ab-13,v),-1);
   for(int i=0;i<2;i++)increment(column,ix1(w,a,i),A[b][i][v]);
   for(int j=0;j<c1;j++)if(column[j])sparse2[index].push_back({j,column[j]});
   rank2.add(column,index);
  }
  int target=c2-rank2.rank,processed=0;
  for(int w=0;w<3 && rank3.rank<target;w++)
  for(int a=0;a<q && rank3.rank<target;a++)
  for(int b=0;b<q && rank3.rank<target;b++)
  for(int c=0;c<q && rank3.rank<target;c++)
  for(int v=0;v<2 && rank3.rank<target;v++){
   int index=(((w*q+a)*q+b)*q+c)*2+v;
   Vec column(c2);
   for(int j=0;j<3;j++)increment(column,ix2(j,b,c,v),B[a][j][w]);
   int ab=table[13+a][13+b],bc=table[13+b][13+c];
   if(ab>=13)increment(column,ix2(w,ab-13,c,v),-1);
   if(bc>=13)increment(column,ix2(w,a,bc-13,v),1);
   for(int i=0;i<2;i++)increment(column,ix2(w,a,b,i),-A[c][i][v]);
   Vec composite(c1);
   for(int j=0;j<c2;j++)if(column[j])for(auto [k,x]:sparse2[j])
     increment(composite,k,column[j]*x);
   if(std::any_of(composite.begin(),composite.end(),[](auto x){return x!=0;}))
     throw std::runtime_error("d2*d3 nonzero");
   rank3.add(column,index);processed++;
  }
  int dimension=c2-rank2.rank-rank3.rank;
  if(dimension && processed!=c3)throw std::runtime_error("incomplete positive dimension");
  if(current)output<<",\n";
  output<<"{\"number\":"<<number<<",\"order\":"<<n<<",\"q\":"<<q
        <<",\"d2_rank_mod5\":"<<rank2.rank<<",\"d3_rank_mod5\":"<<rank3.rank
        <<",\"C2_dimension\":"<<c2<<",\"H4_mod5_dimension\":"<<dimension
        <<",\"d3_columns_processed\":"<<processed<<",\"d3_columns_total\":"<<c3
        <<",\"selected_d2_columns\":[";
  for(size_t i=0;i<rank2.selected.size();i++){if(i)output<<',';output<<rank2.selected[i];}
  output<<"],\"selected_d3_columns\":[";
  for(size_t i=0;i<rank3.selected.size();i++){if(i)output<<',';output<<rank3.selected[i];}
  output<<"]}";output.flush();
  std::cout<<number<<" order "<<n<<" ranks "<<rank2.rank<<','<<rank3.rank
           <<" H4(F5) "<<dimension<<" columns "<<processed<<'/'<<c3<<std::endl;
 }
 output<<"\n]\n";
}
