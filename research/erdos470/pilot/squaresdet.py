"""Symbolic identities for squaresdet.md. Uses python-flint."""
from flint import fmpz_mpoly_ctx
assert __debug__
ctx=fmpz_mpoly_ctx.get(('q','r','M','d','E','x'))
q,r,M,d,E,x=ctx.gens() # M stands for 2m, or m after halving
s=q+r
P=q*r
A=(q*q+q+1)*(r*r+r+1)
assert A==P**2+P*(s-1)+s**2+s+1
h=M*(s-1)-d*P
b=3*d+h
R=d*A-M*(A-P**2)+E
assert h*A-M*(q**3+r**3-1)-E*P==-P*R
assert (h-d)*A-M*(s*(r-q)**2-(s**2-P+s+2))-E*(P+1)==-(P+1)*R
def f(z):
    return d*d*(z*z+z+1)-h*d*(z-1)+h*h+E*d
assert f(s)-(b*s-h)*M==d*R
res=d*d*(h*h+h*b+b*b)-h*d*(h*b-b*b)+(h*h+E*d)*b*b
assert b*b*f(s)-res==(b*s-h)*(d*d*(b*s+h+b)-h*d*b)
assert (q**3+r**3)-P*s==s*(q-r)**2
print('square-pair identities verified symbolically')
count=0
for i in range(3,302,2):
    for j in range(i+2,404,2):
        S=i+j
        Y=i*j
        W=(i*i+i+1)*(j*j+j+1)
        assert S*S-Y+S+2<=4*j*j
        assert j*(Y+1)<W-Y**2
        assert (i**3+j**3)*(S-1)>=Y**2
        assert Y**3>W*(i-1)*(j-1)
        count+=1
print('ordered odd base pairs checked',count)
# Here M=2m, A0=q^a, B0=r^b are formal independent variables.
ctx=fmpz_mpoly_ctx.get(('q','r','M','A0','B0','j','h'))
q,r,M,A0,B0,j,h=ctx.gens()
assert q*r*(M*A0*B0+2)-M*(q*A0-1)*(r*B0-1)==M*(r*B0+q*A0-1)+2*q*r
assert q*r*(M*A0*r**2+2)-M*(q*A0-1)*(r**3-1)==r*(M*r*r+2*q)+M*(q*A0-1)
k=h*(r+1)-j
assert (M*r*r+2*q)*(q-1)-(j*r**3+h*r**2+2*q*(q-1))==r**2*(M*(q-1)-j*r-h)
R=(j-h)**2*(j*(j-h)+h*h)+2*q*(q-1)*h**3
assert h**3*(j*r**3+h*r**2+2*q*(q-1))-R==k*(j*((h*r)**2+h*r*(j-h)+(j-h)**2)+h*h*(h*r+j-h))
print('mixed-power elimination verified symbolically')
ctx=fmpz_mpoly_ctx.get(('q','j','h','t','k'))
q,j,h,t,k=ctx.gens()
x=j-h
R=x**2*(j*x+h**2)+2*q*(q-1)*h**3
assert j*(k+x)**3+h**2*(k+x)**2+2*q*(q-1)*h**3==k*(j*k**2+(3*j*x+h**2)*k+3*j*x**2+2*h**2*x)+R
F=j*R**2+(3*j*x+h**2)*R*t+(3*j*x**2+2*h**2*x+t+h**3)*t**2-h**3*t**2*q**9
rem=F-(j**9-h**3*t**2*q**9-6*h*j**8+17*h**2*j**7+4*h**3*q**2*j**5)
assert all(m[0]+m[1]<=6 for m in rem.to_dict())
assert 17*9-36*4==9
print('degree-nine curve and leading coefficients verified')
