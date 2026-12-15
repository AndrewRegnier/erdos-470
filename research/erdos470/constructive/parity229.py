"""Pipe replay227.py after this driver as in run229.md."""
import sys,resource,signal
resource.setrlimit(resource.RLIMIT_CPU,(130,135))
signal.signal(signal.SIGXCPU,lambda *_:sys.exit("incomplete CPU limit"))
def parity(source):
    source=source.split("for job in")[0].replace("range(3,100000,2)","range(3,1000000,2)")
    source=source.replace("if fixed%q and prime(q):","if fixed%q and gcd(q,K)==1 and pow(2,q-1,q)==1:")
    source=source.replace("if gcd(g,K) == 1:", "if permitted(g,K,fixed):")
    source=source.replace("if 2 <= S-2*N < P:","if S-2*N==E:")
    source=source.replace("        if S >= 2*N:", "        if N>limit:return\n        if S >= 2*N:",2)
    source=source.replace("            if a*prod(window)", "            if N*prod(window)**(2 if E==3 else 1)>limit:return\n            if a*prod(window)")
    source=source.replace("        if r == 1:",'''        B=[]
        for x,p in A:
            g=(x-1)//(p-1)
            while not permitted(g,K,fixed):
                N*=p
                S=S//g*(g*p+1)
                x*=p
                g=g*p+1
            insort(B,(x,p))
        A=B
        if S>=2*N or N*primes[i]**r>limit:return
        if r == 1:''')
    source=source.replace("        if U < 2*V:\n            lo", "        if N*prev>limit:return\n        if U < 2*V:\n            lo")
    source=source.replace("            grow(A+","""            if r==3:
                low=tuple(sorted(p0 for _,p0 in A)[-3:])
                if low not in todo:return
            if r>=7 and p!=[5,7,11,13][10-r]:return
            grow(A+""")
    source=source.replace("            i += 1","""            if r==4:print('completed',E,sorted([p0 for _,p0 in A]+[p]),supports,full,flush=True)
            i += 1""")
    exec(source+'''
limit=LIMIT
todo={(a,b,p) for a,b,l,h in [(17,19,23,73),(17,23,29,53),(17,29,31,43),(17,31,37,41),(19,23,29,43),(19,29,31,31)] for p in primes if l<=p<=h}
assert len(todo)==32
def permitted(g,K,fixed):
    if E==3:return g%2 and gcd(g,K*3)==1
    return (E==2 or g*fixed%4) and gcd(g,K)==1
for E in jobs:
    print('starting',E,flush=True)
    run(5,10)
''',{'LIMIT':10**int(sys.argv[1]),'jobs':list(map(int,sys.argv[2:])) or [3,4,2]})
