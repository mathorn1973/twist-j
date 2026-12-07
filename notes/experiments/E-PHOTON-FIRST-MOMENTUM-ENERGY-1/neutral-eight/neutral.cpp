// An exact expanded-ensemble purity measurement via opening both temporal cuts.
#include "neutral.hpp"
#include <memory>
#include <iomanip>
#include <numeric>
#include "neutral_endpoint.hpp"
#include <sys/resource.h>
#include <unistd.h>

void relabel(Neutral& m,bool sewn){
    if(sewn==(m.cut>0))return;
    for(int k=0;k<(int)m.order.size();k++)m.toggle(k);
    m.cut=sewn?m.order.size():0;
}
array<double,2> slopes(const Neutral& m,const Factors& f){
    array<double,2> val{};
    bool cross=m.cut>0;
    for(int k=0;k<(int)m.order.size();k++){
        auto [z,ax]=m.order[k];auto pp=m.seams[k];
        int a=m.faces[pp[0]].v,b=m.faces[pp[1]].v;
        int d=(cross?-1:1)*(m.a[m.idx(0,z,ax)]-m.a[m.idx(1,z,ax)]);
        val[cross]+=f.logw[a]+f.logw[b];
        val[!cross]+=f.logw[mod(a+d)]+f.logw[mod(b-d)];
    }
    return val;
}
void local(Neutral& m,Factors& f,const vector<int>& shell,bool full){
    int n=full?int(m.a.size()):int(shell.size()),pos=m.rng.next()%n;bool backwards=(m.rng.next()&1);
    for(int k=0;k<n;k++){
        int b=full?pos:shell[pos];
        const auto &e=m.edge[b];int code=0,sc=0;
        for(int h=0;h<e.n;h++){
            auto z=e.inc[h];int v=m.faces[z.p].v;
            int d=m.pow7[z.c==1?v:(5-v)%5];code+=d;
            if(scaled(z.p,m,true))sc+=d;
        }
        double u=m.rng.u();int shift;
        if(!sc){
            const auto& p=m.table[code];shift=(u>p[0])+(u>p[1])+(u>p[2])+(u>p[3]);
        }else{
            array<double,5> p;double total=0;
            for(int j=0;j<5;j++){total+=(p[j]=f.s[code-sc][j]*f.t[sc][j]);}
            shift=0;u*=total;while(shift<4 && (u-=p[shift])>0)shift++;
        }
        m.change(b,shift);pos=backwards?(pos?pos-1:n-1):(pos==n-1?0:pos+1);
    }
}
void winding(Neutral& m,Factors& f,double g,bool audit){
    bool sewn=m.cut>0;int which=m.rng.next()%6,i=0,p=which;while(p>=3-i){p-=3-i;i++;}int j=i+1+p;
    int nx=m.d[i],ny=m.d[j]*(sewn && j==3?2:1),n=nx*ny;
    if(nx<2||ny<2)return;
    int dx=1,dy=1;for(int k=0;k<i;k++)dx*=m.d[k];for(int k=0;k<j;k++)dy*=m.d[k];
    auto col=[&](int cp,int x){return (x/dx)%nx+nx*((x/dy)%m.d[j]+(sewn&&j==3?cp*m.d[3]:0));};
    for(int group=0;group<(sewn?1:2);group++){
        int first=group,end=sewn?2:group+1;
        vector<array<double,5>> prob(n),suffix(n+1);
        for(int cp=first;cp<end;cp++)for(int x=0;x<m.V;x++){
            int id=6*(cp*m.V+x)+which,v=m.faces[id].v;auto &q=prob[col(cp,x)];
            double factor=scaled(id,m,true)?g:1;
            for(int a=0;a<5;a++)q[a]+=factor*f.logw[(v+a)%5];
        }
        for(auto& q:prob){double high=*max_element(q.begin(),q.end()),sum=0;for(double& v:q){v=exp(v-high);sum+=v;}for(double& v:q)v/=sum;}
        suffix[n][0]=1;
        for(int k=n-1;k>=0;k--)for(int y=0;y<5;y++)for(int z=0;z<5;z++)suffix[k][y]+=prob[k][z]*suffix[k+1][mod(y-z)];
        int rem=0;vector<int> shift(n),vi(n),vj(n);
        const bool electric=j==3;
        for(int k=0;k<n;k++){
            double amount=m.rng.u()*(electric?1:suffix[k][rem]);int s=0;
            while(s<4&&(amount-=prob[k][s]*(electric?1:suffix[k+1][mod(rem-s)]))>0)s++;
            shift[k]=s;rem=mod(rem-s);
        }
        if(!electric&&rem)throw runtime_error("fibre closure");
        auto action=[&](){double v=0;for(int k=0;k<(int)m.faces.size();k++)v+=(scaled(k,m,true)?g:1)*f.logw[m.faces[k].v];return v;};
        double old=0,expected=0;
        if(audit){
            old=action();
            for(int c=first;c<end;c++)for(int x=0;x<m.V;x++){
                int k=6*(c*m.V+x)+which,v=m.faces[k].v;
                expected+=(scaled(k,m,true)?g:1)*(f.logw[mod(v+shift[col(c,x)])]-f.logw[v]);
            }
        }
        if(electric){
            int sink=nx*(ny-1);shift[sink]=mod(shift[sink]+rem);
            m.shift_twist(sewn?1:group,i,rem);
        }
        for(int k=n-1;k>0;k--){int parent;if(k%nx){parent=k-1;vj[k]=mod(-shift[k]);}else{parent=k-nx;vi[k]=shift[k];}shift[parent]=mod(shift[parent]+shift[k]);}
        for(int c=first;c<end;c++)for(int x=0;x<m.V;x++){int k=col(c,x);m.change(m.idx(c,x,i),mod(vi[k]));m.change(m.idx(c,x,j),mod(vj[k]));}
        if(audit&&abs(action()-old-expected)>1e-5)throw runtime_error("fibre action difference");
    }
}

