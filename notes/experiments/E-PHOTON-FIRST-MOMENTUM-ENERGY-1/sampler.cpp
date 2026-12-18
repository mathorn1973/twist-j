// Periodic Z5 Born gauge ensemble, original magnetic sine at the first spatial momentum.
// Build with c++ -O3 -std=c++17 sampler.cpp -lgmpxx -lgmp -o sampler (GMP headers required).
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdint>
#include <iomanip>
#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Complex = std::complex<double>;
using Wide = __int128_t;
using i64 = std::int64_t;
using u64 = std::uint64_t;
constexpr u64 cells = u64(1) << 44;
constexpr std::array<std::array<int, 2>, 6> axes{{
    {{0,1}}, {{0,2}}, {{0,3}}, {{1,2}}, {{1,3}}, {{2,3}}
}};
int mod5(int x) { return (x+15)%5; }
int principal(int x) { return x>2 ? x-5 : x; }

struct Phi {
    i64 a,b;  // a + b phi
};
Phi operator+(Phi x, Phi y) {return {x.a+y.a,x.b+y.b};}
Phi operator*(Phi x, Phi y) {
    return {x.a*y.a+x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};
}
const std::array<Phi,5> weight{{{4,0},{1,1},{2,-1},{2,-1},{1,1}}};
int sign(Wide a, Wide b) {
    // sign of 2(a+b phi)=(2a+b)+b sqrt(5).
    Wide p=2*a+b;
    if(p==0 && b==0) return 0;
    if(p>=0 && b>=0) return 1;
    if(p<=0 && b<=0) return -1;
    // All inputs here have <= 60 bits. Keep the bound executable.
    constexpr Wide cap=Wide(1)<<60;
    if(p>cap || p< -cap || b>cap || b< -cap)
        throw std::runtime_error("STOP exact threshold range");
    Wide d=p*p-5*b*b;
    return ((d>0)-(d<0))*((p>0)?1:-1);
}
struct Boundary {u64 floor; bool exact;};
Boundary threshold(Phi c, Phi t) {
    auto residual=[&](u64 j) {
        return sign(Wide(cells)*c.a-Wide(j)*t.a, Wide(cells)*c.b-Wide(j)*t.b);
    };
    // Integer bisection avoids cancellation in the strongly suppressed categories.
    u64 lo=0,hi=cells;
    while(hi-lo>1) {
        u64 mid=(lo+hi)/2;
        if(residual(mid)>=0) lo=mid;
        else hi=mid;
    }
    return {lo,residual(lo)==0};
}
struct Cdf {
    std::array<u64,4> cut{};
    std::array<bool,4> exact{};
};
int refine_local(int key,u64 prefix,std::mt19937_64 &rng);
struct Kernel {
    std::vector<Cdf> table=std::vector<Cdf>(15625);
    Kernel() {
        // W is even, so W(F+incidence*d)=W(incidence*F+d).
        for(int key=0;key<15625;++key){
            std::array<Phi,5> mass{};
            Phi total{0,0};
            for(int d=0;d<5;++d){
                Phi m{1,0}; int r=key;
                for(int i=0;i<6;++i){m=m*weight[(r%5+d)%5];r/=5;}
                mass[d]=m; total=total+m;
            }
            Phi sum{0,0};
            for(int d=0;d<4;++d){
                sum=sum+mass[d];
                Boundary edge=threshold(sum,total);
                table[key].cut[d]=edge.floor;table[key].exact[d]=edge.exact;
            }
        }
    }
    int draw(int key,std::mt19937_64 &rng) const {
        u64 j=rng()>>20;
        const auto &cdf=table[key];
        for(int i=0;i<4;++i){
            if(j<cdf.cut[i]) return i;
            if(j==cdf.cut[i] && !cdf.exact[i])
                return refine_local(key,j,rng);
        }
        return 4;
    }
};
struct BigPhi {mpz_class a,b;};
BigPhi add(const BigPhi &x,const BigPhi &y){return {x.a+y.a,x.b+y.b};}
BigPhi mul(const BigPhi &x,const BigPhi &y){
    return {x.a*y.a+x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};
}
int bigsign(const mpz_class &a,const mpz_class &b){
    mpz_class twice=2*a+b;
    int p=sgn(twice),q=sgn(b);
    if(!p)return q;
    if(!q || p==q)return p;
    mpz_class delta=twice*twice-5*b*b;
    return p*sgn(delta);
}
BigPhi orbit_mass(const std::array<int,5> &count){
    // 1+phi=phi^2, 2-phi=phi^(-2), so the column products need only one
    // integer shift and one power of a unit. Preserve both real embeddings.
    int exponent=2*(count[1]+count[4]-count[2]-count[3]);
    BigPhi base=exponent<0?BigPhi{-1,1}:BigPhi{0,1};
    BigPhi ret{1,0};
    for(int k=std::abs(exponent);k>0;k/=2){
        if(k%2) ret=mul(ret,base);
        if(k>1)base=mul(base,base);
    }
    ret.a<<=2*count[0];ret.b<<=2*count[0];return ret;
}
int exact_draw(const std::array<BigPhi,5> &mass,std::mt19937_64 &rng,
               mpz_class prefix=0,mpz_class scale=1){
    std::array<BigPhi,4> cum;
    BigPhi total{0,0};
    for(int d=0;d<5;++d){
        total=add(total,mass[d]);if(d<4)cum[d]=total;
    }
    for(int attempt=0;attempt<16;++attempt){
        prefix=(prefix<<32)+static_cast<unsigned long>(rng()>>32);
        scale<<=32;
        bool retry=false;
        for(int d=0;d<4;++d){
            mpz_class a=scale*cum[d].a-prefix*total.a;
            mpz_class b=scale*cum[d].b-prefix*total.b;
            if(bigsign(a-total.a,b-total.b)>=0)return d;
            if(bigsign(a,b)>0){retry=true;break;}
        }
        if(!retry)return 4;
    }
    throw std::runtime_error("STOP unresolved exact categorical");
}
int refine_local(int key,u64 j,std::mt19937_64 &rng){
    std::array<BigPhi,5> mass;
    for(int d=0;d<5;++d){
        std::array<int,5> count{};
        for(int i=0,r=key;i<6;++i,r/=5)++count[(r%5+d)%5];
        mass[d]=orbit_mass(count);
    }
    mpz_class prefix=static_cast<unsigned long>(j>>32);
    prefix=(prefix<<32)+static_cast<unsigned long>(j&0xffffffffu);
    return exact_draw(mass,rng,prefix,mpz_class(1)<<44);
}
struct Geometry {
    int L,T,V;
    std::array<int,4> len,step;
    std::vector<std::array<int,4>> coord,plus,minus;
    // First three entries have positive incidence, last three negative.
    std::vector<std::array<int,6>> incident;
    std::array<std::vector<std::vector<int>>,6> columns;
    Geometry(int space,int time):L(space),T(time),V(L*L*L*T),
        len{L,L,L,T},step{1,L,L*L,L*L*L},coord(V),plus(V),minus(V),incident(4*V){
        for(int x=0;x<V;++x) for(int a=0;a<4;++a){
            int u=coord[x][a]=(x/step[a])%len[a];
            plus[x][a]=x+((u==len[a]-1)?1-len[a]:1)*step[a];
            minus[x][a]=x+((u==0)?len[a]-1:-1)*step[a];
        }
        for(int p=0;p<6;++p){
            auto [i,j]=axes[p];columns[p].resize(len[i]*len[j]);
            for(int x=0;x<V;++x)columns[p][coord[x][i]+len[i]*coord[x][j]].push_back(x);
        }
        for(int x=0;x<V;++x) for(int a=0;a<4;++a){
            int n=0;
            for(int p=0;p<6;++p){
                int i=axes[p][0],j=axes[p][1]; if(a!=i && a!=j)continue;
                int local=6*x+p;
                int prev=6*minus[x][(a==i)?j:i]+p;
                incident[4*x+a][n]=(a==i)?local:prev;
                incident[4*x+a][n+3]=(a==i)?prev:local;
                ++n;
            }
        }
    }
};
struct Lattice {
    Geometry g;
    Kernel kernel;
    std::mt19937_64 rng;
    std::vector<unsigned char> A,F;
    std::array<double,5> cosine{},sine{},tangent{};
    std::vector<Complex> wave;
    int bounded(int n){
        u64 m=static_cast<u64>(n),threshold=(u64(0)-m)%m,u;
        do {u=rng();}while(u<threshold);
        return int(u%m);
    }
    int digit(){
        u64 u;
        do {u=rng();} while(u==std::numeric_limits<u64>::max());
        return int(u%5);
    }
    Lattice(int l,int t,u64 seed,const std::string &start):g(l,t),rng(seed),A(4*g.V),F(6*g.V),wave(l){
        if(start=="hot")for(auto &a:A)a=digit();
        for(int x=0;x<g.V;++x)for(int p=0;p<6;++p)F[6*x+p]=curl(x,p);
        if(start=="winding01" || start=="winding03"){
            int pair=(start=="winding01")?0:2;
            int n=int(g.columns[pair].size());
            for(int k=0;k<5;++k) lift(pair,(k*n)/5,0,1);
            audit();
        }
        const double tau=2*std::acos(-1.);
        for(int a=0;a<5;++a){cosine[a]=std::cos(tau*a/5);sine[a]=std::sin(tau*a/5);tangent[a]=std::tan(tau*a/10);}
        for(int n=0;n<l;++n)wave[n]=std::polar(1.,tau*n/l);
    }
    int curl(int x,int p) const {
        auto [i,j]=axes[p];
        return mod5(A[4*x+i]+A[4*g.plus[x][i]+j]-A[4*g.plus[x][j]+i]-A[4*x+j]);
    }
    void audit() const {
        for(int x=0;x<g.V;++x)for(int p=0;p<6;++p)
            if(F[6*x+p]!=curl(x,p))throw std::runtime_error("STOP flux/curl mismatch");
    }
    void lift(int p,int from,int to,int d){
        if(from==to || d==0)return;
        auto [i,j]=axes[p];
        int ni=g.len[i],nj=g.len[j];
        int x=from%ni,y=from/ni;
        // Positive i-step: increase A_j(next). Positive j-step: decrease
        // A_i(next). Interior curls telescope, transverse faces cancel.
        while(x!=to%ni){
            x=(x+1)%ni;
            for(int v:g.columns[p][x+ni*y]) A[4*v+j]=(A[4*v+j]+d)%5;
        }
        while(y!=to/ni){
            y=(y+1)%nj;
            for(int v:g.columns[p][x+ni*y]) A[4*v+i]=(A[4*v+i]+5-d)%5;
        }
        for(int v:g.columns[p][from])F[6*v+p]=(F[6*v+p]+d)%5;
        for(int v:g.columns[p][to])F[6*v+p]=(F[6*v+p]+5-d)%5;
    }
    std::array<BigPhi,5> column_masses(int p,int from,int to)const{
        std::array<int,5> forward{},backward{};
        for(int x:g.columns[p][from])++forward[F[6*x+p]];
        for(int x:g.columns[p][to])++backward[F[6*x+p]];
        std::array<BigPhi,5> mass;
        for(int d=0;d<5;++d){
            std::array<int,5> histogram{};
            for(int f=0;f<5;++f){
                histogram[(f+d)%5]+=forward[f];
                histogram[(f+5-d)%5]+=backward[f];
            }
            mass[d]=orbit_mass(histogram);
        }
        return mass;
    }
    void sweep(){
        for(size_t e=0;e<A.size();++e){
            const auto &f=g.incident[e];
            int key=0;
            for(int i=0;i<3;++i) key=5*key+F[f[i]];
            for(int i=3;i<6;++i) key=5*key+(5-F[f[i]])%5;
            int d=kernel.draw(key,rng);
            if(d==0)continue;
            A[e]=(A[e]+d)%5;
            for(int i=0;i<3;++i) F[f[i]]=(F[f[i]]+d)%5;
            for(int i=3;i<6;++i) F[f[i]]=(F[f[i]]+5-d)%5;
        }
        int p=bounded(6),n=int(g.columns[p].size()),a=bounded(n),b=bounded(n-1);
        if(b>=a)++b;
        lift(p,a,b,exact_draw(column_masses(p,a,b),rng));
        // An independent uniform center shift in each periodic direction preserves every flux.
        for(int a=0;a<4;++a){
            int d=digit();
            if(d==0)continue;
            for(int x=0;x<g.V;++x)if(g.coord[x][a]==0) A[4*x+a]=(A[4*x+a]+d)%5;
        }
    }
    std::array<int,6> signed_flux() const {
        std::array<int,6> ret{};
        for(int p=0;p<6;++p){
            auto [i,j]=axes[p];
            for(int a=0;a<g.len[i];++a)for(int b=0;b<g.len[j];++b){
                int x=a*g.step[i]+b*g.step[j];ret[p]+=principal(F[6*x+p]);
            }
            if(ret[p]%5)throw std::runtime_error("STOP nonintegral fixed-plane flux");
            ret[p]/=5;
        }
        return ret;
    }
    std::vector<double> measure() const {
        const int T=g.T, L=g.L;
        int lags=1+T/2;
        std::vector<double> out(11+3*lags+6);
        std::array<std::vector<Complex>,6> modes,second;
        for(auto &m:modes)m.assign(T,0.);
        for(auto &m:second)m.assign(T,0.);
        std::array<std::vector<int>,6> winding;
        for(int p=0;p<6;++p)winding[p].assign(g.V/(g.len[axes[p][0]]*g.len[axes[p][1]]),0);
        std::array<Complex,4> hol{};
        for(int x=0;x<g.V;++x){
            const auto &u=g.coord[x];
            for(int p=0;p<6;++p){
                auto [i,j]=axes[p];
                int f=F[6*x+p];out[0]+=cosine[f];
                int id=0;
                for(int a=0;a<4;++a)if(a!=i && a!=j) id=id*g.len[a]+u[a];
                winding[p][id]+=principal(f);
                if(j<3){
                    // Modes 2*i and 2*i+1 correspond to j in sorted order excluding i.
                    int slot_i=2*i+j-1,slot_j=2*j+i;
                    modes[slot_i][u[3]]+=wave[u[i]]*sine[f];
                    modes[slot_j][u[3]]-=wave[u[j]]*sine[f];
                    second[slot_i][u[3]]+=wave[u[i]]*tangent[f];
                    second[slot_j][u[3]]-=wave[u[j]]*tangent[f];
                }
            }
            for(int a=0;a<4;++a) if(u[a]==0){
                int s=0,y=x;
                for(int k=0;k<g.len[a];++k){s+=A[4*y+a];y=g.plus[y][a];}
                hol[a]+=Complex(cosine[s%5],sine[s%5]);
            }
        }
        out[0]/=6.*g.V;
        for(int a=0;a<4;++a)out[1+a]=std::abs(hol[a])*g.len[a]/g.V;
        for(int p=0;p<6;++p){
            for(int w:winding[p]){
                if(w%5!=0)throw std::runtime_error("STOP nonintegral plane winding");
                double n=w/5;out[5+p]+=n*n;out[11+3*lags+p]+=n;
            }
            out[5+p]/=winding[p].size();out[11+3*lags+p]/=winding[p].size();
        }
        for(int d=0;d<=T/2;++d){
            double c=0,x=0,b=0;
            for(int k=0;k<6;++k)for(int t=0;t<T;++t){
                int later=(t+d)%T;
                c+=std::real(std::conj(modes[k][t])*modes[k][later]);
                b+=std::real(std::conj(second[k][t])*second[k][later]);
                x+=std::real(std::conj(modes[k][t])*second[k][later]
                            +std::conj(second[k][t])*modes[k][later])/2;
            }
            double norm=6.*T*L*L*L;
            out[11+d]=c/norm;out[11+lags+d]=x/norm;out[11+2*lags+d]=b/norm;
        }
        return out;
    }
};
void selftest(){
    // Exact continuation retains the 44-bit prefix (first and last cells).
    std::mt19937_64 test_rng(456);
    if(refine_local(7331,0,test_rng)!=0 || refine_local(7331,cells-1,test_rng)!=4)
        throw std::runtime_error("selftest: exact local prefix refinement");
    // A transverse plane pattern with known Fourier power at every time lag.
    const int L=3,T=7;
    Lattice lat(L,T,92841,"cold");
    const std::array<int,T> h{0,1,1,2,4,3,0};
    for(int x=0;x<lat.g.V;++x)
        if(lat.g.coord[x][0]==0) lat.A[4*x+1]=h[lat.g.coord[x][3]];
    for(int x=0;x<lat.g.V;++x)for(int p=0;p<6;++p)lat.F[6*x+p]=lat.curl(x,p);
    auto obs=lat.measure();
    for(int d=0;d<=T/2;++d){
        double e11=0.,e12=0.,e22=0.;
        for(int t=0;t<T;++t){
            int u=h[t],v=h[(t+d)%T];
            e11+=lat.sine[u]*lat.sine[v];
            e12+=(lat.sine[u]*lat.tangent[v]+lat.tangent[u]*lat.sine[v])/2;
            e22+=lat.tangent[u]*lat.tangent[v];
        }
        int n=1+T/2;
        double factor=2.*L*std::pow(std::sin(std::acos(-1.)/L),2)/(3*T);
        if(std::abs(obs[11+d]-e11*factor)>2e-13 ||
           std::abs(obs[11+n+d]-e12*factor)>2e-13 ||
           std::abs(obs[11+2*n+d]-e22*factor)>2e-13)
            throw std::runtime_error("selftest: Fourier Gram normalization or lag");
    }
    for(int p=0;p<6;++p) if(obs[5+p]!=(p==4?double(L):0.))
        throw std::runtime_error("selftest: plane winding");
    std::vector<int> gauge(lat.g.V);
    for(auto &v:gauge)v=lat.digit();
    for(int x=0;x<lat.g.V;++x)for(int a=0;a<4;++a)
        lat.A[4*x+a]=mod5(lat.A[4*x+a]+gauge[lat.g.plus[x][a]]-gauge[x]);
    lat.audit();
    auto moved=lat.measure();
    for(size_t i=0;i<obs.size();++i) if(std::abs(moved[i]-obs[i])>2e-13)
        throw std::runtime_error("selftest: gauge invariance");
    // Independently recompute relative global Boltzmann factors by modifying a link
    // and evaluating *every* plaquette from the primary links, including the seams.
    for(int a=0;a<4;++a){
        int e=4*(lat.g.V-1)+a,key=0;
        const auto &f=lat.g.incident[e];
        for(int n=0;n<6;++n) key=5*key+mod5((n<3?1:-1)*lat.F[f[n]]);
        int previous=lat.A[e];
        std::array<long double,5> mass{};
        long double sum=0.,cdf=0.;
        for(int d=0;d<5;++d){
            lat.A[e]=(previous+d)%5;long double w=1.;
            for(int x=0;x<lat.g.V;++x)for(int p=0;p<6;++p){
                int old=lat.F[6*x+p],now=lat.curl(x,p);
                if(old!=now) w*=(1+lat.cosine[now])/(1+lat.cosine[old]);
            }
            mass[d]=w;sum+=w;
        }
        lat.A[e]=previous;
        for(int d=0;d<4;++d){
            cdf+=mass[d]/sum;
            if(std::abs(cdf-static_cast<long double>(lat.kernel.table[key].cut[d])/cells)>7e-14L)
                throw std::runtime_error("selftest: global/local conditional");
        }
    }
    // Independent products directly over changed global fluxes, at every point
    // of a five-state seam-crossing orbit, in all six orientations.
    for(int p=0;p<6;++p){
        int first=int(lat.g.columns[p].size())-1,last=0;
        auto masses=lat.column_masses(p,first,last);
        for(int d=0;d<5;++d){
            auto initial=lat.F;lat.lift(p,first,last,d);lat.audit();
            BigPhi num{1,0},den{1,0};
            for(size_t k=0;k<initial.size();++k)if(initial[k]!=lat.F[k]){
                auto a=weight[lat.F[k]],b=weight[initial[k]];
                num=mul(num,{long(a.a),long(a.b)});den=mul(den,{long(b.a),long(b.b)});
            }
            BigPhi lhs=mul(masses[d],den),rhs=mul(masses[0],num);
            if(lhs.a!=rhs.a || lhs.b!=rhs.b)throw std::runtime_error("selftest: orbit/global weight");
            lat.lift(p,first,last,(5-d)%5);lat.audit();
        }
    }
    for(int p:{0,2}){
        Lattice wound(L,T,9098,p==0?"winding01":"winding03");
        auto flux=wound.signed_flux();
        auto wound_obs=wound.measure();
        for(int q=0;q<6;++q)if(flux[q]!=(p==q?1:0) || wound_obs[11+3*(1+T/2)+q]!=(p==q?1.:0.))
            throw std::runtime_error("selftest: winding start");
    }
    lat.sweep();lat.audit();
    std::cout<<"PASS Fourier Gram lags, gauge invariance, local and column conditionals, winding starts, cached curl\n";
}
int positive(const char *s,int lower,int upper){
    size_t n=0;long long v=std::stoll(s,&n);
    if(s[n]!='\0'||v<lower||v>upper)throw std::runtime_error("integer argument outside bounds");
    return int(v);
}
} // namespace

