from sizeseven import *
cases={11:(2,7,22),13:(2,),17:(2,7,11),19:(2,7,11),23:(2,22),29:(2,22),31:(2,)}
def triples(p,E,L):
    for x,X in powers(3,2,L):
        if E%2 and x%4!=1:continue
        for y,Y in powers(5,2,L//x):
            if y%6!=1:continue
            for z,Z in powers(p,1,L//(x*y)):
                if E%2 and z%(p+1)!=1:continue
                n=x*y*z;s=X*Y*Z
                D=2*n-s
                if D<=0:break
                if E%gcd(s,2*n):continue
                lo=max(p+2,s//D+1)
                hi=min((8*n-1)//D,isqrt(isqrt(L//n)))
                if E%2:hi=min(hi,isqrt(isqrt(isqrt(L//n))))
                if lo<=hi:yield n,s,lo,hi
if __name__=='__main__':
    for p,es in cases.items():
        for E in es:
            r=list(triples(p,E,10**int(sys.argv[1])))
            print(p,E,len(r),sum(h-l+1 for _,_,l,h in r),max([h for _,_,_,h in r],default=0))
