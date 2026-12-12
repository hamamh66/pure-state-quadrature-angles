#include <iostream>
#include <iomanip>
#include <cmath>
#include <complex>
#include <vector>
using namespace std;
int main(){
 int D,K;
 while(cin>>D>>K){
 vector<complex<double>> u(D),v(D),p(D);
 for(auto a:{&u,&v})for(auto &z:*a){double x,y;cin>>x>>y;z={x,y};}
 double L=sqrt(2*D)+7,B=0,M=0;
 int n=int(2*L/.012)+1;
 double dx=2*L/n;
 for(int j=0;j<K;j++){
 double t;cin>>t;
 for(int i=0;i<D;i++)p[i]=polar(1.,-i*t);
 double H=0;
 for(int k=0;k<=n;k++){
 double x=k*dx-L,h=exp(-x*x/2)/pow(acos(-1.),.25),old=0;
 complex<double>a=0,b=0;
 for(int i=0;i<D;i++){
 a+=u[i]*p[i]*h;b+=v[i]*p[i]*h;
 double next=(sqrt(2.)*x*h-sqrt(double(i))*old)/sqrt(i+1.);
 old=h;h=next;
 }
 double d=abs(a)-abs(b);H+=d*d*dx/2;
 }
 double z=-log1p(-H);B+=z/K;M=max(M,z);
 }
 cout<<setprecision(16)<<B<<" "<<M<<endl;
 }}
