// Orthographic depth tie diagnostic. Build via depth_check.py.
// Pixel centres on shared edges do not count. Only parallel surfaces
// facing the camera and visible after the last depth test count.
#include <algorithm>
#include <array>
#include <cmath>
#include <map>
#include <vector>
#include <cstdint>
using namespace std;
namespace {
struct Pixel {
    double depth = -1.e30;
    int first = -1, other = -1;
};
struct V { double x, y, z; };
V operator-(V a, V b) { return {a.x-b.x,a.y-b.y,a.z-b.z}; }
V cross(V a, V b) { return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x}; }
double dot(V a, V b) { return a.x*b.x+a.y*b.y+a.z*b.z; }
V unit(V a) { double f=1/sqrt(dot(a,a)); return {a.x*f,a.y*f,a.z*f}; }
}
extern "C" int depth_ties(const double* pts, int n, int width, double epsilon, int* worst, int limit) {
    vector<Pixel> screen(width*width);
    vector<V> normals(n), view(3*n);
    for(int k=0;k<3*n;k++) view[k]={pts[3*k],pts[3*k+1],pts[3*k+2]};
    for(int i=0;i<n;i++){
        auto p=&view[i*3];
        V a=p[0], b=p[1], c=p[2];
        V u=b-a, v=c-a;
        auto d=cross(u,v);
        if(d.z<=1e-10) continue;
        normals[i]=unit(d);
        int x0=max(0,int(ceil(min({a.x,b.x,c.x})))),x1=min(width-1,int(max({a.x,b.x,c.x})));
        int y0=max(0,int(ceil(min({a.y,b.y,c.y})))),y1=min(width-1,int(max({a.y,b.y,c.y})));
        for(int y=y0;y<=y1;y++) {
            double dy=y-a.y;
            for(int x=x0;x<=x1;x++) {
                double dx=x-a.x;
                double beta=(dx*v.y-dy*v.x)/d.z, gamma=(u.x*dy-u.y*dx)/d.z;
                if(beta<=1e-6 || gamma<=1e-6 || beta+gamma>=0.999999) continue;
                double z=a.z+beta*u.z+gamma*v.z;
                auto& q=screen[y*width+x];
                if(z>q.depth+epsilon) { q={z,i,-1}; }
                else if(z>=q.depth-epsilon && q.first>=0 &&
                        dot(normals[i],normals[q.first])>.99999995) {
                    q.other=i;
                }
            }
        }
    }
    int count=0;
    map<pair<int,int>,int> groups;
    for(auto& q:screen) if(q.other>=0) {
        groups[{q.first,q.other}]++;
        count++;
    }
    vector<array<int,3>> ranked;
    for(auto const& g:groups) ranked.push_back({g.second,g.first.first,g.first.second});
    sort(ranked.rbegin(),ranked.rend());
    for(int j=0;j<min(limit,int(ranked.size()));j++) copy_n(ranked[j].begin(),3,worst+3*j);
    return count;
}
