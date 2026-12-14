# A uniform sparse-base theorem without an exponent cutoff

For some absolute c>0 let L=log X and H=floor(c L^(1/3)). Among primes p≤X there are at most

    O(X exp(−H))

for which an odd weird N=m p^a exists with p∤m, a≥1 and

    max(σ(N)−2N, m/p^a, sf(m)) ≤ exp(H/2).

Here sf is the squarefree part. The union includes every exponent and requires no extra condition on the square class of the coefficients. The result bounds bases, not N. In particular it does not show there are no such bases. This is an ordinary proof for review, using the earlier uniformorder.md and opposite.md arguments.

## Remaining equation and height

Use the notation of opposite.md, with E the excess. That proof and uniformorder.md already give the conclusion except when D=1, J odd and a≥2. In this case

    x² = J G_{M+s}(p) − Fp,    1≤J,F≤exp(H),    G_k(p)=(p^k−1)/(p−1),
    s=1 for F even, s=2 for F odd,   M=a+1−s positive and even.

We first need only log M=O(L). Here are details to avoid relying on a numerical exponent bound outside its range. Put A=p−1, U=Ax, B=A(J+FpA), b=floor((a+1)/2), V=AJ p^(a+1−2b). Then

    U² − V p^(2b) = −B.

B,V are polynomially bounded in X. If V is square, factoring bounds p^b by B. Otherwise there is a norm-one unit ε>1 in Z[√V] with 1<log ε≤X^O(1). Indeed as in pellheight.md, put R=ceil(2√V+2). For Q=R^(2i), Dirichlet approximation supplies 1≤v≤Q and u with |u−v√V|≤1/Q. Then z=u+v√V satisfies Q≤z≤RQ and has signed nonzero integral norm of absolute value ≤R. Among 2R³+1 successive indices i≥1 two have the same signed norm and both coefficients agree modulo its absolute value. Their larger-to-smaller ratio is the required integral unit by conjugation, with integer rational part at least two.

Put α=U+√V p^b and write α=β ε^u with u≥0 and 1≤β<ε. The algebraic integer β has norm −B, hence logarithmic height O(log ε+log B). The nonzero expression

    (β/(2√V)) ε^u p^(−b) − 1 = −B/(2√V p^b α)

