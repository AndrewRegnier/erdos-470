from sevenbranch_seed import *
if __name__=='__main__':
    assert __debug__
    parity=int(sys.argv[1]);k=int(sys.argv[2]); budget=int(sys.argv[3])
    for p,r,x,y in reversed(list(strata())):
        if len(sys.argv)>4 and p!=int(sys.argv[4]):continue
        if len(sys.argv)>5 and r!=int(sys.argv[5]):continue
        targets=tuple(t for t in verify(p,r,x,y) if t%2==parity)
        if not targets:continue
        c=Counter()
        before=monotonic()
        try:
            search(p,r,x,y,k,targets,c,budget)
            result='complete'
        except OverflowError as exc:
            result='open '+str(exc)
        except AssertionError as exc:
            result='check '+str(exc)
        print(p,r,targets,round(monotonic()-before,3),dict(c),result,flush=True)
