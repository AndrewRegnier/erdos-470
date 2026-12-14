from math import prod
for a,b in [(2,2),(4,2),(4,4),(6,4),(6,6),(8,6)]:
    n=3**a*5**b
    ds=sorted(3**i*5**j for i in range(a+1) for j in range(b+1))[:-1]
    w=1
    for d in ds:w|=w<<d
    r=sum(ds)
    holes=(~w)&((1<<(r//2+1))-1)
    print(n,r,holes.bit_length(),holes.bit_count(),[i for i in range(0,200,3) if holes>>i&1])