has absolute value at most B p^(−2b). The real Matveev bound ([Bugeaud–Mignotte–Siksek, Theorem 9.4](https://doi.org/10.4007/annals.2006.163.969)) in degree two with at most three positive algebraic numbers bounds minus its log absolute value by X^O(1) log(2+b), since u=O((b+1)L) and all logarithmic heights and absolute real logarithms are polynomially bounded. This gives b≤X^O(1), as required.

## Initial missing primes

Let W(t) be the sum of (log q)/q over odd primes q≤t not dividing M. Fix a small absolute δ>0 and a much smaller η>0, specified by the inequalities below. We can discard, at the stated cost, bases admitting a solution with W(H)>η log H. Indeed at least ηH/3 odd h≤H fail to divide M. Sum log q over missing q dividing each odd h. There are at least H/(3q) odd multiples of q up to H, and each h contributes at most log H. For each failed order, opposite.md gives a nonsquare at ζ or −ζ. The uniformorder.md sieve applies unchanged except that we choose a fixed number of windows greater than 1500/η, giving total weight at least 20H. Choose c sufficiently small after fixing these constants. The exponent residues modulo twice lcm(1,…,H) and the parameter union cost at most 2 exp(5H), just as before.

## Finding a scale

Assume now W(H)≤η log H. For t≥L,

    W(t) ≥ log t − log L − O(1),

by the prime Mertens estimate and ∑_{q|M, q>L} (log q)/q ≤ log M/L. Thus there is a first T in 2H,4H,8H,… with W(T)>η log T, and T≤2 L^(1+3η) for sufficiently large X and η<1/10. Since W(T/2)≤η log(T/2), the set of missing primes ℓ in (T/2,T] has size ≫ηT/log T. We also have W(T)≤η log T+O(1).

Put R=T^(2+δ), Y=T^(1−δ). We claim that for some such ℓ there are ≫ R/(T log T) distinct primes

    R<r≤2R,    r−1=ℓ d,    d | lcm(1,…,floor Y),
    gcd(M,d) ≥ d/T^(δ/4),    r∤J.                              (1)

The letter d here denotes a progression cofactor, unrelated to sf(m).

## Proof of (1)

By Bombieri–Vinogradov for the prime counting function at R and 2R, some missing ℓ gives at least R/(4ℓ log T) primes in this interval congruent to 1 modulo ℓ. Indeed T≤R^(1/2)/(log R)^A for every fixed A eventually, and the summed main term over the missing primes is ≫η R/log² T while the summed absolute error is O(R/log⁴ T). Take 0<δ<1/10.

First remove d with a prime q>Y. Write d=wq, so w≤4T^(2δ). For fixed w the number of possible q is at most

    C (wℓ/φ(wℓ)) R/(wℓ log² T)

by the classical upper-bound sieve for the two linear forms q and wℓq+1. The constant is absolute. For detail, odd w gives none. For even w sieve integers up to Z=2R/(wℓ) by primes through Z^κ for a small absolute κ. There are two forbidden classes except at primes dividing wℓ, where there is one. The Euler product lower bound for the Selberg denominator is ≫(φ(wℓ)/(wℓ)) log² Z by Mertens, taking κ small enough for the mean log product to be below (log Z)/16 at level Z^(1/8), as in uniformorder.md. The O(Z^(1/2)) error is absorbed and both primes exceed Z^κ. Since ∑_{w≤u} 1/φ(w) ≪ log(2u) (expand w/φ(w)=∑_{b|w} μ²(b)/φ(b)), this removes at most O(δ+1/log T) times R/(ℓ log T). Choose δ sufficiently small once and for all.

Next remove any d with a prime power q^i>Y, i≥2. The count is O((R/ℓ)Y^(−1/2) log T) by summing 2R/(ℓ q^i) for q^i≤2R/ℓ. For each i the reciprocal tail over integers above Y^(1/i) is O(Y^(−1+1/i)) by integration. This leaves d dividing the indicated lcm.

For the remaining d, sum log(d/gcd(M,d)) over r. Its contribution at a prime q is log q per power q^i|d with i>v_q(M). By Brun–Titchmarsh the number of r for each such power is

    ≪ R/(δ ℓ φ(q^i) log T),

since q^i≤Y<ℓ and log(R/(ℓ q^i))≥2δ log T. For i≥2 the sum of log q/φ(q^i) converges. For i=1 the corresponding sum is at most W(T)+O(1), using the convergent correction for q−1 instead of q. Thus the number losing more than (δ/4)log T is at most

    O((η+1/log T)/δ²) R/(ℓ log T).

Choose η sufficiently small compared to δ², also ensuring (1+3η)(1−δ)<1. Finally at most H/log R primes divide J, negligible since T≥H and δ>0. These deletions prove (1).

## Why a tester rejects at least a quarter of all classes

At a prime r in (1) put g'=gcd(M,r−1)=gcd(M,d), n=(r−1)/g'. Then n≥ℓ and g'/√r ≫ T^(δ/4). For z nonzero modulo r partition by y=z^M. There are n fibers of size g'. Omit y=1. On any other fiber the square test for the base z is equivalent to asking that

    P_y(z)=(z−1)(Jy z^s−J−Fz(z−1))

be a square, since this is the original expression multiplied by (z−1)². The root 1 is simple because J(y−1)≠0.

For a representative z₀ of the fiber, z=z₀u^n parametrizes it n times as u ranges over the nonzero field elements. The polynomial P_y(z₀u^n) has degree ≤3n and simple roots over z=1 since r∤n. The Weil bound for the quadratic character sum therefore bounds the absolute character sum on the fiber by ((3n−1)√r+1)/n ≤3√r. At most two zeros lie on this fiber. Hence at least (g'−2−3√r)/2 classes fail there. Since n≥ℓ and g'/√r grows, the total number of failing classes exceeds r/4 eventually.

## Paying for the unknown exponent

For each scale and ℓ, fix J,F and M modulo ℓ·lcm(1,…,floor Y). All tests (1) and the rejected classes are now determined. Indeed each r−1 divides that modulus and ℓ∤M. For any such choice admitting (1) take the first

    B₀ = floor(min(T^(1+δ/2), L/(10 log(2R))))

testers. There are enough by (1). Their product is ≤X^(1/10). By CRT the count through X is at most 2X (3/4)^B₀. The exponent classes cost exp(O(Y+log T)) by Chebyshev. There are at most exp(2H) choices of J,F, and polynomially many choices in L of scale and ℓ. Uniformly B₀/(H+Y+log L) tends to infinity. For the first term of the minimum use T≥H, and for the second use T≤2 L^(1+3η) with (1+3η)(1−δ)<1. This gives o(X exp(−H)) for this part and completes the proof.

## Controls and limits

missingorder.py directly checks the polynomial identity and the fiber character bound on 1,660,883 fibers containing 4,684,278 inputs. A separate artificial M divisible by all integers through 50 gives 156 test primes and 468 coefficient rows. In these rows 2,008,426 of 4,040,088 residue classes fail, and every row rejects at least a quarter. See missingorder.log. These controls do not certify the analytic estimates. This argument uses classical theorems and has not been checked in Lean. The constants are impractical. Large cofactor ratios, large excess and large squarefree cofactors remain outside the theorem, and sparsity alone leaves individual solutions open.
