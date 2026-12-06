// Reuse the frozen positive physical two-copy mask action and sentinels.
#define main original_sewing_main
#include "../purity/sew.cpp"
#undef main
#include <memory>
#include <string>
#include <sstream>
#include <filesystem>

void conditional_mask(Soft& m, double u){
    if(u!=0 && u!=1){m.resample(u);return;}
    int desired=u==0?0:m.order.size();
    for(int k=min(m.cut,desired);k<max(m.cut,desired);k++)m.toggle(k);
    m.cut=desired;
}

double reference_correction(const Soft& m, bool sewn){
    double sum=0;
    // Marginal links were NOT substituted for the current exact mask here.
    const int start=sewn?m.cut:0, end=sewn?m.order.size():m.cut;
    for(int k=start;k<end;k++){
        auto z=m.pair_weights(k);
        sum+=log(sewn?z[0]/z[1]:z[1]/z[0]);
    }
    return sum;
}

void sewn_orbit(Soft& m,int i,int j,bool audit){
    // One 2s-periodic physical torus. c is the time-half index, NOT
    // an independent periodic copy. Crossing either half exchanges c.
    int nx=m.d[i],ny=m.d[j]*(j==3?2:1),n=nx*ny;
    if(nx<2 || ny<2)return;
    int dx=1,dy=1;for(int k=0;k<i;k++)dx*=m.d[k];for(int k=0;k<j;k++)dy*=m.d[k];
    auto col=[&](int c,int x){return (x/dx)%nx+nx*((x/dy)%m.d[j]+(j==3?c*m.d[3]:0));};
    auto val=[&](int c,int x){
        int head=c^(j==3 && x/m.S==m.d[3]-1);
        return mod(m.a[m.idx(c,x,i)]+m.a[m.idx(c,m.plus(x,i),j)]
                   -m.a[m.idx(head,m.plus(x,j),i)]-m.a[m.idx(c,x,j)]);
    };
    array<double,5> lw;for(int a=0;a<5;a++)lw[a]=log(m.w[a]);
    vector<array<double,5>> probs(n),suffix(n+1);
    for(int c=0;c<2;c++)for(int x=0;x<m.V;x++){
        auto& p=probs[col(c,x)];int v=val(c,x);
        for(int s=0;s<5;s++)p[s]+=lw[(v+s)%5];
    }
    for(auto& p:probs){
        double mx=*max_element(p.begin(),p.end()),total=0;
        for(double& v:p){v=exp(v-mx);total+=v;}
        for(double& v:p)v/=total;
    }
    suffix[n][0]=1;
    for(int k=n-1;k>=0;k--)for(int y=0;y<5;y++)for(int s=0;s<5;s++)
        suffix[k][y]+=probs[k][s]*suffix[k+1][mod(y-s)];
    vector<int> shift(n),vi(n),vj(n);int remaining=0;
    for(int k=0;k<n;k++){
        double amount=m.rng.u()*suffix[k][remaining];int s=0;
        while(s<4 && (amount-=probs[k][s]*suffix[k+1][mod(remaining-s)])>0)s++;
        shift[k]=s;remaining=mod(remaining-s);
    }
    if(remaining)throw runtime_error("doubled orbit closure");
    auto g=shift;
    for(int k=n-1;k>0;k--){
        int parent;
        if(k%nx){parent=k-1;vj[k]=mod(-g[k]);}
        else{parent=k-nx;vi[k]=g[k];}
        g[parent]=mod(g[parent]+g[k]);
    }
    auto apply=[&](int sign){for(int c=0;c<2;c++)for(int x=0;x<m.V;x++){
        int k=col(c,x);m.change(m.idx(c,x,i),mod(sign*vi[k]));m.change(m.idx(c,x,j),mod(sign*vj[k]));
    }};
    auto actual=[&](){double a=0;for(const auto& p:m.faces)a+=lw[p.v];return a;};
    double old=reference_correction(m,true), initial=0, expected=0;
    if(audit){
        initial=actual();
        for(int c=0;c<2;c++)for(int x=0;x<m.V;x++){
            int v=val(c,x);expected+=lw[mod(v+shift[col(c,x)])]-lw[v];
        }
    }
    apply(1);
    double d=reference_correction(m,true)-old;
    if(audit && abs(actual()-initial-d-expected)>2e-7)throw runtime_error("joint MH correction");
    if(log(m.rng.u()+1e-300)>d)apply(-1);
}

