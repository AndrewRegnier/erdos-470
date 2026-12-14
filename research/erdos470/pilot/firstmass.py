"""Upper density of odd abundant integers with all divisors through X deficient."""
from bisect import bisect_right
from math import isqrt
import heapq,sys
assert __debug__
END=1000000
UNIT=10**25

def up(a,b):return (a+b-1)//b

def prepare():
    sieve=bytearray([1])*(END+1)
    for p in range(2,isqrt(END)+1):
        if sieve[p]:sieve[p*p::p]=bytes((END-p*p)//p+1)
    ps=[p for p in range(3,END+1) if sieve[p]]
    mu=[up(UNIT,END)]
    for p in reversed(ps):
        mu.append(mu[-1]+up(UNIT,p*p))
    mu.reverse()
    return ps+[END+1],mu

ps,mu=prepare()
def score(w,m,s,i):
    # Moment bound, truncating before any factor that cannot improve it.
    if s>=2*m:return w
    p=ps[i]
    t=(2*m-s)*p
    b=2*m
    M=mu[i]*b*p
    for _ in range(24):
        if t*UNIT<=M or w<=1:break
        w=up(w*M,t*UNIT)
        t-=b
    return w

# Upper sums of reciprocals for a block of possible least primes.
survive=[UNIT]
reach=[0]
for p in ps[:-1]:
    reach.append(reach[-1]+up(UNIT,p))
    survive.append(survive[-1]-survive[-1]//p)
def avoid(w,i,j):
    return up(w*survive[j],survive[i])

def bound(X,steps,limit=None):
    heap=[]
    terminal=0
    total=0
    def push(w,m,s,i):
        nonlocal total,terminal
        if s>=2*m:
            if m>X:
                terminal+=w
                total+=w
            return
        cap=min(X//m,s//(2*m-s))
        # Any prime through cap makes a nondeficient divisor <=X.
        j=max(i,bisect_right(ps, min(END,cap)))
        if j>i:
            w=avoid(w,i,j)
        cost=score(w,m,s,j)
        if limit:cost=min(cost,limit(w,m,s,j,X//m))
        total+=cost
        if j==len(ps)-1 or cost<100000000000:
            terminal+=cost
        else:
            heapq.heappush(heap,(-cost,w,m,s,j,0))
    def group(w,m,s,i,j):
        nonlocal total,terminal
        # p in [ps[i],ps[j-1]], all exponents allowed
        a,b=ps[i],ps[j-1]
        mass=up(w*(reach[j]-reach[i]),UNIT)
        # If the second prime r is small enough, m*p*r is forbidden
        # even at the largest p with the smallest index.
        cap=min(X//(m*b),s*(b+1)//(2*m*b-s*(b+1))) if s*(b+1)<2*m*b else 0
        l=max(i+1,bisect_right(ps,min(END,cap)))
        cost=min(score(mass,m*(a-1),s*a,l),score(mass,m*a,s*(a+1),l)+score(up(mass,a),m*(a-1),s*a,l))
        if limit:cost=min(cost,limit(mass,m*a,s*(a+1),l,X//(m*b))+score(up(mass,a),m*(a-1),s*a,l))
        total+=cost
        if cost<100000000000:
            terminal+=cost
        else:
            heapq.heappush(heap,(-cost,w,m,s,i,j))
    push(UNIT//2,1,1,0)
    for t in range(1,steps+1):
        if t%500000==0:print(t-1,total,terminal,len(heap),flush=True)
        if not heap:break
        neg,w,m,s,i,j=heapq.heappop(heap)
        total+=neg
        p=ps[i]
        if j==0:
            j=bisect_right(ps,min(END,2*p))
            push(avoid(w,i,j),m,s,j)
            group(w,m,s,i,j)
            continue
        if j>i+1:
            mid=(i+j)//2
            group(w,m,s,i,mid)
            group(avoid(w,i,mid),m,s,mid,j)
            continue
        w=up(w,p)
        y=m*p
        z=s*(p+1)
        while z<2*y and w>=100000000000 and y<=X:
            push(w-w//p,y,z,i+1)
            w=up(w,p)
            y*=p
            z=z*p+s
        if z<2*y or y>X:
            cost=score(w,m*(p-1),s*p,i+1)
            terminal+=cost
            total+=cost
        if t in (1000,10000,100000,steps):
            print(t,total,terminal,len(heap),total/UNIT,flush=True)
    assert total==terminal-sum(x[0] for x in heap)
    return total

if __name__=='__main__':
    print('X',sys.argv[1],'unit',UNIT)
    print('upper',bound(int(sys.argv[1]),int(sys.argv[2])))
