from math import gcd
def ps(b):
    a=[]
    for t in range(3,b,2):
        if all(t%p for p in a if p*p<=t):a.append(t)
    return a
pr=ps(20000)
for d in (3,5):
    for p in (3,5,7,11,13,17,19):
        good=[]
        for e in range(2,160,2):
            s=(p**(e+1)-1)//(p-1)
            for l in pr:
                if s%l==0 and ((l==3 and d==5) or (l==5 and d==3) or pow(2*d,(l-1)//2,l)==l-1):break
            else:
                t=s
                while t%d==0:t//=d
                if d==3:
                    if ((t%8 in (1,7))^(t%12 in (1,11))):continue
                else:
                    if ((t%8 in (1,7))^(t%5 in (1,4))):continue
                good.append(e)
        print(d,p,good[:10])
