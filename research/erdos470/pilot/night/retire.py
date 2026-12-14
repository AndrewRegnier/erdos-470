"""Retire only the original submitted worker labels on process exit."""
import os, re, subprocess, select, pathlib, sys
H=pathlib.Path(__file__).resolve().parent
jobs={'rank5':14762,'rank7':14764,'oddparts':14768,'variable':17339,'affine315':33628,'affine1155':33816,'retry3':35931}
def info(name):
    label='org.lefttosolve.470night.'+name
    data=subprocess.run(['/bin/launchctl','print',f'gui/{os.getuid()}/{label}'],capture_output=True,text=True)
    if data.returncode:return None
    if ('stdout path = '+str(H/(name+'.log'))+'\n' not in data.stdout or
        'type = Submitted' not in data.stdout or 'properties = keepalive' not in data.stdout):
        raise RuntimeError('unexpected label '+name)
    return data.stdout
def retire(name):
    data=info(name)
    if data is None:return
    if re.search(r'\bpid = \d+',data):
        print(name,'active replacement, left alone',flush=True)
        return
    print(name,[line.strip() for line in data.splitlines() if 'last exit' in line],flush=True)
    subprocess.run(['/bin/launchctl','remove','org.lefttosolve.470night.'+name],check=True)
if __name__=='__main__':
    import time
    q=select.kqueue()
    active={}
    for name,pid in jobs.items():
        data=info(name)
        if not data:continue
        if not re.search(r'\bpid = '+str(pid)+r'\b',data):
            if '--verify' not in sys.argv:retire(name)
            continue
        ev=select.kevent(pid,filter=select.KQ_FILTER_PROC,flags=select.KQ_EV_ADD|select.KQ_EV_ONESHOT,fflags=select.KQ_NOTE_EXIT)
        q.control([ev],0,0)
        active[pid]=name
    print(active,flush=True)
    if '--verify' in sys.argv:sys.exit()
    while active:
        for ev in q.control([],len(active),None):
            name=active.pop(ev.ident)
            for _ in range(50):
                if not re.search(r'\bpid = '+str(ev.ident)+r'\b',info(name) or ''):break
                time.sleep(.05)
            retire(name)
