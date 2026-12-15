from math import prod, isqrt
def prime(x):
    return x>=2 and all(x%i for i in range(2,isqrt(x)+1))
for a,b in [(4,2),(4,4)]:
    m=3**a*5**b
    S=(3**(a+1)-1)*(5**(b+1)-1)//8
    D=2*m-S
    B=23
    for p in range((m-D-2*B+1)//B+1,20000):
        if not prime(p):continue
        t=[];q=p;N=m;U=S
        while True:
            if prime(q):
                x=q*q;y=x+q+1
                if U*y>2*N*x:break
                N*=x;U*=y;t.append(q)
            q+=1
        lo=q;hi=U//(2*N-U)+2
        while hi-lo>1:
            z=(lo+hi)//2
            if U*(z*z+z+1)>2*N*z*z:lo=z
            else:hi=z
        if not prime(lo):continue
        Q=lo
        N*=Q*Q;U*=Q*Q+Q+1;t.append(Q)
        E=U-2*N
        if not (E>=B and E*m*m < B*D*N):continue
        if any(U*(r**e-1)*r>=2*N*(r**(e+1)-1) for r,e in [(3,a),(5,b)]+[(z,2) for z in t]):continue
        assert m*2>S and p*B>S-m-2*B+1 and all(prime(r) for r in t)
        print((a,b,2),'one_copy_primitive',True,'m',m,'D',D,'p',p,'penultimate',t[-2],'Q',Q,'k',len(t),'lambda','%.6g'%(E*m*m/(B*D*N)),'Ebits',E.bit_length(),'Nbits',N.bit_length(),flush=True)
        break
    else:raise ValueError('no hit')
