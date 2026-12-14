"""Grid upper bounds, fed into the firstmass partition. Requires assertions."""
import firstmass as f
from bisect import bisect_right,bisect_left
from array import array
import ctypes,sys,os
assert __debug__
U=10**12
def build(res,K):
    g=[3]
    while g[-1]<=f.END:
        a=g[-1]
        g.append(min(f.END+1,max(a+1,a+a//res)))
    N=len(g)
    ix=[bisect_left(f.ps,a) for a in g]
    def convert(t):return f.up(t*U,f.UNIT)
    masses=[convert(f.reach[j]-f.reach[i]) for i,j in zip(ix,ix[1:])]+[0]
    moments=[convert(f.mu[i]) for i in ix]
    lib=ctypes.CDLL(os.environ['GRIDLIB'])
    grid=lib.grid
    row=ctypes.c_int64*N
    table=array('q',[0])*((K+1)*N*N)
    assert table.itemsize==8 and K<=70 and res>=8
    grid.argtypes=[ctypes.c_int,ctypes.c_int,row,row,row,ctypes.c_void_p]
    grid.restype=None
    grid(N,K,row(*g),row(*masses),row(*moments),table.buffer_info()[0])
    assert min(table)>=0 and max(table)<=U
    print('grid',res,N,len(table),table[-N*N],flush=True)
    return g,table
def run(X,steps,res):
    K=X.bit_length()-1
    g,table=build(res,K)
    N=len(g)
    def limit(w,m,s,i,budget):
        if s>=2*m:return w
        h=bisect_left(g,f.up(2*m,2*m-s))
        if h>=N:return w
        j=bisect_right(g,f.ps[i])-1
        k=max(0,budget.bit_length()-1)
        return f.up(w*table[(k*N+h)*N+j],U)
    print('upper',f.bound(X,steps,limit))
if __name__=='__main__':run(*map(int,sys.argv[1:]))
