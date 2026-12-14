"""Exact AP window test. Uses only the prime-scale blocks to start."""
from math import isqrt,prod
assert __debug__
for m,M,Q in [(315,330,299311),(1155,1170,1712881)]:
    ds=[d for d in range(1,m+1) if m%d==0]
    S=sum(ds)
    ps=[p for p in range(2*m//M*M+1,Q+1,M) if p>2*m and all(p%i for i in range(2,isqrt(p)+1))]
    T=prod(ps)
    E=S*prod(p+1 for p in ps)-2*m*T
    assert E>0 and (E+2*m*T)//(Q+1)<2*m*(T//Q)
    bits=1
    U=0
    for count,t in enumerate([1]+ps[:12]):
        for d in ds:
            bits |= bits << (d*t)
            U+=d*t
        B=(((1<<(U//2+1))-1)&~bits).bit_length()
        W=U+1-2*B
        # seed spacing 2, pay Q and allow insertions of all selected tops
        if W>=2*Q and E>=B and S-m>0 and m*(U//S)+1>=2*B:
            break
    assert W>=2*Q and E>=B and m*(U//S)+1>=2*B
    assert Q<ps[0]**2 and (S-m)*(2*m-S)>=4*m and T*m>B
    print(m,M,len(ps),ps[:count],U,B,W,E.bit_length())
