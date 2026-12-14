from math import isqrt,prod,gcd
assert __debug__
def admissible(t,v):
    c=t*t-t*v-3*v*v-(3*t-3)//2
    w=(t-v)//2
    den=3*t
    if c>=0:return
    def evaluate(k):
        m,r=divmod(4*k*k-c,den)
        return m,3*m-2+2*v,3*m-2+2*w-2*k,3*m-2+2*w+2*k,r
    if min(-3*c+den*(-2+2*v),-3*c+den*(-2+2*w)-den**2//12-1)<=0:return
    b=den*75
    for k in range(b):
        m,p,q,r,rem=evaluate(k)
        if rem or m%75 or gcd(p*q*r,b)!=1:continue
        # all other primes >6 exclude at most six classes
        delta=-(1-4*v*v)*(2*w-3*v)+2*v+1
        if delta<=0:continue
        for i in range(8):
            n,a,x,y,h=evaluate(k+b*i)
            assert not h and n%75==0 and n%2==1
            assert (2*n-2)*(a+1)*(x+1)*(y+1)-2*n*a*x*y==2*n-2+delta
        return delta,t,v,w,c,b,k,m,p,q,r
a=[]
for t in range(1,62,4):
    for v in range(-99,16,2):
        row=admissible(t,v)
        if row:a.append(row)
print(len(a),sorted(a)[:4])
