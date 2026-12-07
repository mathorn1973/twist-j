// Full physical trace. Native lattice and soft-mask implementations adapted from
// the earlier A. M. Thorn sew_isotropic.cpp and soft.hpp experiments.
#include <algorithm>
#include <iomanip>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;
using I4=array<int,4>;
struct Rng {
    uint64_t state;
    uint64_t next(){state^=state>>12;state^=state<<25;state^=state>>27;return state*2685821657736338717ULL;}
    double u(){return (next()>>11)*0x1p-53;}
};
int mod(int a){return (a%5+5)%5;}
struct P { array<int,4> e{},sg{}; int n=0,v=0; };
struct Incident {int p,c;};
struct E {array<Incident,6> inc{};int n=0;};
struct Lattice {
    I4 d;int S,V;Rng rng;vector<int>a;vector<P> faces;vector<E> edge;
    vector<pair<int,int>> order;vector<array<int,2>> seams;
    double w[5];array<array<double,5>,16807> table{};int pow7[5]={1,7,49,343,2401};
    Lattice(I4 dims,uint64_t seed,int start):d(dims),S(d[0]*d[1]*d[2]),V(S*d[3]),rng{seed},a(8*V),edge(8*V){
        for(int q=0;q<5;q++)w[q]=1+cos(2*acos(-1.)*q/5);
        for(int i=0;i<16807;i++){
            int k=i;array<int,5> h{};int n=0;
            for(int j=0;j<5;j++){h[j]=k%7;n+=h[j];k/=7;}
            if(n>6)continue;
            double sum=0;
            for(int z=0;z<5;z++){double v=1;for(int j=0;j<5;j++)for(int s=0;s<h[j];s++)v*=w[(j+z)%5];table[i][z]=(sum+=v);}
            for(double &v:table[i])v/=sum;
        }
        if(start==1)for(int &x:a)x=rng.next()%5;
        if(start>=2){int sign=start%2?4:1;int ax=0,ay=(start>=4)?3:1;
            int nx=d[ax],ny=d[ay];vector<int> need(nx*ny),vx(nx*ny),vy(nx*ny);
            if(nx*ny>=5){for(int i=0;i<5;i++)need[i]=sign;
                for(int u=nx*ny-1;u>0;u--){int t=need[u],v;
                    if(u%nx){v=u-1;vy[u]=mod(-t);}else{v=u-nx;vx[u]=t;}
                    need[v]=mod(need[v]+t);
                }
                int sy=1;for(int z=0;z<ay;z++)sy*=d[z];
                for(int c=0;c<2;c++)for(int x=0;x<V;x++){int col=x%nx+nx*((x/sy)%ny);
                    a[idx(c,x,ax)]=vx[col];a[idx(c,x,ay)]=vy[col];}
            }
        }
        if(d[1]==1 && d[2]==1){for(int j:{1,2,0})for(int s=0;s<S;s++)order.push_back({s,j});}
        else{for(int s=0;s<S;s++)for(int j=0;j<3;j++)order.push_back({s,j});}
        seams.resize(order.size());
    }
    int idx(int c,int site,int ax)const{return 4*(c*V+site)+ax;}
    int plus(int site,int ax)const{int stride=1;for(int j=0;j<ax;j++)stride*=d[j];return site+stride-(((site/stride)%d[ax]+1==d[ax])?stride*d[ax]:0);}
    void rebuild(int cut){
        faces.clear(); for(auto &e:edge)e.n=0;
        vector<int> rank(3*S);for(int k=0;k<3*S;k++)rank[3*order[k].first+order[k].second]=k;
        for(int c=0;c<2;c++)for(int site=0;site<V;site++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
            bool seam=j==3 && site/S==d[3]-1;int k=seam?rank[3*(site%S)+i]:0;
            I4 ids={idx(c,site,i),idx(c,plus(site,i),j),idx(c^(seam && k<cut),plus(site,j),i),idx(c,site,j)};
            map<int,int> coeff;for(int u=0;u<4;u++)coeff[ids[u]]+=u<2?1:-1;
            P p;int f=faces.size();
            for(auto [b,sg]:coeff)if(sg){if(abs(sg)!=1||edge[b].n>=6)throw runtime_error("incidence");p.e[p.n]=b;p.sg[p.n++]=sg;p.v+=sg*a[b];auto &e=edge[b];e.inc[e.n++]={f,sg};}
            if(seam)seams[k][c]=f;
            p.v=mod(p.v);faces.push_back(p);
        }
    }
    void change(int b,int u){if(!u)return;a[b]=(a[b]+u)%5;const auto &e=edge[b];for(int j=0;j<e.n;j++){auto z=e.inc[j];auto &v=faces[z.p].v;v=(v+z.c*u+5)%5;}}
    void sweep(){
        int n=a.size();bool backwards=(rng.next()&1);int b=rng.next()%n;
        for(int h=0;h<n;h++){
            const E &e=edge[b];int ix=0;
            for(int j=0;j<e.n;j++){auto z=e.inc[j];int v=faces[z.p].v;ix+=pow7[z.c==1?v:(5-v)%5];}
            const auto &c=table[ix];double x=rng.u();int k=int(x>c[0])+int(x>c[1])+int(x>c[2])+int(x>c[3]);change(b,k);
            b=backwards?(b==0?n-1:b-1):(b==n-1?0:b+1);
        }
    }
    void check()const{for(const auto &p:faces){int v=0;for(int j=0;j<p.n;j++)v+=p.sg[j]*a[p.e[j]];if(mod(v)!=p.v)throw runtime_error("curvature");}}
    array<double,12> wind()const{
        array<double,12> total{};
        for(int c=0;c<2;c++)for(int x=0;x<V;x++){int id=0;
            for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
                int v=mod(a[idx(c,x,i)]+a[idx(c,plus(x,i),j)]-a[idx(c,plus(x,j),i)]-a[idx(c,x,j)]);
                total[c*6+id++]+=(v<=2?v:v-5)*double(d[i]*d[j])/(5*V);
            }
        }return total;
    }
    double energy()const{double s=0;for(const auto&p:faces)s+=w[p.v]-1;return s/faces.size();}
};
struct Soft:Lattice{
    int cut=0;
    using Lattice::Lattice;
    array<double,2> pair_weights(int k)const{
        auto [site,ax]=order[k];array<int,2> p=seams[k];bool old=k<cut;
        int b0=idx(0,site,ax),b1=idx(1,site,ax);
        int delta=(old?-1:1)*(a[b0]-a[b1]);
        double here=w[faces[p[0]].v]*w[faces[p[1]].v];
        double flip=w[mod(faces[p[0]].v+delta)]*w[mod(faces[p[1]].v-delta)];
        return old?array<double,2>{flip,here}:array<double,2>{here,flip};
    }
    void toggle(int k){
        auto [site,ax]=order[k];int c0=(k<cut),c1=1-c0;int b=idx(c0,site,ax),d2=idx(c1,site,ax);
        int f=seams[k][0],g=seams[k][1];int changed=0;
        for(int i=0;i<faces[f].n;i++)if(faces[f].e[i]==b&&faces[f].sg[i]==-1){faces[f].e[i]=d2;changed++;}
        for(int i=0;i<faces[g].n;i++)if(faces[g].e[i]==d2&&faces[g].sg[i]==-1){faces[g].e[i]=b;changed++;}
        for(int i=0;i<edge[b].n;i++)if(edge[b].inc[i].p==f){edge[b].inc[i].p=g;changed++;}
        for(int i=0;i<edge[d2].n;i++)if(edge[d2].inc[i].p==g){edge[d2].inc[i].p=f;changed++;}
        if(changed!=4)throw runtime_error("invalid hybrid rewire");
        faces[f].v=mod(faces[f].v+a[b]-a[d2]);faces[g].v=mod(faces[g].v+a[d2]-a[b]);
    }
    void resample(double u,bool audit=false){
        if(u==0||u==1)return;
        int n=order.size(),left=0;vector<char>swapped(n);
        for(int k=0;k<n;k++){
            auto z=pair_weights(k);double a=(1-u)*z[0],b=u*z[1];swapped[k]=rng.u()*(a+b)<b;
            if(swapped[k]!=(k<cut))toggle(k);
        }
        // Keep the crossed edges first so each single-copy spatial proposal uses the actual collateral seam.
        for(int k=0;k<n;k++)if(swapped[k]){swap(order[left],order[k]);swap(seams[left],seams[k]);left++;}
        cut=left;if(audit)check();
    }
    array<double,2> likelihood(double u,double v1,double v2)const{
        array<double,2> logratio{};
        for(int k=0;k<(int)order.size();k++){
            auto z=pair_weights(k);double a=z[0],diff=z[1]-a,base=a+u*diff;
            logratio[0]+=log1p((v1-u)*diff/base);logratio[1]+=log1p((v2-u)*diff/base);
        }
        return logratio;
    }
};
double grid(int j,int n){double a=j,b=n-j;return a*a/(a*a+b*b);}

