// Quark-led rank-one continuation. Data: Antusch, Hinze and Saad, arXiv:2510.01312v2 Table 6, see papers/QUARK-INVERSE.md.
// g++ -O3 -std=c++17 -o /tmp/ada-phase scripts/quark_phase.cpp
// /tmp/ada-phase 72 3 0.417
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <vector>
using namespace std;
using R=long double; using C=complex<R>;
using V=array<R,3>; using M=array<V,3>; using Z=array<array<C,3>,3>;
constexpr R pi=3.141592653589793238462643383279502884L;
constexpr int I[3]={0,1,2};
R sq(R x){return x*x;}
R wrap(R t){return t-2*pi*floor(t/(2*pi));}
R dist(R x,R y){return abs(wrap(x-y+pi)-pi);}
M trans(M a){for(int i:I)for(int j=0;j<i;j++)swap(a[i][j],a[j][i]);return a;}
M mul(const M& a,const M& b){M c{};for(int i:I)for(int j:I)for(int k:I)c[i][j]+=a[i][k]*b[k][j];return c;}
V mv(const M& a,V v){V y{};for(int i:I)for(int j:I)y[i]+=a[i][j]*v[j];return y;}
R normv(V v){return sqrt(sq(v[0])+sq(v[1])+sq(v[2]));}
// Orthogonal Jacobi: columns of O diagonalize A
template<size_t N> using Mat=array<array<R,N>,N>;
template<size_t N> void jac(Mat<N>& A, Mat<N>& O){
 R eps=numeric_limits<R>::epsilon(), mx=0;
 for(unsigned i=0;i<N;i++){O[i][i]=1;for(auto t:A[i])mx=max(mx,abs(t));}
 for(int sweep=0;sweep<25;sweep++){
   bool any=false;
   for(unsigned p=0;p+1<N;p++)for(unsigned q=p+1;q<N;q++){
     R w=A[p][q];
     if(abs(w)<mx*eps*.1L||w==0)continue;
     R z=(A[q][q]-A[p][p])/(2*w);
     R t=copysign(1.L,z)/(abs(z)+sqrt(1+z*z)), c=1/sqrt(1+t*t),s=c*t;
     A[p][p]-=t*w;A[q][q]+=t*w;A[p][q]=A[q][p]=0;
     for(unsigned k=0;k<N;k++){
       if(k!=p&&k!=q){
         R x=A[k][p], y=A[k][q];
         A[k][p]=A[p][k]=c*x-s*y; A[k][q]=A[q][k]=s*x+c*y;
       }
       R x=O[k][p], y=O[k][q]; O[k][p]=c*x-s*y;O[k][q]=s*x+c*y;
     }
     any=true;
   }
   if(!any)break;
 }
}
struct Data {
 V a{2.76L/502000,1390.L/502000,1},b{5.2L/6000,103.L/6000,1};
 Z CKM{};
 R Re=7889.L/2.1128L,tau=7889e-6L*sqrt(901.L);
 Data(int varied=-1,R shift=0){
  R input[12]={2.76L,1390.L,502000.L,5.2L,103.L,6000.L,2.1128L,7889.L,.22702L,.03823L,.00337L,1.139L};
  R sigma[12]={.07L,30,8100,.1L,2,70,.002L,8,.00082L,.00038L,.00007L,.023L};
  if(varied>=0)input[varied]+=sigma[varied]*shift;
  for(int i:I){a[i]=input[i]/input[2];b[i]=input[3+i]/input[5];}
  Re=input[7]/input[6];tau=input[7]*sqrt(901.L)*1e-6L;
  R x=input[8],y=input[9],z=input[10];
  R s=sin(x),c=cos(x),t=sin(y),d=cos(y),r=sin(z),e=cos(z);C h=polar(1.L,input[11]);
  CKM[0]={c*e,s*e,r*conj(h)};
  CKM[1]={-s*d-c*t*r*h,c*d-s*t*r*h,t*e};
  CKM[2]={s*t-c*d*r*h,-c*t-s*d*r*h,d*e};
 }
} data0;
struct Result {
 R f=0,h=0,cosh2=0,rho=0,triple=0,minGapK=0,minGapU=0,exactFit=0;
 V u{},v{},q{},ti{},dn{}; R totalError=0;
 M n{};
 bool finite()const{return isfinite(f)&&isfinite(h);}
 R err()const{return max(abs(f),abs(h));}
};
long evals=0;

