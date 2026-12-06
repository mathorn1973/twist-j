// An extended physical/flux-biased measure. Only one plaquette orientation is biased at a time.
#define main legacy_entry_unused
#include "../sampler.cpp"
#undef main
#include <sys/resource.h>
#include <fstream>
namespace {
struct Bias { int exp, num; };
Bias one(){return {0,1024};}
long double value(Bias b){return std::ldexp(static_cast<long double>(b.num)/1024,b.exp);}
bool pass(Bias next,Bias prev,Lattice& l){
    int e=next.exp-prev.exp;
    unsigned a=next.num,b=prev.num;
    if(e>=1 || (e==0 && a>=b))return true;
    if(e<0 && a>b){b*=2;++e;}
    for(int k=-e;k>0;){int m=std::min(k,32);if((l.rng()>>(64-m))!=0)return false;k-=m;}
    return a==b || unsigned(l.bounded(b))<a;
}
struct Biased {
    Lattice l;
    std::array<int,6> sums{}, nplanes{};
    std::array<std::vector<Bias>,6> table;
    int label=6;
    Biased(int L,int T,u64 seed,std::string start,int amplitude,int tilt):l(L,T,seed,start){
        for(int p=0;p<6;++p){
            auto ij=axes[p];int area=l.g.len[ij[0]]*l.g.len[ij[1]];
            nplanes[p]=l.g.V/area;
            table[p].resize(2*nplanes[p]+2);
            // Widths scale as the number of parallel planes divided by the plane area.
            double scale=double(nplanes[p])/area;
            for(std::size_t k=0;k<table[p].size();++k){
                double x=double(k)/nplanes[p]/.93;
                double bell= x<1? std::pow(std::sin(std::acos(-1.)*x),2):0.;
                double ramp= x<1? x*x*(3-2*x):std::max(0.,1.-3*(x-1));
                double z=std::min(145.,scale*(amplitude*bell+tilt*ramp));
                int ex=int(std::floor(z));int n=int(std::floor(1024*std::exp2(z-ex)+.5));
                table[p][k]=(n==2048?Bias{ex+1,1024}:Bias{ex,n});
            }
        }
        refresh();
    }
    void refresh(){sums={};for(int x=0;x<l.g.V;++x)for(int p=0;p<6;++p)sums[p]+=principal(l.F[6*x+p]);}
    Bias at(int p,int s)const{
        if(p==6)return one();
        if(s%5)throw std::runtime_error("nonintegral global sheet count");
        std::size_t k=std::abs(s/5);
        return k<table[p].size()?table[p][k]:one();
    }
    long double rw() const{
        long double z=1.;for(int p=0;p<6;++p)z+=value(at(p,sums[p]));
        return 7./z;
    }
    void sweep(){
        for(int n=0;n<8;++n){
            int other=l.bounded(7);
            if(pass(at(other,other==6?0:sums[other]),at(label,label==6?0:sums[label]),l))label=other;
        }
        for(std::size_t e=0;e<l.A.size();++e){
            const auto& ix=l.g.incident[e];int key=0;
            for(int i=0;i<3;++i)key=5*key+l.F[ix[i]];
            for(int i=3;i<6;++i)key=5*key+(5-l.F[ix[i]])%5;
            int d=l.kernel.draw(key,l.rng);if(!d)continue;
            std::array<int,3> diff{},ori{},plus{},minus{};
            bool ok=true;
            for(int i=0;i<3;++i){
                int a=l.F[ix[i]],b=l.F[ix[i+3]],p=ix[i]%6;
                ori[i]=p;plus[i]=(a+d)%5;minus[i]=(b+5-d)%5;
                diff[i]=principal(plus[i])+principal(minus[i])-principal(a)-principal(b);
                if(label==p && diff[i] && !pass(at(p,sums[p]+diff[i]),at(p,sums[p]),l))ok=false;
            }
            if(!ok)continue;
            l.A[e]=(l.A[e]+d)%5;
            for(int i=0;i<3;++i){l.F[ix[i]]=plus[i];l.F[ix[i+3]]=minus[i];sums[ori[i]]+=diff[i];}
        }
        for(int a=0;a<4;++a){
            int d=l.digit();if(!d)continue;
            for(int x=0;x<l.g.V;++x)if(!l.g.coord[x][a])l.A[4*x+a]=(l.A[4*x+a]+d)%5;
        }
    }
    void audit(){auto before=sums;refresh();l.audit();if(before!=sums)throw std::runtime_error("incremental flux mismatch");}
};
void rss(){struct rusage r{}; getrusage(RUSAGE_SELF,&r);
#ifdef __APPLE__
    auto b=r.ru_maxrss;
#else
    auto b=1024L*r.ru_maxrss;
#endif
    if(b>1024L*1024*1024)throw std::runtime_error("RSS limit");
}
}
int main(int argc,char** argv){try{
    if(argc==2 && std::string(argv[1])=="--selftest"){
        Biased b(3,5,81,"winding01",24,12);for(int k=0;k<64;++k){b.sweep();b.audit();}
        for(int p=0;p<6;++p)for(int i=-b.nplanes[p];i<=b.nplanes[p];++i){
            auto a=b.at(p,5*i),c=b.at(p,5*(i+1));
            if(std::abs(value(a)*std::min(1.L,value(c)/value(a))-value(c)*std::min(1.L,value(a)/value(c)))>1e-8*std::max(value(a),value(c)))throw std::runtime_error("balance");
        }
        std::cout<<"PASS physical proposal, bias balance, cached curl and global flux\n";return 0;
    }
    if(argc!=11)throw std::runtime_error("L T seed start burn blocks batch stride peak tilt");
    int L=positive(argv[1],3,8),T=positive(argv[2],4,64),burn=positive(argv[5],0,1000000),blocks=positive(argv[6],1,100000),batch=positive(argv[7],1,4096),stride=positive(argv[8],1,1000);
    std::string start=argv[4]; if(start!="cold"&&start!="hot"&&start!="winding01"&&start!="winding03")throw std::runtime_error("invalid start");
    Biased b(L,T,std::stoull(argv[3]),start,positive(argv[9],0,180),positive(argv[10],0,120));
    int h=1+T/2;std::vector<std::string> names={"plaquette","poly0","poly1","poly2","poly3"};
    auto name=[](int p){return std::to_string(axes[p][0])+std::to_string(axes[p][1]);};
    for(int p=0;p<6;++p)names.push_back("wind"+name(p));
    for(char c:std::string("CXB"))for(int k=0;k<h;++k)names.push_back(std::string(1,c)+std::to_string(k));
    for(auto pre:{"global","flux","global_sq"})for(int p=0;p<6;++p)names.push_back(pre+name(p));
    names.push_back("global_norm2");
    std::cout<<"block\trw\trw2\tphys";for(auto n:names)std::cout<<'\t'<<n;
    for(auto pre:{"moves","vislow","vishigh","trips","nexc","rawmax","rawmin","wexc"})for(int p=0;p<6;++p)std::cout<<'\t'<<pre<<name(p);
    std::cout<<'\n'<<std::setprecision(16);
    for(int i=0;i<burn;++i){b.sweep();if(i%128==0){rss();b.audit();}}
    std::array<int,6> state{};auto prev=b.l.signed_flux();
    for(int k=0;k<blocks;++k){
       std::vector<long double> sums(names.size());long double sw=0,sw2=0;int phys=0;
       std::array<std::array<double,6>,8> diag{};diag[5].fill(-1e99);diag[6].fill(1e99);
       for(int j=0;j<batch;++j){
          for(int n=0;n<stride;++n)b.sweep();
          auto obs=b.l.measure();auto f=b.l.signed_flux();long double w=b.rw();
          sw+=w;sw2+=w*w;phys+=b.label==6;
          for(auto v:f)obs.push_back(v);
          double norm=0;
          for(int p=0;p<6;++p){
              double m=double(b.sums[p])/(5*b.nplanes[p]);
              if(std::abs(m-obs[11+3*h+p])>1e-12)throw std::runtime_error("observable/global mismatch");
              obs.push_back(m*m);norm+=m*m;diag[0][p]+=(prev[p]!=f[p]);
              if(std::abs(m)<=.25){diag[1][p]++;if(state[p]==2)diag[3][p]++;state[p]=1;}
              if(std::abs(m)>=.70){diag[2][p]++; if(state[p]==1)state[p]=2;}
              diag[4][p]+=(std::abs(m)>=.70);diag[5][p]=std::max(diag[5][p],m);diag[6][p]=std::min(diag[6][p],m);
              if(std::abs(m)>=.70)diag[7][p]+=double(w);
          }
          prev=f;obs.push_back(norm);for(std::size_t i=0;i<sums.size();++i)sums[i]+=w*obs[i];
       }
       b.audit();rss();std::cout<<k<<'\t'<<double(sw/batch)<<'\t'<<double(sw2/batch)<<'\t'<<phys;
       for(auto s:sums)std::cout<<'\t'<<double(s/batch);
       for(auto a:diag)for(auto v:a)std::cout<<'\t'<<v;
       std::cout<<std::endl;
    }
}catch(const std::exception& ex){std::cerr<<ex.what()<<'\n';return 2;}return 0;}
