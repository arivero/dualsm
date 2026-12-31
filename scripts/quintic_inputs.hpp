#pragma once
// Rounded central quark inputs shared by the two phase tests.
#include "../papers/bisector/interval.hpp"

using Mat = array<array<C,3>,3>;
const I d=rat(52,60000), s=rat(103,6000);
const V up{rat(276,50200000), rat(1390,502000), I(1)}, down{d,s,I(1)};
Mat ckm() {
    I x=rat(22702,100000),y=rat(3823,100000),z=rat(337,100000),p=rat(1139,1000);
    I u=trig(x,1),v=trig(y,1),w=trig(z,1);
    I a=trig(x,0),b=trig(y,0),c=trig(z,0);
    C h(trig(p,0),trig(p,1));
    return Mat{{
        {C(a*c),C(u*c),h.conj()*w},
        {C(-u*b)-h*(a*v*w),C(a*b)-h*(u*v*w),C(v*c)},
        {C(u*v)-h*(a*b*w),C(-a*v)-h*(u*b*w),C(b*c)}
    }};
}

Mat gram(const Mat& m) {
    Mat out{};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
        out[i][j]=out[i][j]+m[k][i].conj()*m[k][j];
    return out;
}

C phase(I x,int sign) {
    I den=(I(1)+sq(x))*sign;
    return {(I(1)-sq(x))/den,I(2)*x/den};
}
