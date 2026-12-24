// Emit an independently regenerable primary-link fixture for field comparisons.
#define TOPOLOGY_LIBRARY
#include "neutral.cpp"
int main(){
    I4 dims={3,3,3,4};Neutral m(dims,421,0);
    uint64_t v=941;
    for(int& a:m.a){v=(v*1664525+1013904223)&0xffffffff;a=(v>>16)%5;}
    for(int flag=0;flag<2;flag++){
        m.twist={};m.cut=flag?m.order.size():0;m.rebuild(m.cut);
        for(int cp=0;cp<2;cp++)for(int axis=0;axis<3;axis++)m.shift_twist(cp,axis,1+(cp+axis)%3);
        m.check();
        auto q=endpoint(m);
        for(int j=0;j<(int)q.names.size();j++)
            cout<<flag<<' '<<q.names[j]<<' '<<setprecision(16)<<q.values[j]<<'\n';
    }
}
