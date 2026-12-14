# Returning to deficiency h takes at least three distinct fresh primes

For the particular twelve-prime core m of rank.md, let h=gcd(2m,σ(m)), a=2m/h, b=σ(m)/h, d=a−b, and P=1522576146025377. With gcd(m,u)=1 the equation 2mu−σ(mu)=h becomes

    a u − b σ(u) = 1.

By firstreturn.md every prime factor of u is at least P, d(P−1)>b, and u cannot be 1, a single prime power or a product of two distinct primes each to the first power. Here we eliminate **all** two-prime u.

## Bounding both exponents

Write u=p^i q^j with P≤p<q. Set F=a p^i−b σ(p^i)>1 and B=b σ(p^i). The equation gives

    q^j [B−F(q−1)] = B−(q−1).

In fact B>F(q−1). Otherwise F q^j−B(1+…+q^(j−1))≥F>1. Thus q^j<B<2b p^i, and symmetrically p^i<2b q^j. Also

    q < 1+B/F < a(p−1)/(dp−a) < 3p²,

using σ(p^i)/p^i < p/(p−1) and the checked a<3P(dP−a). In particular dp<2a. Since P²>2b we have j≤i+1.

The positive integer H=b p q−a(p−1)(q−1) satisfies

    H = b(q/p^i + p/q^j − 1/(p^i q^j)) − (p−1)(q−1)/(p^i q^j).

Positivity follows from the bound on q. If i≥4 then H<3b/p²+2b²/p³<1 by the two bounds on q and q^j above, impossible. Hence i≤3. Direct substitution of all unit residues into the original equation excludes (2,2) modulo 8, (2,3) and (3,2) modulo 7, (3,3) modulo 9 and (3,4) modulo 3.

## One exponent equal to one

The case u=x²y allows either order. Put C=ab. Then F=dx²−b(x+1) divides G=b(x²+x+1)+1, hence divides dG−bF=C(x+1)+d. Multiplying F by C² and replacing Cx by −C−d modulo F gives

    F | d((C+d)²+bC).

The independent audit verifies a complete prime factorization and checks all 128 divisors as possible F using the quadratic discriminant. None permits an integer x≥P satisfying F|G.

For u=p³q put W=p²+p+1, F=dp³−bW, G=b(p³+W)+1, T=dG−bF=CW+d and L=C+b+d. From F|G and

    CF = d(L−dp) + (dp−a)T

we obtain F|d(L−dp), with L>2a>dp. Here d=3R with R=1127167 prime. If R does not divide F we can cancel R to get F|3(L−dp). Otherwise p²+p+1 vanishes modulo R, leaving two residue classes.

For scale z equal to 3 or d respectively, F>p²(dp−a) by b/(p−1)<d. Therefore

    p ≤ floor((aP²+zL−1)/(dP²)).

The first loop checks every odd p from P through this ceiling. The second checks both residue classes through the larger ceiling, retaining odd values. Each tests F|z(L−dp) and, if necessary, F|G. No primality assumption is needed in the loops. The 5,072,252 and 10,144,503 tests exclude the last case.

## Scope

In second.md under k≤0.9h, at least three fresh primes now occur through M, at least h/2+1 between M and B, and at least two after B. Thus an odd weird multiple of this core requires **at least 2,213,198,634,604,210,070,397 distinct primes outside it**. Above the cap this is automatic. The return obstruction is independent of the layer arguments. The deduction for weird multiples uses them. No claim is made for numbers avoiding the core.

Run night/tworeturn.py with Python and python-flint, assertions enabled. It imports night/audit_return.py which independently reconstructs the core and first-return numbers with FLINT, verifies the seed interval, and checks the pair and quadratic cases. These calculations and the ordinary proof are not Lean certificates.
