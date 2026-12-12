#ifdef __APPLE__
#include <Accelerate/Accelerate.h>
#else
#include <cblas.h>
#endif
#include <cmath>
#include <algorithm>
#include <vector>
#include <string>
#include <iostream>
#include <iomanip>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){
 double c,mu,step=stod(argv[1]);int D,K,last=0,M=0;string name;V H;
 cout<<"D,c,K,menu,mu,scaled_gap,kappa,w,B,b\n"<<setprecision(13);
 while(cin>>D>>c>>K>>name>>mu){
 V t(K);for(auto&x:t)cin>>x;
 double gap=0,phi=0;
 for(int j=0;j<K;j++){
 double g=(j+1<K?t[j+1]:M_PI+t[0])-t[j];
 if(g>gap+1e-13){gap=g;phi=t[j]+g/2-M_PI/2;}
 }
 double s=sin(gap/2),dx=step/sqrt(D/32.);
 if(D!=last){
 last=D;M=ceil((sqrt(2*D)+7)/dx);H.assign(D*M,0);
 for(int i=0;i<M;i++){
 long double x=(i+.5L)*dx,h=expl(-x*x/2)/powl(M_PI,.25),old=0;
 // Start in a scaled basis to avoid underflow on platforms with 64-bit long double.
 double scale=0;if(x>30){h=1;scale=-x*x/2-.25*log(M_PI);}
 for(int n=0;n<D;n++){
 if(abs(h)>1.e120){h*=1.e-100;old*=1.e-100;scale+=100*log(10.);}
 H[n*M+i]=h*exp(scale);
 long double next=(sqrt(2.)*x*h-sqrt(double(n))*old)/sqrt(n+1.);
 old=h;h=next;
 }
 }
 }
 for(auto pars:vector<pair<double,double>>{{.25,1.},{.39,.65},{.6,.48},{.75,.35}}){
 double kap=pars.first,w=pars.second,W=w/s,a=sqrt(kap*D),tau=(W-1)/(W+1),beta=sqrt(2.)*a/(W+1);
 V v(D);v[0]=1;v[1]=beta;double norm[2]={1,beta*beta};
 for(int n=2;n<D;n++){v[n]=(beta*v[n-1]+tau*sqrt(n-1.)*v[n-2])/sqrt(double(n));norm[n%2]+=v[n]*v[n];}
 V A(4*K*D),Y(4*K*M);
 for(int j=0;j<K;j++)for(int n=0;n<D;n++){
 double ang=(t[j]-phi)*n,z=v[n]/sqrt(norm[n%2]);
 int r=(4*j+2*(n%2))*D+n;
 A[r]=cos(ang)*z;A[r+D]=sin(ang)*z;
 }
 cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,4*K,M,D,1,A.data(),D,H.data(),M,0,Y.data(),M);
 double B=0,b=0;
 for(int j=0;j<K;j++){
 double h=0;for(int i=4*j*M;i<(4*j+1)*M;i++){
 double d=sqrt(Y[i]*Y[i]+Y[i+M]*Y[i+M])-sqrt(Y[i+2*M]*Y[i+2*M]+Y[i+3*M]*Y[i+3*M]);h+=d*d*dx;
 }
 double z=-log1p(-h);B+=z/K;b=max(b,z);
 }
 if(!isfinite(B)||!isfinite(b))return 2;
 cout<<D<<","<<c<<","<<K<<","<<name<<","<<mu<<","<<K*gap/M_PI<<","<<kap<<","<<w<<","<<B<<","<<b<<endl;
 }
 }}
