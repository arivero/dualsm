// Full-box bisector current certificate. Build with assertions enabled.
// Adapted fixed-point interval primitives from the associated central-input certificate.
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
constexpr int BITS=160;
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
 for(int k=1;k<=48;k++){term=-term*x*x/I((2*k+n-1)*(2*k+n));sum=sum+term;}
 static_assert(BITS<=350);return sum+I(-1,1);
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
#include <cstdio>
#include <cmath>
#include <limits>
#include <iomanip>
#include <fstream>
using std::string;
I box(long l,long h,long scale=1){return I(rat(l,scale).l,rat(h,scale).h);}
I mag(const I& a){return a.sign()==1?a:a.sign()==-1?-a:I(Z(0),max(Z(-a.l),a.h));}
I sq(I a){a=mag(a);return a*a;}
I root(I a){assert(a.h>=0);Z u,v,w;w=max(a.l,Z(0))*U;mpz_sqrt(u.get_mpz_t(),w.get_mpz_t());w=a.h*U;mpz_sqrt(v.get_mpz_t(),w.get_mpz_t());return I(u,v+1);}
bool intersect(I&a,I b){a.l=max(a.l,b.l);a.h=min(a.h,b.h);return a.l<=a.h;}
I half(I a,int side){Z m=(a.l+a.h)>>1;return side?I(m,a.h):I(a.l,m);}
I hull(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}
I exact(I a){Z m=(a.l+a.h)>>1;return I(m,m);}
double val(Z t){return ldexp(t.get_d(),-BITS);}
double mid(I a){return val(a.l+a.h)/2;}
double wid(I a){return val(a.h-a.l);}
ostream& operator<<(ostream& o,const I&r){return o<<"["<<val(r.l)<<","<<val(r.h)<<"]";}
I trigmon(I x,int n){assert(x.l>=0&&x.h<I(1).h*6/5);return hull(trig(I(x.l,x.l),n),trig(I(x.h,x.h),n));}
I bound(long a,long width,long den){return box(a-width,a+width,den);}
using Inputs=array<I,6>;
Inputs downbox(){
 return {bound(52,1,1)/bound(60000,700,1), bound(103,2,1)/bound(6000,70,1),
 bound(22702,82,100000),bound(3823,38,100000),bound(337,7,100000),bound(1139,23,1000)};}
