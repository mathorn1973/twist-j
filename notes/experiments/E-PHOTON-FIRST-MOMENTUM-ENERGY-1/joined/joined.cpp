// Compiled with the unchanged, hash-checked Gibbs and umbrella kernels by build.py.
#include "soft.hpp"
#include "windows.hpp"
namespace {
using Flux=std::array<int,6>;
struct Walker:State {
    Flux sums{};
    bool fresh=false;
    using State::State;
    Flux count_flux()const{
        Flux s{};for(std::size_t f=0;f<F.size();++f)s[f%6]+=principal(F[f]);
        for(auto &v:s){if(v%5)throw std::runtime_error("nonintegral plane total");v/=5;}
        return s;
    }
    void get_flux(){if(!fresh){sums=count_flux();fresh=true;}}
    void window_sweep(const Window &win,const Geometry &g,const Catalogue &cat,const Bath &b){
        get_flux();Factor before=win.factor(sums);
        for(std::size_t e=0;e<A.size();++e){
            auto &ix=g.incident[e];int key=0;
            for(int k=0;k<3;++k)key=5*key+F[ix[k]];
            for(int k=3;k<6;++k)key=5*key+(5-F[ix[k]])%5;
            int id=cat.id[key],d=b.draw(id,cat,rng);if(!d)continue;
            Flux next=sums;std::array<unsigned char,6> future{};
            for(int k=0;k<3;++k){
                int a=F[ix[k]],c=F[ix[k+3]];
                future[k]=(a+d)%5;future[k+3]=(c+5-d)%5;
                next[ix[k]%6]+=(principal(future[k])+principal(future[k+3])-principal(a)-principal(c))/5;
            }
            auto after=win.factor(next);
            if(!accept(rng,after.exponent-before.exponent,after.mantissa,before.mantissa))continue;
            sums=next;before=after;A[e]=(A[e]+d)%5;
            for(int k=0;k<6;++k)F[ix[k]]=future[k];
            hist[0]+=cat.change[id][d][0];hist[1]+=cat.change[id][d][1];
        }
        for(int a=0;a<4;++a){
            int d=uniform_n(rng,5);if(d)for(int x=0;x<g.V;++x)if(!g.coord[x][a])A[4*x+a]=(A[4*x+a]+d)%5;
        }
    }
};
struct Rail{
    Lattice geom;
    Catalogue cat;
    int M,parts,count,cycle=0;
    std::vector<Bath> bath;
    std::vector<Window> windows;
    std::vector<Walker> walkers;
    std::vector<int> soft,win,sa,st,wa,wt,top_visits,stage;
    int roundtrips=0;
    std::mt19937_64 rng;
    SwapLog swaps;
    static std::vector<Bath> baths(int M,const Catalogue &cat){
        std::vector<Bath> b;b.reserve(M+1);
        for(int j=0;j<=M;++j)b.emplace_back(2000*M*M,40*j*(3*M-j),cat);return b;
    }
    Rail(int L,int T,const std::string &start,u64 seed,int intervals,int perunit,int nwin,int stiff):
      geom(L,T,7,"cold"),M(intervals),parts(8),count(nwin),bath(baths(M,cat)),sa(M),st(M),
      rng(mixed(seed)),swaps(bath){
        windows.emplace_back(-1,0,L,T,perunit,stiff);
        int banks=L==T?1:2;
        for(int i=0;i<banks;++i)for(int j=1;j<=count;++j)
            windows.emplace_back(banks==1?2:i,j,L,T,perunit,stiff);
        for(int j=0;j<=M;++j)soft.push_back(j);
        for(std::size_t j=0;j<windows.size();++j)win.push_back(M+1+j);
        for(std::size_t j=0;j<soft.size()+win.size();++j)walkers.emplace_back(geom,start,mixed(seed+1+j));
        wa.resize(win.size());wt.resize(win.size());top_visits.resize(walkers.size());stage.resize(walkers.size());
    }
    void reset(){
        roundtrips=0;std::fill(top_visits.begin(),top_visits.end(),0);std::fill(stage.begin(),stage.end(),0);
        stage[soft[0]]=stage[win[0]]=1;
    }
    void clear_edges(){
        for(auto ptr:{&sa,&st,&wa,&wt})std::fill(ptr->begin(),ptr->end(),0);
    }
    void anchor(int id){if(stage[id]==2)++roundtrips;stage[id]=1;}
    void top(int id){++top_visits[id];if(stage[id]==1)stage[id]=2;}
    void step(){
        int n=geom.A.size();
        for(int k=0;k<parts;++k){
            for(int j=0;j<=M;++j){
                auto &s=walkers[soft[j]];s.update(n*k/parts,n*(k+1)/parts,geom.g,cat,bath[j]);s.fresh=false;
            }
            for(int j=k%2;j<M;j+=2){
                ++st[j];if(!swaps.accept(j,walkers[soft[j]].hist,walkers[soft[j+1]].hist,bath,rng))continue;
                std::swap(soft[j],soft[j+1]);++sa[j];if(j==0)anchor(soft[0]);if(j+1==M)top(soft[M]);
            }
        }
        for(std::size_t j=0;j<win.size();++j)walkers[win[j]].window_sweep(windows[j],geom.g,cat,bath[0]);
        for(int turn=0;turn<2;++turn)for(std::size_t j=1;j<win.size();++j){
            int pos=(j-1)%count;if((pos&1)!=(cycle+turn)%2)continue;
            int parent=pos?j-1:0;
            auto &l=walkers[win[parent]],&r=walkers[win[j]];
            auto a=windows[parent].factor(l.sums),b=windows[j].factor(r.sums);
            auto c=windows[parent].factor(r.sums),d=windows[j].factor(l.sums);
            ++wt[j];if(!accept(rng,c.exponent+d.exponent-a.exponent-b.exponent,c.mantissa*d.mantissa,a.mantissa*b.mantissa))continue;
            std::swap(win[parent],win[j]);++wa[j];if(parent==0)anchor(win[0]);
        }
        // Only material labels move. Their complete links, plaquettes, counts and histories travel together.
        std::swap(win[0],soft[0]);anchor(win[0]);anchor(soft[0]);++cycle;
    }
    void audit(){
        std::vector<int> lab=soft;lab.insert(lab.end(),win.begin(),win.end());std::sort(lab.begin(),lab.end());
        for(std::size_t j=0;j<walkers.size();++j){
            auto &s=walkers[j];if(lab[j]!=int(j)||s.hist!=s.counts()||(s.fresh && s.sums!=s.count_flux()))
                throw std::runtime_error("configuration identity, histogram or flux mismatch");
            geom.A=s.A;geom.F=s.F;geom.audit();
        }rss_check();
    }
    void output(int bl,int sample){
        for(int j=0;j<=int(win.size());++j){
            bool twin=j==int(win.size());int label=twin?soft[0]:win[j];auto &s=walkers[label];s.get_flux();
            geom.A=s.A;geom.F=s.F;auto obs=geom.measure();auto fixed=geom.signed_flux();
            int q=0,group=twin?-1:windows[j].group;
            for(int p=0;p<6;++p)if(group>=0 && (group==2 || ((axes[p][1]==3)==(group==1))))
                q=std::max(q,std::abs(s.sums[p]));
            std::cout<<bl<<'\t'<<sample<<'\t'<<j<<'\t'<<label<<'\t'<<(twin?0:wa[j])<<'\t'<<(twin?0:wt[j])<<'\t'<<q;
            for(int v:s.sums)std::cout<<'\t'<<v;for(auto v:fixed)std::cout<<'\t'<<v;
            for(int p=0;p<6;++p){
                auto [a,b]=axes[p];std::vector<int> planes(geom.g.V/(geom.g.len[a]*geom.g.len[b]));
                for(int x=0;x<geom.g.V;++x){
                    int ix=0;for(int h=0;h<4;++h)if(h!=a && h!=b)ix=ix*geom.g.len[h]+geom.g.coord[x][h];
                    planes[ix]+=principal(s.F[6*x+p]);
                }
                int yes=0;for(int n:planes)yes+=n*s.sums[p]>0;std::cout<<'\t'<<double(yes)/planes.size();
            }
            for(int k=0;k<11;++k)std::cout<<'\t'<<obs[k];
            for(int c=0;c<3;++c)for(int k=0;k<5;++k)std::cout<<'\t'<<obs[11+c*(1+geom.g.len[3]/2)+k];
            std::cout<<'\t'<<top_visits[label]<<'\t'<<roundtrips;
            // Per-edge totals once per observation, on the duplicate free row only.
            for(int e=0;e<M;++e)std::cout<<'\t'<<(twin?sa[e]:0);
            std::cout<<'\n';
        }
    }
};
}
int main(int argc,char **argv){try{
    if(argc==2 && std::string(argv[1])=="--selftest"){
        Rail r(3,8,"winding03",883,4,6,5,60);
        for(int n=0;n<80;++n){r.step();r.audit();}
        std::cout<<"PASS immutable kernels, joined label permutations, cached fluxes and primary curls\n";return 0;
    }
    if(argc!=12)throw std::runtime_error("L T start seed warm blocks batch stride M perunit count (stiffness=640)");
    int L=positive(argv[1],3,8),T=positive(argv[2],8,32),m=positive(argv[9],2,64);
    std::string start=argv[3];if(start!="cold"&&start!="hot"&&start!="winding01"&&start!="winding03")throw std::runtime_error("start");
    int warm=positive(argv[5],0,100000),blocks=positive(argv[6],1,256),batch=positive(argv[7],1,256),stride=positive(argv[8],1,32);
    int per=positive(argv[10],3,30),nw=positive(argv[11],3,40);
    Rail r(L,T,start,std::stoull(argv[4]),m,per,nw,640);
    for(int j=0;j<warm;++j){r.step();if((j%512)==0)rss_check();}
    r.audit();r.reset();
    std::cout<<"block\tsample\trung\twalker\tswap\ttries\tqint";
    for(const std::string &prefix:{"g","f","align"})for(auto [a,b]:axes)std::cout<<'\t'<<prefix<<a<<b;
    std::cout<<"\tplaq\tpoly0\tpoly1\tpoly2\tpoly3";
    for(auto [a,b]:axes)std::cout<<"\tw"<<a<<b;
    for(char c:std::string("CXB"))for(int k=0;k<5;++k)std::cout<<'\t'<<c<<k;
    std::cout<<"\ttopvisits\tsoftroundtrips";
    for(int e=0;e<m;++e)std::cout<<"\tswapsoft"<<e;
    std::cout<<'\n'<<std::setprecision(11);
    for(int bl=0;bl<blocks;++bl){r.clear_edges();
        for(int o=0;o<batch;++o){for(int k=0;k<stride;++k)r.step();r.output(bl,o);}
        r.audit();std::cout.flush();
    }
}catch(const std::exception &e){std::cerr<<e.what()<<'\n';return 2;}
}
