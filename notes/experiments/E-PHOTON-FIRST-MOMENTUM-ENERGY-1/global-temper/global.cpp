// Whole-volume Born-to-softer-action replica exchange; compile without fast-math.
// Depends on the unchanged E-PHOTON-FIRST-MOMENTUM-ENERGY-1/sampler.cpp.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main previous_sampler_entry
#include "sampler.cpp"
#undef main
#pragma GCC diagnostic pop
#include <mpfr.h>
#include <sys/resource.h>
#include <numeric>
#include <map>

namespace {
void rss_check(){
    struct rusage ru{};
    if(getrusage(RUSAGE_SELF,&ru))throw std::runtime_error("RSS unavailable");
    i64 n=ru.ru_maxrss;
#ifndef __APPLE__
    n*=1024;
#endif
    if(n>i64(2)*1024*1024*1024)throw std::runtime_error("RSS cap 2 GiB");
}
constexpr int bins=4096;
constexpr unsigned logbits=40;
int cls(int f){return f>2?5-f:f;}
u64 mixed(u64 z){
    z+=0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);
}
BigPhi pw(BigPhi x,int n){
    BigPhi y{1,0};
    while(n){if(n&1)y=mul(x,y);n>>=1;if(n)x=mul(x,x);}
    return y;
}
struct Catalogue {
    // Six signed old fluxes suffice for the local increment law. Sort them once.
    std::array<unsigned char,15625> id{};
    std::vector<std::array<int,6>> digits;
    std::vector<std::array<std::array<int,2>,5>> change;
    Catalogue(){
        std::map<int,int> seen;
        for(int key=0;key<15625;++key){
            std::array<int,6> d{};
            int n=key;
            for(auto &v:d){v=n%5;n/=5;}
            std::sort(d.begin(),d.end());
            n=0;for(auto v:d)n=5*n+v;
            auto entry=seen.emplace(n,int(digits.size()));
            if(entry.second){
                digits.push_back(d);std::array<std::array<int,2>,5> delta{};
                for(int j=0;j<5;++j)for(int f:d){
                    int old=cls(f),fresh=cls((f+j)%5);
                    if(old) --delta[j][old-1];
                    if(fresh) ++delta[j][fresh-1];
                }
                change.push_back(delta);
            }
            id[key]=(unsigned char)entry.first->second;
        }
        if(digits.size()!=210)throw std::runtime_error("bad environment catalogue");
    }
};
struct Bath{
    int denominator,soft;
    std::array<BigPhi,5> w;
    std::array<long double,5> numerical{};
    std::vector<Cdf> tab;
    Bath(int n,int j,const Catalogue &c):denominator(n),soft(j),tab(c.digits.size()){
        const long double phi=(1+std::sqrt(5.L))/2;
        for(int f=0;f<5;++f){
            w[f]={long((n-j)*weight[f].a+4*j),long((n-j)*weight[f].b)};
            numerical[f]=(n-j)*(weight[f].a+phi*weight[f].b)+4*j;
        }
        for(size_t id=0;id<c.digits.size();++id){
            std::array<long double,5> numeric{};
            auto m=masses(c.digits[id],&numeric);
            BigPhi sum{0,0},total{0,0};long double ns=0,nt=0;
            for(int d=0;d<5;++d){total=add(total,m[d]);nt+=numeric[d];}
            for(int d=0;d<4;++d){
                sum=add(sum,m[d]);ns+=numeric[d];
                unsigned long x=static_cast<unsigned long>(cells*ns/nt);
                auto at=[&](unsigned long v){
                    return bigsign((sum.a<<44)-total.a*v,(sum.b<<44)-total.b*v);
                };
                while(at(x)<0)--x;
                while(at(x+1)>=0)++x;
                tab[id].cut[d]=x;tab[id].exact[d]=(at(x)==0);
            }
        }
    }
    std::array<BigPhi,5> masses(const std::array<int,6> &digits,std::array<long double,5>* approx=nullptr)const{
        std::array<BigPhi,5> mass;
        for(int d=0;d<5;++d){
            BigPhi x{1,0};long double y=1;
            for(int f:digits){int k=(f+d)%5;x=mul(x,w[k]);if(approx)y*=numerical[k];}
            mass[d]=x;if(approx)(*approx)[d]=y;
        }
        return mass;
    }
    int draw(int id,const Catalogue &cat,std::mt19937_64 &rng)const{
        u64 v=rng()>>20;
        for(int d=0;d<4;++d){
            if(v<tab[id].cut[d])return d;
            if(v==tab[id].cut[d]&&!tab[id].exact[d])
                return exact_draw(masses(cat.digits[id]),rng,mpz_class((unsigned long)v),mpz_class(1)<<44);
        }
        return 4;
    }
};
// Return a rigorous integer interval for log(W) times 2^40, rounded outwards.
using Bounds=std::array<i64,2>;
Bounds log_weight(const BigPhi &w){
    Bounds b{};
    for(int k=0;k<2;++k){
        mpfr_rnd_t dir=k?MPFR_RNDU:MPFR_RNDD;
        mpfr_rnd_t sqrt_dir=sgn(w.b)<0?(k?MPFR_RNDD:MPFR_RNDU):dir;
        mpfr_t x;mpfr_init2(x,160);
        // W=(2a+b+b sqrt5)/2.
        mpfr_sqrt_ui(x,5,sqrt_dir);
        mpfr_mul_z(x,x,w.b.get_mpz_t(),dir);
        mpz_class c=2*w.a+w.b;
        mpfr_add_z(x,x,c.get_mpz_t(),dir);
        mpfr_div_2ui(x,x,1,dir);
        mpfr_log(x,x,dir);mpfr_mul_2ui(x,x,logbits,dir);
        b[k]=mpfr_get_si(x,dir);mpfr_clear(x);
    }
    return b;
}
struct SwapLog {
    std::array<Bounds,bins> logu{};
    std::vector<std::array<Bounds,2>> coeff;
    explicit SwapLog(const std::vector<Bath> &bath){
        for(int i=0;i<bins;++i){
            for(int k=0;k<2;++k){
                if(i+k==0){logu[i][k]=std::numeric_limits<i64>::min();continue;}
                mpfr_t x;mpfr_init2(x,128);auto dir=k?MPFR_RNDU:MPFR_RNDD;
                mpfr_set_ui(x,i+k,dir);mpfr_div_ui(x,x,bins,dir);
                mpfr_log(x,x,dir);mpfr_mul_2ui(x,x,logbits,dir);logu[i][k]=mpfr_get_si(x,dir);mpfr_clear(x);
            }
        }
        for(size_t j=0;j+1<bath.size();++j){
            std::array<Bounds,2> edge{};
            for(int c=1;c<=2;++c){
                auto old=log_weight(bath[j].w[c]),next=log_weight(bath[j+1].w[c]);
                edge[c-1]={next[0]-old[1],next[1]-old[0]};
            }
            coeff.push_back(edge);
        }
    }
    bool accept(int e,const std::array<int,2>& a,const std::array<int,2>& b,
                const std::vector<Bath>& bath,std::mt19937_64 &rng)const{
        int coin=int(rng()>>52);
        Wide lo=0,hi=0;
        for(int k=0;k<2;++k){
            int n=a[k]-b[k];
            lo+=Wide(n)*coeff[e][k][n<0];hi+=Wide(n)*coeff[e][k][n>=0];
        }
        if(lo>=logu[coin][1])return true;
        if(coin&&hi<=logu[coin][0])return false;
        BigPhi num{1,0},den{1,0};
        for(int k=0;k<2;++k){
            int n=a[k]-b[k];
            if(n==0)continue;
            BigPhi old=pw(bath[e].w[k+1],std::abs(n)),next=pw(bath[e+1].w[k+1],std::abs(n));
            num=mul(num,n>0?next:old);den=mul(den,n>0?old:next);
        }
        BigPhi rest{den.a-num.a,den.b-num.b};
        if(bigsign(rest.a,rest.b)<=0)return true;
        return exact_draw({num,rest,{0,0},{0,0},{0,0}},rng,mpz_class(coin),mpz_class(bins))==0;
    }
};
struct State{
    std::vector<unsigned char>A,F;
    std::array<int,2> hist{};
    std::mt19937_64 rng;
    State(Lattice &scratch,const std::string &start,u64 seed):rng(seed){
        std::fill(scratch.A.begin(),scratch.A.end(),0);
        if(start=="hot")for(auto &v:scratch.A){
            u64 x;do{x=rng();}while(x==std::numeric_limits<u64>::max());v=x%5;
        }
        for(int x=0;x<scratch.g.V;++x)for(int p=0;p<6;++p)scratch.F[6*x+p]=scratch.curl(x,p);
        if(start=="winding01"||start=="winding03"){
            int p=start=="winding01"?0:2;
            int n=int(scratch.g.columns[p].size());
            for(int k=0;k<5;++k)scratch.lift(p,k*n/5,0,1);
        }
        A=scratch.A;F=scratch.F;hist=counts();
    }
    std::array<int,2> counts()const{
        std::array<int,2> ret{};
        for(auto f:F){int c=cls(f);if(c)++ret[c-1];}
        return ret;
    }
    void update(int begin,int end,const Geometry &g,const Catalogue &cat,const Bath &bath){
        for(int e=begin;e<end;++e){
            const auto &f=g.incident[e];
            int key=0;
            for(int k=0;k<3;++k)key=5*key+F[f[k]];
            for(int k=3;k<6;++k)key=5*key+(5-F[f[k]])%5;
            int id=cat.id[key],d=bath.draw(id,cat,rng);
            if(!d)continue;
            A[e]=(A[e]+d)%5;
            for(int k=0;k<3;++k)F[f[k]]=(F[f[k]]+d)%5;
            for(int k=3;k<6;++k)F[f[k]]=(F[f[k]]+5-d)%5;
            hist[0]+=cat.change[id][d][0];hist[1]+=cat.change[id][d][1];
        }
    }
    std::array<int,6> sector(const Geometry &g,int* spatial=nullptr)const{
        std::array<int,6> ret{};
        for(int x=0;x<g.V;++x)for(int p=0;p<6;++p)ret[p]+=principal(F[6*x+p]);
        bool all_low=true,any_high=false;
        for(int p=0;p<6;++p){
            auto [a,b]=axes[p];int den=5*g.V/(g.len[a]*g.len[b]),v=ret[p];
            if(b<3){all_low&=4*std::abs(v)<=den;any_high|=4*std::abs(v)>=3*den;}
            ret[p]=((v<0)?-1:1)*((2*std::abs(v)+den)/(2*den));
        }
        if(spatial)*spatial=all_low?0:(any_high?1:-1);
        return ret;
    }
};
bool zero(const std::array<int,6> &x){return x==std::array<int,6>{};}
struct Chain{
    Lattice scratch;
    Catalogue cat;
    int M,chunks,sweep=0;
    std::vector<Bath> bath;
    std::vector<State> st;
    std::vector<int> lab,hist,accepted,tried,trip_per_label,leave_spatial;
    std::vector<std::array<int,6>> leave;
    std::mt19937_64 rng;
    SwapLog swaps;
    int trips=0,changed=0,removed=0,created=0,spatial_up=0,spatial_down=0;
    static std::vector<Bath> baths(int M,int top,const Catalogue &cat){
        std::vector<Bath> r;r.reserve(M+1);
        // Monotone rational grid: lambda=(top/1000)*s*(3-s)/2, s=j/M.
        for(int j=0;j<=M;++j)r.emplace_back(2000*M*M,top*j*(3*M-j),cat);
        return r;
    }
    Chain(int L,int T,int m,int top,int pieces,const std::string& start,u64 seed):
        scratch(L,T,1,"cold"),M(m),chunks(pieces),bath(baths(M,top,cat)),hist(M+1),accepted(M),
        tried(M),trip_per_label(M+1),leave_spatial(M+1,-1),leave(M+1),rng(mixed(seed)),swaps(bath){
        for(int j=0;j<=M;++j){st.emplace_back(scratch,start,mixed(seed+j+1));lab.push_back(j);}
        hist[0]=1;rss_check();
    }
    State& at(int j){return st[lab[j]];}
    void step(){
        int n=int(scratch.A.size());
        for(int k=0;k<chunks;++k){
            for(int j=0;j<=M;++j)at(j).update(n*k/chunks,n*(k+1)/chunks,scratch.g,cat,bath[j]);
            int parity=(sweep*chunks+k)&1;
            for(int j=parity;j<M;j+=2){
                ++tried[j];
                if(!swaps.accept(j,at(j).hist,at(j+1).hist,bath,rng))continue;
                if(j==0 && hist[lab[0]]==1)leave[lab[0]]=at(0).sector(scratch.g,&leave_spatial[lab[0]]);
                std::swap(lab[j],lab[j+1]);++accepted[j];
                if(j+1==M && hist[lab[M]]==1)hist[lab[M]]=2;
                if(j==0){
                    if(hist[lab[0]]==2){
                        int arrived=-1;auto returned=at(0).sector(scratch.g,&arrived),old=leave[lab[0]];
                        spatial_up+=(leave_spatial[lab[0]]==0&&arrived==1);
                        spatial_down+=(leave_spatial[lab[0]]==1&&arrived==0);
                        ++trips;++trip_per_label[lab[0]];
                        changed+=(returned!=old);removed+=(!zero(old)&&zero(returned));created+=(zero(old)&&!zero(returned));
                    }
                    hist[lab[0]]=1;
                }
            }
        }
        ++sweep;
    }
    void audit(){
        for(auto &s:st){
            if(s.counts()!=s.hist)throw std::runtime_error("plaquette count mismatch");
            scratch.A=s.A;scratch.F=s.F;scratch.audit();
        }rss_check();
    }
    void reset_motion(bool full){
        trips=changed=removed=created=spatial_up=spatial_down=0;
        std::fill(tried.begin(),tried.end(),0);std::fill(accepted.begin(),accepted.end(),0);
        if(full){std::fill(hist.begin(),hist.end(),0);hist[lab[0]]=1;std::fill(trip_per_label.begin(),trip_per_label.end(),0);}
    }
};
void audit_self(){
    selftest();Chain x(3,6,5,180,4,"winding03",91447);
    auto &s=x.at(0);const auto &g=x.scratch.g;
    // Every candidate weight ratio on every rung agrees with primary curl action.
    for(int e:{0,3,4*g.V-1})for(int j=0;j<=x.M;++j){
        x.scratch.A=s.A;int key=0;
        for(int k=0;k<6;++k)key=5*key+mod5((k<3?1:-1)*s.F[g.incident[e][k]]);
        auto mass=x.bath[j].masses(x.cat.digits[x.cat.id[key]]);
        for(int d=0;d<5;++d){
            x.scratch.A[e]=(s.A[e]+d)%5;BigPhi num{1,0},den{1,0};
            for(int v=0;v<g.V;++v)for(int p=0;p<6;++p){
                int f=x.scratch.curl(v,p),old=s.F[6*v+p];if(f==old)continue;
                num=mul(num,x.bath[j].w[f]);den=mul(den,x.bath[j].w[old]);
            }
            auto l=mul(num,mass[0]),r=mul(den,mass[d]);if(l.a!=r.a||l.b!=r.b)throw std::runtime_error("global local ratio");
        }
    }
    for(const std::string start:{"cold","winding01","winding03"}){
        State st(x.scratch,start,41);int h=-1;auto q=st.sector(x.scratch.g,&h);
        if(h!=(start=="winding01")||q[0]!=(start=="winding01")||q[2]!=(start=="winding03"))
            throw std::runtime_error("wrong physical spatial/temporal flux classification");
    }
    // Independent exact Metropolis reference for all adjacent edges, with a
    // fresh identical random stream per comparison. Use counts from two actual
    // curl configurations and synthetic count differences of either sign.
    auto check_edge=[&](int j,std::array<int,2> a,std::array<int,2> b,int trial){
        BigPhi num{1,0},den{1,0};
        for(int f=1;f<=2;++f){
            int n=a[f-1]-b[f-1];
            for(int k=0;k<std::abs(n);++k){
                num=mul(num,x.bath[n>0?j+1:j].w[f]);den=mul(den,x.bath[n>0?j:j+1].w[f]);
            }
        }
        std::mt19937_64 left(mixed(trial)),right(left);
        int bin=int(right()>>52);
        BigPhi rest{den.a-num.a,den.b-num.b};
        bool expected=(bigsign(rest.a,rest.b)<=0 ||
                       exact_draw({num,rest,{0,0},{0,0},{0,0}},right,mpz_class(bin),mpz_class(bins))==0);
        if(expected!=x.swaps.accept(j,a,b,x.bath,left))throw std::runtime_error("exchange reference");
    };
    for(int j=0;j<x.M;++j)for(int n=0;n<150;++n)
        check_edge(j,{n%13,(47*n)%41},{(31*n)%19,(67*n)%47},j*1000+n);
    for(int j=0;j<50;++j)x.step();
    x.audit();
    std::cout<<"PASS whole-volume Gibbs, bounded exchange, primary curl and counts\n";
}
} // namespace
int main(int argc,char **argv){
try{
    if(argc==2 && std::string(argv[1])=="--selftest"){audit_self();return 0;}
    if(argc!=12)throw std::runtime_error("usage: global L T start seed burn blocks samples stride intervals top_permille chunks");
    int L=positive(argv[1],2,16),T=positive(argv[2],4,128);
    std::string start=argv[3];
    if(start!="hot"&&start!="cold"&&start!="winding01"&&start!="winding03")throw std::runtime_error("start");
    std::size_t end=0;u64 seed=std::stoull(argv[4],&end);if(argv[4][0]=='-'||argv[4][end])throw std::runtime_error("seed");
    int warm=positive(argv[5],0,100000),blocks=positive(argv[6],1,4096),batch=positive(argv[7],1,16384);
    int stride=positive(argv[8],1,128),M=positive(argv[9],2,256),top=positive(argv[10],1,1000),chunks=positive(argv[11],1,32);
    if(i64(L)*L*L*T*(M+1)>6000000)throw std::runtime_error("replica geometry cap");
    Chain c(L,T,M,top,chunks,start,seed);
    for(int j=0;j<warm;++j)c.step();c.reset_motion(true);
    std::cout<<"block\tplaquette\tpoly0\tpoly1\tpoly2\tpoly3\twind01\twind02\twind03\twind12\twind13\twind23";
    for(char op:{'C','X','B'})for(int d=0;d<=T/2;++d)std::cout<<'\t'<<op<<d;
    for(const char* label:{"global","global_sq","flux","moves"})for(auto [a,b]:axes)std::cout<<'\t'<<label<<a<<b;
    std::cout<<"\tglobal_norm2\troundtrips\ttrips_changed\ttrips_zero_to_nonzero\ttrips_nonzero_to_zero\tzero_samples\tenter_zero\texit_zero\tlabels_returned\tspatial_low\tspatial_high\tspatial_up\tspatial_down\tspatial_trip_up\tspatial_trip_down\thot_plaquette\thot_occup2";
    for(int j=0;j<M;++j)std::cout<<"\tswap"<<j<<"\ttry"<<j;
    std::cout<<'\n'<<std::setprecision(17);
    c.scratch.A=c.at(0).A;c.scratch.F=c.at(0).F;
    int last_spatial=-1;auto previous=c.scratch.signed_flux();bool was_zero=zero(c.at(0).sector(c.scratch.g,&last_spatial));
    for(int block=0;block<blocks;++block){
        c.reset_motion(false);
        std::vector<double> sum(11+3*(1+T/2)+6);
        std::array<double,6> sq{},fluxsum{};std::array<int,6> moves{};
        double norm=0,hot_p=0,hot2=0;int zeros=0,enter=0,exit=0,low=0,high=0,sup=0,sdn=0;
        for(int sample=0;sample<batch;++sample){
            for(int i=0;i<stride;++i)c.step();
            c.scratch.A=c.at(0).A;c.scratch.F=c.at(0).F;
            auto obs=c.scratch.measure();auto flux=c.scratch.signed_flux();
            for(size_t i=0;i<obs.size();++i)sum[i]+=obs[i];
            for(int p=0;p<6;++p){
                double g=obs[obs.size()-6+p];sq[p]+=g*g;norm+=g*g;fluxsum[p]+=flux[p];moves[p]+=(previous[p]!=flux[p]);
            }
            previous=flux;int spatial=-1;bool now=zero(c.at(0).sector(c.scratch.g,&spatial));
            low+=spatial==0;high+=spatial==1;
            if(spatial>=0){sup+=(last_spatial==0&&spatial==1);sdn+=(last_spatial==1&&spatial==0);last_spatial=spatial;}
            zeros+=now;enter+=(now&&!was_zero);exit+=(!now&&was_zero);was_zero=now;
            double V=6.*c.scratch.g.V;auto h=c.at(M).hist;
            hot_p+=(V-h[0]-h[1]+c.scratch.cosine[1]*h[0]+c.scratch.cosine[2]*h[1])/V;hot2+=h[1]/V;
        }
        c.audit();
        std::cout<<block;for(double s:sum)std::cout<<'\t'<<s/batch;
        for(double x:sq)std::cout<<'\t'<<x/batch;for(double x:fluxsum)std::cout<<'\t'<<x/batch;for(int n:moves)std::cout<<'\t'<<n;
        std::cout<<'\t'<<norm/batch<<'\t'<<c.trips<<'\t'<<c.changed<<'\t'<<c.created<<'\t'<<c.removed
                 <<'\t'<<zeros<<'\t'<<enter<<'\t'<<exit<<'\t'<<std::count_if(c.trip_per_label.begin(),c.trip_per_label.end(),[](int n){return n>0;})
                 <<'\t'<<low<<'\t'<<high<<'\t'<<sup<<'\t'<<sdn<<'\t'<<c.spatial_up<<'\t'<<c.spatial_down<<'\t'<<hot_p/batch<<'\t'<<hot2/batch;
        for(int j=0;j<M;++j)std::cout<<'\t'<<c.accepted[j]<<'\t'<<c.tried[j];std::cout<<std::endl;
    }
}catch(const std::exception &e){std::cerr<<e.what()<<'\n';return 2;}
}
