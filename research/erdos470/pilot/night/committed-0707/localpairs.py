from audit_return import a,b
from math import gcd
def test(i,j,m):
    def vals(k):
        return {(pow(t,k,m),sum(pow(t,r,m) for r in range(k+1))%m) for t in range(1,m) if gcd(t,m)==1}
    U,V=vals(i),vals(j)
    return any((a*x*y-b*s*t-1)%m==0 for x,s in U for y,t in V)
for i,j in [(3,1),(1,2),(2,2),(3,2),(4,2),(5,2),(2,3),(3,3),(3,4)]:
 print(i,j,[k for k in range(2,120) if not test(i,j,k)][:10])
