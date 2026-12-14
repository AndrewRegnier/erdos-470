"""Exact counterexamples to necessity of Run 209's scale tests and automatic fringe coverage."""
from math import gcd, isqrt, prod

assert __debug__


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def next_prime(n):
    while not prime(n):
        n += 1
    return n


def sigma(n):
    return sum(d for d in range(1, n+1) if n % d == 0)


def verify(m, tail, dense):
    S = sigma(m)
    R = S-m
    P, Q = tail[0], tail[-1]
    k = len(tail)
    assert S < P and all(prime(p) for p in tail) and sorted(set(tail)) == tail
    N, A = m*prod(tail), S*prod(p+1 for p in tail)
    E = A-2*N
    assert E > 0
    # It suffices to check each one-prime deletion, including the seed.
    for p in tail:
        assert A//(p+1) < 2*(N//p)
    for p in range(2,m+1):
        if m % p == 0 and prime(p):
            assert sigma(m//p)*(A//S) < 2*(N//p)
    print('m',m,'tail',tail,'N',N,'E',E,'P^2',P*P,'kR',k*R,'GQ',2*Q)
    if not dense:
        assert Q >= P*P and k*R < 2*Q
        return
    a,b = P,tail[3]
    delta = b-a
    C = R-5
    j = 6+max(0,(a-C+delta-1)//delta)
    B = 3+a*j+3*delta
    W = R*(1+a+b)-2*B+1
    assert delta <= C and j <= R and Q < P*P and P*R >= m and k*R >= 2*Q
    assert W >= m and W+m >= m*a and W+m+m*a >= m*b
    assert W+m*(1+a+b) >= 2*Q and m*(1+a+b)+1 >= 2*B
    assert B <= P*P and E >= B
    bits = 1
    for d in range(1,m+1):
        if m % d == 0:
            bits |= bits << d
            if d == 1:
                continue
            if d < m:
                proper = bits
    assert all((proper >> x)&1 for x in range(3,R-2)) and (proper >> (R-1))&1
    # Below P only unscaled m-divisors can occur. Even the full gcd can fail.
    h = gcd(A,2*N)
    x = (S//h+1)*h
    print('dense B',B,'h',h,'missing',x)
    assert h % 6 == 0 and S < x < min(P,B) and not (bits >> x)&1
    return B


for m in [315,1155]:
    S = sigma(m)
    for start in range(S+7,S+501):
        tail = []
        n,s = m,S
        p = next_prime(start)
        while s*(p+1) < 2*n*p:
            n *= p
            s *= p+1
            tail.append(p)
            p = next_prime(p+1)
        N,A = n*p,s*(p+1)
        h = gcd(A,2*N)
        if (S//h+1)*h < tail[0] and A > 2*N:
            break
    B = verify(m,tail+[p],True)
    # Insert the smallest prime preserving deficiency. Then jump beyond P^2.
    u = next_prime(s//(2*n-s)+1)
    v = next_prime(max(u+1,tail[0]**2))
    verify(m,tail+[u,v],False)

    # The dense certificate still applies when the seventh prime is removed:
    # a,b are unchanged and the only comparison weakened is kR >= 2Q.
    assert len(tail) == 6 and len(tail)*(S-m) >= 2*tail[-1]
    assert n == m*prod(tail) and s == S*prod(t+1 for t in tail)
    E = s*(u+1)*(v+1)-2*n*u*v
    # Represent E by disjoint proper n-divisor blocks at scales 1 and v.
    y = (E-B)//v
    x = E-v*y
    assert B <= x <= s-n-B and B <= y <= s-n-B and E == x+v*y
    print('repair n',n,'R(n)',s-n,'B',B,'E',E,'= x+v*y with x',x,'v',v,'y',y)
