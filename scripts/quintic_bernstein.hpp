#pragma once
#include "quintic_inputs.hpp"
// Tensor Bernstein positivity on [-1,1]^2, allowing degree elevation to eight.
constexpr int n=8;
using Line=array<I,n+1>;
using Patch=array<Line,n+1>;
long binom(int a,int b) {
    if (b<0 || b>a) return 0;
    long c=1;
    for(int j=1;j<=b;j++)c=c*(a+1-j)/j;
    return c;
}
// Invert exactly the degree-eight Bernstein evaluation matrix at i/8.
Patch inverse() {
    mpq_class a[n+1][2*n+2]{};
    for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){
        a[i][j]=binom(n,j);
        for(int k=0;k<n;k++)a[i][j]*=mpq_class(k<j?i:n-i)/n;
        a[i][n+1+j]=(i==j);
    }
    for(int i=0;i<=n;i++){
        mpq_class p=a[i][i];assert(p!=0);
        for(auto& x:a[i]) x/=p;
        for(int j=0;j<=n;j++)if(i!=j){
            mpq_class f=a[j][i];
            for(int k=0;k<2*n+2;k++)a[j][k]-=f*a[i][k];
        }
    }
    Patch q;
    for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){
        auto x=a[i][n+1+j]; x.canonicalize();
        Z r=x.get_num()*U,t=x.get_den();
        q[i][j]=I(r/t-1,r/t+1);
    }
    return q;
}
Patch transform(const Patch& p,const Patch& q) {
    Patch out{};
    for(int i=0;i<=n;i++)for(int j=0;j<=n;j++)for(int k=0;k<=n;k++)
        out[j][i]=out[j][i]+q[i][k]*p[k][j];
    return out;
}
long leaves=0;
int maxdepth=0;
void positive(const Patch& p,int depth=0) {
    bool pass=true;
    for(auto& row:p)for(auto& x:row)pass&=x.sign()==1;
    if(pass){leaves++;maxdepth=max(maxdepth,depth);return;}
    assert(depth<50);
    Patch left{},right{};
    for(int j=0;j<=n;j++){
        Line line=p[j];
        for(int i=0;i<=n;i++){
            left[i][j]=line[0];right[n-i][j]=line[n-i];
            for(int k=0;k<n-i;k++)line[k]=(line[k]+line[k+1])*rat(1,2);
        }
    }
    // Both patches are transposed, so successive cuts alternate coordinates.
    positive(left,depth+1);positive(right,depth+1);
}
