#ifdef __APPLE__
#include <Accelerate/Accelerate.h>
#else
#include <cblas.h>
#endif
#include <complex>
#include <vector>
#include <random>
#include <algorithm>
#include <iomanip>
#include <iostream>
using namespace std;
using C=complex<double>;using Z=vector<C>;using V=vector<double>;
int D,K,M;V H;Z P;double dx,B,b;
void setup(double step){
 int n=ceil((sqrt(2.*D)+7)/step);M=2*n;dx=step;H.resize(D*M);
 for(int i=0;i<M;i++){double x=(i-n+.5)*dx,h=exp(-x*x/2)/pow(M_PI,.25),old=0;
 for(int j=0;j<D;j++){H[j*M+i]=h;double w=(sqrt(2.)*x*h-sqrt(double(j))*old)/sqrt(j+1.);old=h;h=w;}}
}
void orth(Z& z){
 for(int k=0;k<2;k++){
 if(k){C a=0;for(int i=0;i<D;i++)a+=conj(z[i])*z[i+D];for(int i=0;i<D;i++)z[i+D]-=a*z[i];}
 double n=0;for(int i=k*D;i<(k+1)*D;i++)n+=norm(z[i]);for(int i=k*D;i<(k+1)*D;i++)z[i]/=sqrt(n);}
}
double eval(const Z&z,int p,Z*grad=nullptr){
 V A(4*K*D),Y(4*K*M),L(K);
 for(int j=0;j<K;j++)for(int k=0;k<2;k++)for(int i=0;i<D;i++){
 C a=P[j*D+i]*z[k*D+i];int r=(4*j+2*k)*D+i;A[r]=real(a);A[r+D]=imag(a);}
 cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,4*K,M,D,1,A.data(),D,H.data(),M,0,Y.data(),M);
 B=b=0;double loss=0;
 for(int j=0;j<K;j++){
 double h=0;for(int i=4*j*M;i<(4*j+1)*M;i++){
 double u=sqrt(Y[i]*Y[i]+Y[i+M]*Y[i+M]),v=sqrt(Y[i+2*M]*Y[i+2*M]+Y[i+3*M]*Y[i+3*M]);
 double r=u-v;h+=r*r;
 if(grad)for(int l=0;l<4;l++)Y[i+l*M]*=l<2?r/max(u,1.e-70):-r/max(v,1.e-70);
 }
 L[j]=-log1p(-.5*h*dx);B+=L[j]/K;b=max(b,L[j]);loss+=pow(L[j],p)/K;
 }
 double val=pow(loss,1./p);
 if(grad){
 cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasTrans,4*K,D,M,dx,Y.data(),M,H.data(),M,0,A.data(),D);
 grad->assign(2*D,0);
 for(int j=0;j<K;j++){
 double w=exp(L[j])*pow(L[j]/val,p-1)/K;
 for(int k=0;k<2;k++)for(int i=0;i<D;i++){int r=(4*j+2*k)*D+i;(*grad)[k*D+i]+=w*conj(P[j*D+i])*C(A[r],A[r+D]);}}
 Z g=*grad;
 for(int k=0;k<2;k++)for(int l=0;l<2;l++){C a=0;for(int i=0;i<D;i++)a+=(conj(z[l*D+i])*g[k*D+i]+conj(g[l*D+i])*z[k*D+i])*.5;
 for(int i=0;i<D;i++)(*grad)[k*D+i]-=a*z[l*D+i];}
 }
 return val;
}
int main(){
 string name;double c,mu;mt19937 gen(234);normal_distribution<double> rnd;
 cout<<setprecision(15)<<"D,c,K,menu,p,start,initial,coarse_B,coarse_b,B,b,steps\n";
 while(cin>>D>>c>>K>>name>>mu){
 V t(K);for(auto&x:t)cin>>x;
 if(D>128||(c!=.5&&c!=1&&c!=2)||(name!="golden"&&name!="jitter"&&name!="selected"))continue;
 P.resize(K*D);double gap=0,phi=0;
 for(int j=0;j<K;j++){double a=(j+1<K?t[j+1]:M_PI+t[0])-t[j];if(a>gap+1e-13){gap=a;phi=t[j]+a/2-M_PI/2;}
 for(int i=0;i<D;i++)P[j*D+i]=polar(1.,-i*t[j]);}
 for(int init=0;init<2;init++){
 Z base(2*D);if(init)for(auto&x:base)x=C(rnd(gen),rnd(gen));
 else{double W=.65/sin(gap/2),beta=sqrt(.78*D)/(W+1),tau=(W-1)/(W+1),old=0,h=1;
 for(int i=0;i<D;i++){base[(i%2)*D+i]=h*polar(1.,phi*i);double tmp=(beta*h+tau*sqrt(double(i))*old)/sqrt(i+1.);old=h;h=tmp;}}
 orth(base);
 Z warm;for(int mode:{1,8,9}){
 int p=min(8,mode);setup(.03);Z z=mode==9?warm:base,g;double st=1,start=eval(z,p);int it=0;
 for(;it<150;it++){double f=eval(z,p,&g),r=0;for(C a:g)r+=norm(a);if(r<1.e-28)break;
 st=min(5.,st*1.5);Z w=z;
 while(st>1.e-10){for(int i=0;i<2*D;i++)w[i]=z[i]-st*g[i];orth(w);if(eval(w,p)<f-.0001*st*r)break;st*=.5;}
 if(st<=1.e-10)break;z=w;}
 if(mode==1)warm=z;setup(.015);eval(z,p);double B0=B,b0=b;setup(.0075);eval(z,p);
 cout<<D<<","<<c<<","<<K<<","<<name<<","<<mode<<","<<init<<","<<start<<","<<B0<<","<<b0<<","<<B<<","<<b<<","<<it<<endl;
 }
 }
 }}
