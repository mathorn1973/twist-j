// Exact replica exchange on orientation-labelled five-column apertures.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main primary_entry
#include "../sampler.cpp"
#undef main
#pragma GCC diagnostic pop
#include <map>
#include <sys/resource.h>
namespace {
#include "sheet_kernel.inc"
void check_rss(){
    struct rusage ru{};if(getrusage(RUSAGE_SELF,&ru)!=0)throw std::runtime_error("RSS unreadable");
#ifdef __APPLE__
    long bytes=ru.ru_maxrss;
#else
    long bytes=ru.ru_maxrss*1024;
#endif
    if(bytes>1024L*1024*1024)throw std::runtime_error("1 GiB RSS cap");
}
}

#include <memory>
struct OpenFaces {
    int p, copies;std::vector<int> marked;
    std::vector<unsigned char> mask;
    std::array<std::vector<int>,6> rim;
    OpenFaces(const Geometry &g,int plane):p(plane),copies(g.V/int(g.columns[plane].size())),mask(4*g.V){
        std::vector<bool> select(6*g.V,false);
        auto [a,b]=axes[plane];int nx=g.len[a],ny=g.len[b];
        rim[plane]={0,nx/2,nx*(ny/2),nx/2+nx*(ny/2),nx/4+nx*(ny/4)};
        const int required=5*g.L*g.T/copies;
        for(int offset=1;int(rim[plane].size())<required;++offset){
            int c=(nx*ny/4+rim[plane][(offset-1)%5]+(offset-1)/5)%(nx*ny);
            if(std::find(rim[plane].begin(),rim[plane].end(),c)==rim[plane].end())rim[plane].push_back(c);
        }
        auto ordered=rim[plane];std::sort(ordered.begin(),ordered.end());
        if(std::adjacent_find(ordered.begin(),ordered.end())!=ordered.end())throw std::runtime_error("duplicate aperture column");
        for(int col:rim[plane])for(int x:g.columns[plane][col]){select[6*x+plane]=true;marked.push_back(6*x+plane);}
        for(size_t e=0;e<mask.size();++e)for(int n=0;n<6;++n)if(select[g.incident[e][n]])mask[e]|=1<<n;
    }
    std::array<int,3> hist(const Lattice &lat)const{
        std::array<int,3> out{};
        for(int f:marked)++out[std::abs(principal(lat.F[f]))];return out;
    }
    int core(const Lattice& lat)const{
        int s=0;for(int x=0;x<lat.g.V;++x)s+=principal(lat.F[6*x+p]);
        for(int f:marked)s-=principal(lat.F[f]);return s;
    }
    void randomize(Lattice &lat) const{
        // Every marked direction-p column is free at the open end; conditional
        // uniform draws on the boundary columns have a single mod-five constraint.
        for(int p=0;p<6;++p)if(!rim[p].empty()){auto root=rim[p][0];for(int c:rim[p])if(c!=root)lat.lift(p,c,root,lat.digit());}
    }
};
struct BoundaryLadder {
    int L,T,M,H;std::vector<int> core;
    Cut lookup;
    std::vector<AuxKernel> kernels;
    std::vector<std::unique_ptr<Lattice>> replica;
    std::vector<OpenFaces> layouts;
    std::vector<int> plane;
    std::vector<int> identity,origin,visited,round;
    std::vector<std::array<int,3>> hists;
    std::vector<int> swaps;
    std::array<int,6> classes(const Lattice& lat,int& spatial_state)const{
        std::array<int,6> rounded{},sum{};int dominant=0,den=5*lat.g.L*lat.g.T;
        for(int p=0;p<6;++p){
            auto [a,b]=axes[p];for(int x=0;x<lat.g.V;++x)sum[p]+=principal(lat.F[6*x+p]);
            int copies=lat.g.V/(lat.g.len[a]*lat.g.len[b]);rounded[p]=std::lround(double(sum[p])/(5*copies));
            if(p==0||p==1||p==3)dominant=std::max(dominant,std::abs(sum[p]));
        }
        spatial_state=4*dominant<=den?0:-1;
        if(4*dominant>=3*den)for(int p:{0,1,3})if(std::abs(sum[p])==dominant){
            auto [a,b]=axes[p];const int c=3-a-b;int copies=lat.g.L*lat.g.T;
            std::vector<int> plane_sum(copies);
            for(int x=0;x<lat.g.V;++x){int key=lat.g.coord[x][c]*lat.g.T+lat.g.coord[x][3];plane_sum[key]+=principal(lat.F[6*x+p]);}
            int aligned=0;for(int z:plane_sum){if(z%5)throw std::runtime_error("nonintegral plane winding");aligned+=(z*sum[p]>0);}
            if(5*aligned>=3*copies)spatial_state=1;
        }
        return rounded;
    }
    BoundaryLadder(int side,int time,int steps,const std::string &initial,u64 seed,int height=14):L(side),T(time),M(steps),H(height),core(M+1),plane(M+1),identity(M+1),origin(M+1),visited(M+1),round(M+1),hists(M+1),swaps(M){
        const Geometry g(L,T);for(int p=0;p<6;++p)layouts.emplace_back(g,p);
        for(int j=0;j<=M;++j){
            plane[j]=j%6;identity[j]=j;origin[j]=-1;
            replica.push_back(std::make_unique<Lattice>(L,T,seed+1000000007ull*j,initial));kernels.emplace_back(M,j,lookup);
            hists[j]=layouts[plane[j]].hist(*replica[j]);core[j]=layouts[plane[j]].core(*replica[j]);check_rss();
        }
    }
    int exponent(int j,int p,int score)const{
        const int ceiling=5*layouts[p].copies;
        return H*j*std::min(std::abs(score),ceiling)/(M*ceiling);
    }
    static bool dyadic(int delta,Lattice &lat){return delta>=0 || (lat.rng() & ((u64(1)<<(-delta))-1))==0;}
    void sweep(int j,int part,int parts){
        auto &lat=*replica[j];auto &k=kernels[j];auto &g=lat.g;auto &boundary=layouts[plane[j]];
        for(size_t e=lat.A.size()*part/parts;e<lat.A.size()*(part+1)/parts;++e){
            const auto &f=g.incident[e];int key=0;
            for(int i=0;i<3;++i)key=5*key+lat.F[f[i]];
            for(int i=3;i<6;++i)key=5*key+(5-lat.F[f[i]])%5;
            int mask=boundary.mask[e],d=(j && mask)?k.draw(lookup.lookup[mask][key],lat.rng):lat.kernel.draw(key,lat.rng);
            if(!d)continue;
            int delta=0;
            for(int i=0;i<6;++i)if(f[i]%6==plane[j] && ((mask>>i)&1)==0){
                int q=lat.F[f[i]];delta+=principal((q+(i<3?d:5-d))%5)-principal(q);
            }
            if(delta && !dyadic(exponent(j,plane[j],core[j]+delta)-exponent(j,plane[j],core[j]),lat))continue;
            core[j]+=delta;
            if(mask){
                for(int i=0;i<6;++i)if((mask>>i)&1){
                    int before=lat.F[f[i]],after=(before+(i<3?d:5-d))%5;
                    --hists[j][std::abs(principal(before))];++hists[j][std::abs(principal(after))];
                }
            }
            lat.A[e]=(lat.A[e]+d)%5;
            for(int i=0;i<3;++i)lat.F[f[i]]=(lat.F[f[i]]+d)%5;
            for(int i=3;i<6;++i)lat.F[f[i]]=(lat.F[f[i]]+5-d)%5;
        }
        if(j==M && part+1==parts){boundary.randomize(lat);hists[j]=boundary.hist(lat);}
    }
    bool swap_at(int j){
        std::array<int,3> n{};
        for(int f=0;f<3;++f)n[f]=hists[j+1][f]-hists[j][f];
        BigPhi num{1,0},den{1,0};
        for(int f=0;f<3;++f)if(n[f]){
            auto a=power(soft_weight(M,j,f),std::abs(n[f])),b=power(soft_weight(M,j+1,f),std::abs(n[f]));
            if(n[f]<0)std::swap(a,b);
            num=mul(num,a);den=mul(den,b);
        }
        int f=exponent(j,plane[j+1],core[j+1])+exponent(j+1,plane[j],core[j])-exponent(j,plane[j],core[j])-exponent(j+1,plane[j+1],core[j+1]);
        if(f>0){num.a<<=f;num.b<<=f;}else if(f<0){den.a<<=-f;den.b<<=-f;}
        BigPhi rest{den.a-num.a,den.b-num.b};
        bool accept=bigsign(rest.a,rest.b)<=0 || exact_draw({num,rest,{0,0},{0,0},{0,0}},replica[0]->rng)==0;
        if(accept){++swaps[j];std::swap(core[j],core[j+1]);std::swap(plane[j],plane[j+1]);std::swap(replica[j],replica[j+1]);std::swap(identity[j],identity[j+1]);std::swap(hists[j],hists[j+1]);}
        return accept;
    }
    int epoch=0;
    void step(int parts){
        for(int part=0;part<parts;++part,++epoch){
            plane[0]=replica[0]->bounded(6);hists[0]=layouts[plane[0]].hist(*replica[0]);core[0]=layouts[plane[0]].core(*replica[0]);
            for(int j=0;j<=M;++j)sweep(j,part,parts);
            for(int j=epoch%2;j<M;j+=2)swap_at(j);
            arrivals();
        }
    }
    void audit(){
        for(int j=0;j<=M;++j){replica[j]->audit();if(core[j]!=layouts[plane[j]].core(*replica[j]) || hists[j]!=layouts[plane[j]].hist(*replica[j]))throw std::runtime_error("seam count mismatch");}
        check_rss();
    }
    struct Movement {
        int trips=0, changed=0, up=0, down=0, radial_up=0, radial_down=0, spatial_up=0, spatial_down=0;
        int strong_tour_up=0,strong_tour_down=0,strong_lo=0,strong_hi=0,strong_up=0,strong_down=0;
        std::array<int,6> signed_changes{};
    } movement;
    std::vector<std::array<int,6>> departure=std::vector<std::array<int,6>>(M+1);
    std::array<int,6> previous{};
    bool evidence=false;
    bool started=false;int prior_strong=-1,current_strong=-1;
    std::vector<int> return_strength=std::vector<int>(M+1,-1),tour_tags=std::vector<int>(M+1),
        walker_last=std::vector<int>(M+1,-1),walker_tags=std::vector<int>(M+1);
    static bool spatial(const std::array<int,6>& v){return v[0]||v[1]||v[3];}
    static bool nonzero(const std::array<int,6>& v){return std::any_of(v.begin(),v.end(),[](int x){return x!=0;});}
    void reset(){
        evidence=true;movement=Movement{};prior_strong=-1;current_strong=-1;
        for(auto ptr:{&return_strength,&walker_last})std::fill(ptr->begin(),ptr->end(),-1);
        for(auto ptr:{&tour_tags,&walker_tags})std::fill(ptr->begin(),ptr->end(),0);std::fill(round.begin(),round.end(),0);std::fill(origin.begin(),origin.end(),-1);
        std::fill(visited.begin(),visited.end(),0);std::fill(swaps.begin(),swaps.end(),0);started=false;
    }
    void arrivals(){
        int a=identity[0],z=identity[M];const auto v=classes(*replica[0],current_strong);
        if(current_strong!=-1){
            movement.strong_lo+=(current_strong==0);movement.strong_hi+=(current_strong==1);
            movement.strong_up+=(prior_strong==0&&current_strong==1);movement.strong_down+=(prior_strong==1&&current_strong==0);
            prior_strong=current_strong;
            if(walker_last[a]==0&&current_strong==1)walker_tags[a]|=1;
            if(walker_last[a]==1&&current_strong==0)walker_tags[a]|=2;
            walker_last[a]=current_strong;
        }
        if(started){
            movement.radial_up+=!nonzero(previous)&&nonzero(v);movement.radial_down+=nonzero(previous)&&!nonzero(v);
            movement.spatial_up+=!spatial(previous)&&spatial(v);movement.spatial_down+=spatial(previous)&&!spatial(v);
            for(int p=0;p<6;++p)movement.signed_changes[p]+=(v[p]!=previous[p]);
        }
        started=true;previous=v;
        if(origin[a]==0 && visited[a]){
            ++movement.trips;++round[a];movement.changed+=(v!=departure[a]);
            movement.up+=!spatial(departure[a])&&spatial(v);movement.down+=spatial(departure[a])&&!spatial(v);
            if(evidence && return_strength[a]>=0 && current_strong>=0 && return_strength[a]!=current_strong)
                std::cerr<<epoch<<'\t'<<a<<'\t'<<return_strength[a]<<'\t'<<current_strong<<'\n';
            if(return_strength[a]==0 && current_strong==1){++movement.strong_tour_up;tour_tags[a]|=1;}
            if(return_strength[a]==1 && current_strong==0){++movement.strong_tour_down;tour_tags[a]|=2;}
            visited[a]=0;
        }
        departure[a]=v;return_strength[a]=current_strong;origin[a]=0;
        if(origin[z]==0)visited[z]=1;
    }

};
std::vector<double> components(const Lattice& lat){
    const auto &g=lat.g;int T=g.T,nd=T/2+1;std::vector<double> data(6*nd);std::vector<Complex> modes(6*T);
    for(int x=0;x<g.V;++x)for(int p:{0,1,3}){
        auto [i,j]=axes[p];auto u=g.coord[x];double f=lat.sine[lat.F[6*x+p]];
        modes[(2*i+j-1)*T+u[3]]+=lat.wave[u[i]]*f;
        modes[(2*j+i)*T+u[3]]-=lat.wave[u[j]]*f;
    }
    for(int k=0;k<6;++k)for(int d=0;d<nd;++d){
        for(int t=0;t<T;++t)data[k*nd+d]+=std::real(std::conj(modes[k*T+t])*modes[k*T+(t+d)%T]);
        data[k*nd+d]/=g.V;
    }
    return data;
}
void selfcheck(){
    BoundaryLadder lane(4,4,4,"hot",824931);
    for(int j=0;j<=4;++j){
        auto &lat=*lane.replica[j];auto state=lat.F;
        if(j==4){lane.layouts[lane.plane[j]].randomize(lat);std::vector<bool> marked(state.size());for(int z:lane.layouts[lane.plane[j]].marked)marked[z]=true;
            for(size_t z=0;z<state.size();++z)if(!marked[z]&&state[z]!=lat.F[z])throw std::runtime_error("opening changes interior");
            lane.hists[j]=lane.layouts[lane.plane[j]].hist(lat);
        }
    }
    for(int it=0;it<16;++it)lane.step(4);
    lane.audit();auto &lat=*lane.replica[0];auto v=lat.measure();auto pol=components(lat);
    for(int d=0;d<3;++d){double q=0;for(int k=0;k<6;++k)q+=pol[3*k+d]/6.;if(std::abs(q-v[11+d])>1e-13)throw std::runtime_error("polarization sum");}
    // Compare every single-link categorical product against all six native
    // incident factors, including the mixed signs of their oriented curls.
    for(int j:{1,2,3,4}){
        auto &h=lane.kernels[j];auto &l=*lane.replica[j];for(size_t e=0;e<l.A.size();++e){
            int mask=lane.layouts[lane.plane[j]].mask[e];if(!mask)continue;auto &faces=l.g.incident[e];int key=0;
            for(int u=0;u<6;++u){int f=l.F[faces[u]];key=5*key+(u<3?f:(5-f)%5);}
            auto masses=h.masses(lane.lookup.lookup[mask][key]);
            for(int d=0;d<5;++d){BigPhi prod{1,0};for(int u=0;u<6;++u){int f=(l.F[faces[u]]+(u<3?d:5-d))%5;auto w=weight[f];prod=mul(prod,((mask>>u)&1)?soft_weight(4,j,f):BigPhi{long(w.a),long(w.b)});}
                if(prod.a!=masses[d].a || prod.b!=masses[d].b)throw std::runtime_error("conditional disagrees with full action");
            }
        }
    }
    // Check every possible one-link change of the exterior flux score by
    // editing the links and directly summing the complement of the aperture.
    auto &l=*lane.replica[2];const auto &lay=lane.layouts[lane.plane[2]];
    for(size_t e=0;e<l.A.size();++e){auto &faces=l.g.incident[e];int mask=lay.mask[e];
        for(int d=0;d<5;++d){int before=lay.core(l),change=0;auto F=l.F;
            for(int i=0;i<6;++i){int q=l.F[faces[i]],w=(q+(i<3?d:5-d))%5;
                if(faces[i]%6==lay.p && !((mask>>i)&1))change+=principal(w)-principal(q);
                l.F[faces[i]]=w;
            }
            if(before+change!=lay.core(l))throw std::runtime_error("core conductance increment");l.F.swap(F);
        }
    }
    auto action=[&](const Lattice& l,int plane,int j){BigPhi z{1,0};z.a<<=lane.exponent(j,plane,lane.layouts[plane].core(l));std::vector<bool> cut(l.F.size());for(int f:lane.layouts[plane].marked)cut[f]=true;
        for(size_t f=0;f<l.F.size();++f){auto w=weight[l.F[f]];z=mul(z,cut[f]?soft_weight(4,j,l.F[f]):BigPhi{long(w.a),long(w.b)});}return z;};
    for(int j=0;j<4;++j){
        auto &x=*lane.replica[j],&y=*lane.replica[j+1];auto base=mul(action(x,lane.plane[j],j),action(y,lane.plane[j+1],j+1)),swapped=mul(action(x,lane.plane[j],j+1),action(y,lane.plane[j+1],j));
        BigPhi num{1,0},den{1,0};for(int f=0;f<3;++f){int d=lane.hists[j+1][f]-lane.hists[j][f];
            auto a=power(soft_weight(4,j,f),std::abs(d)),b=power(soft_weight(4,j+1,f),std::abs(d));if(d<0)std::swap(a,b);num=mul(num,a);den=mul(den,b);}
        int f=lane.exponent(j,lane.plane[j+1],lane.core[j+1])+lane.exponent(j+1,lane.plane[j],lane.core[j])-lane.exponent(j,lane.plane[j],lane.core[j])-lane.exponent(j+1,lane.plane[j+1],lane.core[j+1]);
        if(f>0){num.a<<=f;num.b<<=f;}else if(f<0){den.a<<=-f;den.b<<=-f;}
        auto left=mul(num,base),right=mul(den,swapped);if(left.a!=right.a||left.b!=right.b)throw std::runtime_error("direct exchange law disagrees");
    }
    std::cout<<"PASS physical polarization reconstruction, mixed-action conditionals, open-rim shifts, routed curls, direct action swap odds and histograms\n";
}
int main(int argc,char**v){try{
    if(argc==2 && std::string(v[1])=="--selftest"){selfcheck();return 0;}
    if(argc!=11)throw std::runtime_error("L T intervals parts start seed burn blocks per_block bias_height");
    int L=positive(v[1],4,8),T=positive(v[2],4,16),M=positive(v[3],4,100),parts=positive(v[4],1,32);
    int burn=positive(v[7],0,131072),blocks=positive(v[8],1,2048),batch=positive(v[9],1,8192);
    std::string initial=v[5];if(initial!="cold" && initial!="hot" && initial!="winding01" && initial!="winding03")throw std::runtime_error("unknown start");
    BoundaryLadder lane(L,T,M,initial,std::stoull(v[6]),positive(v[10],0,32));for(int i=0;i<burn;++i){lane.step(parts);if(i%1024==0)lane.audit();}
    int nd=T/2+1;auto before=lane.replica[0]->signed_flux();
    std::cout<<"block\tplaquette\tpoly0\tpoly1\tpoly2\tpoly3";
    for(auto [i,j]:axes)std::cout<<"\twind"<<i<<j;
    for(char q:{'C','X','B'})for(int d=0;d<nd;++d)std::cout<<'\t'<<q<<d;
    for(auto name:{"global","flux","moves","global_sq"})for(auto [i,j]:axes)std::cout<<'\t'<<name<<i<<j;
    std::cout<<"\tglobal_norm2";for(int k=0;k<6;++k)for(int d=0;d<nd;++d)std::cout<<"\tpol"<<k<<"_"<<d;
    std::cout<<"\tstrong_high_samples\tstrong_low_samples\tstrong_high_segments\tstrong_low_segments\tstrong_up\tstrong_down\tstrong_tour_up\tstrong_tour_down\ttour_labels_bidir\twalker_labels_bidir";
    std::cout<<"\topen_core_abs\topen_core_high\troundtrips\tchanged\treturn_spatial_up\treturn_spatial_down\tradial_up\tradial_down\tspatial_up\tspatial_down\tspatial_samples\tnonzero_samples\tlabels";
    for(auto [i,j]:axes)std::cout<<"\tclass_changes"<<i<<j;
    for(int j=0;j<M;++j)std::cout<<"\tswap"<<j;
    std::cout<<'\n'<<std::setprecision(17);lane.reset();
    for(int b=0;b<blocks;++b){
        auto old=lane.movement;auto swaps=lane.swaps;std::vector<double> sum(17+3*nd),pol(6*nd);
        std::array<double,6> fixed{},sq{};std::array<int,6> moves{};int nsp=0,nrad=0,nhigh=0,strong_high=0,strong_low=0;double abs_core=0;
        for(int t=0;t<batch;++t){
            lane.step(parts);auto &lat=*lane.replica[0];auto v0=lat.measure(),orient=components(lat);auto f=lat.signed_flux();
            for(size_t k=0;k<sum.size();++k)sum[k]+=v0[k];for(size_t k=0;k<pol.size();++k)pol[k]+=orient[k];
            for(int k=0;k<6;++k){moves[k]+=(f[k]!=before[k]);fixed[k]+=f[k];double g=v0[11+3*nd+k];sq[k]+=g*g;}
            double bulk=std::abs(lane.core[M])/(5.*lane.layouts[lane.plane[M]].copies);abs_core+=bulk;nhigh+=(bulk>=.5);
            strong_high+=(lane.current_strong==1);strong_low+=(lane.current_strong==0);
            before=f;nsp+=lane.spatial(lane.previous);nrad+=lane.nonzero(lane.previous);
        }
        std::cout<<b;for(double x:sum)std::cout<<'\t'<<x/batch;for(double x:fixed)std::cout<<'\t'<<x/batch;
        for(int x:moves)std::cout<<'\t'<<x;for(double x:sq)std::cout<<'\t'<<x/batch;
        std::cout<<'\t'<<std::accumulate(sq.begin(),sq.end(),0.)/batch;for(double x:pol)std::cout<<'\t'<<x/batch;
        auto w=lane.movement;for(int x:{strong_high,strong_low,w.strong_hi-old.strong_hi,w.strong_lo-old.strong_lo,w.strong_up-old.strong_up,w.strong_down-old.strong_down,w.strong_tour_up-old.strong_tour_up,w.strong_tour_down-old.strong_tour_down})std::cout<<'\t'<<x;
        std::cout<<'\t'<<std::count(lane.tour_tags.begin(),lane.tour_tags.end(),3)<<'\t'<<std::count(lane.walker_tags.begin(),lane.walker_tags.end(),3);
        std::cout<<'\t'<<abs_core/batch<<'\t'<<nhigh;
        for(int x:{w.trips-old.trips,w.changed-old.changed,w.up-old.up,w.down-old.down,w.radial_up-old.radial_up,w.radial_down-old.radial_down,w.spatial_up-old.spatial_up,w.spatial_down-old.spatial_down,nsp,nrad})std::cout<<'\t'<<x;
        std::cout<<'\t'<<std::count_if(lane.round.begin(),lane.round.end(),[](int x){return x>0;});
        for(int k=0;k<6;++k)std::cout<<'\t'<<w.signed_changes[k]-old.signed_changes[k];
        for(int j=0;j<M;++j)std::cout<<'\t'<<lane.swaps[j]-swaps[j];std::cout<<std::endl;lane.audit();
    }
}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}return 0;}
