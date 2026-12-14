"""Check adaptive shifts by exact integer grids and deficiency inequalities."""
from random import Random
assert __debug__
rng=Random(470)
def grid():
    cases=shorter=0
    for _ in range(5000):
        s=rng.randrange(30,180)
        r=rng.randrange(s+1,3*s//2+1)
        c=rng.randrange(r+1,8*r)
        delta=min(c%r,r-c%r)
        if not delta: continue
        j=(r-s+delta-1)//delta
        assert r-s<=j*delta<=s
        assert j<=(r+3*delta-1)//(3*delta)
        if j*c>r*s: continue
        holes=set(rng.sample(range(1,s),rng.randrange(6)))
        X=sum(1<<v for v in range(s+1) if v not in holes)
        G=0
        for i in range(s+1):
            if i not in holes:G|=X<<(r*i)
        both=G|(G<<(j*c))
        length=r*s-j*c+1
        lost=length-((both>>(j*c))&((1<<length)-1)).bit_count()
        assert lost<=4*(s+1)*len(holes)
        cases+=1
        shorter+=j<(r+3*delta-1)//(3*delta)
    print('overlapping grid tests',cases,'strictly shorter',shorter)

def scale():
    cases=aligned=0
    for m in range(5,160,2):
        s=2*m-2
        for r in range(s+1,3*s//2+5,2):
            for t in range(r+2,2*r+5,2):
                # Take the first positive deficiency in the final variable.
                D=2*r*t-s*(r+t+1)
                if D<=0:continue
                l=s*(r+1)*(t+1)//D+1
                if l<=t: continue
                d=D*l-s*(r+1)*(t+1)
                assert d==(s+2)*r*t*l-s*(r+1)*(t+1)*(l+1)
                assert 2*(r-s)*t*l<=s*(r*t+r+t+l+1)+d
                assert 2*(r-s)*t*l<=s*r*t+4*s*l+d
                assert r*t<=s*(r+t)
                cases+=1
                aligned+=min(l%r,r-l%r)<5 and t-r<5
    print('synthetic deficiency tests',cases,'near multiples',aligned)
grid()
scale()
