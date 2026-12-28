// Winding-family reflection. The degree-60 quark elimination follows
// papers/bisector/certify.cpp. C++17 and GMP, no input files.
#ifdef NDEBUG
#error "The interval certificate requires assertions"
#endif
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <initializer_list>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Z=mpz_class;
// All interval endpoints are integers in units of 2^-BITS.
// Right shift of a negative GMP integer rounds toward minus infinity.
constexpr int BITS=2048;
const Z U=Z(1)<<BITS;
struct I {
 Z l,h;
 I(long k=0):l(k*U),h(l){}
 I(Z a,Z b):l(a),h(b){assert(a<=b);}
 int sign()const{return l>0?1:h<0?-1:0;}
 I operator-()const{return I(-h,-l);}
 I operator+(const I&b)const{return I(l+b.l,h+b.h);}
 I operator-(const I&b)const{return I(l-b.h,h-b.l);}
 I operator*(const I&b)const{
   Z a0=l*b.l,a1=l*b.h,a2=h*b.l,a3=h*b.h;
   return I(min(min(a0,a1),min(a2,a3))>>BITS,-((-max(max(a0,a1),max(a2,a3)))>>BITS));
 }
 I inv()const{
   if(!sign()) throw runtime_error("division by zero");
   Z a,b,w=U*U;
   mpz_fdiv_q(a.get_mpz_t(),w.get_mpz_t(),h.get_mpz_t());
   mpz_cdiv_q(b.get_mpz_t(),w.get_mpz_t(),l.get_mpz_t());
   return I(a,b);
 }
 I operator/(const I&b)const{return (*this)*b.inv();}

 long prec()const{Z w=h-l;return BITS-(long)mpz_sizeinbase(w.get_mpz_t(),2);}
};
I rat(long a,long b){return I(a)/I(b);}
// The Taylor remainder is smaller than one unit for all four angles.
I trig(I x,int n){I term=n?x:I(1),sum=term;
 for(int k=1;k<=256;k++){term=-term*x*x/I((2*k+n-1)*(2*k+n));sum=sum+term;}
 static_assert(BITS<=3500);return sum+I(-1,1);
}
struct C{
 I a,b; C(I r=0,I i=0):a(r),b(i){}
 C operator+(C q)const{return {a+q.a,b+q.b};}
 C operator-(C q)const{return {a-q.a,b-q.b};}
 C operator*(C q)const{return {a*q.a-b*q.b,a*q.b+b*q.a};}
 C conj()const{return {a,-b};}
 I abs2()const{return a*a+b*b;}
};
using V=array<I,3>;
// Down Gram N = V diag(b^2) V^dagger. Fix the signed top to +1.
struct Data{
 V n,m,x,pd; I cp,sc,S,P,D;
 Data(int code){
   I angles[]={rat(22702,100000),rat(3823,100000),rat(337,100000),rat(1139,1000)};
   I co[4],si[4];for(int i=0;i<4;i++){co[i]=trig(angles[i],0);si[i]=trig(angles[i],1);}
   I c=co[0],s=si[0],d=co[1],t=si[1],e=co[2],r=si[2];C h(co[3],si[3]);
   C W[3][3]={{c*e,s*e,C(r)*h.conj()},{C(-s*d)-C(c*t*r)*h,C(c*d)-C(s*t*r)*h,t*e},
      {C(s*t)-C(c*d*r)*h,C(-c*t)-C(s*d*r)*h,d*e}};
   V b{rat(52,60000),rat(103,6000),I(1)};
   C N[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)N[i][j]=N[i][j]+W[i][k]*C(b[k]*b[k])*W[j][k].conj();
   for(int i=0;i<3;i++){n[i]=N[i][i].a;m[i]=N[(i+1)%3][(i+2)%3].abs2();}
   C cyc=N[1][2]*N[2][0]*N[0][1];cp=cyc.a;sc=cyc.b;assert(sc.sign());
   x={rat((code&1)?-276:276,50200000),rat((code&2)?-1390:1390,502000),I(1)};
   S=x[0]+x[1]+x[2];P=x[0]*x[1]+x[1]*x[2]+x[0]*x[2];D=x[0]*x[1]*x[2];
   for(int i=0;i<3;i++)pd[i]=(x[i]-x[(i+1)%3])*(x[i]-x[(i+2)%3]);
 }
};
// Low coefficients first. Formal degrees survive zero coefficients.
struct Poly{
 vector<I>a;
 Poly(I c=0):a{c}{}
 Poly(initializer_list<I> q):a(q){}
 int deg()const{return (int)a.size()-1;}
 I operator[](int i)const{return i<=deg()?a[i]:I(0);}
 Poly operator+(const Poly&q)const{
   Poly b=*this;b.a.resize(max(a.size(),q.a.size()));
   for(int i=0;i<=q.deg();i++)b.a[i]=b.a[i]+q.a[i];
   return b;
 }
 Poly operator-(const Poly&q)const{
   Poly b=*this;b.a.resize(max(a.size(),q.a.size()));
   for(int i=0;i<=q.deg();i++)b.a[i]=b.a[i]-q.a[i];
   return b;
 }
 Poly operator*(const Poly&q)const{
   Poly b;b.a.resize(a.size()+q.a.size()-1);
   for(int i=0;i<=deg();i++)for(int j=0;j<=q.deg();j++)b.a[i+j]=b.a[i+j]+a[i]*q.a[j];
   return b;
 }
 I at(I x)const{I r=a.back();for(int i=deg()-1;i>=0;i--)r=r*x+a[i];return r;}
};
I powi(I a,int n){I b=1;while(n-->0)b=b*a;return b;}
V cross(V a,V b){V c;for(int i=0;i<3;i++){int j=(i+1)%3,k=(i+2)%3;c[i]=a[j]*b[k]-a[k]*b[j];}return c;}
I dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}

