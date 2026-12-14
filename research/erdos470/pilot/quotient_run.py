from math import gcd
import subprocess,sys
def pairs():
    for e in (7,11):
        for j in range(7,102,2):
            if gcd(j,15*e)==1:yield e,j
def check(e,j,p,k):
    for c in ([11,17,19] if e==7 else [17,19]):
        if any(j%q==0 for q in (3,5,c)):continue
        for q in (3,5,c):
            if q==p:continue
            # Geometric sum repeats after 2*720720 terms modulo q.
            assert (2*720720)%(q if p%q==1 else q-1)==0
            S=(pow(p,2*k+1,q*(p-1))-1)//(p-1)
            if (j*S-e*p)%q:break
        else:return False
    return True
if __name__=='__main__':
    assert __debug__
    for e,j in pairs():
        r=subprocess.run([sys.argv[1],'10000000',str(e),str(j)],capture_output=True,text=True)
        counts=list(map(int,r.stderr.split()))
        assert counts[:2]==[e,j] and len(counts)==11 and r.returncode in (0,1)
        lines=r.stdout.splitlines();assert len(lines)==counts[-1]
        missing=[]
        for line in lines:
            E,J,p,c,first,last=map(int,line.split())
            assert (E,J)==(e,j)
            if c>2 or not all(check(e,j,p,k) for k in [first,last]):missing.append(line)
        print(*counts,'open' if missing else 'pass',missing,flush=True)
