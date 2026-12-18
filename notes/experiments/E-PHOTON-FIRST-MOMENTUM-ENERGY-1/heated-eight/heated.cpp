// Bent open-seam and bulk-temperature neutral replica ensemble.
#define TOPOLOGY_LIBRARY
#include "neutral.cpp"
#include <numeric>
#include <limits>

using Count=array<int,2>;
int cl(int v){return v==0?0:(v==1||v==4?1:2);}
struct Box : Neutral {
    using Neutral::Neutral;
    Count bulk{},seam{};
    Count check_bulk()const{
        Count c{};
        for(int id=0;id<(int)faces.size();id++)if(!scaled(id,*this,true)){
            int k=cl(faces[id].v);if(k)c[k-1]++;
        }
        return c;
    }
    array<Count,2> seam_classes()const{
        array<Count,2> cc{};bool z=cut>0;
        for(int k=0;k<(int)order.size();k++){
            auto [x,axis]=order[k];auto pp=seams[k];int a=faces[pp[0]].v,b=faces[pp[1]].v;
            int d=(z?-1:1)*(this->a[idx(0,x,axis)]-this->a[idx(1,x,axis)]);
            int here[2]={cl(a),cl(b)},other[2]={cl(mod(a+d)),cl(mod(b-d))};
            for(int v:here)if(v)cc[z][v-1]++;
            for(int v:other)if(v)cc[!z][v-1]++;
        }
        return cc;
    }
    void local_change(int edge_no,int delta){
        if(!delta)return;
        a[edge_no]=(a[edge_no]+delta)%5;const auto& e=edge[edge_no];
        for(int k=0;k<e.n;k++){
            auto inc=e.inc[k];int& v=faces[inc.p].v;int nv=mod(v+inc.c*delta);
            if(!scaled(inc.p,*this,true)){
                int b=cl(v),c=cl(nv);if(b)bulk[b-1]--;if(c)bulk[c-1]++;
            }
            v=nv;
        }
    }
};
struct Heated:Factors {
    array<array<double,5>,16807> cdf{};
    double g,lambda;
    Heated(const Box& m,double u):Factors(m,u),g(u),lambda((1-u)/16){
        for(int k=0;k<5;k++)logw[k]=log((1-lambda)*m.w[k]+2*lambda);
        for(int ix=0;ix<16807;ix++){
            int rem=ix,n=0;array<int,5> h{};
            for(int j=0;j<5;j++){h[j]=rem%7;rem/=7;n+=h[j];}
            if(n>6)continue;
            double total=0;
            for(int z=0;z<5;z++){
                double a=0;for(int j=0;j<5;j++)a+=h[j]*logw[(j+z)%5];
                s[ix][z]=exp(a);t[ix][z]=exp(g*a);cdf[ix][z]=(total+=s[ix][z]);
            }
            for(double& z:cdf[ix])z/=total;
        }
    }
    double score(const Count& c)const{return c[0]*(logw[1]-logw[0])+c[1]*(logw[2]-logw[0]);}
    double action(const Box& x)const{return score(x.bulk)+g*score(x.seam);}
};
void segment(Box& m,const Heated& f,const vector<int>& shell,bool full,int off,int dir,int half){
    int n=full?int(m.a.size()):int(shell.size());
    int first=half*n/2,last=(half+1)*n/2,pos=(off+dir*first+n)%n;
    for(int it=first;it<last;it++){
        int b=full?pos:shell[pos];const auto& e=m.edge[b];int code=0,sc=0;
        for(int k=0;k<e.n;k++){
            auto z=e.inc[k];int v=m.faces[z.p].v;
            int kcode=m.pow7[z.c==1?v:(5-v)%5];code+=kcode;
            if(scaled(z.p,m,true))sc+=kcode;
        }
        int shift=0;double u=m.rng.u();
        if(!sc){const auto& p=f.cdf[code];shift=(u>p[0])+(u>p[1])+(u>p[2])+(u>p[3]);}
        else{
            array<double,5> p;double tot=0;
            for(int k=0;k<5;k++)tot+=(p[k]=f.s[code-sc][k]*f.t[sc][k]);
            u*=tot;while(shift<4&&(u-=p[shift])>0)shift++;
        }
        m.local_change(b,shift);pos=dir==1?(pos==n-1?0:pos+1):(pos==0?n-1:pos-1);
    }
}
double heat_prob(const vector<unique_ptr<Box>>& x,const vector<unique_ptr<Heated>>& f){
    // Exact finite assignment average over the six end rungs. Gauge away
    // row and column constants before exponentiating to avoid underflow.
    constexpr int K=6;int base=int(x.size())-K;double a[K][K];
    for(int i=0;i<K;i++)for(int j=0;j<K;j++)a[i][j]=f[base+i]->action(*x[base+j])-f[base]->action(*x[base+j]);
    for(int i=0;i<K;i++){double max=*max_element(a[i],a[i]+K);for(double &z:a[i])z=exp(z-max);}
    array<double,1<<K> dp{};dp[0]=1;
    for(int mask=0;mask<(1<<K)-1;mask++){
        int i=__builtin_popcount((unsigned)mask);
        if(i==K-1)continue;
        for(int j=0;j<K;j++)if(!(mask&(1<<j)))dp[mask|(1<<j)]+=dp[mask]*a[i][j];
    }
    double yes=0,all=0;
    for(int j=0;j<K;j++){double v=dp[((1<<K)-1)^(1<<j)]*a[K-1][j];all+=v;if(x[base+j]->cut)yes+=v;}
    if(!(all>0))throw runtime_error("permutation normalization");
    return yes/all;
}
double native_spatial_peak(const Box& m){
    // Spatial faces have identical curvature in the split and joined charts.
    double v=0;
    for(int cp=0;cp<2;cp++){
        array<int,3> sum{};
        for(int x=0;x<m.V;x++)for(int j=0;j<3;j++){
            const int axes[3]={0,1,3};
            int w=m.faces[6*(cp*m.V+x)+axes[j]].v;
            sum[j]+=w>2?w-5:w;
        }
        const int areas[3]={m.d[0]*m.d[1],m.d[0]*m.d[2],m.d[1]*m.d[2]};
        for(int j=0;j<3;j++)v=max(v,abs(sum[j]*areas[j]/(5.*m.V)));
    }
    return v;
}
#ifndef HEATED_LIBRARY
int main(int argc,char**argv){
    if(argc!=15){cerr<<"Lx Ly Lz s intervals start burn sweeps seed odds stride fullperiod nodes fast\n";return 2;}
    I4 dims;for(int i=0;i<4;i++)dims[i]=atoi(argv[i+1]);
    int N=atoi(argv[5]),init=atoi(argv[6]),burn=atoi(argv[7]),count=atoi(argv[8]),seed=atoi(argv[9]),stride=atoi(argv[11]),period=atoi(argv[12]);double K=atof(argv[10]);
    if(N<6||init<0||stride<1||period<1||K<=0||count<128)return 2;
    ofstream diag(argv[13]),fast(argv[14]);Rng rr{uint64_t(seed)};
    vector<unique_ptr<Box>> stage;vector<unique_ptr<Heated>> f;vector<int> walker(N+1),seen(N+1,-1),trips(N+1),edge(N),off(N+1),dir(N+1);
    for(int i=0;i<=N;i++){
        auto m=make_unique<Box>(dims,rr.next(),init<6?init:2+init%2);
        if(init>=6)for(int b=4*m->V;b<8*m->V;b++)m->a[b]=mod(-m->a[b]);
        m->cut=(i+init)%2?m->order.size():0;m->rebuild(m->cut);
        m->bulk=m->check_bulk();m->seam=m->seam_classes()[m->cut>0];rss_guard();
        f.push_back(make_unique<Heated>(*m,double(i)/N));stage.push_back(std::move(m));walker[i]=i;
    }
    vector<int> shell;for(int b=0;b<(int)stage[0]->a.size();b++){int t=(b/4/stage[0]->S)%dims[3];if(t<=1||t>=dims[3]-2)shell.push_back(b);}
    cout<<"t sewn walker0 walker1 trips energy";for(int i=0;i<6;i++)cout<<" twist"<<i;
    for(int i=0;i<12;i++)cout<<" plane"<<i;for(int i=0;i<12;i++)cout<<" flux"<<i;
    for(int i=0;i<N;i++)cout<<" a"<<i;for(auto& k:endpoint(*stage[N]).names)cout<<' '<<k;cout<<'\n'<<setprecision(12);
    diag<<"t node sewn slope";for(int i=0;i<6;i++)diag<<" twist"<<i;
    for(int i=0;i<12;i++)diag<<" plane"<<i;for(int i=0;i<12;i++)diag<<" flux"<<i;diag<<" bulk1 bulk2\n"<<setprecision(12);
    fast<<"t half sewn rb walker0 walker1 spatial_peak\n"<<setprecision(15);
    for(int t=-burn;t<count;t++){
        bool full=(t+burn)%period==0;
        int n=full?int(stage[0]->a.size()):int(shell.size());
        for(int j=0;j<=N;j++){off[j]=rr.next()%n;dir[j]=(rr.next()&1)?1:-1;}
        for(int half=0;half<2;half++){
            for(int j=0;j<=N;j++){
                auto& m=*stage[j];auto& h=*f[j];segment(m,h,shell,full,off[j],dir[j],half);
                if(half==1){
                    m.twist_heatbath(h,h.g);
                    if(full){m.redundant_center();winding(m,h,h.g,t+burn<period*3);m.bulk=m.check_bulk();}
                }
                auto seam=m.seam_classes();double d=h.g*(h.score(seam[1])-h.score(seam[0]))+log(K);
                double u=rr.u();bool flag=log(u+1e-300)-log1p(-u)<d;
                relabel(m,flag);m.seam=seam[flag];
            }
            for(int j=half;j<N;j+=2){
                auto& a=*stage[j];auto& b=*stage[j+1];
                double delta=f[j]->action(b)+f[j+1]->action(a)-f[j]->action(a)-f[j+1]->action(b);
                if(log(rr.u()+1e-300)<delta){
                    swap(stage[j],stage[j+1]);swap(walker[j],walker[j+1]);
                    if(t>=0)edge[j]++;
                }
            }
            if(t>=0){
                for(int j:{0,N}){int id=walker[j],end=j==N;if(seen[id]!=end&&seen[id]>=0)trips[id]++;seen[id]=end;}
                fast<<t<<' '<<half<<' '<<(stage[N]->cut>0)<<' '<<heat_prob(stage,f)<<' '<<walker[0]<<' '<<walker[N]<<' '<<native_spatial_peak(*stage[N])<<'\n';
            }
        }
        if((t+burn)%128==0){
            rss_guard();for(auto& v:stage){
                v->check();if(v->bulk!=v->check_bulk()||v->seam!=v->seam_classes()[v->cut>0])throw runtime_error("class count mismatch");
            }
        }
        // Include warmup views at the hot and physical ends, for direct relaxation checks.
        if(t%128==0){
            for(int j=0;j<=N;j++){
                if(t<0 && j!=0 && j!=N)continue;
                auto& m=*stage[j];bool sewn=m.cut>0;
                diag<<t<<' '<<j<<' '<<sewn<<' '<<f[j]->score(m.seam);for(auto& triple:m.twist)for(int z:triple)diag<<' '<<z;
                for(double z:twisted_planes(m,sewn))diag<<' '<<z;for(double z:twisted_coherent(m,sewn))diag<<' '<<z;
                diag<<' '<<m.bulk[0]<<' '<<m.bulk[1]<<'\n';
            }
        }
        if(t<0||t%stride)continue;
        auto& m=*stage[N];bool sewn=m.cut>0;
        cout<<t<<' '<<sewn<<' '<<walker[0]<<' '<<walker[N]<<' '<<accumulate(trips.begin(),trips.end(),0)<<' '<<f[N]->score(m.seam);
        for(auto& tr:m.twist)for(int z:tr)cout<<' '<<z;for(double z:twisted_planes(m,sewn))cout<<' '<<z;
        for(double z:twisted_coherent(m,sewn))cout<<' '<<z;for(int z:edge)cout<<' '<<z;
        for(double z:endpoint(m).values)cout<<' '<<z;cout<<'\n';
    }
    return cout&&diag&&fast?0:3;
}
#endif
