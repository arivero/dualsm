// Sample continuations only. The interval calculation in certify.cpp
// performs the global central count with no starting roots.
#include <gmpxx.h>
#include <array>
#include <vector>
#include <iostream>
#include <string>
#include <algorithm>
#include <cassert>
#include <iomanip>
#include <cmath>
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif
using namespace std;
using R=mpf_class;
using V=array<R,3>;
R sum(V x){return x[0]+x[1]+x[2];}
R prod(V x){return x[0]*x[1]*x[2];}
R dot(V x,V y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
R sq(R x){return x*x;}
R sym(V x){return x[0]*x[1]+x[1]*x[2]+x[2]*x[0];}
R her(V x){return sq(sum(x))-2*dot(x,x);}
R sine(R x){R t=x,s=x;for(int j=1;j<=48;j++){t=-t*x*x/(2*j*(2*j+1));s+=t;}return s;}
R cosine(R x){return sqrt(1-x*x);}
struct C { R x,y; C(R a=0,R b=0):x(a),y(b){} };
C operator*(C a,C b){return C(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x);}
C operator+(C a,C b){return C(a.x+b.x,a.y+b.y);}
C conj(C a){return C(a.x,-a.y);}
C N[3][3];
// All inputs are shifted in units of their tabulated marginal errors.
using Inputs=array<R,12>;
using Direction=array<int,12>;
Inputs shift(const Direction& dir,const R& scale) {
 const Inputs center{R("2.76"),1390,502000,R("5.2"),103,6000,
   R(".22702"),R(".03823"),R(".00337"),R("1.139"),R("2.1128"),7889};
 const Inputs sigma{R(".07"),30,8100,R(".1"),2,70,
   R(".00082"),R(".00038"),R(".00007"),R(".023"),R(".002"),8};
 Inputs r=center;
 for (int i=0;i<12;i++)r[i]+=dir[i]*scale*sigma[i];
 return r;
}
void init(const Inputs& data) {
 for (auto&row:N)for(auto&z:row)z=C();
 R s=sine(data[6]),c=cosine(s),t=sine(data[7]),d=cosine(t);
 R r=sine(data[8]),e=cosine(r),h=sine(data[9]);
 C a(cosine(h),h);
 C v[3][3]={{C(c*e),C(s*e),C(r)*conj(a)},{C(-s*d)+C(-c*t*r)*a,C(c*d)+C(-s*t*r)*a,C(t*e)},
 {C(s*t)+C(-c*d*r)*a,C(-c*t)+C(-s*d*r)*a,C(d*e)}};
 V D={sq(data[3]/data[5]),sq(data[4]/data[5]),1};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)N[i][j]=N[i][j]+v[i][k]*C(D[k])*conj(v[j][k]);
}
R be(R d){return (8+d*d)/6;}
R aa(R d){return be(d)+(1+d)/3;}
// Keep t near the preceding simple root of the up cubic.
struct Answer{R F,t,y,err,p,sign,pt;};
Answer test(V x,R delta,R t){
 R a=aa(delta),b=aa(-delta),W=a*b,U=a*(1+b),S=sum(x),E=sym(x),D=prod(x);
 for(int j=0;j<12;j++){
 R f=U*(W*t-S)*t*t+(1+a)*(E*t-D),fp=U*t*(3*W*t-2*S)+(1+a)*E;
 R step=f/fp; t-=step;
 if(abs(step)<R("1e-50"))break;}
 assert(abs(U*(W*t-S)*t*t+(1+a)*(E*t-D))<R("1e-48"));
 V y,T,p,n,q,mm;
 R g=(N[0][1]*N[1][2]*N[2][0]).x/D;
 for(int i=0;i<3;i++){
 int j=(i+1)%3,k=(i+2)%3;
 y[i]=(W*t*t-(x[j]+x[k])*t+x[j]*x[k])/((x[i]-x[j])*(x[i]-x[k]));
 T[i]=x[i]*y[i];p[i]=t/2-T[i];n[i]=N[i][i].x/x[i];mm[i]=(N[j][k]*conj(N[j][k])).x/(x[j]*x[k]);q[i]=T[i]*mm[i];
 }
 R Tp=prod(T),P=prod(p),M=dot(p,q),h=sum(n),L=0,Ln=0,Mn=0,K=0,C0=0;
 for(int i=0;i<3;i++){
 int j=(i+1)%3,k=(i+2)%3;
 L+=q[i]*p[j]*p[k]; Ln+=n[i]*q[i]*p[j]*p[k]; Mn+=n[i]*q[i]*p[i];
 K+=n[i]*p[j]*p[k]; C0+=q[i]*p[i]*n[j]*n[k];}
 R f3=-Tp,f2=Tp*h,f1=L-Tp*sym(n),f0=Tp*prod(n)-Ln-2*P*g;
 R E2=Tp*M,E1=Tp*(Mn-h*M-2*g*sym(p)),E0=Tp*(C0+2*g*K)+P*her(q);
 R F1=Mn-2*g*sym(p),C1=(E0+M*f1)/Tp,D1=(M*f0+F1*f1)/Tp;
 V row0={E0,M*f0,F1*f0},row1={E1/Tp,C1,D1},row2={M,F1,C1+h*F1};
 R det=0;
 for(int i=0;i<3;i++){
 int j=(i+1)%3,k=(i+2)%3;
 det+=row0[i]*(row1[j]*row2[k]-row1[k]*row2[j]);}
 // Recover lambda from the linear remainder and check both raw equations.
 R rho=-(f0*E2*E2-E0*(f2*E2-f3*E1))/(f1*E2*E2-f3*E0*E2-E1*(f2*E2-f3*E1));
 V m0,Z,A;
 for(int i=0;i<3;i++)m0[i]=T[i]*(n[i]*T[i]-dot(T,n)/2);
 R lam=(Tp*(rho-n[0])-p[0]*(sum(m0)-2*m0[0]))/(2*P);
 for(int i=0;i<3;i++){
 A[i]=m0[i]+T[i]*p[i]*lam;
 Z[i]=Tp*q[i]-sq(A[i]);}
 R G0=2*prod(A)-2*sq(Tp)*g-2*dot(A,Z)+sum(A)*sum(Z);
 R err=abs(her(Z))/dot(Z,Z)+abs(G0)/(abs(prod(A))+abs(sq(Tp)*g));
 R pt=y[0]*y[1]*sq(x[0]-x[1])/((W-1)*sq(t));
 return {det/P,t,*min_element(y.begin(),y.end()),err,abs(P),*min_element(Z.begin(),Z.end()),pt};
}

