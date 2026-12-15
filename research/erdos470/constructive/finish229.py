"""Run from the constructive directory, piping this file and replay227.py to WSL as documented."""
import sys
import resource
import signal
resource.setrlimit(resource.RLIMIT_CPU,(62,64))
def stop(*args):
    print('CPU cutoff, incomplete',flush=True)
    raise SystemExit
signal.signal(signal.SIGXCPU,stop)

def scout(source):
    source=source.split('for job in')[0].replace('range(3,100000,2)','range(3,1000000,2)')
    call='            grow(A+[(p*p,p)],N*p,S*(p+1),U*p,V*(p-1),K*p,fixed,i+1,r-1)'
    assert source.count(call)==1
    source=source.replace(call,'''            if r <= 3:
    '''+call+'''
            else:
                pending.append((p,i))''')
    source=source.replace('        while True:', '        pending=[]\n        while True:')
    source=source.replace('                return\n            p = window[0]', '''                break
            p = window[0]''')
    source=source.replace('    prev = P','''        for p,i in reversed(pending):
'''+call+'''
            print("returned filtered prefix", [t for _,t in A]+[p], "cumulative supports",supports,"full boxes",full,"cpu",round(process_time()-start,3), flush=True)

    prev = P''')
    source=source.replace("            p = window[0]", """            p = window[0]
            if (r==7 and p!=13) or (r==8 and p!=11):
                i+=1
                continue""")
    source=source.replace('        pending=[]', """        if r == 3 and 8*b > 3*primes[i]*(2*b-a):
            print('deferred', [p for _,p in A], 2*b//(2*b-a),flush=True)
            return
        pending=[]""")
    if 'extra' in sys.argv:
        source=source.replace('if r == 3 and 8*b > 3*primes[i]*(2*b-a):',"""if r == 3 and (8*b <= 3*primes[i]*(2*b-a) or
                (2*b >= primes[i]*(2*b-a) and [p for _,p in A][-3:] != [19,29,37])):""")

    source=source.replace('        if r == 1:', """        if r == 1:
            B=[]
            for x,p in A:
                g=(x-1)//(p-1)
                while gcd(g,K)>1:
                    N*=p
                    S=S//g*(g*p+1)
                    x*=p
                    g=g*p+1
                insort(B,(x,p))
            A=B""")
    exec(source+'\nrun(5,10)',{})
