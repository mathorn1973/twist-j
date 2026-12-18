// Both spatial loop orientations at k=2*pi/L and quadratic flux checks.
#include <complex>
using Cx=std::complex<double>;
struct Magnetic {
    vector<string> names;
    vector<double> values;
    void add(string name,double value){names.push_back(std::move(name));values.push_back(value);}
};
Magnetic endpoint(const Neutral& m){
    const int L=m.d[0],s=m.d[3];bool sewn=m.cut>0;const int T=sewn?2*s:s;
    Magnetic out;
    if(m.d[1]!=L||m.d[2]!=L)return out;
    constexpr int axes[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    int lengths[4]={L,L,L,T};const int stride[4]={1,L,L*L,m.S};
    int groups=sewn?1:2,lags=T/2+1;
    vector<double> mean(5+18+1+3*(1+s),0.);
    double sn[5],tn[5];Cx phase[5];
    for(int a=0;a<5;a++){double z=2*acos(-1.)*a/5;sn[a]=sin(z);tn[a]=tan(z/2);phase[a]=std::polar(1.,z);}
    vector<Cx> wave(L);for(int a=0;a<L;a++)wave[a]=std::polar(1.,2*acos(-1.)*a/L);
    for(int group=0;group<groups;group++){
        array<vector<Cx>,6> v,w;
        for(int p=0;p<6;p++){v[p].resize(T);w[p].resize(T);}
        array<vector<int>,6> wind;
        for(int p=0;p<6;p++)wind[p].resize(m.S*T/(lengths[axes[p][0]]*lengths[axes[p][1]]));
        double action=0;
        array<Cx,4> hol{};
        for(int t=0;t<T;t++)for(int x0=0;x0<m.S;x0++){
            int x=x0+(t%s)*m.S,cp=sewn?t/s:group;
            int coord[4]={x0%L,(x0/L)%L,x0/(L*L),t};
            for(int p=0;p<6;p++){
                int i=axes[p][0],j=axes[p][1],id=0;
                int f=m.faces[6*(cp*m.V+x)+p].v;action+=m.w[f]-1;
                for(int d=0;d<4;d++)if(d!=i&&d!=j)id=id*lengths[d]+coord[d];
                wind[p][id]+=f<=2?f:f-5;
                if(j<3){
                    int xchan=2*i+j-1,ychan=2*j+i;
                    v[xchan][t]+=wave[coord[i]]*sn[f];v[ychan][t]-=wave[coord[j]]*sn[f];
                    w[xchan][t]+=wave[coord[i]]*tn[f];w[ychan][t]-=wave[coord[j]]*tn[f];
                }
            }
            for(int d=0;d<4;d++)if(!coord[d]){
                int loop=0;
                for(int k=0;k<lengths[d];k++){
                    int cc=cp,xx=x+k*stride[d];
                    if(d==3){cc=sewn?k/s:group;xx=x0+(k%s)*m.S;}
                    loop+=m.a[m.idx(cc,xx,d)];
                }
                if(sewn&&d<3&&cp==1)loop+=m.twist[0][d];
                hol[d]+=phase[mod(loop)];
            }
        }
        const double volume=double(m.S)*T;
        mean[0]+=action/(6*volume*groups);
        for(int d=0;d<4;d++)mean[1+d]+=abs(hol[d])*lengths[d]/(volume*groups);
        for(int p=0;p<6;p++){
            double first=0,second=0;
            for(int f:wind[p]){int z0=axes[p][1]==3?m.net_twist(sewn,group,axes[p][0]):0;if(mod(f+z0))throw runtime_error("plane twist inconsistent");double z=f/5.;first+=z;second+=z*z;}
            first/=wind[p].size();second/=wind[p].size();
            mean[5+p]+=second/groups;mean[11+p]+=first/groups;
            mean[17+p]+=first*first/groups;mean[23]+=first*first/groups;
        }
        for(int lag=0;lag<lags;lag++){
            double C=0,X=0,B=0;
            for(int p=0;p<6;p++)for(int t=0;t<T;t++){
                int u=(t+lag)%T;
                C+=real(conj(v[p][t])*v[p][u]);B+=real(conj(w[p][t])*w[p][u]);
                X+=.5*real(conj(v[p][t])*w[p][u]+conj(w[p][t])*v[p][u]);
            }
            double z=6*volume*groups;
            mean[24+lag]+=C/z;mean[24+(1+s)+lag]+=X/z;mean[24+2*(1+s)+lag]+=B/z;
        }
    }
    out.add("plaquette",mean[0]);
    for(int d=0;d<4;d++)out.add("poly"+to_string(d),mean[1+d]);
    for(int d=0;d<3;d++)for(int j=0;j<6;j++)out.add(string(d==0?"wind":(d==1?"global":"global_sq"))+to_string(j),mean[5+6*d+j]);
    out.add("global_norm2",mean[23]);
    for(int d=0;d<3;d++)for(int k=0;k<=s;k++)out.add(string(d==0?"C":(d==1?"X":"B"))+to_string(k),mean[24+d*(1+s)+k]);
    return out;
}
