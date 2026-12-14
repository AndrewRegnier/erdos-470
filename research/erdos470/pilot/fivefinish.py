from fiveevenlimit import *
def run(p,L,estimate):
    c=Counter()
    es=[e for e in cases[p] if e%2==0]
    E=max(es)
    for n,s,r in fourth(p,E,L):
        c['four']+=1
        d=2*n-s
        t=nextp(max(r,s//d))
        while t*d<6*n and t**3*n<=L:
            for w,h in powers(t,1,L//(n*t*t)):
                a,b=n*w,s*h
                D=2*a-b
                if D<=0:break
                g=gcd(2*a,b)
                if E%g:continue
                lo=max(t+2,b//D+1)
                B=L//a
                if lo*lo>B:break
                c['rows']+=1
                for e in es:
                    if e%g:continue
                    if estimate:
                        if B>=6*(b//g):
                            c['split']+=1
                            if lo**3<=B:c['cost']+=min((4*a-1)//D-lo+1,int(B**(1/3))-lo+2)
                            c['sums']+=(4*a//D+min(B//lo,b*(lo+1)//(D*lo-b)))//(D//g)+1
                    else:solve(a,b,D,g,lo,B,c,e)
            t=nextp(t)
    print('estimate' if estimate else 'complete',p,L,es,c,flush=True)
if __name__=='__main__':
    assert __debug__
    for p in map(int,sys.argv[3:]):run(p,10**int(sys.argv[1]),sys.argv[2]=='estimate')
