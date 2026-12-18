// Physical all-column conditional update of one oriented periodic plaquette family.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main primary_sampler_entry
#include "sampler.cpp"
#undef main
#pragma GCC diagnostic pop
#include <map>
#include <sys/resource.h>

namespace {
using Counts = std::array<int,5>;
using Masses = std::array<BigPhi,5>;

void memory_guard(){
    struct rusage usage{};
    if(getrusage(RUSAGE_SELF,&usage)!=0)throw std::runtime_error("STOP RSS unavailable");
#ifdef __APPLE__
    auto bytes=usage.ru_maxrss;
#else
    auto bytes=usage.ru_maxrss*1024L;
#endif
    if(bytes>1024L*1024*1024)throw std::runtime_error("STOP RSS exceeded 1 GiB");
}

Masses masses(const Counts& count){
    Masses result;
    // A common factor 4^min_f n_f cancels from all conditional probabilities.
    int common=*std::min_element(count.begin(),count.end());
    for(int s=0;s<5;++s){
        Counts adjusted{};
        for(int f=0;f<5;++f)adjusted[(f+s)%5]=count[f];
        adjusted[0]-=common;
        result[s]=orbit_mass(adjusted);
    }
    return result;
}

struct Column{
    Masses mass;
    Cdf cdf{};
    bool tabled=false;
    explicit Column(const Counts& count,bool cache):mass(masses(count)),tabled(cache){
        if(!cache)return;
        std::array<long double,5> logs{};
        const long double logphi=std::log((1+std::sqrt(5.L))/2),logfour=std::log(4.L);
        for(int s=0;s<5;++s)
            logs[s]=logfour*count[(5-s)%5]+2*logphi*(count[(6-s)%5]+count[(9-s)%5]
                         -count[(7-s)%5]-count[(8-s)%5]);
        long double peak=*std::max_element(logs.begin(),logs.end()),total_numeric=0;
        for(auto& z:logs){z=std::exp(z-peak);total_numeric+=z;}
        BigPhi total{0,0},sum{0,0};
        for(const auto& z:mass)total=add(total,z);
        long double partial=0;mpz_class scale=mpz_class(1)<<44;
        for(int i=0;i<4;++i){
            sum=add(sum,mass[i]);partial+=logs[i];
            unsigned long n=static_cast<unsigned long>(cells*partial/total_numeric);
            auto sign_at=[&](unsigned long k){
                return bigsign(scale*sum.a-k*total.a,scale*sum.b-k*total.b);
            };
            // Floating point locates the boundary; exact arithmetic decides it.
            while(sign_at(n)<0)--n;
            while(sign_at(n+1)>=0)++n;
            cdf.cut[i]=n;cdf.exact[i]=sign_at(n)==0;
        }
    }
    int draw(std::mt19937_64& rng) const{
        if(!tabled)return exact_draw(mass,rng);
        u64 n=rng()>>20;
        for(int i=0;i<4;++i){
            if(n<cdf.cut[i])return i;
            if(n==cdf.cut[i] && !cdf.exact[i])
                return exact_draw(mass,rng,mpz_class(static_cast<unsigned long>(n)),mpz_class(1)<<44);
        }
        return 4;
    }
};

std::vector<Masses> suffixes(const std::vector<const Column*>& col){
    std::vector<Masses> suffix(col.size()+1);
    suffix.back()[0]={1,0};
    for(std::size_t k=col.size();k-->0;){
        for(int y=0;y<5;++y)for(int s=0;s<5;++s)
            suffix[k][y]=add(suffix[k][y],mul(col[k]->mass[s],suffix[k+1][(y+5-s)%5]));
    }
    return suffix;
}

void lift_all(Lattice& lat,int plane,std::vector<int> inc){
    auto [i,j]=axes[plane];int nx=lat.g.len[i],ny=lat.g.len[j];
    for(int v=nx*ny-1;v>0;--v){
        int parent=v%nx?v-1:v-nx;
        lat.lift(plane,parent,v,(5-inc[v])%5);
        inc[parent]=(inc[parent]+inc[v])%5;
    }
    if(inc[0]!=0)throw std::runtime_error("STOP nonclosed comb lift");
}

struct Orbit{
    std::map<Counts,Column> cache;
    std::vector<Column> transient;
    std::vector<const Column*> columns(Lattice& lat,int plane){
        const auto& cols=lat.g.columns[plane];
        std::vector<const Column*> result;result.reserve(cols.size());
        transient.clear();transient.reserve(cols.size());
        for(const auto& sites:cols){
            Counts counts{};
            for(int site:sites)++counts[lat.F[6*site+plane]];
            if(sites.size()<=16 && (cache.size()<6000 || cache.count(counts)))
                result.push_back(&cache.try_emplace(counts,counts,true).first->second);
            else{
                transient.emplace_back(counts,false);
                result.push_back(&transient.back());
            }
        }
        return result;
    }
    void update(Lattice& lat,int p,int attempts=32){
        auto col=columns(lat,p);
        std::vector<int> inc(col.size());
        // The first successful independent product draw has precisely the
        // distribution conditioned on a zero modular sum. On repeated failure
        // switch to the same conditional law via a five-state backward table.
        for(int k=0;k<attempts;++k){
            int sum=0;
            for(std::size_t j=0;j<col.size();++j){inc[j]=col[j]->draw(lat.rng);sum+=inc[j];}
            if(sum%5==0){lift_all(lat,p,inc);return;}
        }
        auto suffix=suffixes(col);
        int remaining=0;
        for(std::size_t k=0;k+1<col.size();++k){
            Masses cond;
            for(int s=0;s<5;++s)cond[s]=mul(col[k]->mass[s],suffix[k+1][(remaining+5-s)%5]);
            inc[k]=exact_draw(cond,lat.rng);remaining=(remaining+5-inc[k])%5;
        }
        inc.back()=remaining;
        lift_all(lat,p,inc);
    }
};

bool same(const BigPhi& x,const BigPhi& y){return x.a==y.a && x.b==y.b;}
void verify(){
    Lattice a(2,4,313959,"hot");Orbit orb;
    int plane=0;auto col=orb.columns(a,plane);auto suff=suffixes(col);
    auto actual_weight=[&](){
        BigPhi ret{1,0};
        for(int x=0;x<a.g.V;++x){
            auto z=weight[a.F[6*x+plane]];ret=mul(ret,BigPhi{long(z.a),long(z.b)});
        }
        return ret;
    };
    auto base=actual_weight();BigPhi scaled_base{1,0},total{0,0};
    for(auto c:col)scaled_base=mul(scaled_base,c->mass[0]);
    auto original_a=a.A;auto original_f=a.F;
    // Enumerate all 125 closed four-column increments on a 2 by 2 plane.
    // Compare direct link-action weights, the dynamic partition, and all
    // one-coordinate conditionals; action ratios are forward/reverse heat-bath odds.
    Masses first{};std::array<BigPhi,125> frozen{};
    for(int state=0;state<125;++state){
        int u=state%5,v=state/5%5,w=state/25,h=(15-u-v-w)%5;
        std::vector<int> move{u,v,w,h};BigPhi product{1,0};
        for(int k=0;k<4;++k)product=mul(product,col[k]->mass[move[k]]);
        lift_all(a,plane,move);a.audit();
        for(int x=0;x<a.g.V;++x)for(int p=0;p<6;++p)
            if(p!=plane && original_f[6*x+p]!=a.F[6*x+p])throw std::runtime_error("off-plane flux");
        auto newweight=actual_weight();
        if(!same(mul(product,base),mul(newweight,scaled_base)))throw std::runtime_error("direct orbit odds");
        frozen[state]=newweight;first[u]=add(first[u],product);total=add(total,product);
        a.A=original_a;a.F=original_f;
    }
    if(!same(total,suff[0][0]))throw std::runtime_error("suffix partition mismatch");
    for(int u=0;u<5;++u)if(!same(first[u],mul(col[0]->mass[u],suff[1][(5-u)%5])))
        throw std::runtime_error("first coordinate conditional mismatch");
    // Conditionals from a second starting state must describe the same orbit law.
    lift_all(a,plane,{1,2,3,4});auto second=orb.columns(a,plane);auto next=suffixes(second);
    for(int state=0;state<125;++state){
        int u=state%5,v=state/5%5,w=state/25,h=(15-u-v-w)%5;
        std::array<int,4> inc{(u+4)%5,(v+3)%5,(w+2)%5,(h+1)%5};
        BigPhi probnum{1,0};for(int j=0;j<4;++j)probnum=mul(probnum,second[j]->mass[inc[j]]);
        BigPhi total_weight{0,0};for(auto& val:frozen)total_weight=add(total_weight,val);
        if(!same(mul(probnum,total_weight),mul(next[0][0],frozen[state])))
            throw std::runtime_error("recentered conditional mismatch");
    }
    for(int p=0;p<6;++p){orb.update(a,p,0);a.audit();orb.update(a,p);a.audit();}
    std::cout<<"PASS: all 125 closed layouts, direct Born odds and resampling balance from two centers, suffix and comb gauges\n";
}
}

