"""Run from the constructive directory, piping this file and replay227.py to WSL as documented."""
import resource
import signal
resource.setrlimit(resource.RLIMIT_CPU,(30,32))
def stop(*args):
    print('CPU cutoff, incomplete',flush=True)
    raise SystemExit
signal.signal(signal.SIGXCPU,stop)

def scout(source):
    source=source.split('for job in')[0].replace('range(3,100000,2)','range(3,1000000,2)')
    call='            grow(A+[(p*p,p)],N*p,S*(p+1),U*p,V*(p-1),K*p,fixed,i+1,r-1)'
    assert source.count(call)==1
    source=source.replace(call,'''            if r <= 6:
    '''+call+'''
            else:
                pending.append((p,i))''')
    source=source.replace('        while True:', '        pending=[]\n        while True:')
    source=source.replace('                return\n            p = window[0]', '''                break
            p = window[0]''')
    source=source.replace('    prev = P','''        for p,i in reversed(pending):
'''+call+'''
            print("complete prefix", [t for _,t in A]+[p], "cumulative supports",supports,"full boxes",full,"cpu",round(process_time()-start,3), flush=True)

    prev = P''')
    exec(source+'\nrun(5,10)',{})
