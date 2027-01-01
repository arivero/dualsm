// Finite gg -> hh, real symmetric affine Dirac masses and two paired complex scalars.
// Build with LoopTools 2.16 as documented in COMPOSITE-TOP-GLUON.md.
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>
#include <clooptools.h>
using namespace std;
using Z=complex<double>;
using Pol=array<Z,2>;
constexpr double mt=172.60;
constexpr double sq(double x){return x*x;}

struct Point{
    double s,h,t,u,pt;
    // All four momenta incoming. The last row is a common unit transverse polarization.
    double scalar[5][5];
    Point(double energy,double cosine,double mh):s(sq(energy)),h(sq(mh)){
        double beta=sqrt(1-4*h/s);
        t=h-s/2*(1-beta*cosine);
        u=2*h-s-t;
        pt=sqrt((t*u-h*h)/s);
        for(int i=0;i<4;i++)for(int j=0;j<4;j++){
            if(i==j)scalar[i][j]=(i<2?0:h);
            else if(i+j==1)scalar[i][j]=s/2;
            else if(i+j==5)scalar[i][j]=s/2-h;
            else scalar[i][j]=((i+j==3?u:t)-h)/2;
        }
        scalar[4][4]=-1;
    }
    void polarize(int a){
        for(int i=0;i<4;i++)scalar[i][4]=scalar[4][i]=(a==0 && i>=2 ? (i==2?pt:-pt):0);
    }
    // Normalized gamma trace by pairing the first slash with the others.
    double trace(const int *w,int n) const{
        if(!n)return 1;
        double result=0;
        for(int i=1;i<n;i++){
            int next[6],k=0;
            for(int j=1;j<n;j++)if(i!=j)next[k++]=w[j];
            result+=(i%2?1:-1)*scalar[w[0]][w[i]]*trace(next,n-2);
        }
        return result;
    }
    double pauli(const array<int,4>& order,int mask) const{
        int w[6],count=0;
        for(int j:order){
            if(j>=2)w[count++]=j;
            // Reverse the spin trace to follow the momentum flow.
            else if(mask&(1<<j)){w[count++]=4;w[count++]=j;}
        }
        return trace(w,count);
    }
    double pair(int a,int b) const{
        return scalar[a][a]+scalar[b][b]+2*scalar[a][b];
    }
    // Contribution per ordered Y_ij^2. First mass runs across gluon 1.
    // orbital is the spin-independent Dirac term, needed only for the SM check.
    Pol boxes(double mi,double mj,Pol* orbital=nullptr){
        const double a=mi*mi,b=mj*mj;
        const Z cg=C0(0,0,s,a,a,a), ch=C0(s,h,h,a,a,b);
        const Z contacts=2*s*cg+4*(s/2-h)*ch;
        Pol amp{contacts,contacts};
        if(orbital){
            Z c=16*a*ch+4.*B0(s,a,a)-16.*C0i(cc00,0,0,s,a,a,a);
            *orbital={c,c};
        }
        array<int,4> order={0,1,2,3};
        const int ij[3][3]={{dd11,dd12,dd13},{dd12,dd22,dd23},{dd13,dd23,dd33}};
        do {
            double m[4],p[4],mass=a;
            for(int i=0;i<4;i++){
                m[i]=mass;
                p[i]=scalar[order[i]][order[i]];
                if(order[i]>=2)mass=mass==a?b:a;
            }
            auto id=Dget(p[0],p[1],p[2],p[3],pair(order[0],order[1]),pair(order[1],order[2]),
                         m[0],m[1],m[2],m[3]);
            Z box=Dval(dd0,id);
            for(int pol=0;pol<2;pol++){
                polarize(pol);
                double k[3]={},delta=0,shift=0;
                for(int i=0;i<3;i++){
                    if(order[i]==1)shift=delta;
                    delta+=scalar[order[i]][4];
                    k[i]=delta;
                }
                // If gluon 2 is last, the polarization shift is zero.
                Z rank1=0,rank2=-Dval(dd00,id);
                for(int i=0;i<3;i++){
                    rank1+=k[i]*Dval(dd1+3*i,id);
                    for(int j=0;j<3;j++)rank2+=k[i]*k[j]*Dval(ij[i][j],id);
                }
                Z orbital_product=4.*(rank2+shift*rank1);
                amp[pol]+=box*(s/2*sq(mi+mj)+pauli(order,3))
                    +2.*((rank1+shift*box)*pauli(order,1)+rank1*pauli(order,2))
                    +orbital_product*(s/2-h);
                if(orbital)(*orbital)[pol]+=orbital_product*(4*a);
            }
        }while(next_permutation(order.begin()+1,order.end()));
        for(int k=0;k<2;k++){
            amp[k]/=-s;
            if(orbital)(*orbital)[k]/=-s;
        }
        return amp;
    }
    // Independent Dirac form factors from Plehn, Spira & Zerwas, Appendix A1.
    Pol dirac(double mass) const {
        double a=sq(mass),S=s/a,T=t/a,U=u/a,r=h/a,T1=T-r,U1=U-r,det=T*U-r*r;
        Z ab=a*C0(0,0,s,a,a,a),ac=a*C0(0,h,t,a,a,a),bc=a*C0(0,h,u,a,a,a),cd=a*C0(s,h,h,a,a,a);
        Z abc=a*a*D0(0,0,h,h,s,u,a,a,a,a);
        Z bac=a*a*D0(0,0,h,h,s,t,a,a,a,a);
        Z acb=a*a*D0(0,h,0,h,t,u,a,a,a,a);
        Z sum=abc+bac+acb;
        Z f=(4*S+8*S*ab-2*S*(S+2*r-8)*sum+(2*r-8)*(2*T1*ac+2*U1*bc-det*acb))/(S*S);
        Z g=((T*T+r*r-8*T)*(S*ab+2*T1*ac-S*T*bac)
            +(U*U+r*r-8*U)*(S*ab+2*U1*bc-S*U*abc)
            -(T*T+U*U-2*r*r)*(T+U-8)*cd-2*(T+U-8)*det*sum)/(S*det);
        return {f,g};
    }
};
static Pol spins(Pol x){return {0.5*(x[0]+x[1]),0.5*(x[1]-x[0])};}