// The quark solve uses GMP. The smooth charged-lepton projection here
// uses long double. Only the central reference uses interval enclosures.
using Real=long double;
using Triple=array<Real,3>;
struct Pole { Real value, current; };
Pole pole(Triple d,Triple a,Triple b,Triple w) {
 Real S=0,P=0,K=1,T=0,B=0;
 for(int i=0;i<3;i++) {
   Real q=d[(i+1)%3]*d[(i+2)%3];
   S+=d[i]*a[i]; P+=q*b[i]; K*=d[i];
   T+=d[i]*(3-2*w[i]-a[i]); B+=q*(3-2*w[i]-b[i]);
 }
 Real u=S;
 for(int i=0;i<25;i++)u-=(((u-S)*u+P)*u-K)/(3*u*u-2*S*u+P);
 assert(2*u>S);
 return {u,abs((u*T-B)/(3*u*u-2*S*u+P))};
}
Real fourth(Real x){return x*x*x*x;}
struct Point {Real delta,Y,pt,current,gram;};
struct Branch {int code; R d,t;};
Point solve(Branch& root,const Inputs& data) {
 init(data);
 V x{data[0]/data[2],data[1]/data[2],1};
 if(root.code&1)x[0]=-x[0];
 if(root.code&2)x[1]=-x[1];
 // Newton along the up cubic using the stripped determinant.
 R h("1e-27"),d=root.d,t=root.t;
 for(int k=0;k<12;k++) {
   Answer q=test(x,d,t);
   t=q.t;
   R step=q.F*h/(test(x,d+h,t).F-q.F);
   d-=step;
   if(abs(step)<R("1e-28"))break;
 }
 Answer q=test(x,d,t);
 assert(q.y>0 && q.sign>0 && q.err<R("1e-28") && q.p>0);
 assert(abs(d-root.d)<R(".15") && abs(q.t-root.t)<abs(root.t)/4);
 root.d=d;root.t=q.t;
 Real E=data[10].get_d(),Tau=data[11].get_d(),delta=d.get_d();
 Real s=(4+delta*delta-2*delta)/6,tau=(4+delta*delta+2*delta)/6;
 Real lo=0,hi=.1L;
 for(int k=0;;k++){
   Real x0=(lo+hi)/2,u=2*(1+x0)-sqrt(3*(1+4*x0+x0*x0)),p=(u-x0)/(1-x0);
   Triple w{p,0,1-p},A{1+s*(1-p),1+tau,1+s*p},B{1+tau*(1-p),1+s,1+tau*p};
   Pole U=pole({fourth(x0),fourth(u),1},A,B,w);
   Pole W=pole({1,fourth(x0/u),fourth(x0)},B,A,w);
   Real ratio=x0*x0/sqrt(U.value*W.value);
   if(k==80) {
     assert(abs(ratio-E/Tau)<1e-16L);
     return {delta,Tau*u*u*sqrt(W.value)/U.value,q.pt.get_d(),
             U.current,(13+delta*delta)/3};
   }
   if(ratio<E/Tau)lo=x0;
   else hi=x0;
 }
}

