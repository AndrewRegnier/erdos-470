# A repeated final prime requires a strict gap, except at 1

Use the [general gap construction](gapcharge.md). Let B>1 be odd
deficient with S=σ(B), D=2B−S. For a proper divisor d of B put
L equal to the sum of smaller divisors and g=d−L. Take odd z>1
coprime to B, T=σ(z)−z, and a fresh odd prime s. Suppose

    E=σ(B z s^a)−2B z s^a,   Lz+ST<E<dz,   s>E,   a≥2.

Then **a=2**. If d>1, necessarily **g>D**, and both B and z
are squares. In particular a step exactly equal to the deficiency
at any d>1 can only work with a linear final prime. This rules out
all higher final powers in this construction at the equal returns
of [onecenter](onecenter.md). It does not restrict witnesses whose
excess is outside this interval or at least the last prime.

## Why the square branch requires a strict gap

Put F=Dz−ST, the deficiency at Bz. It is positive since otherwise
multiplicativity gives E≥σ(Bz)σ(s^(a−1))>s. As in
[the unit quotient](../unit_quotient.md),

    J=2Bz−Fs,    E+F=Jσ(s^(a−1)).

Thus J is a positive integer. Abundance and s>ST give

    F < S(z+T)/(s−1) ≤ z/T+1.

If d>1 then F≤z<s by L≥1. Also if z is composite then
T≥1+√z by its least prime divisor, so F<1+√z<s even at d=1.
In either case E+F<2s, forcing J=1 and a=2. Now F is odd, so
σ(Bz) is odd and B,z are squares by factor pairing and coprimality.
Write z=x². Since F<1+x we have F≤x. The interval becomes

    (L+D)z < s+1 < dz+F.

Hence g≥D since F≤x<z. If s≥dz, the nonnegative integer
j=s−dz satisfies j≤F−2 and Fj+1 is divisible by z since Fs=2Bz−1.
But 0<Fj+1<z. This proves s<dz and g>D, excluding d=1 here too.
In this surviving sector s is forced to equal (2Bz−1)/F.

### Size and prime-power restrictions on z

Put K=B/d. Since g>D, the [reciprocal cutoff](gapcut.md) gives
K>3000. From Fs=2Bz−1 and s<dz we have F≥2K, strictly by
oddness. For the least prime p of z, T≥z/p gives F≤p. Thus
every prime of z exceeds 6000. Also gcd(Bz,σ(Bz))=1 since
any common factor would divide J.

If z=p^e, necessarily D²>2B. Indeed T=1+p+...+p^(e−1)
with e≥2, and F=D+(Dp−2B)T. The coefficient Dp−2B
cannot vanish by freshness, and if positive would give F>p.
Writing C=2B−Dp>0 gives D=F+CT>p and C<D.
Consequently D²−2B=D(D−p)−C>0. In particular for D²≤2B
the inner block must use at least two distinct primes.

## The step at 1

Only d=1 and z=q prime remain. Since F≤z, D=1 follows from
the earlier gap test (or F<z+1 and E>S with q>E>S).
Thus B is an odd almost-perfect square and S=2B−1. Put

    k=s−S−1≥1,   t=E−S,    1≤t≤k.

Here F=q−S≥s since otherwise J=1 would force q square.
Since J=S(S+1)−kF>0, k<S. Put H=2Bs^a−Sσ(s^a)
=1+kσ(s^(a−1)). We have

    qH=Sσ(s^a)−E,     H | kE+S(S+1),

where the second assertion uses kσ(s^a)=sH−S−1.
Now kE+S(S+1)<ks+S(S+1)<s², whereas a≥3 gives H>s².
This proves a=2 even in this exceptional branch.

There is a further split. Write m=(q+t)/(s+1), an integer since
q(1+k(s+1))=Ss(s+1)−t. Put b=S−km. Then

    Ss−kq=m,    bs=m(k+1)−kt,    b(s+1)=S+m−kt.