// Multiply by q modulo p. A rank-two zero recovers the shared root
// from the left null row (1, root, root^2).
struct Norm {
 V col[3]; I res;
 Norm(Poly p,Poly q){
  assert(p.deg()==3 && q.deg()>=3);
  I iv=p[3].inv(); V g;for(int i=0;i<3;i++)g[i]=-p[i]*iv;
  auto step=[&](V a,I b){return V{b+a[2]*g[0],a[0]+a[2]*g[1],a[1]+a[2]*g[2]};};
  V v{}; for(int i=q.deg();i>=0;i--)v=step(v,q[i]);
  col[0]=v;col[1]=step(v,0);col[2]=step(col[1],0);
  res=dot(col[2],cross(col[0],col[1]))*powi(p[3],q.deg());
 }
 I root(){
  assert(!res.sign()); for(int i=0;i<3;i++){auto v=cross(col[i],col[(i+1)%3]);if(v[0].sign())return v[1]/v[0];}
  throw runtime_error("not rank 2");
 }
};
// Raw lambda equations. The divisor removes the y and p factors.
struct Cycle{
 V t,M; I divi; Poly F,E,h[3];
 Cycle(const Data&d,V y){
  Poly l{I(0),I(1)},r[3],g[3],z[3],r0,z0;
  I Y=y[0]*y[1]*y[2],t0;
  for(int i=0;i<3;i++){
   t[i]=y[i]*d.x[i];t0=t0+t[i];r[i]=l*t[i]-Poly(y[i]*d.n[i]);r0=r0+r[i];
   M[i]=y[(i+1)%3]*y[(i+2)%3]*d.m[i];
  }
  divi=powi(Y,8);
  for(int i=0;i<3;i++){
   divi=divi*powi(t0-I(2)*t[i],6);
   h[i]=r0*rat(1,2)-r[i];g[i]=h[i]*t[i];
   z[i]=Poly(t[i]*t[i]*M[i])-g[i]*g[i];z0=z0+z[i];
  }
  F=(g[0]*g[1]*g[2]-Poly(Y*Y*d.D*d.cp))*I(2);
  E=z0*z0;
  for(int i=0;i<3;i++){F=F-g[i]*(z[i]*I(2)-z0);E=E-z[i]*z[i]*I(2);}
 }
};
// G(t) is the up cubic. L = ab = 1 + beta^2.
struct Trace{
 I a,L; Poly G,y[3];
 Trace(const Data&d,I delta){
   I beta=(I(8)+delta*delta)/I(6);a=beta+(I(1)+delta)/I(3);L=I(1)+beta*beta;
   G=Poly{-(I(1)+a)*d.D,(I(1)+a)*d.P,-d.S*(a+L),L*(a+L)};
   for(int i=0;i<3;i++)y[i]=Poly{d.x[(i+1)%3]*d.x[(i+2)%3],d.x[i]-d.S,L}*d.pd[i].inv();
 }
};
// Independent down elimination via the quadratic determinant.
// The interpolation nodes avoid all removed factors, so the first row
// can be divided by P inside the determinant without adding other rows.
I determinantSextic(const Data&d, V y) {
 V t,p,n,q;
 I total, h, M, M1, L, L1, K, C0, h2, p2;
 for (int i=0;i<3;i++) {
   t[i]=d.x[i]*y[i];
   total=total+t[i];
   n[i]=d.n[i]/d.x[i];
   h=h+n[i];
 }
 for (int i=0;i<3;i++) {
   p[i]=total*rat(1,2)-t[i];
   q[i]=t[i]*d.m[i]/(d.x[(i+1)%3]*d.x[(i+2)%3]);
 }
 I T=t[0]*t[1]*t[2], P=p[0]*p[1]*p[2], g=d.cp/d.D;
 for (int i=0;i<3;i++) {
   int j=(i+1)%3, k=(i+2)%3;
   M=M+q[i]*p[i];
   M1=M1+n[i]*q[i]*p[i];
   L=L+q[i]*p[j]*p[k];
   L1=L1+n[i]*q[i]*p[j]*p[k];
   K=K+n[i]*p[j]*p[k];
   C0=C0+q[i]*p[i]*n[j]*n[k];
   h2=h2+n[j]*n[k];
   p2=p2+p[j]*p[k];
 }
 I f1=L-T*h2, f0=T*n[0]*n[1]*n[2]-L1-I(2)*P*g;
 I F1=M1-I(2)*g*p2, e1=F1-h*M;
 I e0=T*(C0+I(2)*g*K)+P*(powi(q[0]+q[1]+q[2],2)-I(2)*dot(q,q));
 I C1=(e0+M*f1)/T, D1=(M*f0+F1*f1)/T;
 V row0{e0,M*f0,F1*f0}, row1{e1,C1,D1}, row2{M,F1,C1+h*F1};
 return dot(row0,cross(row1,row2))/P;
}