// Draw a zero-total column shift in the ordinary unsewn ensemble, then
// Metropolis-correct the collateral factors of the actual partial seam.
void orbit(Soft& m, int cp, int i, int j) {
    int nx=m.d[i], ny=m.d[j], n=nx*ny;
    if(nx<2 || ny<2)return;
    int dx=1,dy=1;
    for(int k=0;k<i;k++)dx*=m.d[k];
    for(int k=0;k<j;k++)dy*=m.d[k];
    auto column=[&](int x){return (x/dx)%nx+nx*((x/dy)%ny);};
    array<double,5> lw;
    for(int z=0;z<5;z++)lw[z]=log(m.w[z]);
    vector<array<double,5>> prob(n), suffix(n+1);
    for(int x=0;x<m.V;x++){
        int v=mod(m.a[m.idx(cp,x,i)]+m.a[m.idx(cp,m.plus(x,i),j)]-
                  m.a[m.idx(cp,m.plus(x,j),i)]-m.a[m.idx(cp,x,j)]);
        for(int s=0;s<5;s++)prob[column(x)][s]+=lw[(v+s)%5];
    }
    for(auto& p:prob){
        double mx=*max_element(p.begin(),p.end()),total=0;
        for(double& v:p){v=exp(v-mx);total+=v;}
        for(double& v:p)v/=total;
    }
    suffix[n][0]=1;
    for(int k=n-1;k>=0;k--)for(int y=0;y<5;y++)for(int s=0;s<5;s++)
        suffix[k][y]+=prob[k][s]*suffix[k+1][mod(y-s)];
    vector<int> g(n),vi(n),vj(n);
    int remaining=0;
    for(int k=0;k<n;k++){
        double target=m.rng.u()*suffix[k][remaining];
        int s=0;
        while(s<4 && (target-=prob[k][s]*suffix[k+1][mod(remaining-s)])>0)s++;
        g[k]=s;remaining=mod(remaining-s);
    }
    if(remaining)throw runtime_error("orbit residue");
    for(int k=n-1;k>0;k--){
        int parent;
        if(k%nx){parent=k-1;vj[k]=mod(-g[k]);}
        else{parent=k-nx;vi[k]=g[k];}
        g[parent]=mod(g[parent]+g[k]);
    }
    // Ordinary and actual actions differ only at swapped seam pairs.
    auto difference=[&](){
        double result=0;
        for(int k=0;k<m.cut;k++){
            auto z=m.pair_weights(k);
            result+=log(z[1]/z[0]);
        }
        return result;
    };
    auto apply=[&](int sign){
        for(int x=0;x<m.V;x++){
            int c=column(x);
            m.change(m.idx(cp,x,i),mod(sign*vi[c]));
            m.change(m.idx(cp,x,j),mod(sign*vj[c]));
        }
    };
    double old=difference();
    apply(1);
    if(log(m.rng.u()+1e-300)>difference()-old)apply(-1);
}

