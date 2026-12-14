from pathlib import Path
from math import gcd,prod,comb
from itertools import combinations
from collections import Counter
from hashlib import sha256
assert __debug__
root=Path(__file__).parent
raw=(root/'gap198.log').read_text().splitlines()
assert raw[0].split()[0]==sha256((root/'gap198.c').read_bytes()).hexdigest()
def pool(i,n):
    C,S,start,j,D,v=[(3,4,11,5,6,11),(75,124,13,6,2,13),(81,121,7,6,2,7),(25,31,7,16,2,5)][i]
    L=[]
    for p in range(start,10000,2):
        if any(p%q==0 for q in range(2,int(p**.5)+1)):continue
        if D%gcd(C*p,S*(p+1)):continue
        if j:
            j-=1;C*=p;S*=p+1
        else:L.append(p)
        if len(L)==2*n:break
    g=v-sum(e for e in range(1,v) if C%e==0)
    assert len(L)==2*n and C%v==0 and D<g and [e for e in range(1,g) if e%4==2 and e%gcd(C,S)==0]==[D]
    return C,S,L[::2],L[1::2],D
def residues(P):
    a=[Counter() for _ in range(5)];a[0][1,1]=1
    for p in P:
        for i in range(4,0,-1):
            for (x,s),cnt in a[i-1].items():a[i][x*p%60,s*(p+1)%60]+=cnt
    assert sum(a[4].values())==comb(len(P),4)
    return a[4]
for i in range(4):
    C,S,P,Q,D=pool(i,130)
    j,= [j for j,r in enumerate(raw) if r.startswith('grid '+str(i)+' ')]
    a=raw[j].split();X,Y=map(int,a[-2:])
    def local(x,P):
        f=[p for p in P if x%p==0]
        assert len(f)==4 and prod(f)==x
        return prod(p+1 for p in f)
    assert 2*C*X*Y-S*local(X,P)*local(Y,Q)==int(a[9])>D
    A,B=residues(P),residues(Q)
    cnt=sum(l*r for (x,s),l in A.items() for (y,t),r in B.items() if (2*C*x*y-S*s*t-D)%60==0)
    total=comb(130,4)**2
    assert total==int(a[3])
    print(i,'mod60',cnt,'of',total,'factor',60*cnt/total,'adjusted',float(raw[j+2].split()[-1])*60*cnt/total)
    if not (root/'small198.log').exists():continue
    lines=(root/'small198.log').read_text().splitlines()
    row,=[r.split() for r in lines if r.startswith('grid '+str(i)+' ')]
    C,S,P,Q,D=pool(i,130);P=P[::10];Q=Q[::10]
    def halves(P):return [(prod(v),prod(p+1 for p in v)) for v in combinations(P,4)]
    A,B=halves(P),halves(Q)
    pos=[d for x,s in A for y,t in B if (d:=2*C*x*y-S*s*t)>0]
    assert (len(pos),min(pos,default=0))==(int(row[5]),int(row[9]))
    print('brute pairs',len(A)*len(B),'deficient',len(pos))
