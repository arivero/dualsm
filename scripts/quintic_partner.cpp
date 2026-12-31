// QUINTIC-CP: central lepton calibration and one complex pair.
// g++ -O2 -std=c++17 scripts/quintic_partner.cpp -lgmpxx -lgmp -o /tmp/partner
#include "quintic_bernstein.hpp"

I cube(I a) { return a*sq(a); }
I cbr(I a) {
    assert(a.sign()==1);
    Z l,h,x=a.l*U*U,y=a.h*U*U;
    mpz_root(l.get_mpz_t(),x.get_mpz_t(),3);
    mpz_root(h.get_mpz_t(),y.get_mpz_t(),3);
    return I(l,h+1);
}
template<class F> I bracket(F f,I x) {
    int sign=f(I(x.l,x.l)).sign();
    assert(sign && sign==-f(I(x.h,x.h)).sign());
    for(int i=0;i<148;i++){
        I m=exact(x);
        int test=f(m).sign();
        if(!test)break;
        if(test==sign)x.l=m.l;else x.h=m.h;
    }
    assert(x.prec()>93);
    return x;
}
I calibration(){
    I e=sq(rat(21128,78890000)), m=sq(rat(44515,788900)), prod=cbr(e*m);
    I ratio=(e*m+e+m)/((I(1)+e+m)*prod);
    auto poly=[&](I p){
        return cube(rat(1,1296)-p/9+I(8)*sq(p)/3)-cube(ratio*(rat(7,18)+I(4)*p))*sq(sq(p));
    };
    I p=bracket(poly,box(2,3,1000));
    return (I(1)+e+m)*cbr(sq(sq(p)))/(prod*(rat(7,18)+I(4)*p));
}

Mat mul(const Mat& a,const Mat& b) {
    Mat out{};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
        out[i][j]=out[i][j]+a[i][k]*b[k][j];
    return out;
}

// Given product sign and the sign of the middle seed, enclose the real diagonal
// seed from the first two squared singular invariants. Sort by absolute value.
Mat frame(I a,int detsign,int middle,int orient){
    I prod=up[0]*up[1]*detsign, A=sq(a), B=I(1)-I(3)*A;
    I t=I(1)+sq(up[0])+sq(up[1]), r=sq(up[0])+sq(up[1])+sq(prod);
    auto second=[&](I sum){return (t-A*sq(sum))/B;};
    auto quartic=[&](I sum){return A*sq(second(sum))+B*sum*prod-r;};
    I c=root(t)/a;
    I sum=bracket(quartic,hull(c,c+rat(middle,100)));
    I q=second(sum);
    assert(q.sign()==middle);
    auto polynomial=[&](I z){return ((z-sum)*z+q)*z-prod;};
    V seed{bracket(polynomial,box(-1,1,10000)),
           bracket(polynomial,box(1,100,10000)*middle),
           bracket(polynomial,box(85,95,100))};
    I ch=root((I(3)*a+I(1))/4), sh=root((a-I(1))/4)*orient;
    Mat g{},inv{},diag{};
    for(int i=0;i<3;i++){
        diag[i][i]=seed[i];
        for(int j=0;j<3;j++){
            g[i][j]=C((I(1)-ch)/3+(i==j?ch:I()), sh*((j-i+4)%3-1));
            inv[i][j]=g[i][j].conj();
        }
    }
    Mat h=gram(mul(mul(inv,diag),g)), l{};
    for(int k=0;k<3;k++){
        Mat m=h,n=h;
        for(int j=0;j<3;j++){
            m[j][j].a=m[j][j].a-sq(up[(k+1)%3]);
            n[j][j].a=n[j][j].a-sq(up[(k+2)%3]);
        }
        auto p=mul(m,n);
        I length;
        for(int i=0;i<3;i++)length=length+p[i][k].abs2();
        assert(length.sign()==1);
        for(int i=0;i<3;i++)l[i][k]=p[i][k]*root(length).inv();
    }
    return mul(inv,l);
}

Mat down_gram() {
    Mat v=ckm(),n{};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
        n[i][j]=n[i][j]+v[i][k]*v[j][k].conj()*sq(down[k]);
    return n;
}
struct PhaseBox {
    // Precompute the constant and three complex harmonics for each entry.
    C terms[3][3][4];
    PhaseBox(const Mat& g){
        Mat n=down_gram();
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++){
            terms[i][j][3]=terms[i][j][3]+g[i][k]*g[j][k].conj()*n[k][k];
            int l=(k+1)%3;
            terms[i][j][k]=g[i][k]*g[j][l].conj()*n[k][l];
        }
    }
    Mat matrix(I x,I y,int sx,int sy)const{
        C u=phase(x,sx),v=phase(y,sy);
        C z[3]={u*v.conj(),v,u.conj()};
        Mat out{};
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){
            out[i][j]=terms[i][j][3];
            for(int k=0;k<3;k++)
                out[i][j]=out[i][j]+terms[i][j][k]*z[k]+(terms[j][i][k]*z[k]).conj();
        }
        return out;
    }
};
long nodes=0;
// For a general real seed the least heavy ratio exceeds h iff
// det Re X > det X (h+1/h)^2/4. The determinant has Laurent degree <=3.
I margin(const Mat& g,I h){
    I det;
    for(int j=0;j<3;j++){
        int k=(j+1)%3,l=(j+2)%3;
        det=det+g[0][j].a*(g[1][k].a*g[2][l].a-g[1][l].a*g[2][k].a);
    }
    return det-sq(d*s*(h+h.inv())/2);
}
void general(const PhaseBox& data,int sx,int sy){
    static const Patch q=inverse();
    Patch p{};
    for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){
        I x=rat(2*i-n,n), y=rat(2*j-n,n);
        I den=cube((I(1)+sq(x))*(I(1)+sq(y)));
        p[i][j]=margin(data.matrix(x,y,sx,sy),rat(21134,10000))*den;
    }
    positive(transform(transform(p,q),q));
}
// For a diagonal real seed, rank-one subtraction forces a nonpositive real triple.
void cover(const PhaseBox& box,I x,I y,int sx,int sy,int depth=0){
    ++nodes;
    Mat g=box.matrix(x,y,sx,sy);
    C z=g[0][1]*g[1][2]*g[2][0];
    if(z.b.sign() || z.a.sign()==1)return;
    if(depth>=36){
        cerr<<"unresolved "<<x<<" "<<y<<" "<<sx<<" "<<sy<<" "<<z.a<<z.b<<endl;
        abort();
    }
    for(int i=0;i<=1;i++){
        if(depth%2)cover(box,x,half(y,i),sx,sy,depth+1);
        else cover(box,half(x,i),y,sx,sy,depth+1);
    }
}
int main(){
    I a=calibration();cout<<"boost "<<a<<endl;
    for(int detsign:{1,-1})for(int middle:{1,-1})for(int orient:{1,-1}){
        PhaseBox data(frame(a,detsign,middle,orient));
        for(int i:{1,-1})for(int j:{1,-1}){
            cover(data,box(-1,1),box(-1,1),i,j);
            general(data,i,j);
        }
        if(detsign==-1 && middle==-1 && orient==-1){
            auto g=data.matrix(rat(-13022,100000),rat(-18012,100000),-1,-1);
            assert(margin(g,rat(21135,10000)).sign()==-1);
        }
    }
    cout<<"Diagonal seed excluded on "<<nodes<<" boxes"<<endl;
    cout<<"General real seed minimum in (2.1134,2.1135), "
        <<leaves<<" leaves, maximum depth "<<maxdepth<<endl;
}
