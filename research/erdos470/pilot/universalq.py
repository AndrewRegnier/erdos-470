import subprocess,sys
from math import isqrt
def run(path,e,j):
    r=subprocess.run([path,'10000000',str(e),str(j)],capture_output=True,text=True)
    counts=list(map(int,r.stderr.split()))
    assert counts[:2]==[e,j] and len(counts)==11 and r.returncode in (0,1)
    lines=r.stdout.splitlines();assert len(lines)==counts[-1]
    for line in lines:
        E,J,p,c,k,last=map(int,line.split())
        assert (E,J)==(e,j)
        print('hit',line,flush=True)
    print('row',*counts,flush=True)
if __name__=='__main__':
    assert __debug__
    for e in (7,11):
        for j in range(1,102,2):run(sys.argv[1],e,j)
