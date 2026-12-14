"""Produce and replay exact odd abundant controls. Python-flint 0.9.0."""
import json,sys,math
from flint import fmpz
assert __debug__
def nextprime(n):
    p=n+1+(n%2)
    while not fmpz(p).is_probable_prime():p+=2
    assert fmpz(p).is_prime()
    return p
def step(d):
    total=0;g=0
    for x in d:
        g=max(g,x-total);total+=x
    return g
def generate(iters):
    C,D=495,54
    rows=[]
    for i in range(iters):
        A=nextprime(11*C//(10*D))
        p=nextprime(2*C//D+1)
        rows.append([A,p])
        D=(p+1)*D-2*C; C*=p
    return rows
def check(rows):
    ds=[x for x in range(1,496) if 495%x==0]
    powers=[9,5,11];bits=1
    for x in ds[:-1]:bits|=bits<<x
    assert all(bits>>x&1 for x in range(23,441-23+1))
    print('index bits(N) digits(D) log(N)/log(k) floor(A*(I(N)-2)*1000) exact-step')
    for i,(A,p) in enumerate(rows):
        C=max(ds);D=2*C-sum(ds)
        assert D>=54 and step(ds)==D and step(ds[:-1])==2
        assert 2*p<=sum(ds[:-1])-45 and p>max(powers) and D*(p-1)>2*C
        assert fmpz(p).is_prime() and fmpz(A).is_prime()
        if A>max(powers) and 11*C<=10*A*D<=12*C:
            N=A*C
            digits=sorted(ds+[A*t for t in ds])
            E=sum(digits)-2*N
            assert 23<=E<=C-D-23 and step(digits[:-1])==2
            for Q in powers+[A]:
                assert E<sum(d for d in digits if math.gcd(Q,d)==1)
            left=2*N; R=1
            for k in digits:
                left-=N//k; R=math.lcm(R,k)
                if left<N//k:break
            assert A<=k and k*k<=N and R==N
            assert sum(N//t for t in digits if t*t<=N)>2*N
            print(i,N.bit_length(),len(str(D)),round(math.log(N)/math.log(k),6),E*1000//C,2,flush=True)
        ds=sorted(ds+[p*x for x in ds]);powers.append(p)
if __name__=='__main__':
    if sys.argv[1]=='make':print(json.dumps(generate(int(sys.argv[2]))))
    else:check(json.load(open(sys.argv[1])))
