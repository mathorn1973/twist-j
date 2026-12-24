// Replica exchange in a reaction coordinate defined by the coherent integer flux.
#define main inherited_main
#include "../sampler.cpp"
#undef main
#include <memory>
#include <sys/resource.h>
namespace {
struct Factor{int exponent; unsigned mantissa;}; // mantissa times 2^exponent, common 1/1024
unsigned uniform_n(std::mt19937_64& rng,unsigned n){
    u64 r,cut=(u64(0)-n)%n;do{r=rng();}while(r<cut);return r%n;
}
bool accept(std::mt19937_64& rng,int exp,unsigned a,unsigned b){
    // Mantissa ratios for compound exchanges are bounded by 4, shifts here stay small.
    while(a>=2*b){b*=2;++exp;}while(b>=2*a){a*=2;--exp;}
    if(exp>0 || (exp==0 && a>=b))return true;
    if(exp<0 && a>b){b*=2;++exp;}
    for(int k=-exp;k>0;){int m=std::min(k,32);if((rng()>>(64-m))!=0)return false;k-=m;}
    return a==b || uniform_n(rng,b)<a;
}
struct Window{
    int group,den;
    std::vector<Factor> table;
    Window(int family,int number,int L,int T,int spacing,int stiffness):group(family),den(group==1?L*L:L*T){
        if(group<0)return;
        // Cap outside the tabulated interval; a positive bias leaves every state accessible.
        for(int n=0;n<=2*den;++n){
            double q=double(n)/den,c=double(number)/spacing;
            double u=-std::min(900.,stiffness*(q-c)*(q-c));
            int e=int(std::floor(u));unsigned m=std::lround(std::exp2(u-e)*1024);
            table.push_back(m==2048?Factor{e+1,1024}:Factor{e,m});
        }
    }
    Factor factor(const std::array<int,6>& s) const{
        if(group<0)return {0,1024};int n=0;
        for(int p=0;p<6;++p)if(group==2 || ((axes[p][1]==3)==(group==1)))n=std::max(n,std::abs(s[p]));
        return table[std::min(n,2*den)];
    }
};
struct State {
    Lattice l;
    std::array<int,6> sums{};int walker;
    State(int L,int T,u64 seed,const std::string& start,int w):l(L,T,seed,start),walker(w){recount();}
    void recount(){sums={};for(int x=0;x<l.g.V;++x)for(int p=0;p<6;++p)sums[p]+=principal(l.F[6*x+p]);for(int& v:sums){if(v%5)throw std::runtime_error("closure");v/=5;}}
    void audit(){auto old=sums;recount();l.audit();if(old!=sums)throw std::runtime_error("flux mismatch");}
    void sweep(const Window& w){
        Factor before=w.factor(sums);
        for(std::size_t e=0;e<l.A.size();++e){
            const auto& ix=l.g.incident[e];int key=0;
            for(int i=0;i<3;++i)key=5*key+l.F[ix[i]];
            for(int i=3;i<6;++i)key=5*key+(5-l.F[ix[i]])%5;
            int d=l.kernel.draw(key,l.rng);if(!d)continue;
            auto trial=sums;
            std::array<int,3> plus{},minus{};
            for(int i=0;i<3;++i){
                int a=l.F[ix[i]],b=l.F[ix[i+3]];
                plus[i]=(a+d)%5;minus[i]=(b+5-d)%5;
                trial[ix[i]%6]+=(principal(plus[i])+principal(minus[i])-principal(a)-principal(b))/5;
            }
            auto after=w.factor(trial);
            if(!accept(l.rng,after.exponent-before.exponent,after.mantissa,before.mantissa))continue;
            sums=trial;before=after;l.A[e]=(l.A[e]+d)%5;
            for(int i=0;i<3;++i){l.F[ix[i]]=plus[i];l.F[ix[i+3]]=minus[i];}
        }
        for(int a=0;a<4;++a){int d=l.digit();if(d)for(int x=0;x<l.g.V;++x)if(!l.g.coord[x][a])l.A[4*x+a]=(l.A[4*x+a]+d)%5;}
    }
};
struct Edge{int a,b;};
void memory(){
    struct rusage r{};getrusage(RUSAGE_SELF,&r);
#ifdef __APPLE__
    long b=r.ru_maxrss;
#else
    long b=1024L*r.ru_maxrss;
#endif
    if(b>3L*1024*1024*1024)throw std::runtime_error("RSS limit");
}
void run(int L,int T,u64 seed,std::string start,int burn,int blocks,int batch,int stride,int perunit,int count,int stiffness){
    std::vector<Window> windows;std::vector<Edge> edges;
    windows.emplace_back(-1,0,L,T,perunit,stiffness);
    int banks=L==T?1:2;
    for(int b=0;b<banks;++b)for(int j=1;j<=count;++j){
        int n=windows.size();windows.emplace_back(banks==1?2:b,j,L,T,perunit,stiffness);edges.push_back({j==1?0:n-1,n});
    }
    std::vector<std::unique_ptr<State>> states;
    for(int j=0;j<int(windows.size());++j)states.emplace_back(new State(L,T,seed+7187*j,start,j));
    std::vector<int> hits(edges.size()),tries(edges.size());int update=0;
    auto step=[&]{
        for(std::size_t j=0;j<windows.size();++j)states[j]->sweep(windows[j]);
        for(int turn=0;turn<2;++turn)for(std::size_t k=0;k<edges.size();++k){
            if(int((k%count)%2)!=(update+turn)%2)continue;
            auto [a,b]=edges[k];auto& s=*states[a];auto& t=*states[b];
            auto u=windows[a].factor(s.sums),v=windows[b].factor(t.sums);
            auto x=windows[a].factor(t.sums),y=windows[b].factor(s.sums);
            ++tries[k];if(accept(s.l.rng,x.exponent+y.exponent-u.exponent-v.exponent,x.mantissa*y.mantissa,u.mantissa*v.mantissa)){
                s.l.A.swap(t.l.A);s.l.F.swap(t.l.F);std::swap(s.sums,t.sums);std::swap(s.walker,t.walker);++hits[k];
            }
        }
        ++update;
    };
    memory();for(int i=0;i<burn;++i){step();if(i%512==0)memory();}
    std::cout<<"block\tsample\trung\twalker\tswap\ttries\tqint";
    for(auto ij:axes)std::cout<<"\tg"<<ij[0]<<ij[1];
    for(auto ij:axes)std::cout<<"\tf"<<ij[0]<<ij[1];
    for(auto ij:axes)std::cout<<"\talign"<<ij[0]<<ij[1];
    std::cout<<"\tplaq\tpoly0\tpoly1\tpoly2\tpoly3";
    for(auto ij:axes)std::cout<<"\tw"<<ij[0]<<ij[1];
    for(char c:std::string("CXB"))for(int d=0;d<5;++d)std::cout<<'\t'<<c<<d;
    std::cout<<'\n'<<std::setprecision(11);
    for(int bl=0;bl<blocks;++bl){std::fill(hits.begin(),hits.end(),0);std::fill(tries.begin(),tries.end(),0);
        for(int obs=0;obs<batch;++obs){
            for(int d=0;d<stride;++d)step();
            for(int j=0;j<int(windows.size());++j){
                auto& s=*states[j];auto all=s.l.measure();auto fixed=s.l.signed_flux();
                int num=0,group=windows[j].group;
                for(int p=0;p<6;++p)if(group>=0 && (group==2 || ((axes[p][1]==3)==(group==1))))num=std::max(num,std::abs(s.sums[p]));
                std::cout<<bl<<'\t'<<obs<<'\t'<<j<<'\t'<<s.walker<<'\t'<<(j?hits[j-1]:0)<<'\t'<<(j?tries[j-1]:0)<<'\t'<<num;
                for(auto v:s.sums)std::cout<<'\t'<<v;for(auto v:fixed)std::cout<<'\t'<<v;
                for(int p=0;p<6;++p){
                    auto ij=axes[p];std::vector<int> planes(s.l.g.V/(s.l.g.len[ij[0]]*s.l.g.len[ij[1]]));
                    for(int x=0;x<s.l.g.V;++x){int id=0;for(int a=0;a<4;++a)if(a!=ij[0] && a!=ij[1])id=id*s.l.g.len[a]+s.l.g.coord[x][a];planes[id]+=principal(s.l.F[6*x+p]);}
                    int aligned=0;for(int v:planes)aligned+=(v*s.sums[p]>0);
                    std::cout<<'\t'<<double(aligned)/planes.size();
                }
                for(int i=0;i<11;++i)std::cout<<'\t'<<all[i];
                for(int c=0;c<3;++c)for(int d=0;d<5;++d)std::cout<<'\t'<<all[11+c*(1+T/2)+d];std::cout<<'\n';
            }
        }for(auto& s:states)s->audit();memory();std::cout.flush();
    }
}
}
int main(int argc,char** argv){try{
    if(argc==2 && std::string(argv[1])=="--selftest"){
        Window w(2,5,4,4,10,300);State s(4,4,35,"winding01",0);
        for(int k=0;k<100;++k){s.sweep(w);s.audit();}
        // Check Bernoulli code against exact rational probabilities for compound mantissa ratios.
        for(auto v:std::vector<std::array<int,3>>{{-1,1832,1054},{-4,3987123,1001024},{2,1011024,4010891},{-3,1091,1872},{0,1201,1829}}){
            double pr=std::min(1.,std::ldexp(double(v[1])/v[2],v[0]));int n=0;
            for(int i=0;i<100000;++i)n+=accept(s.l.rng,v[0],v[1],v[2]);
            if(std::abs(n-100000*pr)>8*std::sqrt(100000*pr*(1-pr))+2)throw std::runtime_error("acceptance check");
        }
        std::cout<<"PASS label ratio and link curls\n";return 0;
    }
    if(argc!=12)throw std::runtime_error("L T seed start burn blocks batch stride centers_per_unit count stiffness");
    int L=positive(argv[1],3,8),T=positive(argv[2],8,64);std::string start=argv[4];
    if(start!="cold"&&start!="hot"&&start!="winding01"&&start!="winding03")throw std::runtime_error("invalid start");
    run(L,T,std::stoull(argv[3]),start,positive(argv[5],0,100000),positive(argv[6],1,1024),positive(argv[7],1,256),positive(argv[8],1,128),positive(argv[9],3,30),positive(argv[10],3,40),positive(argv[11],1,1500));
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 2;}return 0;}