Result eval(R x,R y,int bits,int mode,bool full=false){
 ++evals;Result r{};
 const Data& d=data0;
 array<C,3> alpha{polar(d.a[0],x),polar(d.a[1],y),1.L};
 Z k{};
 Mat<6> A{}, O{};
 for(int i:I)for(int j:I){
   for(int l:I)k[i][j]+=d.CKM[l][i]*alpha[l]*d.CKM[l][j]/(d.b[i]*d.b[j]);
   A[i][j]=k[i][j].real();A[i+3][j+3]=-A[i][j];
   A[i][j+3]=A[i+3][j]=k[i][j].imag();
 }
 jac(A,O); int p[6]={0,1,2,3,4,5};
 sort(p,p+6,[&](int i,int j){return A[i][i]>A[j][j];});
 Z Zb{}; M J{};
 for(int i:I){
   bool neg=i&&(bits&(1<<(i-1))); C s=neg?C(0,-1):C(1);
   J[i][i]=(neg?-1:1)*A[p[i]][p[i]];
   for(int j:I)Zb[i][j]=s*C(O[j][p[i]],O[j+3][p[i]])*d.b[j];
 }
 r.minGapK=min(A[p[0]][p[0]]-A[p[1]][p[1]],A[p[1]][p[1]]-A[p[2]][p[2]]);
 M B{},H{};
 for(int i:I)for(int j:I)for(int k:I){
   C a=Zb[i][k]*conj(Zb[j][k]);B[i][j]+=a.real();H[i][j]+=a.imag();
 }
 M L{},Li{};
 for(int i:I){
  for(int j=0;j<=i;j++){
   R a=B[i][j];for(int k=0;k<j;k++)a-=L[i][k]*L[j][k];
   L[i][j]=i==j?sqrt(a):a/L[j][j];
  }
  for(int j=0;j<=i;j++){
   R a=(i==j);for(int k=j;k<i;k++)a-=L[i][k]*Li[k][j];
   Li[i][j]=a/L[i][i];
  }
 }
 r.cosh2=L[0][0]*L[1][1]*L[2][2]/(d.b[0]*d.b[1]);
 M Y=mul(mul(Li,H),trans(Li));
 V axis{Y[1][2],Y[2][0],Y[0][1]}; R t=normv(axis);for(auto& a:axis)a/=t;
 R scale=1/sqrt(r.cosh2); M G0{};
 for(int i:I)for(int j:I)G0[i][j]=(i==j?scale:0)+(1-scale)*axis[i]*axis[j];
 M D=mul(L,G0),U=mul(mul(trans(D),J),D),W{};jac(U,W);
 int order[3]={0,1,2};sort(order,order+3,[&](int i,int j){return U[i][i]<U[j][j];});
 M Wt{};
 for(int i:I){r.u[i]=U[order[i]][order[i]];for(int j:I)Wt[i][j]=W[j][order[i]];}
 r.minGapU=min(r.u[1]-r.u[0],r.u[2]-r.u[1]);
 r.v=mv(Wt,axis);
 M T=mul(D,trans(Wt)),N=mul(trans(T),T);
 r.n=N;r.triple=N[0][1]*N[1][2]*N[2][0];
 V w{},eq{};
 for(int i:I){
   int j=(i+1)%3,k=(i+2)%3; R l=abs(N[i][j]*N[i][k]/N[j][k]);
   r.ti[i]=l/(N[i][i]+l);r.dn[i]=sqrt(N[i][i]+l);
   r.rho+=r.ti[i];w[i]=sq(r.v[i]);
 }
 for(int i:I){
  int j=(i+1)%3,k=(i+2)%3;
  if(mode==0)eq[i]=log(r.ti[i]/w[i]);
  if(mode==1)eq[i]=r.ti[i]/r.rho-w[i];
  if(mode==2){
    R val=N[i][j]*N[i][j]*N[k][k]+N[i][k]*N[i][k]*N[j][j]-2*r.triple;
    eq[i]=log(val/(w[i]*(w[j]+w[k])));
  }
  r.q[i]=r.ti[i]/w[i];
 }
 r.f=eq[0]-eq[2];r.h=eq[1]-eq[2];
 if(full){
  // Recover signed bare entries, setting the first positive.
  for(int i=1;i<3;i++)r.dn[i]=copysign(r.dn[i],-N[0][i]*r.v[0]*r.v[i]);
  // Evaluate the physical-scale matrices directly from the inverse.
  // G = W^T D^{-1} Zb = W^T [sqrt(a)I+(1-sqrt(a))vv^T] L^{-1} Zb.
  M inv0{};R a=sqrt(r.cosh2);
  for(int i:I)for(int j:I)inv0[i][j]=(i==j?a:0)+(1-a)*axis[i]*axis[j];
  M Gi=mul(Wt,mul(inv0,Li)); Z G{};
  for(int i:I)for(int j:I)for(int l:I)G[i][j]+=Gi[i][l]*Zb[l][j];
  for(int i:I)for(int j:I){
   C up{},down{},gram{};
   for(int l:I){
    up+=G[l][i]*r.u[l]*G[l][j];
    gram+=G[i][l]*conj(G[j][l]);
    for(int m:I){
     R bare=r.dn[l]*((l==m?1.L:0.L)-r.rho*r.v[l]*r.v[m])*r.dn[m];
     down+=conj(G[l][i])*bare*G[m][j];
     r.exactFit=max(r.exactFit,abs(bare-N[l][m]));
    }
   }
   r.totalError=max({r.totalError,abs(up-k[i][j]*d.b[i]*d.b[j]),abs(down-(i==j?sq(d.b[i]):0.L))});
   R re=(i==j?r.cosh2:0.L)-(r.cosh2-1)*r.v[i]*r.v[j];
   r.totalError=max(r.totalError,abs(re-gram.real())/r.cosh2);
  }
 }
 return r;
}