// Cardinal polynomials on the 28 nodes (i+1,j+1,k+1)/9, i+j+k=6.
struct Sextic{
 I v[7][7];
 Sextic(const Data&d,int degree){
  for(int i=0;i<=6;i++)for(int j=0;j+i<=6;j++){
    V y{rat(i+1,9),rat(j+1,9),rat(7-i-j,9)};
    if (degree==96) {
      Cycle c(d,y);
      v[i][j]=Norm(c.F,c.E).res/c.divi;
    } else {
      v[i][j]=determinantSextic(d,y);
    }
  }
 }
 Poly at(const Trace&w){
   Poly b[3][7],s;
   for(int i=0;i<3;i++){
    b[i][0]=Poly(I(1));for(int j=1;j<=6;j++)b[i][j]=b[i][j-1]*(w.y[i]*I(9)-Poly(I(j)))*rat(1,j);
   }
   for(int i=0;i<=6;i++)for(int j=0;i+j<=6;j++)s=s+b[0][i]*b[1][j]*b[2][6-i-j]*v[i][j];
   assert(s.deg()==12);return s;
 }
 // Newton interpolation on degree+1 successive integer nodes.
 Poly eliminate(const Data&d,int degree) {
   vector<I> vals(degree+1);
   for (int i=0;i<=degree;i++) {
     I delta=i-degree/2;
     Trace w(d,delta);
     vals[i]=Norm(w.G,at(w)).res;
     if (degree==60) {
       I b=w.a-I(2)*delta/I(3);
       vals[i]=vals[i]/(powi(w.a,12)*powi(b,6));
     }
   }
   Poly r(vals[0]),b(I(1));
   for (int i=1;i<=degree;i++) {
     for(int j=0;j<=degree-i;j++)vals[j]=vals[j+1]-vals[j];
     b=b*Poly{I(1+degree/2-i),I(1)}*rat(1,i);
     r=r+b*vals[0];
   }
   return r;
 }
};