int main(int argc,char**argv){
    try {
        if(argc==2 && std::string(argv[1])=="--selftest"){verify();return 0;}
        if(argc!=9)throw std::runtime_error("usage: orbit L T start seed burn blocks samples_per_block stride");
        int L=positive(argv[1],2,4),T=positive(argv[2],4,128);
        std::string start=argv[3];
        if(start!="hot" && start!="cold" && start!="winding01" && start!="winding03")
            throw std::runtime_error("invalid start");
        std::string key=argv[4];if(key.empty() || key.find_first_not_of("0123456789")!=std::string::npos)
            throw std::runtime_error("invalid unsigned seed");
        auto seed=std::stoull(key);
        int burn=positive(argv[5],0,1000000),blocks=positive(argv[6],1,100000);
        int batch=positive(argv[7],1,100000),stride=positive(argv[8],1,10000);
        Lattice lat(L,T,seed,start);Orbit orb;
        auto step=[&](){lat.sweep();orb.update(lat,lat.bounded(6));};
        for(int i=0;i<burn;++i){step();if(i%512==0)memory_guard();}
        std::cout<<"block\tplaquette\tpoly0\tpoly1\tpoly2\tpoly3\twind01\twind02\twind03\twind12\twind13\twind23";
        for(char sensor:{'C','X','B'})for(int d=0;d<=T/2;++d)std::cout<<'\t'<<sensor<<d;
        for(const char* label:{"global","flux","moves"})for(auto [i,j]:axes)std::cout<<'\t'<<label<<i<<j;
        for(auto [i,j]:axes)std::cout<<"\tglobal_sq"<<i<<j;
        std::cout<<"\tglobal_norm2\n"<<std::setprecision(17);
        auto previous=lat.signed_flux();int lags=1+T/2;
        for(int b=0;b<blocks;++b){
            std::vector<double> sum(17+3*lags);std::array<i64,6> fixed{},moved{};std::array<double,6> square{};double norm2=0;
            for(int k=0;k<batch;++k){
                for(int i=0;i<stride;++i)step();
                auto obs=lat.measure();auto flux=lat.signed_flux();
                for(std::size_t j=0;j<sum.size();++j)sum[j]+=obs[j];
                for(int p=0;p<6;++p){
                    auto g=obs[11+3*lags+p];norm2+=g*g;square[p]+=g*g;
                    fixed[p]+=flux[p];moved[p]+=flux[p]!=previous[p];
                }
                previous=flux;
            }
            lat.audit();memory_guard();std::cout<<b;
            for(auto x:sum)std::cout<<'\t'<<x/batch;
            for(auto x:fixed)std::cout<<'\t'<<double(x)/batch;
            for(auto x:moved)std::cout<<'\t'<<x;
            for(auto x:square)std::cout<<'\t'<<x/batch;
            std::cout<<'\t'<<norm2/batch<<std::endl;
        }
    }catch(const std::exception& err){std::cerr<<err.what()<<'\n';return 2;}
    return 0;
}
