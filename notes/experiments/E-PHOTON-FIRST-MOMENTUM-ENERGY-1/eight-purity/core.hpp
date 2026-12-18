// Native plaquette weights and temporal-cut energy exponents.
// Earlier frozen sew.cpp supplies link incidence, periodic seam, and RNG.
#define main old_sewing_main
#include "sew.cpp"
#undef main
struct Factors {
    array<array<double,5>,16807> s{},t{};
    double logw[5];
    Factors(const Lattice& m,double g){
        for(int i=0;i<5;i++)logw[i]=log(m.w[i]);
        for(int i=0;i<16807;i++){
            int n=i;array<int,5> h{};
            for(int j=0;j<5;j++){h[j]=n%7;n/=7;}
            for(int z=0;z<5;z++){
                double logv=0;for(int j=0;j<5;j++)logv+=h[j]*logw[(j+z)%5];
                s[i][z]=exp(logv);t[i][z]=exp(g*logv);
            }
        }
    }
};
bool temporal(int f){int o=f%6;return o==2||o==4||o==5;}
bool scaled(int f,const Lattice& m,bool seam){return temporal(f)&&(!seam||(f/6)%m.V >= m.V-m.S);}
