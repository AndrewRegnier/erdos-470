"""Serial independent replay of Run 212, seed 315. Only exact Python arithmetic."""

from math import prod, isqrt
from collections import Counter
from time import process_time
assert __debug__

# A finite sieve-free bound. Test the six least primes with an extra
# hypothetical seventh factor of at least 4000, all geometrically saturated.
ps = [n for n in range(625,4000) if all(n%i for i in range(2,isqrt(n)+1))]
assert len(ps)>7 and 624*prod(ps[:6])*4000 <= 630*prod(p-1 for p in ps[:6])*3999
stats=Counter()

def split(xs, border):
    # At height h, fixed powers are exact, live exponents are all >= h.
    # Node bounds: exact floor sig - twice number, and upper index/2 via saturation.
    def level(h, live, lo, num, u, v):
        stats[h]+=1
        # For each p: exact h removes the saturated p/(p-1)
        # in favor of its actual geometric sum. Raising to h+1
        # changes the floor sigma by sigma_(h+1)/sigma_h.
        data=[]
        for p in live:
            t=p**(h+1)
            f=(t-1)//(p-1)
            data.append((p,t,f,f+t))
        def choose(i, live2, lo, num, u, v):
            if i==len(data):
                assert live2
                return level(h+1,live2,lo,num,u,v)
            p,t,f,g=data[i]
            # One split affects only one of the two bound tests in each child.
            if u*(t-1)>v*t:
                choose(i+1,live2,lo,num,u*(t-1),v*t)
            y=lo//f*g
            w=num*p
            if y<=w:
                choose(i+1,live2+(p,),y,w,u,v)
            elif y-w<=border:
                raise AssertionError((xs,h,i,live,live2,y-w,border))
        choose(0,(),lo,num,u,v)
    a=624*prod(p+1 for p in xs)
    b=630*prod(xs)
    c=624*prod(xs)
    d=630*prod(p-1 for p in xs)
    if c<=d or a-b>border: return
    assert a<=b,(xs,a-b)
    level(1,xs,a,b,c,d)

def scan(start, xs, a, b):
    left=7-len(xs)
    for i in range(start,len(ps)-left+1):
        # Bound by the exact next consecutive primes, even if the actual
        # support skips some. Increasing the start only reduces this bound.
        run=ps[i:i+left]
        if a*prod(run)<=b*prod(p-1 for p in run):
            return
        p=ps[i]
        if left>1:
            scan(i+1,xs+(p,),a*p,b*(p-1))
        else:
            # Enumerate the entire interval between the first possible
            # largest prime and the upper saturation threshold, backwards.
            stats['prefixes']+=1
            s=624*prod(x+1 for x in xs)
            n=630*prod(xs)
            for j in range(len(ps)-1,i-1,-1):
                q=ps[j]
                if s*(q+1)-n*q > 309*q+3:
                    # Since s>3, failure at q entails failure below q.
                    break
                if a*q>b*(q-1):
                    stats['supports']+=1
                    split(xs+(q,),309*q+3)
            return

if __name__=='__main__':
    begin=process_time()
    # Positive controls: known squarefree excess, and an excess first
    # reached by increasing one exponent.
    for support,border in [((103,),624*104-630*103),((127,587),624*(127**2+127+1)*588-630*127**2*587)]:
        assert border>0
        try: split(support,border)
        except AssertionError as ex:
            assert ex.args and ex.args[0][0]==support
        else: raise AssertionError('positive control missed')
    stats.clear()
    scan(0,(),624,630)
    print('saturation bound <4000, trial primes', len(ps), ps[:6])
    print(stats)
    print('complete, no fringe excess, cpu',process_time()-begin)
