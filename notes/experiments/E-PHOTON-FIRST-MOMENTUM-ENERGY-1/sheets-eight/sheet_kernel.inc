BigPhi power(BigPhi base, int n){
    BigPhi val{1,0};
    while(n){
        if(n&1)val=mul(val,base);
        n/=2;if(n)base=mul(base,base);
    }
    return val;
}
BigPhi soft_weight(int M,int j,int f){
    auto w=weight[f];
    int D=M*M,h=j*j;
    return {long((D-h)*w.a+4*h),long((D-h)*w.b)};
}
struct Pattern {
    std::array<int,6> digit;
    int soft;
};
struct Cut {
    std::vector<int> marked;
    std::vector<unsigned char> masks;
    std::array<std::vector<int>,64> lookup;
    std::vector<Pattern> patterns;
    Cut(){
        std::array<bool,64> used{};
        for(int i=1;i<64;++i) used[i]=true;
        std::map<int,int> index;
        for(int mask=1;mask<64;++mask)if(used[mask]){
            lookup[mask].resize(15625);
            for(int key=0;key<15625;++key){
                int r=key;
                Pattern pat{{},0};std::array<int,6> digits{};
                for(int k=5;k>=0;--k,r/=5)digits[k]=r%5;
                for(int k=0;k<6;++k)if((mask>>k)&1)pat.digit[pat.soft++]=digits[k];
                int pos=pat.soft;
                for(int k=0;k<6;++k)if(!((mask>>k)&1))pat.digit[pos++]=digits[k];
                std::sort(pat.digit.begin(),pat.digit.begin()+pat.soft);
                std::sort(pat.digit.begin()+pat.soft,pat.digit.end());
                int code=pat.soft;
                for(int d:pat.digit)code=5*code+d;
                auto hit=index.emplace(code,int(patterns.size()));
                if(hit.second)patterns.push_back(pat);
                lookup[mask][key]=hit.first->second;
            }
        }
    }
};
struct AuxKernel {
    int M,j;
    const Cut &cut;
    std::vector<Cdf> table;
    std::vector<unsigned char> ready;
    AuxKernel(int maximum,int rung,const Cut &c):M(maximum),j(rung),cut(c),table(c.patterns.size()),ready(c.patterns.size()){}
    std::array<BigPhi,5> masses(int id,std::array<long double,5>* numeric=nullptr)const{
        const auto &p=cut.patterns[id];
        const long double phi=(1+std::sqrt(5.L))/2;
        std::array<BigPhi,5> vals;
        for(int d=0;d<5;++d){
            BigPhi w{1,0};long double v=1;
            for(int n=0;n<6;++n){
                int f=(p.digit[n]+d)%5;auto a=weight[f];
                auto h=n<p.soft?soft_weight(M,j,f):BigPhi{long(a.a),long(a.b)};
                w=mul(w,h);
                if(numeric){
                    long double hard=a.a+phi*a.b;
                    v*=n<p.soft?(M*M-j*j)*hard+4*j*j:hard;
                }
            }
            vals[d]=w;if(numeric)(*numeric)[d]=v;
        }
        return vals;
    }
    void build(int id){
        std::array<long double,5> numeric{};
        auto vals=masses(id,&numeric);
        BigPhi total{0,0},sum{0,0};
        long double nt=0,ns=0;
        for(int d=0;d<5;++d){total=add(total,vals[d]);nt+=numeric[d];}
        mpz_class grid=mpz_class(1)<<44;
        for(int d=0;d<4;++d){
            sum=add(sum,vals[d]);ns+=numeric[d];
            // Numeric approximation only proposes a bracket. Correct it exactly.
            unsigned long u=static_cast<unsigned long>(cells*ns/nt);
            auto sgn_at=[&](unsigned long n){
                return bigsign(grid*sum.a-n*total.a,grid*sum.b-n*total.b);
            };
            while(sgn_at(u)<0)--u;
            while(sgn_at(u+1)>=0)++u;
            table[id].cut[d]=u;table[id].exact[d]=(sgn_at(u)==0);
        }
        ready[id]=1;
    }
    int draw(int id,std::mt19937_64 &rng){
        if(!ready[id])build(id);
        u64 value=rng()>>20;
        for(int d=0;d<4;++d){
            if(value<table[id].cut[d])return d;
            if(value==table[id].cut[d]&&!table[id].exact[d]){
                mpz_class prefix=static_cast<unsigned long>(value);
                return exact_draw(masses(id),rng,prefix,mpz_class(1)<<44);
            }
        }
        return 4;
    }
};