struct Root {R x,y;int bits;Result r;R det;int hits=1;};
vector<Root> sol,excluded;
long wrong=0,stalled=0,rejected=0;
R nearestK=1,nearestU=1;
struct Diff{R a,b,c,d,det;};
Diff derivative(R x,R y,int bits,int mode,R h){
 Result l=eval(x-h,y,bits,mode),r=eval(x+h,y,bits,mode),t=eval(x,y+h,bits,mode),b=eval(x,y-h,bits,mode);
 Diff D{(r.f-l.f)/(2*h),(t.f-b.f)/(2*h),(r.h-l.h)/(2*h),(t.h-b.h)/(2*h),0};
 D.det=D.a*D.d-D.b*D.c;return D;
}
void solve(R x,R y,int bits,int mode){
 Result now=eval(x,y,bits,mode);
 nearestK=min(now.minGapK,nearestK);nearestU=min(now.minGapU,nearestU);
 for(int i=0;i<55&&now.finite();i++){
  if(mode&&now.err()<1.e-7L){now=eval(x,y,bits,0);mode=0;continue;}
  if(now.err()<3.e-12L && mode==0)break;
  Diff D=derivative(x,y,bits,mode,now.err()<.0001L?2e-8L:2e-6L);
  if(abs(D.det)<1e-22L)break;
  R dx=(D.b*now.h-D.d*now.f)/D.det,dy=(D.c*now.f-D.a*now.h)/D.det;
  R step=min(1.L,.68L/max(abs(dx),abs(dy)));
  bool improved=false;
  for(int j=0;j<12;j++,step*=.5L){
   Result next=eval(x+dx*step,y+dy*step,bits,mode);
   if(next.finite() && sq(next.f)+sq(next.h)<sq(now.f)+sq(now.h)){
      now=next;x+=dx*step;y+=dy*step;improved=true;break;
   }
  }
  if(!improved)break;
 }
 if(mode||!now.finite()||now.err()>2.e-9L){stalled++;return;}
 bool omit=now.triple>=0||!(now.rho>0&&now.rho<1);
 if(now.triple>=0)wrong++;else if(omit)rejected++;
 auto& roots=omit?excluded:sol;
 for(auto& q:roots)if(q.bits==bits && max(dist(x,q.x),dist(y,q.y))<1e-7L){
  q.hits++; if(now.err()<q.r.err()){q.r=now;q.x=wrap(x);q.y=wrap(y);}return;
 }
 roots.push_back({wrap(x),wrap(y),bits,now,0});
}
struct Pred{ R middle=0,heavy=0,xi=0,margin=0,threshold=0;};
Pred predict(const Result& q){
 R d=.2L;
 for(int k=0;k<6;k++){
  R b=sqrt(2+2*d);
  d-=(2+d*d-4*d-4*d*b)/(2*d-4-4*b-4*d/b);
 }
 Pred z{};
 R P=sq(sq(d)),s=data0.Re,T=(2-d*d)*q.cosh2;
 z.threshold=d*d*(s+1/s)/(2*(2-d*d));
 z.margin=q.cosh2-z.threshold;
 R xp=T+sqrt(T*T-P),xm=P/xp;
 z.xi=(xp-s*s*xm)/(s*s-1);
 if(z.xi>0)z.middle=data0.tau*sqrt((z.xi+xm)/(z.xi+1));
 R a=0,b=0;
 for(int i:I){a+=sq(q.v[i]*q.dn[i]); b+=sq(q.v[i])*q.dn[i];}
 z.heavy=q.rho*(q.cosh2*a-(q.cosh2-1)*b*b);
 return z;
}
Pred refit(Root q,int i,R step){
 data0=Data(i,step);
 for(int j=0;j<6;j++){
  auto r=eval(q.x,q.y,q.bits,0);if(r.err()<1.e-14L)break;
  Diff D=derivative(q.x,q.y,q.bits,0,1e-8L);
  q.x+=(D.b*r.h-D.d*r.f)/D.det;q.y+=(D.c*r.f-D.a*r.h)/D.det;
 }
 auto f=eval(q.x,q.y,q.bits,0,true);auto p=predict(f);
 if(f.err()>1e-10L||f.triple>=0||!f.finite()||f.rho>=1)fprintf(stderr,"unresolved derivative\n");
 data0=Data();return p;
}
void report(Root& r){
 auto f=eval(r.x,r.y,r.bits,0,true);
 auto J=derivative(r.x,r.y,r.bits,0,1e-8L);
 r.det=J.det;
 auto p=predict(f);
 R eM=0,eH=0,eA=0;
 for(int i=0;i<12;i++){
   R step=.0001L;Pred r1=refit(r,i,step),r2=refit(r,i,-step);
   eM+=abs((r1.middle-r2.middle)/(2*step));
   eH+=abs((r1.heavy-r2.heavy)/(2*step));
   eA+=abs((r1.margin-r2.margin)/(2*step));
 }
 printf("row %d %.14Lf %.14Lf %.10Lf %.10Lf %.10Lf %.10Lf %.10Lf %d %.4Le %.2Le %.2Le %.2Le %.2Le %.2Le\n",
   r.bits,r.x,r.y,f.cosh2,f.rho,sq(f.v[0]),sq(f.v[1]),sq(f.v[2]),r.hits,r.det,f.minGapK,f.minGapU,f.err(),f.exactFit,f.totalError);
 printf("pred %.9Lf %.9Lf %.12Lf %.10Lf %.10Lf %.10Lf %.10Lf %.10Lf %.10Lf\n",p.threshold,p.margin,p.xi,p.middle,p.heavy,eA,eM,eH,1/sqrt(1-f.rho));
 printf("seeds %.11Lf %.11Lf %.11Lf %.11Lf %.11Lf %.11Lf\n",f.u[0],f.u[1],f.u[2],f.dn[0],f.dn[1],f.dn[2]);
}
int main(int argc,char**argv){
 int n=argc>1?atoi(argv[1]):72;
 int m=argc>2?atoi(argv[2]):3;
 R offset=argc>3?strtold(argv[3],nullptr):.417L;
 if(m<1||m>3||n<1)return 1;
 for(int k=0;k<m;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)
  for(int bits=0;bits<4;bits++)solve(2*pi*(i+offset)/n,2*pi*(j+offset)/n,bits,k);
 sort(sol.begin(),sol.end(),[](auto& a,auto& b){return a.bits<b.bits||(a.bits==b.bits&&a.x<b.x);});
 printf("bits %d starts %d evals %ld stalled %ld wrongTriangle %ld rejected %ld roots %zu excluded %zu minSampleGap K %.5Le U %.5Le\n",numeric_limits<R>::digits,4*n*n*m,evals,stalled,wrong,rejected,sol.size(),excluded.size(),nearestK,nearestU);
 for(auto& r:sol)report(r);
 for(auto& r:excluded)printf("rejected %d %.12Lf %.12Lf %.12Lf %.4Le %d\n",r.bits,r.x,r.y,r.r.rho,r.r.triple,r.hits);
}
