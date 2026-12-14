from dominantfloors import *
@cache
def allows(q,e,a,j):
    # m square if j odd. even j, v2 sigma(m) at least one
    if q==2:
        for x in range(1,16,2):
            s=sum(pow(x,i,16) for i in range(a+1))
            m=(j*s-e*x)%16
            t=(j*x**a-e*(x-1))%4
            if m%4!=2 or (j%2 and (m!=2 or pow(2*j,(x-1)//2,x)==-1)):continue
            if t==2 and m%8!=2:continue
            return True
        return False
    t=q*q if j%2 or q in (3,5) else q
    for x in range(1,t):
        if x%q==0:continue
        s=(pow(x,a+1,t*(x-1))-1)//(x-1) if x!=1 else a+1
        if (j*s-e*x)%t==0:return True
    return False
if __name__=='__main__':
 for j in range(2,9):
    for e in (2,6,7,11,14,18,22,26):
        if e%2 and j%2==0:continue
        hits=[a for a in range(2,121) if any(t==e and all(allows(q,e,a,j) for q in (2,*f)) for f,t in rows())]
        print(j,e,len(hits),hits[:5])