struct Down{
 V diag,absn;
 V invn; C corr[3];
 C phase;
 Down(Inputs q){
 I co[4],si[4];for(int i=0;i<4;i++){co[i]=trigmon(q[2+i],0);si[i]=trigmon(q[2+i],1);}
 I c=co[0],s=si[0],d=co[1],t=si[1],e=co[2],r=si[2];C h(co[3],si[3]);
 C W[3][3]={{c*e,s*e,C(r)*h.conj()},{C(-s*d)-C(c*t*r)*h,C(c*d)-C(s*t*r)*h,t*e},
 {C(s*t)-C(c*d*r)*h,C(-c*t)-C(s*d*r)*h,d*e}};
 V b{q[0],q[1],I(1)};
 C N[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)N[i][j]=N[i][j]+W[i][k]*C(b[k]*b[k])*W[j][k].conj();
 for(int i=0;i<3;i++){
 diag[i]=N[i][i].a;auto u=N[(i+1)%3][(i+2)%3];absn[i]=root(sq(u.a)+sq(u.b));assert(absn[i].sign()==1);}
 C cyc=N[1][2]*N[2][0]*N[0][1];assert(cyc.a.sign()&&cyc.b.sign());
 I tan=cyc.b/cyc.a;phase=C(I(cyc.a.sign())/root(I(1)+sq(tan)),I(cyc.b.sign())/root(I(1)+sq(tan.inv())));
 I v1=c*s*(sq(b[1])-sq(b[0])),v2=r*(I(1)-sq(c)*sq(b[0])-sq(s)*sq(b[1]));
 I u=v1/v2;
 C pair=C(t*d*(I(1)-sq(u))+u*(sq(d)-sq(t))*h.a,u*h.b);
 C z=N[1][2]*pair;
 I az=z.b/z.a;
 assert(intersect(phase.a,I(1)/root(I(1)+sq(az))));
 assert(intersect(phase.b,I(1)/root(I(1)+sq(az.inv()))));
 assert(intersect(absn[2],e*root(sq(d*v1)+sq(t*v2)+I(2)*d*t*v1*v2*h.a)));
 assert(intersect(absn[1],e*root(sq(t*v1)+sq(d*v2)-I(2)*d*t*v1*v2*h.a)));
 C Z2[3][3];
 V v={1,sq(b[0]/b[1]),sq(b[0])};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++) Z2[i][j]=Z2[i][j]+W[i][k]*C(v[k])*W[j][k].conj();
 for(int i=0;i<3;i++) {
 int j=(i+1)%3,k=(i+2)%3;
 invn[i]=Z2[i][i].a;
 corr[i]=Z2[j][k]*N[j][k].conj()*C(absn[i].inv());
 }
 }
};
// Stage A. Dyadic t strips, up bounds and the forward and inverse phase tests.
I unit=box(-1,1);
V absup={bound(276,7,100)/bound(502000,8100,1),bound(1390,30,1)/bound(502000,8100,1),I(1)};
array<I,4> portals={box(-74,-64,100),box(920,940,100),box(37,39),box(-40,-38)};
struct Box{I t,d;V x;};
struct Up{
 I a,b,beta,L,S,E,D,A,C2,pt;
 V y,T,p,r;bool ok=false;
 Up(Box& box){
 auto x=box.x;I& t=box.t;I d=box.d;
 beta=(I(8)+sq(d))/6;a=beta+(I(1)+d)/3;b=beta+(I(1)-d)/3;
 L=I(1)+sq(beta);S=x[0]+x[1]+1;D=x[0]*x[1];E=x[0]+x[1]+D;
 I h=(I(1)+a)/(a+L);
 assert(intersect(h,(I(1)+a.inv())/(I(1)+b)));
 for(int i=0;i<5;i++){
 I hp=L*t-S;
 I fp=hp*sq(t)+h*(t*E-D);if(fp.sign())return;
 I der=t*(I(3)*L*t-I(2)*S)+h*E;
 if(!der.sign()) break;
 I u=exact(t),fu=(L*u-S)*sq(u)+h*(u*E-D);
 double w=wid(t);
 if(!intersect(t,u-fu/der))return;
 if(wid(t)>.9*w)break;
 }
 assert(t.sign());
 A=(S-L*t)/(I(1)+a);
 if(!intersect(A,(t*E-D)/((a+L)*sq(t))))return;
 C2=sq(A)-D/(a*t); if(C2.h<0)return;
 for(int i=0;i<3;i++){
 int j=(i+1)%3,k=(i+2)%3;
 I h=(x[i]-x[j])*(x[i]-x[k]);
 y[i]=(L*sq(t)-(x[j]+x[k])*t+x[j]*x[k])/h;
 if(!intersect(y[i],(t*(x[i]-(I(1)+a)*A)+x[j]*x[k])/h))return;
 if((x[i]-t).sign()&&!intersect(y[i],sq(beta*t)*(x[i]-A)/((x[i]-t)*h)))return;
 if(!intersect(y[i],I(0,U)))return;
 }
 for(int i=0;i<3;i++){
 int j=(i+1)%3,k=(i+2)%3;
 if(!intersect(y[i],I(1)-y[j]-y[k]))return;
 T[i]=x[i]*y[i];r[i]=root(y[i]);}
 for(int i=0;i<3;i++){
 int j=(i+1)%3,k=(i+2)%3;
 p[i]=t/2-T[i];if(!intersect(p[i],(T[j]+T[k]-T[i])/2))return;}
 pt=y[0]*y[1]*sq(x[0]-x[1])/sq(beta*t);
 ok=true;
 }
};
struct Phase{
 V invalpha,invgamma;
 C adj[3];
 V ir;
 bool rev(I a,I ia,I b,I ib,C z){
 C r[3];
 r[j]=adj[j]*C(a,ia);
 r[k]=adj[k]*C(b,ib);
 r[l]=adj[l]*z;
 I sum;
 for(int i:{j,k})if((r[i].a-invalpha[i]*r[l].a-invgamma[i]).sign())return false;
 for(int i=0;i<3;i++)sum=sum+ir[i]*r[i].b;
 return !sum.sign();
 }
 int l,j,k;V alpha,gamma,cc;
 C ph;
 Phase(Box box,const Up& u,const Down& d){
 auto x=box.x,y=u.y,r=u.r,p=u.p,t=u.T;
 auto diag=d.diag,a=d.absn; ph=d.phase;
 double strength=0;l=-1;
 for(int i=0;i<3;i++){
 cc[i]=x[i]*r[i]*a[i];
 double wd=abs(mid(p[i])*mid(r[i])/mid(a[i]));
 if(p[i].sign()&&r[i].sign()&&wd>strength){strength=wd;l=i;}}
 if(l<0)return;
 j=(l+1)%3;k=(l+2)%3;
 for(int i=0;i<3;i++){ir[i]=r[i];adj[i]=d.corr[i];}
 for(int i:{j,k}){
 int h=3-i-l;
 I z=(I(2)*p[l]*r[l]*x[l]);
 invalpha[i]=I(2)*p[i]*r[i]*x[i]/z;
 invgamma[i]=r[h]*(t[i]*(x[i]*d.invn[i]-x[h]*d.invn[h])-t[l]*(x[l]*d.invn[l]-x[h]*d.invn[h]))/z;
 }
 for(int i:{j,k}){
 int h=3-i-l;
 I z=(I(2)*p[l]*r[l]*a[i]);
 alpha[i]=I(2)*p[i]*r[i]*a[l]/z;
 gamma[i]=r[h]*(y[i]*(x[h]*diag[i]-x[i]*diag[h])-y[l]*(x[h]*diag[l]-x[l]*diag[h]))/z;
 }
 }
 bool maybe(I v,int sj,int sk,int depth){
 for(int s=0;s<4;s++){
 I a=alpha[j]*v+gamma[j],b=alpha[k]*v+gamma[k];
 if(!intersect(a,unit)||!intersect(b,unit))return false;
 I ia=root(I(1)-sq(a))*sj,ib=root(I(1)-sq(b))*sk;
 C z=ph*C(a,-ia)*C(b,-ib);
 double old=wid(v);
 if(!intersect(v,z.a))return false;
 I h=-cc[j]*ia-cc[k]*ib;
 if(!intersect(z.b,h/cc[l]))return false;
 if(!intersect(z.b,unit))return false;
 if(!rev(a,ia,b,ib,C(v,z.b)))return false;
 if((sq(v)+sq(z.b)-1).sign())return false;
 if(z.b.sign()&&v.sign()&&!intersect(v,root(I(1)-sq(z.b))*v.sign()))return false;
 if(wid(v)>.7*old)break;}
 if(depth<=0||wid(v)<.000001) return true;
 return maybe(half(v,0),sj,sk,depth-1)||maybe(half(v,1),sj,sk,depth-1);}
 bool possible(){
 if(l<0)return true;
 for(int sj:{-1,1})for(int sk:{-1,1}) if(maybe(unit,sj,sk,5))return true;
 return false;}
};
long nodes;
int branch,code;
long countcell[2];
bool inside(const I& v,long a,long b,long scale){return (v-rat(a,scale)).sign()==1 && (v-rat(b,scale)).sign()==-1;}
void test(Box box,int depth=0){
 nodes++;
 Up u(box);if(!u.ok)return;
 if(branch==1){
 bool neg=(code&2);
 for(int mid=0;mid<2;mid++){
 I ratio=box.t/box.x[mid];
 if(!(mid?inside(ratio,6,9,100):inside(ratio,9,11,10)))continue;
 I pCheck=u.pt;
 I pCof=(u.A*(I(1)+u.a*box.t)-box.x[0]-box.x[1])/((I(1)-box.x[0])*(I(1)-box.x[1]));
 if(!intersect(pCheck,pCof))continue; // no rejection on a projector mismatch
 I pu=u.y[1]*(I(1)-u.A)*(I(1)-box.x[1])/((I(1)-box.t)*(I(1)-box.x[0]));
 if(!(mid?inside(pu,5,10,100):inside(pu,2,9,100000)))continue;
 if(!(neg?(mid?inside(pCheck,531,555,10000):inside(pCheck,510,531,10000)):
           (mid?inside(pCheck,433,457,10000):inside(pCheck,460,481,10000))))continue;
 I ht=(box.d+1)/3,k=u.beta*box.t/(I(1)-box.t);
 I jt=(I(1)-pCheck)*(I(1)-I(3)*sq(ht-k)/(u.a*(I(1)+sq(k))));
 if(!inside(jt,-830,-770,1000))continue;
 countcell[mid]++;return;
 }
 }
 if(branch!=1||mag(box.t).h>=rat(1,1000).l){
 static const Down down(downbox());Phase f(box,u,down);
 if(!f.possible())return;}
 if(depth>=27){cerr<<"unresolved "<<branch<<" "<<code<<" "<<box.t<<" "<<box.d<<" "<<u.pt<<endl;abort();}
 double priority=0;int idx=-1;
 I* choice[]={&box.t,&box.d,&box.x[0],&box.x[1]};
 for(int i=0;i<4;i++){I x=*choice[i]; double w=wid(x)/abs(mid(x));if(i==1)w*=1.8;if(w>priority){priority=w;idx=i;}}
 assert(idx>=0);I org=*choice[idx];
 for(int i=0;i<2;i++){*choice[idx]=half(org,i);test(box,depth+1);}
}
void screen(){
 cout<<"portal sign nodes tiny medium"<<endl;
 for(branch=0;branch<4;branch++)for(code=0;code<4;code++){
 nodes=0;countcell[0]=countcell[1]=0;
 V x{absup[0]*((code&1)?-1:1),absup[1]*((code&2)?-1:1),1};
 I d=portals[branch];I central=box(-1,1,1L<<23);
 I S=x[0]+x[1]+1,D=x[0]*x[1],E=x[0]+x[1]+D;
 I b=(I(8)+sq(d))/6,a=b+(I(1)+d)/3,L=I(1)+sq(b);
 assert(((L*central-S)*sq(central)+(I(1)+a)/(a+L)*(central*E-D)).sign());
 for(int i=1;i<=23;i++)for(int sign:{-1,1})test({box(1,2,1L<<i)*sign,d,x});
 cout<<branch+1<<" "<<code<<" "<<nodes<<" "<<countcell[0]<<" "<<countcell[1]<<endl;
 }
}
// Stage B. Tighten the surviving portal using the pre-certified lepton x bracket.
I cr(I x){assert(x.l>=0);Z a=x.l*U*U,b=x.h*U*U,l,h;
 mpz_root(l.get_mpz_t(),a.get_mpz_t(),3);mpz_root(h.get_mpz_t(),b.get_mpz_t(),3);return {l,h+1};}
