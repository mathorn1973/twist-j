#define HEATED_LIBRARY
#include "heated.cpp"
int main(){
    I4 d={3,3,3,4};
    vector<unique_ptr<Box>> v;vector<unique_ptr<Heated>> f;
    for(int j=0;j<8;j++){
        auto m=make_unique<Box>(d,1234567+571*j,j%6);
        m->cut=j%2?m->order.size():0;m->rebuild(m->cut);
        for(int cp=0;cp<2;cp++)for(int ax=0;ax<3;ax++)m->shift_twist(cp,ax,(j+cp+ax)%5);
        m->bulk=m->check_bulk();m->seam=m->seam_classes()[m->cut>0];
        f.push_back(make_unique<Heated>(*m,j/7.));v.push_back(std::move(m));
    }
    auto direct=[](const Box& m,const Heated& z){double val=0;
        for(int i=0;i<(int)m.faces.size();i++)val+=(scaled(i,m,true)?z.g:1)*z.logw[m.faces[i].v];
        return val;
    };
    for(int i=0;i<8;i++)for(int j=1;j<8;j++){
        if(abs(f[i]->action(*v[j])-f[i]->action(*v[0])-direct(*v[j],*f[i])+direct(*v[0],*f[i]))>1e-9)return 4;
    }
    double ref=0;vector<int> perm={2,3,4,5,6,7};double hi=-1e100;
    vector<pair<double,bool>> vals;
    do{
        double z=0;for(int i=0;i<6;i++)z+=direct(*v[perm[i]],*f[2+i]);
        hi=max(hi,z);vals.push_back({z,v[perm.back()]->cut!=0});
    }while(next_permutation(perm.begin(),perm.end()));
    double all=0;for(auto [z,flag]:vals){double w=exp(z-hi);all+=w;ref+=w*flag;}
    if(abs(heat_prob(v,f)-ref/all)>2e-11)return 3;
    cout<<"PASS hot/open actions and exact sixth-rung endpoint conditional over all 720 assignments\n";
}