int main() {
 mpf_set_default_prec(256);
 for(auto &row:N)for(auto &z:row){z.x.set_prec(256);z.y.set_prec(256);}
 string line;
 getline(cin,line);
 int id,code,count=0;
 R d,t;
 cout<<setprecision(13)<<"id\taxis\tscale\tdelta\tY\tp_top\tj_tau\tgram\n";
 while(cin>>id>>code>>d>>t){
   getline(cin,line);
   ++count;
   assert(id==count && code>=0 && code<=3);
   Branch root{code,R(d/1000000)/1000000,R(t/1000000)/1000000};
   Point center=solve(root,shift({},0));
   Direction gradient{};
   Real SY=0,SD=0;
   for(int i=0;i<12;i++){
     Direction axis{};
     axis[i]=1;
     Branch left=root,right=root;
     Point a=solve(left,shift(axis,R("-.0001"))),b=solve(right,shift(axis,R(".0001")));
     gradient[i]=b.Y>=a.Y?1:-1;
     SY+=abs(b.Y-a.Y)/.0002L;
     SD+=abs(b.delta-a.delta)/.0002L;
   }
   cerr<<id<<" "<<center.Y<<" "<<SY<<" "<<SD<<" ";
   for(int i:gradient)cerr<<(i>0?'+':'-');
   cerr<<'\n';
   for(int axis=0;axis<=12;axis++)for(int sg:{-1,1}) {
     Direction dir{};
     if(axis==0)dir=gradient;
     else dir[axis-1]=1;
     int steps=axis==0?40:20;
     // Extrapolate from the same labelled branch. The nearest root in
     // delta alone can change when two smooth projections cross.
     Branch walk=root,previous=root,older=root;
     for(int k=1;k<=steps;k++){
       R scale=R(sg*k)/steps;
       Branch last=walk;
       if (k==2) {
         walk.d=2*last.d-previous.d;
         walk.t=2*last.t-previous.t;
       } else if (k>2) {
         walk.d=3*(last.d-previous.d)+older.d;
         walk.t=3*(last.t-previous.t)+older.t;
       }
       Point p=solve(walk,shift(dir,scale));
       older=previous;
       previous=last;
       cout<<id<<'\t'<<axis<<'\t'<<scale<<'\t'<<p.delta<<'\t'<<p.Y<<'\t'
           <<p.pt<<'\t'<<p.current<<'\t'<<p.gram<<'\n';
     }
   }
 }
 assert(count==48);
}
