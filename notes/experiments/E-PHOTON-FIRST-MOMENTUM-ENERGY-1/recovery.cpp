// Localized-cut replica exchange for the cubic first-momentum experiment.
// The included sampler is the pinned physical-rung implementation.
// C++'s implicit return 0 applies only to the original main. Its renamed
// entry point is never called by this standalone experiment.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main first_momentum_entry
#include "sampler.cpp"
#undef main
#pragma GCC diagnostic pop
#include <memory>
#include <map>
#include <sys/resource.h>

namespace {
void check_rss(){
    struct rusage used{};
    if(getrusage(RUSAGE_SELF,&used)!=0)throw std::runtime_error("STOP memory unavailable");
#ifdef __APPLE__
    const i64 bytes=used.ru_maxrss;
#else
    const i64 bytes=i64(used.ru_maxrss)*1024;
#endif
    if(bytes>i64(3)*1024*1024*1024)throw std::runtime_error("STOP RSS exceeds 3 GiB");
}
BigPhi power(BigPhi base, int n){
    BigPhi val{1,0};
    while(n){
        if(n&1)val=mul(val,base);
        n/=2;if(n)base=mul(base,base);
    }
    return val;
}
BigPhi soft_weight(int M,int j,int f){
    auto w=weight[f];
    int D=M*M,h=j*j;
    return {long((D-h)*w.a+4*h),long((D-h)*w.b)};
}
struct Pattern {
    std::array<int,6> digit;
    int soft;
};
struct Cut {
    std::vector<int> marked;
    std::vector<unsigned char> masks;
    std::array<std::vector<int>,64> lookup;
    std::vector<Pattern> patterns;
    explicit Cut(const Geometry &g):masks(g.V*4){
        std::vector<bool> cut(6*g.V,false);
        for(int x=0;x<g.V;++x)for(int p=0;p<6;++p){
            auto [a,b]=axes[p];
            if(g.coord[x][a]==0||g.coord[x][b]==0){
                cut[6*x+p]=true;marked.push_back(6*x+p);
            }
        }
        std::array<bool,64> used{};
        for(int e=0;e<4*g.V;++e){
            int m=0;
            for(int n=0;n<6;++n) if(cut[g.incident[e][n]])m|=1<<n;
            used[m]=true;masks[e]=m;
        }
        std::map<int,int> index;
        for(int mask=1;mask<64;++mask)if(used[mask]){
            lookup[mask].resize(15625);
            for(int key=0;key<15625;++key){
                int r=key;
                Pattern pat{{},0};std::array<int,6> digits{};
                for(int k=5;k>=0;--k,r/=5)digits[k]=r%5;
                for(int k=0;k<6;++k)if((mask>>k)&1)pat.digit[pat.soft++]=digits[k];
                int pos=pat.soft;
                for(int k=0;k<6;++k)if(!((mask>>k)&1))pat.digit[pos++]=digits[k];
                std::sort(pat.digit.begin(),pat.digit.begin()+pat.soft);
                std::sort(pat.digit.begin()+pat.soft,pat.digit.end());
                int code=pat.soft;
                for(int d:pat.digit)code=5*code+d;
                auto hit=index.emplace(code,int(patterns.size()));
                if(hit.second)patterns.push_back(pat);
                lookup[mask][key]=hit.first->second;
            }
        }
    }
};
struct AuxKernel {
    int M,j;
    const Cut &cut;
    std::vector<Cdf> table;
    std::vector<unsigned char> ready;
    AuxKernel(int maximum,int rung,const Cut &c):M(maximum),j(rung),cut(c),table(c.patterns.size()),ready(c.patterns.size()){}
    std::array<BigPhi,5> masses(int id,std::array<long double,5>* numeric=nullptr)const{
        const auto &p=cut.patterns[id];
        const long double phi=(1+std::sqrt(5.L))/2;
        std::array<BigPhi,5> vals;
        for(int d=0;d<5;++d){
            BigPhi w{1,0};long double v=1;
            for(int n=0;n<6;++n){
                int f=(p.digit[n]+d)%5;auto a=weight[f];
                auto h=n<p.soft?soft_weight(M,j,f):BigPhi{long(a.a),long(a.b)};
                w=mul(w,h);
                if(numeric){
                    long double hard=a.a+phi*a.b;
                    v*=n<p.soft?(M*M-j*j)*hard+4*j*j:hard;
                }
            }
            vals[d]=w;if(numeric)(*numeric)[d]=v;
        }
        return vals;
    }
    void build(int id){
        std::array<long double,5> numeric{};
        auto vals=masses(id,&numeric);
        BigPhi total{0,0},sum{0,0};
        long double nt=0,ns=0;
        for(int d=0;d<5;++d){total=add(total,vals[d]);nt+=numeric[d];}
        mpz_class grid=mpz_class(1)<<44;
        for(int d=0;d<4;++d){
            sum=add(sum,vals[d]);ns+=numeric[d];
            // Numeric approximation only proposes a bracket. Correct it exactly.
            unsigned long u=static_cast<unsigned long>(cells*ns/nt);
            auto sgn_at=[&](unsigned long n){
                return bigsign(grid*sum.a-n*total.a,grid*sum.b-n*total.b);
            };
            while(sgn_at(u)<0)--u;
            while(sgn_at(u+1)>=0)++u;
            table[id].cut[d]=u;table[id].exact[d]=(sgn_at(u)==0);
        }
        ready[id]=1;
    }
    int draw(int id,std::mt19937_64 &rng){
        if(!ready[id])build(id);
        u64 value=rng()>>20;
        for(int d=0;d<4;++d){
            if(value<table[id].cut[d])return d;
            if(value==table[id].cut[d]&&!table[id].exact[d]){
                mpz_class prefix=static_cast<unsigned long>(value);
                return exact_draw(masses(id),rng,prefix,mpz_class(1)<<44);
            }
        }
        return 4;
    }
    void sweep(Lattice &lat){
        for(size_t e=0;e<lat.A.size();++e){
            const auto &f=lat.g.incident[e];
            int key=0;
            for(int i=0;i<3;++i)key=5*key+lat.F[f[i]];
            for(int i=3;i<6;++i)key=5*key+(5-lat.F[f[i]])%5;
            int mask=cut.masks[e];
            int d=mask?draw(cut.lookup[mask][key],lat.rng):lat.kernel.draw(key,lat.rng);
            if(d==0)continue;
            lat.A[e]=(lat.A[e]+d)%5;
            for(int i=0;i<3;++i)lat.F[f[i]]=(lat.F[f[i]]+d)%5;
            for(int i=3;i<6;++i)lat.F[f[i]]=(lat.F[f[i]]+5-d)%5;
        }
    }
};
void closed_fibre(Lattice &lat,int p){
    // Each marked column has constant target weight at the fully open rung.
    // One unconstrained uniform column closes the modular sum without rejection.
    auto [i,j]=axes[p];int nx=lat.g.len[i],ny=lat.g.len[j];
    std::vector<int> shift(nx*ny);
    int total=0;
    for(int v=1;v<nx*ny;++v){
        if(v%nx==0||v/nx==0)shift[v]=lat.digit();
        else {
            std::array<int,5> count{};
            for(int x:lat.g.columns[p][v])++count[lat.F[6*x+p]];
            std::array<BigPhi,5> masses;
            for(int d=0;d<5;++d){
                std::array<int,5> moved{};
                for(int f=0;f<5;++f)moved[(f+d)%5]=count[f];
                masses[d]=orbit_mass(moved);
            }
            shift[v]=exact_draw(masses,lat.rng);
        }
        total+=shift[v];
    }
    shift[0]=(5-total%5)%5;
    // Leaf-to-root single-edge transport on a comb tree. Each move implements
    // the desired signed pair via primary links, including transverse links.
    for(int y=0;y<ny;++y)for(int x=nx-1;x>=1;--x){
        int v=x+y*nx;
        lat.lift(p,v-1,v,(5-shift[v])%5);
        shift[v-1]=(shift[v-1]+shift[v])%5;
    }
    for(int y=ny-1;y>=1;--y){
        int v=y*nx;
        lat.lift(p,v-nx,v,(5-shift[v])%5);
        shift[v-nx]=(shift[v-nx]+shift[v])%5;
    }
    if(shift[0]!=0)throw std::runtime_error("STOP unclosed endpoint fibre");
}
std::array<int,3> counts(const Lattice &lat,const Cut &cut){
    std::array<int,3> c{};
    for(int f:cut.marked)++c[std::abs(principal(lat.F[f]))];
    return c;
}
std::array<BigPhi,2> swap_ratio(int M,int j,const std::array<int,3>& low,const std::array<int,3>& high){
    BigPhi num{1,0},den{1,0};
    for(int f=1;f<=2;++f){
        int n=low[f]-high[f];if(!n)continue;
        BigPhi old=power(soft_weight(M,j,f),std::abs(n));
        BigPhi next=power(soft_weight(M,j+1,f),std::abs(n));
        num=mul(num,n>0?next:old);den=mul(den,n>0?old:next);
    }
    return {num,den}; // W_j(0)=4M² for all j
}
bool exchange(int M,int j,const std::array<int,3>& lo,const std::array<int,3>& hi,std::mt19937_64 &rng){
    auto [num,den]=swap_ratio(M,j,lo,hi);
    BigPhi remainder{den.a-num.a,den.b-num.b};
    if(bigsign(remainder.a,remainder.b)<=0)return true;
    return exact_draw({num,remainder,{0,0},{0,0},{0,0}},rng)==0;
}
u64 mix_seed(u64 x){
    x+=0x9e3779b97f4a7c15ULL;
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
std::array<int,6> coherent(const Lattice &lat){
    std::array<int,6> q{};
    for(size_t i=0;i<lat.F.size();++i)q[i%6]+=principal(lat.F[i]);
    for(int p=0;p<6;++p){
        auto [i,j]=axes[p];
        int den=5*(lat.g.V/(lat.g.len[i]*lat.g.len[j]));
        int v=q[p];q[p]=(v<0?-1:1)*((2*std::abs(v)+den)/(2*den));
    }
    return q;
}
struct Ladder {
    int M;Cut cut;std::mt19937_64 rng;
    std::vector<std::unique_ptr<Lattice>> replica;
    std::vector<AuxKernel> kernels;
    std::vector<int> labels,history,accepted,tried;
    std::vector<std::array<int,6>> last_sector;
    int trips=0,trips_changed=0;
    Ladder(int L,int T,int m,const std::string &start,u64 seed):M(m),cut(Geometry(L,T)),
        rng(mix_seed(seed)),history(m+1),accepted(m),tried(m),last_sector(m+1){
        for(int j=0;j<=M;++j){
            replica.emplace_back(std::make_unique<Lattice>(L,T,mix_seed(seed+1+j),start));
            labels.push_back(j);kernels.emplace_back(M,j,cut);check_rss();
        }
        history[0]=1;
    }
    void reset_counts(){
        trips=trips_changed=0;std::fill(tried.begin(),tried.end(),0);std::fill(accepted.begin(),accepted.end(),0);
    }
    void step(){
        replica[0]->sweep(); // Original exact physical transition.
        for(int j=1;j<=M;++j)kernels[j].sweep(*replica[j]);
        closed_fibre(*replica[M],replica[M]->bounded(6));
        // Two disjoint parity rounds visit each edge once per step.
        int first=int(rng()&1);
        for(int pass=0;pass<2;++pass)for(int j=first^pass;j<M;j+=2){
            ++tried[j];
            auto l=counts(*replica[j],cut),u=counts(*replica[j+1],cut);
            if(exchange(M,j,l,u,rng)){
                if(j==0)last_sector[labels[0]]=coherent(*replica[0]);
                std::swap(replica[j],replica[j+1]);std::swap(labels[j],labels[j+1]);++accepted[j];
            }
            // Record endpoint arrivals after each attempted exchange there.
            if(j==0){
                if(history[labels[0]]==2){
                    ++trips;if(last_sector[labels[0]]!=coherent(*replica[0]))++trips_changed;
                }
                history[labels[0]]=1;
            }
            if(j==M-1&&history[labels[M]]==1)history[labels[M]]=2;
        }
    }
};
void recovery_selftest(){
    selftest();
    // Test fresh auxiliary conditionals and exchange ratios via direct global
    // weights. All stored probabilities are selection-increment probabilities.
    const int M=5,j=2;
    Lattice lat(2,4,441,"hot"),other(2,4,946,"hot");
    Cut cut(lat.g);AuxKernel kernel(M,j,cut);
    auto base=lat.A;
    auto action=[&](const Lattice &state,int rung){
        std::vector<bool> marked(state.F.size());
        for(int f:cut.marked)marked[f]=true;
        BigPhi val{1,0};
        for(int x=0;x<state.g.V;++x)for(int p=0;p<6;++p){
            int f=state.curl(x,p);
            BigPhi w=marked[6*x+p]?soft_weight(M,rung,f):soft_weight(1,0,f);
            val=mul(val,w);
        }
        return val;
    };
    for(int e=0;e<4;++e){
        int key=0;const auto &faces=lat.g.incident[e];
        for(int k=0;k<6;++k)key=5*key+mod5((k<3?1:-1)*lat.F[faces[k]]);
        if(!cut.masks[e])throw std::runtime_error("fixture lost soft link");
        auto m=kernel.masses(cut.lookup[cut.masks[e]][key]);auto z=action(lat,j);
        for(int d=0;d<5;++d){
            lat.A[e]=(base[e]+d)%5;
            BigPhi a=mul(action(lat,j),m[0]),b=mul(z,m[d]);
            if(a.a!=b.a||a.b!=b.b)throw std::runtime_error("STOP wrong auxiliary conditional");
        }
        lat.A[e]=base[e];
    }
    auto [n,d]=swap_ratio(M,j,counts(lat,cut),counts(other,cut));
    BigPhi old=mul(action(lat,j),action(other,j+1)),fresh=mul(action(lat,j+1),action(other,j));
    old=mul(old,n);fresh=mul(fresh,d);
    if(old.a!=fresh.a||old.b!=fresh.b)throw std::runtime_error("STOP wrong exchange ratio");
    // Complete xy fibre on the 2x2 column plane: 125 legal layouts. Columns
    // 0,1,2 are open; only column 3 contributes a layout-dependent weight.
    const int pair=0;BigPhi z=action(lat,M);
    std::array<int,5> occ{};
    for(int site:lat.g.columns[pair][3])++occ[lat.F[6*site+pair]];
    for(int a=0;a<5;++a)for(int b=0;b<5;++b)for(int c=0;c<5;++c){
        int shifts[4]{mod5(-a-b-c),a,b,c};
        for(int k=1;k<4;++k)lat.lift(pair,k,0,shifts[k]);
        lat.audit();
        std::array<int,5> moved{};
        for(int f=0;f<5;++f)moved[(f+c)%5]=occ[f];
        auto left=mul(action(lat,M),orbit_mass(occ)),right=mul(z,orbit_mass(moved));
        if(left.a!=right.a||left.b!=right.b)throw std::runtime_error("STOP closed fibre conditional");
        for(int k=1;k<4;++k)lat.lift(pair,k,0,(5-shifts[k])%5);
    }
    for(int p=0;p<6;++p){closed_fibre(lat,p);lat.audit();}
    for(int p:{0,2}){
        Lattice wound(2,4,911,p==0?"winding01":"winding03");
        auto q=coherent(wound);
        for(int t=0;t<6;++t)if(q[t]!=(t==p))throw std::runtime_error("STOP coherent sector label");
    }
    std::cout<<"PASS localized cut weights, independent swap identity, all 125 conditional layouts, full-fibre lift\n";
}
} // namespace
int main(int argc,char **argv){
try{
    if(argc==2&&std::string(argv[1])=="--selftest"){recovery_selftest();return 0;}
    if(argc!=10)throw std::runtime_error("usage: recovery L T start seed burn blocks per_block stride intervals");
    int L=positive(argv[1],2,16),T=positive(argv[2],4,128),M=positive(argv[9],2,128);
    if(i64(L)*L*L*T*(M+1)>1500000)throw std::runtime_error("fixed replica memory budget exceeded");
    std::string start=argv[3];
    if(start!="hot"&&start!="cold"&&start!="winding01"&&start!="winding03")throw std::runtime_error("invalid start");
    size_t end=0;u64 seed=std::stoull(argv[4],&end);
    if(argv[4][0]=='-'||argv[4][end])throw std::runtime_error("invalid seed");
    int burn=positive(argv[5],0,10000000),blocks=positive(argv[6],1,1000000);
    int batch=positive(argv[7],1,100000),stride=positive(argv[8],1,10000);
    Ladder lad(L,T,M,start,seed);
    for(int s=0;s<burn;++s)lad.step();
    std::fill(lad.history.begin(),lad.history.end(),0);
    lad.history[lad.labels[0]]=1;
    std::cout<<"block\tplaquette\tpoly0\tpoly1\tpoly2\tpoly3\twind01\twind02\twind03\twind12\twind13\twind23";
    for(char sensor:{'C','X','B'})for(int d=0;d<=T/2;++d)std::cout<<'\t'<<sensor<<d;
    for(const char* label:{"global","flux","moves"})for(auto [i,j]:axes)std::cout<<'\t'<<label<<i<<j;
    std::cout<<"\tglobal_norm2\troundtrips\ttrips_changed\tsector_changes\tsector_changes_total\tzero_samples\tnonzero_samples";
    for(int e=0;e<M;++e)std::cout<<"\tswap"<<e<<"\ttry"<<e;
    auto previous=lad.replica[0]->signed_flux();
    auto previous_sector=coherent(*lad.replica[0]);
    i64 sector_changes_total=0;
    std::cout<<'\n'<<std::setprecision(17);
    for(int b=0;b<blocks;++b){
        lad.reset_counts();
        std::vector<double> sums(11+3*(1+T/2)+6);
        std::array<i64,6> fluxsum{},moves{};double norm=0;int changes=0,zero=0;
        for(int k=0;k<batch;++k){
            for(int i=0;i<stride;++i)lad.step();
            auto &physical=*lad.replica[0];
            auto obs=physical.measure();auto flux=physical.signed_flux();
            for(int p=0;p<6;++p){
                fluxsum[p]+=flux[p];moves[p]+=(flux[p]!=previous[p]);
                double g=obs[obs.size()-6+p];norm+=g*g;
            }
            previous=flux;
            auto now=coherent(physical);
            changes+=(previous_sector!=now);
            zero+=std::all_of(now.begin(),now.end(),[](int v){return v==0;});
            previous_sector=now;
            for(size_t i=0;i<sums.size();++i)sums[i]+=obs[i];
        }
        for(auto &r:lad.replica)r->audit();
        check_rss();
        std::cout<<b;
        for(double v:sums)std::cout<<'\t'<<v/batch;
        for(auto v:fluxsum)std::cout<<'\t'<<double(v)/batch;
        for(auto v:moves)std::cout<<'\t'<<v;
        sector_changes_total+=changes;
        std::cout<<'\t'<<norm/batch<<'\t'<<lad.trips<<'\t'<<lad.trips_changed<<'\t'<<changes
                 <<'\t'<<sector_changes_total<<'\t'<<zero<<'\t'<<(batch-zero);
        for(int e=0;e<M;++e)std::cout<<'\t'<<lad.accepted[e]<<'\t'<<lad.tried[e];
        std::cout<<std::endl;
    }
}catch(const std::exception &e){std::cerr<<e.what()<<'\n';return 2;}
}
