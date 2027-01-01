#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using i64=long long;
constexpr array<int,8> d={1,7,37,259,73,511,2701,18907};
int signmask(int j){return __builtin_popcount(unsigned(j))%2?-1:1;}
int trial_mu(int n){int s=1;for(int p=2;p*p<=n;p++){if(n%p==0){n/=p;s=-s;if(n%p==0)return 0;}}return n>1?-s:s;}
struct Q {int floor,n,b;};
void ck(bool b,const string &s){if(!b){cerr<<"FAILED "<<s<<"\n";exit(2);}}
int main(int argc,char**argv){
 int nmax=argc>1?stoi(argv[1]):16383;ck(nmax>=1&&nmax<=16383,"range");
 int X=int(i64(nmax)*(nmax+1)/2);
 vector<signed char> mu(X+1,1);mu[0]=0;
 vector<bool> composite(X+1,false);
 for(int p=2;p<=X;p++) if(!composite[p]){
  if(i64(p)*p<=X)for(i64 j=i64(p)*p;j<=X;j+=p)composite[j]=true;
  for(int j=p;j<=X;j+=p)mu[j]=-mu[j];
  if(i64(p)*p<=X)for(i64 j=i64(p)*p;j<=X;j+=i64(p)*p)mu[j]=0;
 }
 int bound=min(X,18907);
 for(int k=1;k<=bound;k++)ck(mu[k]==trial_mu(k),"trial mu "+to_string(k));
 ofstream m("mu_reference.csv");m<<"k,mu\n";for(int k=1;k<=bound;k++)m<<k<<","<<int(mu[k])<<"\n";
 vector<array<i64,8>> direct(nmax+1),scaled(nmax+1),inverse(nmax+1);
 array<i64,8> M{},S{};
 int k=0;
 for(int n=1;n<=nmax;n++){
  i64 x=i64(n)*(n+1)/2;
  while(k<x){++k;int v=mu[k];if(!v)continue;int j=(k%7==0?1:0)|(k%37==0?2:0)|(k%73==0?4:0);M[j]+=v;S[j]+=i64(k)*v;}
  for(int j=0;j<8;j++)direct[n][j]=x*M[j]-S[j];
 }
 // Separate scan: gcd-based coprime prefix sums, exact interpolation at x/d.
 vector<Q> query;
 for(int n=1;n<=nmax;n++)for(int b=0;b<8;b++)query.push_back({int((i64(n)*(n+1)/2)/d[b]),n,b});
 sort(query.begin(),query.end(),[](const Q&a,const Q&b){return a.floor<b.floor;});
 i64 uM=0,uS=0;k=0;
 for(const Q&q:query){
  while(k<q.floor){++k;int v=mu[k];if(v && gcd(k,18907)==1){uM+=v;uS+=i64(k)*v;}}
  i64 x=i64(q.n)*(q.n+1)/2;
  scaled[q.n][q.b]=signmask(q.b)*(x*uM-i64(d[q.b])*uS);
  ck(scaled[q.n][q.b]==direct[q.n][q.b],"sector "+to_string(q.n)+" "+to_string(q.b));
 }
 // Inverse: q-smooth m and R(x/m), using independent unrestricted prefix scan.
 vector<int> smooth;
 for(i64 a=1;a<=X;a*=7){for(i64 b=a;b<=X;b*=37){for(i64 c=b;c<=X;c*=73){smooth.push_back(int(c));if(c>X/73)break;}if(b>X/37)break;}if(a>X/7)break;}
 sort(smooth.begin(),smooth.end());
 struct Inv{int floor,n,m;};vector<Inv> iq;
 for(int n=1;n<=nmax;n++){i64 x=i64(n)*(n+1)/2;for(int m:smooth){if(m>x)break;iq.push_back({int(x/m),n,m});}}
 sort(iq.begin(),iq.end(),[](const Inv&a,const Inv&b){return a.floor<b.floor;});
 i64 fM=0,fS=0;k=0;
 vector<i64> invsum(nmax+1,0);
 for(const Inv&q:iq){while(k<q.floor){++k;int v=mu[k];fM+=v;fS+=i64(k)*v;}i64 x=i64(q.n)*(q.n+1)/2;invsum[q.n]+=x*fM-i64(q.m)*fS;}
 ofstream o("triangular_sectors.csv");o<<"n,x";for(int j=0;j<8;j++)o<<",d"<<d[j];for(int j=0;j<8;j++)o<<",scale"<<d[j];o<<",inverse_U,R\n";
 for(int n=1;n<=nmax;n++){i64 x=i64(n)*(n+1)/2;ck(invsum[n]==direct[n][0],"inverse "+to_string(n));o<<n<<","<<x;for(auto v:direct[n])o<<","<<v;for(auto v:scaled[n])o<<","<<v;o<<","<<invsum[n]<<","<<accumulate(direct[n].begin(),direct[n].end(),i64(0))<<"\n";}
 cout<<"n="<<nmax<<" X="<<X<<" direct_scale_matches="<<8*nmax<<" inverse_matches="<<nmax<<" smooth_terms="<<iq.size()<<" reference_mu="<<bound<<"\n";
}
