// Include the pinned aperture implementation with only its CLI name changed.
#include "extracted.cpp"
int main(){
    constexpr int L=8,T=8;
    const int b[T]={0,1,2,1,4,3,0,2};
    const int expected_pairs[6][2]={{0,1},{0,2},{1,0},{1,2},{2,0},{2,1}};
    const double pi=std::acos(-1.);double maximum_error=0,minimum_harmonic=1e10;
    for(int ch=0;ch<6;++ch)for(bool twice:{false,true}){
        const int mu=expected_pairs[ch][0],nu=expected_pairs[ch][1];Lattice lat(L,T,243801,"cold");
        for(int x=0;x<lat.g.V;++x){const auto u=lat.g.coord[x];if(u[mu]==0 || (twice&&u[mu]==L/2))lat.A[4*x+nu]=b[u[3]];}
        for(int x=0;x<lat.g.V;++x)for(int p=0;p<6;++p)lat.F[6*x+p]=lat.curl(x,p);lat.audit();
        const auto actual=components(lat),center=lat.measure();
        for(int d=0;d<=T/2;++d){
            double lag=0;for(int t=0;t<T;++t)lag+=std::sin(2*pi*b[t]/5)*std::sin(2*pi*b[(t+d)%T]/5);
            // A single periodic step produces opposite neighboring plaquettes.
            const double expected=twice?0.:4*L*std::pow(std::sin(pi/L),2)*lag/T;
            for(int k=0;k<6;++k)maximum_error=std::max(maximum_error,std::abs(actual[k*(T/2+1)+d]-(k==ch?expected:0.)));
            maximum_error=std::max(maximum_error,std::abs(center[11+d]-expected/6));
        }
        // The doubled case must carry a genuine second harmonic, not a null field.
        if(twice){std::complex<double> second{};int a=std::min(mu,nu),c=std::max(mu,nu);
            auto expected_axis=std::array<int,2>{a,c};auto it=std::find(axes.begin(),axes.end(),expected_axis);int plane=int(it-axes.begin());
            for(int x=0;x<lat.g.V;++x){auto u=lat.g.coord[x];if(u[3]==1)second+=std::sin(2*pi*lat.F[6*x+plane]/5)*std::polar(1.,4*pi*u[mu]/L);}
            minimum_harmonic=std::min(minimum_harmonic,std::abs(second));
        }
    }
    if(maximum_error>3e-13 || minimum_harmonic<80)throw std::runtime_error("native momentum or polarization mismatch");
    std::cout<<std::setprecision(17)<<"PASS 6 polarization choices, 5 lags, analytic amplitude and doubled-source Fourier null, max absolute error "<<maximum_error<<", smallest independently measured second-harmonic amplitude "<<minimum_harmonic<<'\n';
}