int main(int argc,char **argv) {
    try {
        if(argc==2 && std::string(argv[1])=="--selftest"){selftest();return 0;}
        if(argc!=9)throw std::runtime_error("usage: sampler L T cold|hot|winding01|winding03 seed burn blocks per_block stride");
        int L=positive(argv[1],2,24),T=positive(argv[2],4,128);
        if(L*L*L*T>150000)throw std::runtime_error("geometry exceeds fixed memory cap");
        std::string start=argv[3];
        if(start!="hot" && start!="cold" && start!="winding01" && start!="winding03")throw std::runtime_error("unknown start");
        size_t end=0;u64 seed=std::stoull(argv[4],&end);
        if(argv[4][0]=='-'||argv[4][end]!='\0')throw std::runtime_error("invalid seed");
        int burn=positive(argv[5],0,10000000),blocks=positive(argv[6],1,1000000);
        int batch=positive(argv[7],1,1000000),stride=positive(argv[8],1,10000);
        Lattice lattice(L,T,seed,start);
        for(int i=0;i<burn;++i)lattice.sweep();
        std::cout<<"block\tplaquette\tpoly0\tpoly1\tpoly2\tpoly3"
                   "\twind01\twind02\twind03\twind12\twind13\twind23";
        for(char sensor:{'C','X','B'})for(int d=0;d<=T/2;++d)std::cout<<'\t'<<sensor<<d;
        for(const char* label:{"global","flux","moves"})for(auto [i,j]:axes)std::cout<<'\t'<<label<<i<<j;
        auto previous=lattice.signed_flux();
        std::cout<<'\n'<<std::setprecision(17);
        for(int b=0;b<blocks;++b){
            std::vector<double> sums(11+3*(1+T/2)+6,0.);
            std::array<i64,6> fluxsum{},moves{};
            for(int k=0;k<batch;++k){
                for(int i=0;i<stride;++i)lattice.sweep();
                auto obs=lattice.measure();
                auto flux=lattice.signed_flux();
                for(int p=0;p<6;++p){
                    fluxsum[p]+=flux[p];moves[p]+=(flux[p]!=previous[p]);
                }
                previous=flux;
                for(size_t i=0;i<sums.size();++i)sums[i]+=obs[i];
            }
            lattice.audit();
            std::cout<<b;
            for(double x:sums)std::cout<<'\t'<<x/batch;
            for(auto f:fluxsum)std::cout<<'\t'<<double(f)/batch;
            for(auto n:moves)std::cout<<'\t'<<n;
            std::cout<<std::endl;
        }
    } catch(const std::exception &e){std::cerr<<e.what()<<'\n';return 2;}
}