Since m=(Ss+kt)/(1+k(s+1))<S/k+1, b<2. Also b is odd
since t is odd (σ(Bqs²) is even), k odd and m=Ss−kq even.
Thus either

* b=1, giving B=c k²+k+1 with c=(t+1)/2≤(k+1)/2, or
* b=−l<0, giving k(t−m−l(m+1))=m−l(l−1).

In the first branch k has at least two distinct prime factors.
Indeed the [earlier size bound](almosttree.md) makes k>10.
If k were an odd prime power then 4B≡(k+2)² mod k² gives
2√B≡±(k+2) mod k² since the two factors cannot both be divisible
by the underlying odd prime. But k+2<2√B<k²−k−2 by the bounds
on c. This last exclusion uses the earlier computational bound.

In the second branch l s=kt−m(k+1) implies m<k and l<k.
Equality m=l(l−1) would give t=m+l(m+1), hence
q=m s−l(m+1) divisible by l, impossible since m>0 and q>s>l.
Thus l(l−1)≥k+m, so l>√k. Also l s<k² and s=(m+1)k+1−l>mk,
so m<√k. In particular k>S^(2/3) by S=mk−l.

[Arithmetic controls](lastpower.py) · [Output](lastpower.log).
The rank and size of B are otherwise unrestricted. These are
ordinary arguments, not Lean proofs. Neither branch constructs an
odd almost-perfect number or disproves its existence.

## Small shifts at the step 1

Still in the exceptional d=1 case, write t=E−S as above. Then

    1≤t≤61  implies  t in {5,13,25,29,37,61}.

This applies with no size ceiling on B, using the earlier size
lower bound. More generally whenever t≤2√S, only b=1 can occur.
Indeed in the negative branch kt>l s>√k(S+k), so t>2√S.
Thus c=(t+1)/2 is odd because B and k are odd. It is not a
square, since for c=r² the value r²k²+k+1 lies strictly between
(rk)² and (rk+1)². Also c cannot be 2 modulo 3. With
s=2B+k, q=(2ck+2)(s+1)−(2c−1), direct reduction gives 3|q
for k=0 modulo 3 and 3|s otherwise.

For the remaining finite list the [periodic sieve](pellshift.py)
uses X=2ck+1, Y=2√B. Then

    X²−cY²=1−4c.

For each nonsquare odd c from 3 to 31 take a positive unit
U=u+v√c>1 of norm one (checked directly). Multiplying X+Y√c
by a suitable integer power of U puts its positive value between
√((4c−1)/U) and √((4c−1)U). The conjugate remains negative.
Adding the absolute values of these embeddings shows the new
positive Y satisfies Y²≤(4c−1)(u+1)/(2c). Enumerating this
finite range and both signs of X gives a covering set of seeds.
A fundamental unit is unnecessary.

From each seed iterate multiplication by U modulo each modulus
16c, 117, 775, 2793, 3, 5 and 7. The determinant is one,
so returning to the seed gives a period covering negative as well
as positive powers. At modulus m check that 2ck=X−1 is soluble
and recover k modulo n=m/gcd(m,2c). Enforce k odd, B=1 modulo
eight and Y=2 modulo four whenever the relevant residues are
available. Both s and q must be units modulo n since the size
bound puts the primes above all test moduli. For p=3,5,7, when
the modulus detects p dividing Y exactly once, p² exactly divides
B. Hence p²+p+1 divides S=2B−1 by multiplicativity, checked
modulo its gcd with n. Intersect the allowed exponent classes
by lifting to the least common multiple of the periods so far.

[Output](pellshift.log) gives c, u, number of seeds and number
of seeds surviving. The latter is positive only for c in
{3,7,13,15,19,31}. Run python3 -B pellshift.py 32. This finite
test needs no third-party arithmetic library. Surviving residue
classes do not imply the existence of a suitable square B.
