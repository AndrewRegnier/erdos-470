"""Arithmetic controls for threebridge.md, using only integer and rational arithmetic."""
from fractions import Fraction as F
from random import Random
assert __debug__
rng=Random(470)

def alignment():
    count=0
    for k in range(1,25):
        w=F(1,k)
        W=2+w
        cubic=(W**3-2-w**3)/12
        assert cubic==(1+w)**2/2
        for a in range(2,24,2):
            for b in range(-23,24):
                if k==1 and b<a+2:continue
                u=F(2*b+1-k,2*k)
                mean=(a+w*u)/W
                var=mean**2+(a-mean)**2+w*(u-mean)**2
                assert var>=F(a*a,2) and var>cubic
                R=F(20001,2)
                tangent=2*(R+mean)/W
                assert (tangent*(2*k+1)**2).denominator==1
                delta=1/R+1/(R+a)+w/(R+u)-2/tangent
                assert delta==(mean**2/R+(a-mean)**2/(R+a)+w*(u-mean)**2/(R+u))/(R+mean)**2
                count+=1
    print('tangent and variance',count)

def grid():
    count=0
    # Allow holes at arbitrary digits, including interior positions.
    for _ in range(2000):
        s=rng.randrange(24,150)
        r=rng.randrange(s+1,3*s//2+1)
        b=rng.randrange(r+1,4*r)
        delta=min(b%r,r-b%r)
        if not delta:continue
        j=(r+3*delta-1)//(3*delta)
        assert r<=3*j*delta<=2*r
        holes=set(rng.sample(range(1,s),rng.randrange(1,5)))
        good=[x for x in range(s+1-j) if x not in holes and x+j not in holes]
        assert good
        X=sum(1<<i for i in range(s+1) if i not in holes)
        pair=0
        for i in range(s+1):
            if i not in holes: pair|=X<<(r*i)
        pair|=pair<<(b*j)
        # Both ideal grids, translated back to common origin.
        if j*b<=r*s:
            length=r*s-j*b+1
            lost=length-((pair>>(j*b))&((1<<length)-1)).bit_count()
            assert lost<=4*(s+1)*len(holes)
        count+=1
    print('paired grids',count)
if __name__=='__main__':
    alignment()
    grid()
