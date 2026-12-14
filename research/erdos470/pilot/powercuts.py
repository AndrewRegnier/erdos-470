"""Odd tests represented as numerator, denominator pairs, after d² reduction."""
from powerparity import q,d,C,K,H,A,T,den,check_recurrence
from fractions import Fraction as F
assert __debug__
def tests(j):
    P=check_recurrence(j)
    X=2*C*d*q+2*(2*j-1)*H*q-T
    Y=X-2*T*(q-1)
    Z=C*Y-2*K*X
    assert Z==((C-2*K)*(C+2*K))*d+(C-2*K)*2*(2*j-1)*H*q-(C-2*K)*(C*C+2*C-2*H)-2*C*(q-1)*(C*C+2*C-2*H)
    for name,v in [('A',X),('B',Y),('Z',Z)]:
        yield name,v,1
    if j==2:
        yield 'short',X**2+den*((4*H+20*K*K-8*K)*Y-8*K*K*X),2
    if j==3:
        for f,g in [(1,0),(2,5)]:
            U=f*4*C*C+g*16*K*K
            V=2*(2*K-C)*(2*f*C-4*g*K)
            J=2*H*(U*q+4*U+V)
            yield f'pair{f}',f*X**2+g*Y**2-J*den**2,2
    if j==4:
        J=2*H*(C*C-4*K*K)**2*(q+4)
        yield 'fourth',Z**2-J*den**2,2

def terms(j):
    P=sum((i+1)*q**(2*j-3-i) for i in range(2*j-2))
    for name,v,n in tests(j):
        reduced=v
        for (i,l,r,s,p,a),coeff in v.to_dict().items():
            assert l<=2 and p==a==0
            if l==2: reduced+=int(coeff)*q**i*C**r*K**s*(2*H*P+A-d*d)
        bounds=[]
        for (i,l,r,s,p,a),coeff in reduced.to_dict().items():
            i,l,r,s,p,a=map(int,(i,l,r,s,p,a))
            assert l+a<=1 and p==0
            # Twice the weight at C=q^x and K=q^y, relative to q^(2n).
            bounds.append((2*(i-2*n)+(2*j-3)*l+(2*j-5)*a,2*r+l+3*a,2*s+l+3*a,
                           abs(int(coeff))*2**l*100**a*F(103,100)))
        yield name,bounds

def verify(j,cap):
    rows=list(terms(j))
    # Each linear form has nonnegative x,y coefficients, so check the frontier.
    points=[]
    for name,bounds in rows:
        lo,hi=0,cap
        for a,b,c,z in bounds:
            # a+b*x+c*(cap-x) <= 0
            num=-a-c*cap
            if a>=0:hi=-1
            if b>c:hi=min(hi,num/(b-c))
            elif b<c:lo=max(lo,num/(b-c))
            elif num<0:hi=-1
        if hi>=lo:
            points.append((lo,hi,name,sum(t[-1] for t in bounds)))
    reach=0
    for lo,hi,name,z in sorted(points):
        print(j,name,lo,hi,z)
        if lo<=reach:reach=max(reach,hi)
    print('reach',reach,'cap',cap)
    assert reach==cap

def explicit(j,cap):
    ranges={2:[('A',0,F(1,5)),('Z',F(1,5),F(1,3)),('B',F(1,3),F(1,2)),('short',F(1,2),cap)],
            3:[('pair1',0,F(1,11)),('Z',F(1,11),F(2,11)),('pair2',F(2,11),cap)],
            4:[('fourth',0,cap)]}
    tests=dict(terms(j))
    start=0
    for name,lo,hi in ranges[j]:
        assert lo==start and lo<=hi
        start=hi
        total=0
        for a,b,c,z in tests[name]:
            W=max(a+b*x+c*(cap-x) for x in (lo,hi))
            assert a<0 and W<=0
            # q >= (2^(13/2) H)^(1/cap), H>=2, and H>=2^20 at j=2
            t=(F(13,2)*a+(20 if j==2 else 1)*W)/(2*cap)
            total+=z*F(2)**(-(-t//1))
        print('explicit',j,name,lo,hi,'upper thousandths',-(-1000*total//1))
        assert total<1
    assert start==cap
if __name__=='__main__':
    assert F(36,48)+F(248,48**2)<1 and F(724,48**2)<1
    assert F(90,48)**33/48 > 2**20
    assert F(5,2)**380 > 2**429*F(201,100)**66
    for j,c in [(2,F(5,9)),(3,F(3,11)),(4,F(1,11))]:
        verify(j,c)
        explicit(j,1-F(8*j,33))