long visits=0;
I out(0);bool first=true;
void lept(I x,I q,I m,int depth=0){
 visits++;
 I u=I(2)*(I(1)+x)-root(I(3)*(I(1)+I(4)*x+sq(x)));
 I a=sq(sq(x)),b=sq(sq(u)),p=(u-x)/(I(1)-x);
 I W=I(1)+x+u+sq(x)+x*u+sq(u),f=I(1)+x+sq(x)+x*sq(x);
 I V=sq(u)*u+sq(u)*x*(I(1)+u)+u*sq(x)*(I(1)+u+sq(u))+sq(x)*x*(I(1)+u+sq(u)+sq(u)*u);
 I P=p+(I(1)-p)*a,Q=I(1)-p+p*a;
 I H=cr(a*b/(sq(q)*sq(m))),s=(I(1)+sq(q)+sq(m))*H-1-a-b,l=(sq(q)+sq(m)+sq(q*m))*sq(H)-a-b-a*b;
 I D=b*p*(I(1)-p)*sq(I(1)-a),A=b*(Q*s-l),B=P*l-a*s;
 I M=(s*V+l*W)/(b*sq(f));
 if(!intersect(M,(A+B)/D))return;
 I d2=I(3)*M-4;
 if(d2.h<0)return;
 I d=root(d2);
 if(!intersect(d,I(3)*(B-A)/(I(2)*D)))return;
 if((I(12)*D*(A+B)-I(16)*sq(D)-I(9)*sq(B-A)).sign())return;
 if(d.l>rat(925,100).h && d.h<rat(934,100).l){
 if(first)out=d;else out=hull(out,d);first=false;return;}
 if(depth>32){cerr<<x<<q<<m<<d<<endl;abort();}
 I* select=&x;
 if(wid(q)*60>wid(*select))select=&q;
 if(wid(m)*.55>max(wid(x),wid(q)*60))select=&m;
 I orig=*select;
 for(int i=0;i<2;i++){*select=half(orig,i);lept(x,q,m,depth+1);}
}
void refinePortal(){lept(box(4305,4386,100000),box(26729,26835,100000000),box(5631,5654,100000));cout<<visits<<" "<<out<<endl;}
// Stage C. Quadratic Taylor enclosures for the remaining signs and currents.
constexpr int dim=11;
using Vec=array<I,dim>;
I sym(I a){Z m=mag(a).h;return I(-m,m);}
I size(I a){Z m=mag(a).h;return I(m,m);}
Z highabs(const I& a){return max(abs(a.l),abs(a.h));}
struct J{
 I m;
 Vec d{};
 array<I,dim*(dim+1)/2> q{};
 I err;
 J(){} J(long a):m(a){} J(I a):m(a){}
 I d1()const{Z x=0;for(auto& i:d)x+=highabs(i);return I(x,x);}
 I d2()const{Z x=0;for(auto& i:q)x+=highabs(i);return I(x,x);}
 I range()const{return m+sym(d1()+d2()+err);}
 J trunc()const{J j=*this;j.err=0;return j;}
 J operator+(J const&b)const{
 J r(m+b.m);for(int i=0;i<dim;i++)r.d[i]=d[i]+b.d[i];for(int i=0;i<int(q.size());i++)r.q[i]=q[i]+b.q[i];
 r.err=err+b.err;return r;}
 J operator-(J const&b)const{
 J r(m-b.m);for(int i=0;i<dim;i++)r.d[i]=d[i]-b.d[i];for(int i=0;i<int(q.size());i++)r.q[i]=q[i]-b.q[i];
 r.err=err+b.err;return r;}
 J operator-()const{return J(0)-*this;}
 J operator*(J const&b)const{
 J r(m*b.m);
 int l=0;
 for(int i=0;i<dim;i++) {
 r.d[i]=m*b.d[i]+b.m*d[i];
 for(int j=0;j<=i;j++,l++)r.q[l]=m*b.q[l]+b.m*q[l]+d[i]*b.d[j]+(i==j?I(0):d[j]*b.d[i]);}
 I x=d1(),y=d2(),u=b.d1(),v=b.d2();
 r.err=x*v+y*(u+v)+err*(size(b.m)+u+v+b.err)+b.err*(size(m)+x+y);
 return r;}
 J operator/(J const&b)const{
 J r(m/b.m);I bb=b.m.inv();
 int l=0;
 for(int i=0;i<dim;i++) {
 r.d[i]=(d[i]-r.m*b.d[i])*bb;
 for(int j=0;j<=i;j++,l++)r.q[l]=(q[l]-r.m*b.q[l]-r.d[i]*b.d[j]-(i==j?I(0):r.d[j]*b.d[i]))*bb;}
 I x=r.d1(),y=r.d2(),u=b.d1(),v=b.d2();
 r.err=(x*v+y*(u+v)+err+b.err*(size(r.m)+x+y))/mag(b.range());
 return r;}
};
J sq(J a){return a*a;}
J root(J a){
 I rg=a.range();if(rg.sign()!=1)throw runtime_error("root");
 J r(root(a.m));I inv=(I(2)*r.m).inv();int l=0;
 for(int i=0;i<dim;i++){r.d[i]=a.d[i]*inv;for(int j=0;j<=i;j++,l++)r.q[l]=(a.q[l]-r.d[i]*r.d[j]*I(i==j?1:2))*inv;}
 I x=r.d1(),y=r.d2(),lo=root(rg)+r.range();
 if(lo.sign()!=1)throw runtime_error("low root");
 r.err=(a.err+y*(x+x+y))/lo;
 return r;}
