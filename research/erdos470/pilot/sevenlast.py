from sevenbranch_exact import *
if __name__=="__main__":
    assert __debug__
    for p,r,x,y in strata():
        for t in (-2,-3):
            c=Counter()
            search(p,r,x,y,6,(t,),c,budget=5000000)
            print(p,r,t,c['nodes'],flush=True)