void rss_guard(){
            struct rusage usage{};getrusage(RUSAGE_SELF,&usage);
            long long bytes=usage.ru_maxrss;
#ifndef __APPLE__
            bytes*=1024;
#endif
            if(bytes>4LL*1024*1024*1024)_exit(137);
}
#ifndef TOPOLOGY_LIBRARY
int main(int argc,char**argv){
    if(argc!=14){cerr<<"Lx Ly Lz s intervals start burn sweeps seed odds stride global-period diag-output\n";return 2;}
    I4 dims;for(int k=0;k<4;k++)dims[k]=atoi(argv[1+k]);
    int N=atoi(argv[5]),init=atoi(argv[6]),burn=atoi(argv[7]),count=atoi(argv[8]),seed=atoi(argv[9]),stride=atoi(argv[11]);double odds=atof(argv[10]);int period=atoi(argv[12]);ofstream diagnostics(argv[13]);
    if(N<2||init<0||burn<0||count<1||stride<1||odds<=0||period<1)return 2;
    Rng rr{uint64_t(seed)};vector<unique_ptr<Neutral>> stage;vector<unique_ptr<Factors>> factors;
    vector<int> walker(N+1);vector<double> energy(N+1),g(N+1);vector<int> seen(N+1,-1),trips(N+1),edge(N);
    for(int j=0;j<=N;j++){
        g[j]=double(j)/N;auto m=make_unique<Neutral>(dims,rr.next(),init<6?init:2+init%2);
        if(init>=6)for(int b=4*m->V;b<8*m->V;b++)m->a[b]=mod(-m->a[b]);
        bool cross=(j+init)%2;m->cut=cross?m->order.size():0;m->rebuild(m->cut);
        rss_guard();factors.push_back(make_unique<Factors>(*m,g[j]));stage.push_back(std::move(m));walker[j]=j;
    }
    vector<int> shell;for(int b=0;b<(int)stage[0]->a.size();b++){int time=(b/4/stage[0]->S)%dims[3];if(time<=1||time>=dims[3]-2)shell.push_back(b);}
    diagnostics<<"t node sewn slope";for(int k=0;k<6;k++)diagnostics<<" twist"<<k;for(int i=0;i<12;i++)diagnostics<<" plane"<<i;for(int i=0;i<12;i++)diagnostics<<" flux"<<i;diagnostics<<'\n'<<setprecision(12);
    cout<<"t sewn walker0 walker1 trips energy";for(int k=0;k<6;k++)cout<<" twist"<<k;for(int i=0;i<12;i++)cout<<" plane"<<i;for(int i=0;i<12;i++)cout<<" flux"<<i;
    for(int i=0;i<N;i++)cout<<" a"<<i;for(auto &name:endpoint(*stage[N]).names)cout<<' '<<name;cout<<'\n'<<setprecision(12);
    for(int t=-burn;t<count;t++){
        for(int j=0;j<=N;j++){
            auto &m=*stage[j];auto &f=*factors[j];bool full=(t+burn)%period==0;
            local(m,f,shell,full);m.twist_heatbath(f,g[j]);if(full)m.redundant_center();if(full)winding(m,f,g[j],t+burn<period*3);
            auto en=slopes(m,f);double h=g[j]*(en[1]-en[0])+log(odds);
            double u=rr.u();bool flag= log(u+1e-300)-log1p(-u)<h;
            relabel(m,flag);energy[j]=en[flag];
        }
        for(int j=(t+burn)%2;j<N;j+=2){
            double delta=(g[j+1]-g[j])*(energy[j]-energy[j+1]);
            if(log(rr.u()+1e-300)<delta){
                swap(stage[j],stage[j+1]);swap(walker[j],walker[j+1]);swap(energy[j],energy[j+1]);
                if(t>=0)edge[j]++;
            }
        }
        if((t+burn)%128==0)rss_guard();
        if(t<0)continue;
        for(int j:{0,N}){int id=walker[j];int end=(j==N);if(seen[id]!=end && seen[id]>=0)trips[id]++;seen[id]=end;}
        if(t%128==0){

            for(int j=0;j<=N;j++){
                auto& d=*stage[j];bool sewn=d.cut>0;
                diagnostics<<t<<' '<<j<<' '<<sewn<<' '<<energy[j];for(auto& triple:d.twist)for(int k:triple)diagnostics<<' '<<k;
                for(double p:twisted_planes(d,sewn))diagnostics<<' '<<p;
                for(double p:twisted_coherent(d,sewn))diagnostics<<' '<<p;
                diagnostics<<'\n';
            }
        }
        if(t%stride)continue;
        auto& m=*stage[N];bool sewn=m.cut>0;
        cout<<t<<' '<<sewn<<' '<<walker[0]<<' '<<walker[N]<<' '<<accumulate(trips.begin(),trips.end(),0)<<' '<<energy[N];for(auto& triple:m.twist)for(int z:triple)cout<<' '<<z;
        for(double p:twisted_planes(m,sewn))cout<<' '<<p;
        for(double p:twisted_coherent(m,sewn))cout<<' '<<p;
        for(int a:edge)cout<<' '<<a;for(double x:endpoint(m).values)cout<<' '<<x;cout<<'\n';
        if(t%128==0)for(auto& st:stage)st->check();
    }
    if(!cout||!diagnostics)return 3;
}

#endif
