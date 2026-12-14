"""Independent reconstruction by modular progressions on small rational windows."""
from math import gcd, isqrt
assert __debug__
X=2**14
s=[0]*(X+1)
rad=[1]*(X+1)
for i in range(1,X+1):
    prime=i>1 and s[i]==1
    for j in range(i,X+1,i):
        s[j]+=i
        if prime:rad[j]*=i
pairs=[(2,1),(3,2),(7,4),(12,5),(4,3),(5,3),(3,1)]
tests=hits=regular=pos=neg=0
for a,b in pairs:
    errors=[b*y-a*n for n,y in enumerate(s)]
    family={}
    for u in range(1,X+1):
        if errors[u]:continue
        for p in range(2,X//u+1):
            if s[p]!=p+1 or u%p==0:continue
            assert u*p not in family and errors[u*p]==a*u
            family[u*p]=u
    L=2*a*14
    for Y in [1,7,16,32]:
        cut=max(4*Y*Y,isqrt(X))
        target={n for n in range(cut+1,X+1) if 0<abs(errors[n])<=Y and n not in family}
        regular+=sum(cut<n and errors[n]<=Y for n in family)
        found=set()
        for v in range(1,X+1):
            if rad[v]**2>X*L or v**4*L<X*rad[v]**2:continue
            g=gcd(a*v,s[v])
            mod=s[v]//g
            inv=pow(a*v//g,-1,mod)
            for z in range(-(Y//g),Y//g+1):
                if not z:continue
                first=(-inv*z)%mod or mod
                for w in range(first,X//v+1,mod):
                    n=v*w
                    if n<=cut or gcd(v,w)>1 or n in family:continue
                    if b*s[v]*s[w]-a*n==z*g:found.add(n)
        assert found==target
        tests+=1
        hits+=len(found)
        pos+=sum(errors[n]>0 for n in found)
        neg+=sum(errors[n]<0 for n in found)
assert pos and neg and regular and pos+neg==hits
print('ceiling',X,'windows',tests,'matches with multiplicity',hits)
print('positive',pos,'negative',neg,'excluded regular with multiplicity',regular)