// One independent eight/ sixteen-start stream owns one complete replica ladder.
// Exchanges operate on primary LINKS marginalized over all masks. Redrawing
// every accepted state's mask at its destination reinstates the augmented law.
int main(int argc,char**argv){
    if(argc!=11){cerr<<"Lx Ly Lz s intervals start burn blocks width output-directory\n";return 2;}
    I4 d;for(int q=0;q<4;q++)d[q]=atoi(argv[q+1]);
    int N=atoi(argv[5]),start=atoi(argv[6]),burn=atoi(argv[7]),blocks=atoi(argv[8]),width=atoi(argv[9]);
    if(start<0 || N<2 || width%8 || d[3]<2)return 2;
    filesystem::path dir(argv[10]);filesystem::create_directories(dir);
    vector<unique_ptr<Soft>> stages;
    vector<ofstream> out;
    vector<int> id(N+1);
    for(int j=0;j<=N;j++){
        const auto seed=1806011009ULL+9703097ULL*d[0]+770111ULL*start+4219ULL*j;
        int init=start%8;
        auto m=make_unique<Soft>(d,seed,init>=6?2+init%2:init);
        if(init>=6)for(int b=4*m->V;b<8*m->V;b++)m->a[b]=mod(-m->a[b]);
        m->cut=(j==N||(start%2&&j>0))?m->order.size():0;m->rebuild(m->cut);
        conditional_mask(*m,grid(j,N));stages.push_back(std::move(m));id[j]=j;
        ostringstream f;f<<"node-"<<setfill('0')<<setw(2)<<j<<"-start-"<<start<<".txt";
        out.emplace_back(dir/f.str());auto& o=out.back();o<<setprecision(12)<<"block logplus logminus mask energy";
        for(int ch=0;ch<12;ch++)o<<" w"<<ch;
        for(int ch=0;ch<12;ch++)o<<" flux"<<ch;
        o<<" walker edge_exchanged\n";
    }
    for(int t=-burn;t<blocks*width;t++){
        for(int j=0;j<=N;j++){
            auto& m=*stages[j];double u=grid(j,N);m.sweep();conditional_mask(m,u);
            int p=m.rng.next()%6,i=0;while(p>=3-i){p-=3-i;i++;}int k=i+1+p;
            if(m.rng.u()<u){sewn_orbit(m,i,k,t< -burn+4);}
            else{orbit(m,0,i,k);orbit(m,1,i,k);}
        }
        vector<int> exchanged(N+1,-1);
        if((t+burn)%4==0){
            int parity=((t+burn)/4)%2;
            for(int j=parity;j<N;j+=2){
                auto& a=*stages[j];auto& b=*stages[j+1];
                double u=grid(j,N),v=grid(j+1,N);
                auto f=a.likelihood(u,v,v);auto g=b.likelihood(v,u,u);
                exchanged[j]=log(a.rng.u()+1e-300)<=f[0]+g[0]?1:0;
                if(exchanged[j]){
                    swap(stages[j],stages[j+1]);swap(id[j],id[j+1]);
                    conditional_mask(*stages[j],u);conditional_mask(*stages[j+1],v);
                }
            }
        }
        if(t<0 || t%4)continue;
        for(int j=0;j<=N;j++){
            auto& m=*stages[j];auto& o=out[j];
            auto lr=m.likelihood(grid(j,N),grid(min(j+1,N),N),grid(max(j-1,0),N));
            o<<t/width<<' '<<lr[0]<<' '<<lr[1]<<' '<<double(m.cut)/m.order.size()<<' '<<m.energy();
            for(auto z:planes(m,j==N))o<<' '<<z;
            for(auto z:coherent(m,j==N))o<<' '<<z;
            o<<' '<<id[j]<<' '<<exchanged[j]<<'\n';
            if(t%width==0)m.check();
        }
    }
    for(int j=0;j<=N;j++){stages[j]->check();if(!out[j])return 2;}
}
