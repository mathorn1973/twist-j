// Electric-center twists live on the outgoing closing temporal faces.
#include "core.hpp"
struct Neutral : Soft {
    using Soft::Soft;
    array<array<int,3>,2> twist{};
    int projection(int x,int axis)const{
        int stride=1;for(int k=0;k<axis;k++)stride*=d[k];
        return (x/stride)%d[axis];
    }
    int face(int cp,int spatial,int axis)const{
        const int temporal_plane[3]={2,4,5};
        return 6*(cp*V+V-S+spatial)+temporal_plane[axis];
    }
    void shift_twist(int cp,int axis,int delta){
        delta=mod(delta);if(!delta)return;
        twist[cp][axis]=mod(twist[cp][axis]+delta);
        for(int x=0;x<S;x++)if(!projection(x,axis)){
            int& v=faces[face(cp,x,axis)].v;v=mod(v-delta);
        }
    }
    int net_twist(int topology,int group,int axis)const{
        return topology?mod(twist[0][axis]+twist[1][axis]):twist[group][axis];
    }
    void check()const{
        vector<int> offset(faces.size(),0);
        for(int cp=0;cp<2;cp++)for(int axis=0;axis<3;axis++)for(int x=0;x<S;x++)
            if(!projection(x,axis))offset[face(cp,x,axis)]-=twist[cp][axis];
        for(int k=0;k<(int)faces.size();k++){
            auto& p=faces[k];int v=offset[k];
            for(int j=0;j<p.n;j++)v+=p.sg[j]*a[p.e[j]];
            if(mod(v)!=p.v)throw runtime_error("twisted native curvature");
        }
    }
    void twist_heatbath(const Factors& f,double g){
        for(int cp=0;cp<2;cp++)for(int axis=0;axis<3;axis++){
            array<double,5> score{};
            for(int x=0;x<S;x++)if(!projection(x,axis)){
                int v=faces[face(cp,x,axis)].v;
                for(int j=0;j<5;j++)score[j]+=f.logw[mod(v-j)];
            }
            double high=*max_element(score.begin(),score.end()),sum=0;
            for(double& z:score){z=exp(g*(z-high));sum+=z;}
            double u=rng.u()*sum;int delta=0;while(delta<4&&(u-=score[delta])>0)delta++;
            shift_twist(cp,axis,delta);
        }
    }
    void redundant_center(){
        if(!cut)return;
        for(int i=0;i<3;i++){
            int z=rng.next()%5;
            for(int x=0;x<V;x++)if(!projection(x,i))change(idx(1,x,i),z);
            shift_twist(0,i,-z);shift_twist(1,i,z);
        }
    }
};
array<double,12> twisted_planes(const Neutral& m,bool sewn){
    array<double,12> a{};
    for(int cp=0;cp<2;cp++)for(int i=0,p=0;i<4;i++)for(int j=i+1;j<4;j++,p++){
        int si=1,sj=1;for(int k=0;k<i;k++)si*=m.d[k];for(int k=0;k<j;k++)sj*=m.d[k];
        int sum=0;
        for(int b=0;b<m.d[j]*(sewn&&j==3?2:1);b++)for(int x=0;x<m.d[i];x++){
            int c=sewn&&j==3?b/m.d[3]:cp;
            int site=x*si+(b%m.d[j])*sj;int v=m.faces[6*(c*m.V+site)+p].v;
            sum+=v>2?v-5:v;
        }
        if(mod(sum+(j==3?m.net_twist(sewn,cp,i):0)))throw runtime_error("twisted plane residue");
        a[cp*6+p]=sum/5.;
    }
    return a;
}
array<double,12> twisted_coherent(const Neutral& m,bool sewn){
    array<double,12> a{};
    for(int i=0,p=0;i<4;i++)for(int j=i+1;j<4;j++,p++){
        for(int c=0;c<2;c++){
            int total=0;for(int x=0;x<m.V;x++){int v=m.faces[6*(c*m.V+x)+p].v;total+=v>2?v-5:v;}
            a[c*6+p]=total*double(m.d[i]*m.d[j])/(5*m.V);
        }
        if(sewn&&j==3){a[p]+=a[6+p];a[6+p]=a[p];}
    }
    return a;
}
