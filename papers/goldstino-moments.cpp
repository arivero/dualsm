// Exact finite calculations for GOLDSTINO-CALIBRATION and CHARGED-EDGE.
// c++ -std=c++17 -O2 goldstino-moments.cpp -lgmpxx -lgmp -o moments
// ./moments
// The integral definition is unnormalized, so the integral of 1 is 1/12.
#include <gmpxx.h>
#include <array>
#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>
#include <utility>
using Q = mpq_class;
using Z = mpz_class;
using VertexPowers = std::array<int,4>;
using Powers = std::array<int,6>;
using Polynomial = std::map<Powers,Q>;

Q ratio(long a, long b) {
    Q x(a,b);
    x.canonicalize();
    return x;
}

void check(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

Z factorial(unsigned long n) {
    Z result;
    mpz_fac_ui(result.get_mpz_t(), n);
    return result;
}

// Edges in complementary pairs 12|34, 13|24, 14|23.
constexpr int edge[6][2] = {{0,1},{2,3},{0,2},{1,3},{0,3},{1,2}};

// Gaussian spinor integration. Expand prod(r_i-r_j)^m_ij, retaining
// the signs until terms with identical exponents have been collected.
Q integral(Powers m) {
    static std::map<Powers,Q> cache;
    if (auto it=cache.find(m); it!=cache.end()) return it->second;
    int n = 0;
    VertexPowers d{};
    std::map<VertexPowers,Z> terms{{{},1}};
    for (int e=0; e<6; ++e) {
        const auto [i,j] = edge[e];
        n += m[e];
        d[i] += m[e];
        d[j] += m[e];
        for (int k=0; k<m[e]; ++k) {
            std::map<VertexPowers,Z> next;
            for (const auto& [p,c] : terms) {
                auto a=p, b=p;
                ++a[i];
                ++b[j];
                next[a] += c;
                next[b] -= c;
            }
            terms.swap(next);
        }
    }
    Z sum=0;
    for (const auto& [p,c] : terms) {
        Z x=c*c;
        for (int i=0; i<4; ++i) x *= factorial(p[i])*factorial(d[i]-p[i]);
        sum += x;
    }
    Q result(sum, factorial(n+2)*factorial(n+3));
    result.canonicalize();
    return cache[m]=result;
}

Polynomial operator+(Polynomial a, const Polynomial& b) {
    for (const auto& [m,c] : b) a[m]+=c;
    return a;
}
Polynomial operator-(Polynomial a, const Polynomial& b) {
    for (const auto& [m,c] : b) a[m]-=c;
    return a;
}
Polynomial operator*(const Polynomial& a, const Polynomial& b) {
    Polynomial result;
    for (const auto& [p,u] : a) for (const auto& [q,v] : b) {
        Powers m{};
        for (int i=0; i<6; ++i) m[i]=p[i]+q[i];
        result[m]+=u*v;
    }
    return result;
}
Polynomial scale(Polynomial a, Q b) {
    for (auto& entry : a) entry.second *= b;
    return a;
}
Q integrate(const Polynomial& a) {
    Q result=0;
    for (const auto& [m,c] : a) if (c!=0) result+=c*integral(m);
    return result;
}

void angular() {
    Polynomial t[3],w[3],g[5],moment[6];
    for (int i=0; i<6; ++i) {
        Powers p{};
        for (int k=0; k<=5; ++k) {
            p[i]=k;
            moment[k][p]+=ratio(1,6);
        }
    }
    for (int i=0; i<3; ++i) {
        Powers p{},q{};
        p[2*i]=1;
        q[2*i+1]=1;
        Polynomial x{{p,1}}, y{{q,1}};
        t[i]=x+y;
        w[i]=x*y;
        g[0]=g[0]+scale(w[i],ratio(1,3));
        g[1]=g[1]+scale(w[i]*t[i],ratio(1,6));
        g[2]=g[2]+scale(w[i]*t[i]*t[i],ratio(1,12));
        g[3]=g[3]+scale(w[i]*(x-y)*(x-y),ratio(1,12));
    }
    for (int i=0; i<3; ++i)
        g[4]=g[4]+w[i]*(t[i]-t[(i+1)%3])*(t[i]-t[(i+2)%3]);

    const long full[] = {175317,-1801704,4575942,-293838,-114688};
    const long four[] = {5685,-57576,143878,-23054,0};
    const long pair5[] = {-313,0,-154980,1411200,-3534300,2665872};
    const long pair4[] = {503,0,-26460,63168,-47124,0};
    check(integral({})==ratio(1,12), "phase volume");
    std::cout << "Gram columns multiplied by 50295168000\n";
    for (int j=0; j<5; ++j) {
        Q p=0, s=0;
        for (int i=0; i<5; ++i) {
            Q entry=integrate(g[i]*g[j]);
            std::cout << entry*Z("50295168000") << (i==4?'\n':'\t');
            p+=full[i]*entry;
            s+=four[i]*entry;
        }
        p*=ratio(41912640,2977);
        s*=ratio(1047816000,8089);
        check(p==Q(j==2), "five-component projection");
        check(ratio(8089,229376)*(s-p)==Q(j==4), "all-chiral test");
    }
    std::cout << "Pair moments in orders 0,1,2,3,4,5 by template\n";
    for (int j=0; j<5; ++j) {
        Q a=0, b=0;
        for (int k=0; k<=5; ++k) {
            Q entry=integrate(moment[k]*g[j]);
            std::cout << entry << (k==5?'\n':'\t');
            a+=pair5[k]*entry;
            b+=pair4[k]*entry;
        }
        check(15120*a==Q(j==2), "pair quintic");
        check(162000*b==(j==4?ratio(408,7):Q(j==2)), "pair quartic");
    }
}

// F_n(s)=H_n(sqrt(s))/s. Enclose its value and first derivative
// with positive series truncation at k=128, as in CHARGED-EDGE section 7.
Q coefficient(int i, long k) {
    long n=2*k;
    if (i==1) return ratio(4,(n-1)*n*(n+1));
    if (i==2) return ratio(12,n*(n+2)*(n+3));
    return ratio(24,(n+3)*(n+4)*(n+5));
}

std::pair<Q,Q> evaluate(int i, const Q& s) {
    Q value=0, derivative=0;
    for (int k=128; k>=1; --k) {
        derivative=s*derivative+value;
        value=s*value+coefficient(i,k);
    }
    return {value,derivative};
}

void monotonicity() {
    int index=-1;
    Q minimum=0;
    for (int j=0; j<64; ++j) {
        const Q l=ratio(j,64), r=ratio(j+1,64);
        Q p=1;
        for (int n=0; n<127; ++n) p*=r;
        const Q u=3*p*r/(2*128*128), v=3*p/128;
        const Q lower=evaluate(1,l).second/(evaluate(1,r).first+u)
                     +evaluate(3,l).second/(evaluate(3,r).first+u)
                     -2*(evaluate(2,r).second+v)/evaluate(2,l).first;
        check(lower>ratio(313,10000), "logarithmic derivative bound");
        if (index<0 || lower<minimum) {
            index=j;
            minimum=lower;
        }
    }
    check(index==63,"minimum location");
    std::cout << "Minimum lower bound at interval " << index << ": "
              << std::setprecision(12) << minimum.get_d() << '\n';
}

int main() {
    angular();
    monotonicity();
}
