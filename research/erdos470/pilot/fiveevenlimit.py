from fivecost36 import *
def fourth(p,E,L):
    for n,s,lo,hi in triples(p,E,L):
        r=nextp(lo-1)
        while r<=hi:
            for w,h in powers(r,1,L//(n*r**3)):
                a,b=n*w,s*h
                if b>=2*a:break
                if E%gcd(2*a,b):continue
                t=max(r+2,b//(2*a-b)+1)
                if a*t**3>L:break
                yield a,b,r
            r=nextp(r)
if __name__=='__main__':
    L=10**int(sys.argv[1])
    for p,es in cases.items():
        E=max(e for e in es if e%2==0)
        c=Counter()
        for a,b,r in fourth(p,E,L):
            c['four']+=1
            d=2*a-b
            lo=max(r+2,b//d+1)
            hi=min((6*a-1)//d,int((L//a)**(1/3))+1)
            g=gcd(2*a,b)
            c['work']+=hi-lo+1
            c['reduced']+=min(hi-lo+1,L*g//(a*b)+1)
        print(p,E,c,flush=True)