// Input: ordered signed masses, then kinematic points from hh_rate.py. All complex
// amplitudes use PSZ normalization (2/3 for a heavy fundamental Dirac triangle).
static Z triangle(double s,double m) {return -2*sq(m)*C0(0,0,s,sq(m),sq(m),sq(m));}
static Z top_triangle(double s) {
    double S=s/sq(mt);
    return 2/S*(2.-.5*(4-S)*triangle(s,mt));
}
static void require(bool test,const char* msg){if(!test)throw runtime_error(msg);}
static void verify() {
    for(double e:{260.,300.,400.,600.,1800.})for(double angle:{-.87,.05,.35,.93}){
        clearcache();
        Point k(e,angle,125.13);
        Pol orbital;
        auto pair=spins(k.boxes(mt,mt,&orbital));
        auto orb=spins(orbital);
        auto dirac=k.dirac(mt);
        for(int i=0;i<2;i++)
            require(abs((pair[i]+orb[i])*sq(mt)-dirac[i])<2e-8,"Dirac decomposition");
        // Exchange of the final Higgs particles for unequal signed masses.
        Point crossed(e,-angle,125.13);
        auto xy=k.boxes(mt,-617.64),yx=crossed.boxes(mt,-617.64);
        for(int i=0;i<2;i++)
            require(abs(xy[i]-yx[i])*sq(mt)<1e-8,"angular reflection");
    }
    for(double m:{mt,-mt,617.64,-617.64,1424.30}){
        // Symmetrize in the intermediate flavours, as in the trace.
        Point low(10.,.3,3.);
        auto x=spins(low.boxes(mt,m)), y=spins(low.boxes(m,mt));
        require(abs((x[0]+y[0])*(mt*m/2)+1.)<.003,"soft mixed limit");
        require(abs((x[1]+y[1])*(mt*m/2))<.003,"soft spin two");
    }
    cerr<<"Dirac, crossing and low-momentum checks passed\n";
}
int main(int argc,char** argv){
    require(argc==3,"usage: hh kinematics.in amplitudes.out");
    ifstream in(argv[1]);
    ofstream out(argv[2]);
    out<<setprecision(16);
    ltini();
    verify();
    size_t pairs;
    require(bool(in>>pairs),"no mass table");
    vector<pair<double,double>> table(pairs);
    for(auto& row:table)require(bool(in>>row.first>>row.second),"bad mass pair");
    double e,angle,mh;
    while(in>>e>>angle>>mh){
        clearcache();
        Point k(e,angle,mh);
        auto put=[&](Z z){
            require(isfinite(z.real())&&isfinite(z.imag()),"nonfinite amplitude");
            out<<z.real()<<' '<<z.imag()<<' ';
        };
        auto sm=k.dirac(mt);
        put(top_triangle(k.s));put(sm[0]);put(sm[1]);
        for(auto [m,n]:table){
            auto xy=spins(k.boxes(m,n));
            put(triangle(k.s,m));put(xy[0]);put(xy[1]);
        }
        out<<'\n';
    }
    require(in.eof()&&out.good(),"kernel file error");
    ltexi();
}
