// QUARK-INVERSE.md. Certify the determinant bound over the two free phases.
// g++ -O2 -std=c++17 scripts/quintic_gap.cpp -lgmpxx -lgmp -o /tmp/quintic-gap
#include "quintic_bernstein.hpp"

// Gram of (H^-1,I,H) in the D-weighted trace. Each entry is a Laurent
// polynomial of degree at most its moment order in either unit phase.
I moment(const Mat& h,const Mat& f,bool inv) {
    I a,b,c,e,g;
    for(int i=0;i<3;i++){
        I w=sq(down[i]);
        if(inv) w=w.inv();
        c=c+w; b=b+w*f[i][i].a; e=e+w*h[i][i].a;
        for(int j=0;j<3;j++){
            a=a+w*f[i][j].abs2();
            g=g+w*h[i][j].abs2();
        }
    }
    return a*(c*g-e*e)-b*(b*g-e*c)+c*(b*e-c*c);
}
I test(I x,I y,int sx,int sy,I goal) {
    static const Mat v=ckm();
    array<C,3> z{phase(x,sx),phase(y,sy),C(1)};
    Mat k{},ki{};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<3;l++){
        C p=z[l]*v[l][i]*v[l][j];
        I scale=up[l]/(down[i]*down[j]);
        k[i][j]=k[i][j]+p*scale;
        ki[i][j]=ki[i][j]+p.conj()*scale.inv();
    }
    auto h=gram(k), f=gram(ki); // H^-1 = K^-1 K^-dagger, so transpose f
    for(int i=0;i<3;i++)for(int j=0;j<i;j++)swap(f[i][j],f[j][i]);
    return moment(h,f,false)-sq(sq(goal*d*s))*moment(h,f,true);
}

int main() {
    auto q=inverse();
    I goal=rat(13260,10000);
    for(int sx:{1,-1})for(int sy:{1,-1}){
        Patch p{};
        for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){
            I x=rat(2*i-n,n), y=rat(2*j-n,n);
            I den=sq(sq((I(1)+sq(x))*(I(1)+sq(y))));
            p[i][j]=test(x,y,sx,sy,goal)*den;
        }
        positive(transform(transform(p,q),q));
    }
    cout<<"Positive above 1.3260, leaves "<<leaves<<", maximum depth "<<maxdepth<<endl;
    // A witness for the minimum of the bound, not a fit of the singular values.
    assert(test(rat(-445,1000),rat(84,1000),1,1,rat(13262,10000)).sign()==-1);
    cout<<"Witness below 1.3262"<<endl;
}