// Coefficients in Bernstein basis for (1-u)^n p(+-u/(1-u)).
vector<I> roots;
void isolate(const Poly&p,vector<I> b,I l,I r,int dir){
 int n=p.deg(),v=0;assert(b[0].sign());
 for(int i=1;i<=n;i++){ assert(b[i].sign());v+=b[i].sign()!=b[i-1].sign(); }
 if(!v)return;
 if(v==1 && r.h<U){
   auto eval=[&](I x){return p.at(I(dir)*x/(I(1)-x)).sign();};
   assert(eval(l)*eval(r)==-1);
   int sl=eval(l);
   for(int i=0;i<384;i++){
      I m=(l+r)*rat(1,2);
      int sm=eval(m);if(!sm)throw runtime_error("ambig bisection");
      if(sl==sm) l=m;else r=m;
   }
   I s(l.l,r.h);roots.push_back(I(dir)*s/(I(1)-s));return;
 }
 vector<I> a(n+1),c(n+1);
 for(int j=0;j<=n;j++){
  a[j]=b[0];c[n-j]=b[n-j];
  for(int k=0;k<n-j;k++)b[k]=I((b[k].l+b[k+1].l)>>1,-((-(b[k].h+b[k+1].h))>>1));
 }
 I m=(l+r)*rat(1,2);
 isolate(p,a,l,m,dir);isolate(p,c,m,r,dir);
}
Z floor12(I x){Z m("1000000000000");Z a=(x.l*m)>>BITS,b=(x.h*m)>>BITS;assert(a==b);return a;}

// Outward square root of a strictly positive dyadic interval.
I radical(I a) {
 assert(a.sign()>0);
 Z lo=a.l*U,hi=a.h*U,lower,upper;
 mpz_sqrt(lower.get_mpz_t(),lo.get_mpz_t());
 mpz_sqrt(upper.get_mpz_t(),hi.get_mpz_t());
 return I(lower,upper+1);
}

// Recover the unique sign triple of the imaginary components, including
// the measured CP sign. Check the original congruences, with no phase fit.
array<I,2> reconstruct(const Data&d, const Trace&w, const Cycle&c,
                 I t, I lambda, V y, I A, I B, I C2, I pt) {
 assert((lambda*t).sign()>0);
 V r,H,J,u;
 I beta=radical(w.L-I(1)), sa=radical(w.a);
 for (int i=0;i<3;i++) {
   r[i]=radical(y[i]);
   u[i]=(d.x[i]-t)*r[i]/(beta*t);
   H[i]=c.h[i].at(lambda);
   J[i]=radical(c.M[i]-H[i]*H[i]);
 }
 // Columns of F^-1.
 V col[3];
 col[2]=cross(r,u);
 assert(!(powi(col[2][2],2)-pt).sign());
 for (int i=0;i<3;i++) {
   col[0][i]=(u[i]-beta*r[i])/sa;
   col[1][i]=sa*r[i];
 }
 C N[3][3];
 int choices=0;
 for (int mask=0;mask<8;mask++) {
   C product(I(1)),edge[3];
   I closure;
   for (int i=0;i<3;i++) {
     I imag=(mask>>i)&1 ? -J[i] : J[i];
     I scale=r[(i+1)%3]*r[(i+2)%3];
     edge[i]=C(H[i]/scale,imag/scale);
     closure=closure+c.t[i]*imag;
     product=product*edge[i];
   }
   if (closure.sign() || (product.a-d.cp).sign() || (product.b-d.sc).sign())continue;
   choices++;
   for (int i=0;i<3;i++) {
     int j=(i+1)%3,k=(i+2)%3;
     N[i][i]=C(d.n[i]);
     N[j][k]=edge[i];
     N[k][j]=edge[i].conj();
     assert(!(edge[i].abs2()-d.m[i]).sign());
   }
 }
 assert(choices==1);
 // Pull back both measured forms. Undo P=diag(1,i,1) on the down Gram.
 V up[3],down[3];
 C phase[3]={C(I(1)),C(0,1),C(I(1))};
 for (int i=0;i<3;i++)for (int j=0;j<3;j++) {
   C gram;
   for (int k=0;k<3;k++) {
     up[i][j]=up[i][j]+col[i][k]*d.x[k]*col[j][k];
     for (int l=0;l<3;l++)
       gram=gram+N[k][l]*C(col[i][k]*col[j][l]);
   }
   gram=phase[i]*gram*phase[j].conj();
   assert(!gram.b.sign());
   down[i][j]=gram.a;
 }
 assert(!(up[0][0]-A).sign() && !(up[2][2]-A).sign());
 assert(!(up[1][1]+B).sign() && !(powi(up[0][2],2)-C2).sign());
 assert(!up[0][1].sign() && !up[1][2].sign());
 assert(down[0][0].sign()>0);
 assert((down[0][0]*down[1][1]-powi(down[0][1],2)).sign()>0);
 assert(dot(down[0],cross(down[1],down[2])).sign()>0);
 I S=down[0][0]+down[1][1]+down[2][2];
 I P=dot(down[0],down[0])+dot(down[1],down[1])+dot(down[2],down[2]);
 return {radical(P/S),radical(S)};
}

