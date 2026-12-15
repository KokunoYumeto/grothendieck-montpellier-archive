// Complete finite column actions for one literal six-element outside table.
// Source-exposed reconstruction of the archived column CSP, with exact leaf
// checks and machine-readable coverage counts. No expected counts are inputs.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
constexpr int MAPS=46656;
struct Transformation { array<int,6> f; array<int,25> aug; int fixed; bool constant; };
array<Transformation,MAPS> maps_;
int table_[6][6],fixed_[6],ideal_[6];
using Domains=array<vector<int>,6>;
long long nodes_=0,solutions_=0;
ofstream output_;
int compose(int a,int b) {
    int result=0,power=1;
    for(int i=0;i<6;i++) {result+=power*maps_[a].f[maps_[b].f[i]];power*=6;}
    return result;
}
bool restrict_to(vector<int>&old,const vector<int>&kept,bool&changed) {
    if(old.size()!=kept.size()) {old=kept;changed=true;}
    return !old.empty();
}
bool propagate(Domains&d) {
    bool changed=true;
    while(changed) {
        changed=false;
        for(int i=1;i<6;i++) for(int j=1;j<6;j++) {
            int k=table_[i][j];bool si=d[i].size()==1,sj=d[j].size()==1;
            if(si&&sj) {
                int c=compose(d[j][0],d[i][0]);
                if(k<0) {if(!maps_[c].constant)return false;}
                else {
                    if(find(d[k].begin(),d[k].end(),c)==d[k].end())return false;
                    if(d[k].size()!=1){d[k]={c};changed=true;}
                }
            } else if(si||sj||i==j) {
                int v=si?j:i;vector<int>kept;set<int>outputs;
                for(int x:d[v]) {
                    int a=i==j?x:(si?d[i][0]:x),b=i==j?x:(sj?d[j][0]:x);
                    int c=compose(b,a);
                    bool ok=k<0?maps_[c].constant:(k==v?c==x:find(d[k].begin(),d[k].end(),c)!=d[k].end());
                    if(ok){kept.push_back(x);outputs.insert(c);}
                }
                if(!restrict_to(d[v],kept,changed))return false;
                if(k>=0&&k!=v) {
                    vector<int>target;for(int x:d[k])if(outputs.count(x))target.push_back(x);
                    if(!restrict_to(d[k],target,changed))return false;
                }
            } else if(k>=0&&d[k].size()==1) {
                vector<char>left(d[i].size()),right(d[j].size());int want=d[k][0];
                for(size_t a=0;a<d[i].size();a++)for(size_t b=0;b<d[j].size();b++)
                    if(compose(d[j][b],d[i][a])==want){left[a]=1;right[b]=1;}
                vector<int>ll,rr;
                for(size_t a=0;a<d[i].size();a++)if(left[a])ll.push_back(d[i][a]);
                for(size_t b=0;b<d[j].size();b++)if(right[b])rr.push_back(d[j][b]);
                if(!restrict_to(d[i],ll,changed)||!restrict_to(d[j],rr,changed))return false;
            }
        }
        int unknown=-1,count=0;array<int,25>sum{};
        for(int i=0;i<6;i++)if(ideal_[i]) {
            if(d[i].size()>1){unknown=i;count++;}
            else for(int j=0;j<25;j++)sum[j]+=ideal_[i]*maps_[d[i][0]].aug[j];
        }
        if(!count){for(int x:sum)if(x)return false;}
        if(count==1) {
            vector<int>kept;
            for(int f:d[unknown]) {
                bool ok=true;for(int j=0;j<25;j++)if(sum[j]+ideal_[unknown]*maps_[f].aug[j])ok=false;
                if(ok)kept.push_back(f);
            }
            if(!restrict_to(d[unknown],kept,changed))return false;
        }
    }
    return true;
}
void search(Domains d) {
    nodes_++;if(!propagate(d))return;
    int v=-1;
    for(int i=1;i<6;i++)if(d[i].size()>1&&(v<0||d[i].size()<d[v].size()))v=i;
    if(v<0) {
        for(int i=0;i<6;i++)for(int j=0;j<6;j++) {
            int z=compose(d[j][0],d[i][0]),k=table_[i][j];
            assert(k<0?maps_[z].constant:z==d[k][0]);
        }
        for(int j=0;j<25;j++){int z=0;for(int i=0;i<6;i++)z+=ideal_[i]*maps_[d[i][0]].aug[j];assert(!z);}
        solutions_++;
        for(int i=0;i<6;i++)output_<<d[i][0]<<(i==5?'\n':' ');
        return;
    }
    for(int x:d[v]){auto next=d;next[v]={x};search(move(next));}
}
int main(int argc,char**argv) {
    assert(argc==4);auto start=chrono::steady_clock::now();ifstream input(argv[1]);
    for(auto&row:table_)for(int&x:row)input>>x;
    for(int&x:fixed_)input>>x;for(int&x:ideal_)input>>x;assert(input);
    for(int code=0;code<MAPS;code++) {
        auto&m=maps_[code];int n=code;
        for(int i=0;i<6;i++){m.f[i]=n%6;n/=6;}
        m.fixed=0;for(int i=0;i<6;i++)m.fixed+=m.f[i]==i;
        m.constant=all_of(m.f.begin(),m.f.end(),[&](int x){return x==m.f[0];});
        for(int i=1;i<6;i++)for(int j=1;j<6;j++)m.aug[5*(i-1)+j-1]=(m.f[j]==i)-(m.f[0]==i);
    }
    Domains d;int id=0,p=1;for(int i=0;i<6;i++){id+=i*p;p*=6;}d[0]={id};
    for(int i=1;i<6;i++)for(int f=0;f<MAPS;f++) {
        if(maps_[f].constant||maps_[f].fixed!=fixed_[i])continue;
        int a=i,g=f;bool ok=true;
        for(int t=2;t<=8;t++) {
            a=a<0?-1:table_[a][i];g=compose(f,g);
            if((a<0&&!maps_[g].constant)||(a==i&&g!=f)||(a==0&&g!=id)){ok=false;break;}
        }
        if(ok)d[i].push_back(f);
    }
    int first=-1;
    for(int i=1;i<6;i++)if(table_[i][i]==i&&(first<0||d[i].size()<d[first].size()))first=i;
    assert(first>=0);
    map<vector<int>,int>representatives;
    for(int f:d[first]) {
        vector<int>fibers;
        for(int i=0;i<6;i++)if(maps_[f].f[i]==i) {
            int size=0;for(int x:maps_[f].f)size+=x==i;fibers.push_back(size);
        }
        sort(fibers.begin(),fibers.end());representatives.emplace(fibers,f);
    }
    output_.open(argv[2]);assert(output_);
    for(auto&[fibers,f]:representatives){auto next=d;next[first]={f};search(move(next));}
    double seconds=chrono::duration<double>(chrono::steady_clock::now()-start).count();
    ofstream report(argv[3]);report<<"{\"complete\":true,\"normalizing_idempotent\":"<<first
        <<",\"fiber_partition_representatives\":"<<representatives.size()<<",\"nodes\":"<<nodes_
        <<",\"solutions\":"<<solutions_<<",\"initial_pool_sizes\":[";
    for(int i=0;i<6;i++)report<<d[i].size()<<(i==5?']':',');
    report<<",\"seconds\":"<<seconds<<"}\n";
    cout<<"complete first "<<first<<" nodes "<<nodes_<<" solutions "<<solutions_<<" seconds "<<seconds<<'\n';
}
