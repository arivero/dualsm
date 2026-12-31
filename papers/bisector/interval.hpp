#pragma once
// Shared fixed-point enclosures for the current and quintic certificates.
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