array<int,12> planes(const Soft& m, bool doubled){
    array<int,12> wind{};
    int ch=0;
    for(int c=0;c<2;c++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
        int x=0,y=0;
        for(int b=0;b<m.d[j];b++){
            x=y;
            for(int l=0;l<m.d[i];l++){
                int v=mod(m.a[m.idx(c,x,i)]+m.a[m.idx(c,m.plus(x,i),j)]
                        -m.a[m.idx(c,m.plus(x,j),i)]-m.a[m.idx(c,x,j)]);
                if(doubled && j==3)v=m.faces[6*(c*m.V+x)+(ch%6)].v;
                wind[ch]+=v>2?v-5:v;x=m.plus(x,i);
            }
            y=m.plus(y,j);
        }
        ch++;
    }
    if(doubled)for(int temporal:{2,4,5}){
        wind[temporal]+=wind[6+temporal];
        wind[6+temporal]=wind[temporal];
    }
    for(int& n:wind){
        if(n%5)throw runtime_error("nonintegral sentinel");
        n/=5;
    }
    return wind;
}

array<double,12> coherent(const Soft& m, bool doubled){
    // At intermediate masks the two original periodic coordinate charts
    // are only diagnostics. The complete seam is one genuine 2T torus.
    auto obs=m.wind();
    if(doubled){
        int ori=0;
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,ori++){
            if(j!=3)continue;
            long total=0;
            for(int c=0;c<2;c++)for(int x=0;x<m.V;x++){
                int v=m.faces[6*(c*m.V+x)+ori].v;
                total+=v>2?v-5:v;
            }
            // One physical plane has doubled temporal area; total volume
            // doubles as well, giving the same prefactor as on a single sheet.
            obs[ori]=obs[6+ori]=total*double(m.d[i]*m.d[j])/(5*m.V);
        }
    }
    return obs;
}