// The outer charged leptons enter only after a quark lift is accepted.
// A Newton estimate is used only to propose the endpoints. Opposite
// polynomial signs above half the trace certify the largest Gram root.
struct Spectrum {
 I root, current;
 Spectrum(V d, V plus, V minus, V w, int precision) {
   I S=dot(d,plus), P, K=d[0]*d[1]*d[2], Bsum, Bpair;
   for (int i=0;i<3;i++) {
     I pair=d[(i+1)%3]*d[(i+2)%3];
     P=P+pair*minus[i];
     Bsum=Bsum+d[i]*(I(3)-I(2)*w[i]-plus[i]);
     Bpair=Bpair+pair*(I(3)-I(2)*w[i]-minus[i]);
   }
   auto chi=[&](I z){return ((z-S)*z+P)*z-K;};
   auto slope=[&](I z){return (I(3)*z-I(2)*S)*z+P;};
   I z=S;
   for (int j=0;j<20;j++) {
     I next=z-chi(z)/slope(z);
     Z m=(next.l+next.h)>>1;
     z=I(m,m);
   }
   Z radius=U>>precision;
   I lo=z-I(radius,radius),hi=z+I(radius,radius);
   assert((I(2)*lo-S).sign()>0 && chi(lo).sign()<0 && chi(hi).sign()>0);
   root=I(lo.l,hi.h);
   current=(root*Bsum-Bpair)/slope(root);
 }
};

struct Leptons {
 I ratio, Y, current, normTx;
 Leptons(I delta, I x, int precision) {
   I u=I(2)*(I(1)+x)-radical(I(3)*(I(1)+I(4)*x+x*x));
   I p=(u-x)/(I(1)-x);
   I s=(I(4)+delta*delta-I(2)*delta)/I(6);
   I t=(I(4)+delta*delta+I(2)*delta)/I(6);
   V plus{I(1)+s*(I(1)-p),I(1)+t,I(1)+s*p};
   V minus{I(1)+t*(I(1)-p),I(1)+s,I(1)+t*p};
   V w{p,0,I(1)-p};
   Spectrum high({powi(x,4),powi(u,4),I(1)},plus,minus,w,precision);
   Spectrum inverse({I(1),powi(x/u,4),powi(x,4)},minus,plus,w,precision);
   normTx=radical(high.root)/radical(I(1)+powi(u,4)+powi(x,4));
   ratio=x*x/radical(high.root*inverse.root);
   Y=I(7889)*u*u*radical(inverse.root)/high.root;
   current=high.current.sign()<0 ? -high.current : high.current;
 }
};

struct Row {
 int code;
 I delta,t,lambda,pt,bigU,smallD,bigD;
};

