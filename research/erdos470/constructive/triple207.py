from math import gcd,isqrt
from flint import fmpz
def prime(n):return fmpz(n).is_prime()
def test(j):
    k=731+6525*29*j
    n,r=divmod(4*k*k+9281,87)
    a,b,c=3*n-128,3*n+90-2*k,3*n+90+2*k
    assert not r and n%75==0 and gcd(6525,a*b*c)==1
    assert (2*n-2)*(a+1)*(b+1)*(c+1)-2*n*a*b*c==2*n-2+4460750
    return n,a,b,c
def ds(n):
    d=[1];p=3
    while p*p<=n:
        x=1;a=d[:]
        while n%p==0:
            n//=p;x*=p;d.extend(i*x for i in a)
        p+=2
    if n>1:d.extend([n*i for i in d])
    return sorted(d)
for i in range(7):test(i)
for i in range(1,100000):
    n,a,b,c=test(i)
    if min(a,b,c)>2*n-2+4460750 and prime(a) and prime(b) and prime(c):
        d=ds(n);s=sum(d);f=0;g=0
        for t in d[:-1]:g=max(g,t-f);f+=t
        print('triple',i,n,a,b,c,'D',2*n-s,'gap',g,'actual excess',s*(a+1)*(b+1)*(c+1)-2*n*a*b*c)
        break
else:raise AssertionError
for p in [3,5,7,11,13,17,19,23,29,31]:
    print(p,[i for i in range(p) if test(i)[0]%p==0 and all(t%p for t in test(i)[1:])])
