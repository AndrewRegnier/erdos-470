"""Remove only idle, successfully completed temporary registrations for this run."""
import os,re,subprocess,pathlib
H=pathlib.Path(__file__).resolve().parent
names='variable wide0504 retry3 oddparts rank7 ceiling0504 mixed rank5b after0504 affine1155 retire'.split()
def clean(name):
    assert name in names
    label='org.lefttosolve.470night.'+name
    target=f'gui/{os.getuid()}/{label}'
    job=subprocess.run(['/bin/launchctl','print',target],text=True,capture_output=True)
    if job.returncode:return 'absent'
    info=job.stdout
    if 'stdout path = '+str(H/(name+'.log'))+'\n' not in info:raise ValueError(label)
    if re.search(r'\bpid = \d+',info) or not re.search(r'^\s*state = (spawn scheduled|not running|exited)$',info,re.M): return 'busy'
    if 'last exit code = 0\n' not in info:return 'inspect exit'
    subprocess.run(['/bin/launchctl','remove',label],check=True)
    return 'retired'
if __name__=='__main__':
    for name in names:print(name,clean(name))