I root5(I x){
 I l=0,r=20;
 for(int j=0;j<90;j++){
  I m=(l+r)/I(2);
  int s=(powi(m,5)-x).sign();if(!s)break;
  if(s<0)l=m;else r=m;
 }
 assert((powi(l,5)-x).sign()<0 && (powi(r,5)-x).sign()>0);
 return I(l.l,r.h);
}
vector<Z> current;
void printRow(int id,const Row& row) {
 I delta=row.delta;
 I q=rat(21128,78890000);
 I lo=0, hi=rat(1,10);
 auto sign=[&](I x){return (Leptons(delta,x,150).ratio-q).sign();};
 assert(sign(lo)<0 && sign(hi)>0);
 for (int i=0;i<92;i++) {
   I m=(lo+hi)*rat(1,2);
   int side=sign(m);
   assert(side);
   if (side<0)lo=m;
   else hi=m;
 }
 I x(lo.l,hi.h);
 Leptons lepton(delta,x,68);
 assert(!(lepton.ratio-q).sign());
 I gram=(I(13)+delta*delta)/I(3);
 I omega=rat(7889,6000)/(lepton.normTx*row.bigD), rho=radical(radical(omega)), eta=root5(omega);
 I kr=I(1)/radical(omega), bias=I(3)-radical(omega)-I(1)/radical(omega);
 I K=gram-I(1), sig=(K+radical(K*K-I(4)))/I(2);
 I ystar=rat(7889,1000000)*radical(901)*rat(3,2)*rat(5,4)*radical(sig)/(lepton.normTx*powi(eta,3));
 assert(bias.sign()>0);
 // A uniform rescaling s of the three down inputs sends omega to omega/s.
 // The largest omega in the permitted interval gives the tighter bias test.
 I mx=omega*rat(6000,5930);
 assert((omega*rat(6000,6070)-I(1)).sign()>0);
 assert((I(3)-radical(mx)-I(1)/radical(mx)).sign()>0);
 current.push_back(floor12(kr));
 cout<<id<<'\t'<<row.code;
 for (I value:{delta,row.pt,x,lepton.Y,lepton.current,gram,omega,rho,eta,kr,bias,ystar})
   cout<<'\t'<<floor12(value);
 cout<<'\n';
}
vector<Row> rows;
void solve(int code, int degree) {
 Data d(code);
 Sextic sext(d,degree);
 Poly p=sext.eliminate(d,degree);
 assert(p.a.back().sign());
 roots.clear();
 for (int dir:{-1,1}) {
   vector<I>b=p.a;
   for (int i=0;i<=degree;i++) {
     Z choose;
     mpz_bin_uiui(choose.get_mpz_t(),degree,i);
     choose*=U;
     b[i]=b[i]*I(i%2?dir:1)/I(choose,choose);
   }
   isolate(p,b,0,1,dir);
 }
 int negative=0;
 for (I delta:roots) {
   assert(delta.sign());
   negative+=delta.sign()<0;
   Trace w(d,delta);
   Poly R=sext.at(w);
   I t=Norm(w.G,R).root();
   assert(!w.G.at(t).sign() && !R.at(t).sign() && t.sign());
   V y;
   for (int i=0;i<3;i++) {
     y[i]=w.y[i].at(t);
     assert(y[i].sign()>0);
   }
   Cycle c(d,y);
   assert(c.divi.sign());
   I lambda=Norm(c.F,c.E).root();
   assert(!c.F.at(lambda).sign() && !c.E.at(lambda).sign());
   I A=(d.S-w.L*t)/(I(1)+w.a), B=-w.a*t, C2=A*A+d.D/B;
   I pt=y[0]*y[1]*powi(d.x[0]-d.x[1],2)/((w.L-I(1))*t*t);
   assert(C2.sign()>0 && pt.sign()>0 && (I(1)-pt).sign()>0);
   const auto [normLower,normUpper]=reconstruct(d,w,c,t,lambda,y,A,B,C2,pt);
   auto absI=[](I x){return x.sign()<0?-x:x;};
   I bigU=absI(A)+radical(C2); assert(A.sign() && (absI(B)-bigU).sign()); if((absI(B)-bigU).sign()>0)bigU=absI(B);
   rows.push_back({code,delta,t,lambda,pt,bigU,normLower,normUpper});
 }
 cerr<<"degree "<<degree<<", sign code "<<code<<", negative "<<negative
     <<", positive "<<roots.size()-negative<<'\n';
}
int main(){
 const int degree=60;
 for (int code=0;code<4;code++)solve(code,degree);
 sort(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.delta.l<b.delta.l;});
 for (size_t i=1;i<rows.size();i++)assert(rows[i-1].delta.h<rows[i].delta.l);
 cout<<"ID\tcode\tdelta\tpt\tx\tY_mid\tj_tau\tGram\tomega\trho\teta\tK2/K3\tmargin\tystar\n";
 int id=0;
 for (const auto&row:rows)printRow(++id,row);
 assert(id==48);
 // Compare the exact integer cells of each pair of static ratios.
 int overlap=0;
 vector<bool> touched(id,false);
 for(int i=0;i<id;i++)for(int j=0;j<i;j++) {
   Z a=min(current[i],current[j]),b=max(current[i],current[j]);
   assert(a<b);
   if(6070*a*a>5930*(b+1)*(b+1)) {
     ++overlap;
     touched[i]=touched[j]=true;
   } else assert(6070*(a+1)*(a+1)<5930*b*b);
 }
 cerr<<"Overlapping pairs under a common down rescaling: "<<overlap
     <<", involving "<<count(touched.begin(),touched.end(),true)<<" IDs\n";
}
