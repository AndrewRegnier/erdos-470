from sevenbranch_even import *
if __name__=='__main__':
    assert __debug__
    e=int(sys.argv[1])
    for p,r,x,y in reversed(list(strata())):
        if r>{11:47,13:31,17:23,19:23}.get(p,0):continue
        if e not in verify(p,r,x,y):continue
        if len(sys.argv)>3 and p!=int(sys.argv[3]):continue
        if len(sys.argv)>4 and r!=int(sys.argv[4]):continue
        c=Counter();before=monotonic()
        try:
            search(p,r,x,y,7,(e,),c,int(sys.argv[2]))
            result='complete'
        except OverflowError as exc:
            result='open '+str(exc)
        print(p,r,e,round(monotonic()-before,3),dict(c),result,flush=True)