J trigjet(J a,int n){ J r(trigmon(a.m,n));I o=trigmon(a.m,1-n)*(n?1:-1);int l=0;
 for(int i=0;i<dim;i++){r.d[i]=a.d[i]*o;for(int j=0;j<=i;j++,l++)r.q[l]=-r.m*a.d[i]*a.d[j]/I(i==j?2:1);}
 r.err=a.d1()*a.d1()*a.d1()/6;return r;}
J input(I a,int i){J r(exact(a));r.d[i]=size(a-r.m);return r;}
using JJ=array<J,3>;
struct JetSet{
 JJ n,m;J cycA,cycB,del;
JJ x,y,r,p,u,A,B; I t;J pt,pu,jt,ju,jct2,juc2,jut2;
 int l,j,k;
 JetSet(Vec inputs,int sign,int branch){
 array<J,dim> w;
 for(int i=0;i<dim;i++) w[i]=input(inputs[i],i);
 del=w[0];
 J xu=(w[1]/w[3])*((sign&1)?-1:1),xc=(w[2]/w[3])*((sign&2)?-1:1);
 x={xu,xc,J(1)};
 J du=sq(w[4]/w[6]),dc=sq(w[5]/w[6]),s=trigjet(w[7],1),c=trigjet(w[7],0),t23=trigjet(w[8],1),d=trigjet(w[8],0),z=trigjet(w[9],1),e=trigjet(w[9],0),h=trigjet(w[10],0),g=trigjet(w[10],1);
 J v1=c*s*(dc-du),uu=sq(c)*du+sq(s)*dc,v2=z*(J(1)-uu),cc=sq(s)*du+sq(c)*dc;
 n[0]=sq(z)+sq(e)*uu;
 J b=sq(e)+sq(z)*uu;
 n[1]=sq(t23)*b+sq(d)*cc-J(2)*d*t23*z*v1*h;
 n[2]=sq(d)*b+sq(t23)*cc+J(2)*d*t23*z*v1*h;
 J real=t23*d*(b-cc)-(sq(d)-sq(t23))*z*v1*h,imag=z*v1*g;
 m[0]=root(sq(real)+sq(imag));
 m[1]=e*root(sq(t23*v1)+sq(d*v2)-J(2)*d*t23*v1*v2*h);
 m[2]=e*root(sq(d*v1)+sq(t23*v2)+J(2)*d*t23*v1*v2*h);
 J ur=v1/v2,va=t23*d*(J(1)-sq(ur))+(sq(d)-sq(t23))*ur*h,vb=ur*g;
 cycA=real*va-imag*vb;
 cycB=real*vb+imag*va;
 assert(cycA.range().sign()==1&&cycB.range().sign()==1);
 J beta=(J(8)+sq(del))/6, a=beta+(J(1)+del)/3,bc=beta+(J(1)-del)/3,L=J(1)+sq(beta),S=J(1)+xu+xc;
 J H=(J(1)+J(1)/a)/(J(1)+bc);
 J alpha=xu/xc, K=J(1)+xu+alpha;
 // t = rho * signed up (branch zero) or signed charm (branch one)
 I br=branch?box(6,9,100):box(9,11,10);
 J xi=branch?xc:xu, F=branch?J(1):alpha, B0=branch?alpha:J(1);
 J f3=F*L*xi,f2=-F*S,f1=H*K,f0=-H*B0;
 auto f=[&](J w){return f3*w*w*w+f2*w*w+f1*w+f0;};
 auto der=[&](I w){return I(3)*f3.range()*sq(w)+I(2)*f2.range()*w+f1.range();};
 auto fc=[&](I w){return f3.range()*w*w*w+f2.range()*w*w+f1.range()*w+f0.range();};
 if(fc(I(br.l,br.l)).sign()!=(branch?1:-1)||fc(I(br.h,br.h)).sign()!=(branch?-1:1)||der(br).sign()!=(branch?-1:1))throw runtime_error("root t");
 I rt=br;
 for(int i=0;i<13;i++){
 I u=exact(rt),v=f3.m*u*u*u+f2.m*u*u+f1.m*u+f0.m;
 assert(intersect(rt,u-v/(I(3)*f3.m*sq(rt)+I(2)*f2.m*rt+f1.m)));}
 J rho(rt);
 for(int i=0;i<2;i++)rho=(rho-f(rho)/(J(3)*f3*sq(rho)+J(2)*f2*rho+f1)).trunc();
 I fp=der(hull(br,rho.range()));
 if(fp.sign()==0) throw runtime_error("der t");
 rho.err=size(f(rho).range()/fp);
 J ss=branch?rho:rho*alpha,tm=rho*xi;
 t=tm.range();
 J X=(S-L*tm)/(J(1)+a);
 y[1]=sq(beta*ss)*(X-xc)/((J(1)-ss)*(J(1)-alpha)*(J(1)-xc));
 y[2]=sq(beta*tm)*(J(1)-X)/((J(1)-tm)*(J(1)-xu)*(J(1)-xc));
 y[0]=J(1)-y[1]-y[2];
 pt=(X*(J(1)+a*tm)-xu-xc)/((J(1)-xu)*(J(1)-xc));
 pu=y[1]*(J(1)-X)*(J(1)-xc)/((J(1)-tm)*(J(1)-xu));
 // Independent squared cross-product formulas, evaluated without tiny divisions.
 J ptCross=y[0]*(X-xc)*(J(1)-alpha)/((J(1)-ss)*(J(1)-xc));
 J puCof=(sq(xu)-(S-X)*xu+X*a*tm)/((xu-xc)*(xu-1));
 assert((ptCross-pt).range().sign()==0 && (puCof-pu).range().sign()==0);
 J reach=beta*tm/(J(1)-tm),mh=(J(1)+del)/3,ru=(xu/tm-1)/beta;
 jt=(J(1)-pt)*(J(1)-J(3)*sq(mh-reach)/(a*(J(1)+sq(reach))));
 ju=(J(1)-pu)*(J(1)-J(3)*sq(J(1)-mh*ru)/(a*(J(1)+sq(ru))));
 l=branch;j=(l+1)%3;k=(l+2)%3;
 for(int i=0;i<3;i++){r[i]=root(y[i]);p[i]=tm/2-x[i]*y[i];u[i]=x[i]*r[i]*m[i];}
 // tighter pivot p_l with identity p_l=-t/2+sum(T_i,i!=l)
 J pl=branch?(-tm/2+x[0]*y[0]+y[2]):p[0];
 if(branch)p[1]=pl;
 JJ uraw;
 uraw[0]=r[0]*((branch?alpha:J(1))/rho-1)/beta;
 uraw[1]=root((J(1)-ss)*(X-xc)/((J(1)-alpha)*(J(1)-xc)))*ss.range().sign();
 uraw[2]=root((J(1)-tm)*(J(1)-X)/((J(1)-xu)*(J(1)-xc)))*tm.range().sign();
 assert(ss.range().sign() && tm.range().sign());
 auto amp=[&](int i,int j){return sq(uraw[i]*uraw[j]+r[i]*r[j]-(J(3)/a)*(mh*uraw[i]-r[i])*(mh*uraw[j]-r[j]));};
 jct2=amp(1,2);juc2=amp(0,1);jut2=amp(0,2);
 for(int i:{j,k}){
 int h=3-i-l;
 J zz=(J(2)*p[l]*r[l]*m[i]);
 A[i]=J(2)*p[i]*r[i]*m[l]/zz;
 B[i]=r[h]*(y[i]*(x[h]*n[i]-x[i]*n[h])-y[l]*(x[h]*n[l]-x[l]*n[h]))/zz;
 }
 }
};
Vec inputBox(){return {box(925,934,100),bound(276,7,100),bound(1390,30,1),bound(502000,8100,1),bound(52,1,10),bound(103,2,1),bound(6000,70,1),bound(22702,82,100000),bound(3823,38,100000),bound(337,7,100000),bound(1139,23,1000)};}
struct Sol{
 J residual,v;I dot;
 Sol(const JetSet& q,int mask){
 int i=q.l,j=q.j,k=q.k;
 J a=q.A[j],b=q.A[k],c=q.B[j],d=q.B[k],D=-q.u[j]/q.u[i],E=-q.u[k]/q.u[i];
 int u=mask&1?-1:1,w=mask&2?-1:1,r=mask&4?-1:1;
 auto sd=[&](J h){return root(J(1)-sq(h));};
 auto fi=[&](J x){return J(u)*D*sd(a*x+c)+J(w)*E*sd(b*x+d);};
 auto ph=[&](J x){return sq(x)+sq(fi(x))-1;};
 auto fd=[&](J x){return J(2)*(x-fi(x)*(J(u)*D*a*(a*x+c)/sd(a*x+c)+J(w)*E*b*(b*x+d)/sd(b*x+d)));};
 auto clamp=[&](I x){if(x.sign()!=1)throw runtime_error("phase rad");return root(x);};
 auto nc=[&](I x){I ia=a.range()*x+c.range(),ib=b.range()*x+d.range(),sa=clamp(I(1)-sq(ia)),sb=clamp(I(1)-sq(ib));
 I g1=I(u)*D.range()*sa+I(w)*E.range()*sb,g2=-(I(u)*D.range()*a.range()*ia/sa+I(w)*E.range()*b.range()*ib/sb);
 return array<I,3>{g1,I(2)*(x+g1*g2),g2};};
 I win=box(0,1)*r;
 for(int h=0;h<5;h++){
 auto y=nc(win);I next=clamp(I(1)-sq(y[0]))*r;
 if(!intersect(win,next))throw runtime_error("solution");}
 I root0=exact(win);
 for(int l=0;l<12;l++){
 I fa=a.m*root0+c.m,fb=b.m*root0+d.m;
 I sa=clamp(I(1)-sq(fa)),sb=clamp(I(1)-sq(fb));
 I gf=D.m*sa*u+E.m*sb*w,dd=-(D.m*a.m*fa*u/sa+E.m*b.m*fb*w/sb);
 root0=exact(root0-(sq(root0)+sq(gf)-1)/(I(2)*(root0+gf*dd)));}
 v=J(root0);
 for(int l=0;l<2;l++)v=(v-ph(v)/fd(v)).trunc();
 I ft=nc(hull(win,v.range()))[1];
 if(!ft.sign())throw runtime_error("no derivative");
 v.err=size(ph(v).range()/ft);
 J cj=a*v+c,ck=b*v+d,sj=J(u)*sd(cj),sk=J(w)*sd(ck),si=fi(v);
 auto re=cj*ck-sj*sk,im=cj*sk+ck*sj;
 J ca=v*re-si*im,sa=v*im+si*re;
 dot=(ca*q.cycA+sa*q.cycB).range();
 residual=sa-ca*(q.cycB/q.cycA);
 }
};
long extra=0;int maxd=0;
void rec(Vec x,int depth=0){
 extra++;maxd=max(maxd,depth);
 JetSet d(x,2,0); Sol s(d,1);
 auto& y=s.residual;
 if(y.range().sign()||s.dot.sign()==-1)return;
 int target=-1;double w=0;
 for(int i=0;i<dim;i++){
 double pr=val(highabs(y.d[i]));
 if(pr>w){w=pr;target=i;}}
 assert(target>=0);
 if(depth>=22){cerr<<"unresolved "<<y.range()<<endl;abort();}
 Vec right=x;
 x[target]=half(x[target],0);right[target]=half(right[target],1);
 rec(x,depth+1);rec(right,depth+1);}