int main(int argc,char**argv){
    if(argc!=13){cerr<<"Lx Ly Lz T node intervals seed start burn blocks block_length output\n";return 2;}
    I4 d;for(int i=0;i<4;i++)d[i]=atoi(argv[i+1]);
    int j=atoi(argv[5]),N=atoi(argv[6]),start=atoi(argv[8]),burn=atoi(argv[9]),blocks=atoi(argv[10]),width=atoi(argv[11]);
    if(N<=0||j<0||j>N||width%4||d[3]<2||start<0||start>7)return 2;
    Soft m(d,strtoull(argv[7],nullptr,10),start>=6?2+start%2:start);
    if(start>=6)for(int b=4*m.V;b<8*m.V;b++)m.a[b]=mod(-m.a[b]);
    double u=grid(j,N),up=grid(min(j+1,N),N),dn=grid(max(j-1,0),N);
    m.cut=(j==N||(start%2 && j>0))?m.order.size():0;
    m.rebuild(m.cut);
    ofstream out(argv[12]);out<<setprecision(12)<<"block logplus logminus mask energy";
    for(int ch=0;ch<12;ch++)out<<" w"<<ch;
    for(int ch=0;ch<12;ch++)out<<" flux"<<ch;
    out<<"\n";
    for(int t=-burn;t<blocks*width;t++){
        m.sweep();
        m.resample(u,t< -burn+2);
        if((t+burn)%4==0){
            int pi=m.rng.next()%6, i=0;
            while(pi>=3-i){pi-=3-i;i++;}
            orbit(m,m.rng.next()%2,i,i+pi+1);
        }
        if(t<0 || t%4)continue;
        auto lr=m.likelihood(u,up,dn);
        out<<t/width<<' '<<lr[0]<<' '<<lr[1]<<' '<<double(m.cut)/m.order.size()<<' '<<m.energy();
        for(int z:planes(m,j==N))out<<' '<<z;
        for(double z:coherent(m,j==N))out<<' '<<z;
        out<<'\n';
        if(t%width==0)m.check();
    }
    m.check();return out?0:2;
}