void witness(int code,int branch,int mask,I d) {
 Vec x=inputBox(),xc=x;
 int c[]={-1,1,-1,1,-1,-1,1,1,-1,-1};
 int b[]={-1,1,-1,-1,1,1,-1,-1,1,1}; // case 27 at negative direction
 for(int i=1;i<dim;i++){xc[i]=exact(x[i]);Z h=(code?c:b)[i-1]>0?x[i].h:x[i].l;x[i]=xc[i]+(I(h,h)-xc[i])*rat(99999,100000);assert(x[i].l>inputBox()[i].l+10&&x[i].h<inputBox()[i].h-10);}
 x[0]=xc[0]=d;
 Sol a(JetSet(xc,code,branch),mask),z(JetSet(x,code,branch),mask);
 assert(a.residual.range().sign()*z.residual.range().sign()==-1);
 cout<<code<<" "<<d<<" center "<<a.residual.range()<<" corner "<<z.residual.range()<<endl;
}
int main(){
 screen(); refinePortal();
 cout<<setprecision(10);
 int checked=0;
 for(int code=0;code<=3;code++)for(int br=0;br<=1;br++){
 JetSet d(inputBox(),code,br);
 cout<<"code "<<code<<" root "<<br;
 for(int mask=0;mask<=7;mask++){
 Sol s(d,mask);
 if(s.dot.sign()==-1||s.residual.range().sign()) {checked++;continue;}
 if(code==2 && !br && mask==1){rec(inputBox());checked++;cout<<" extra cells "<<extra<<" depth "<<maxd;continue;}
 assert(s.dot.sign()==1);
 assert((code==0&&br==0&&mask==7)||(code==1&&br==1&&mask==4));
 cout<<" surviving sign mask "<<mask<<" pt "<<d.pt.range()<<" pu "<<d.pu.range()<<" jt "<<d.jt.range()<<" ju "<<d.ju.range();
 I pt=d.pt.range(),pu=d.pu.range(),ct=d.jct2.range(),uc=d.juc2.range(),ut=d.jut2.range();
 if(code==0) {
  assert(inside(pt,4653,4751,100000) && inside(pu,40,52,1000000));
  assert(inside(ct,3036,3081,100000) && inside(uc,1471,1537,100000));
  assert(inside(ut,2744,2785,10000) && inside(ct/uc,197,210,100));
  assert(inside(d.jt.range(),-8054,-8020,10000) && inside(d.ju.range(),8403,8431,10000));
 } else {
  assert(inside(pt,4392,4511,100000) && inside(pu,7413,7576,100000));
  assert(inside(ct,261,354,1000000) && inside(uc,1093,1117,10000));
  assert(inside(ut,3092,3139,10000) && inside(ct/uc,233,324,100000));
  assert(inside(d.jt.range(),-8039,-8006,10000) && inside(d.ju.range(),7064,7121,10000));
 }
 cout<<"\n ct2 "<<ct<<" uc2 "<<uc<<" ut2 "<<ut<<" ratio "<<ct/uc;
 }
 cout<<endl;
 }
 assert(checked==62);
 I delta=box(929774279385,929774279386,100000000000);
 witness(0,0,7,delta);witness(1,1,4,delta);
}
