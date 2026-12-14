# A cubic integer in the cube-square case

Let N=U p³ q² be odd with p,q distinct primes, gcd(U,pq)=1 and
σ(N)=2N+2. Then

    N ≤ 400000 U⁶,         q ≤ 20 U^(8/5).

This improves the exponents seven and 5/3 in [twopowers](twopowers.md)
for this specific pair. It does not assume U square or constrain
the number of its prime factors. One can take the smaller of these
and the earlier bounds at any U. For N=p³ m², p∤m, it follows
that a prime occurring exactly once in m satisfies q≤20^(5/21) m^(16/21),
by setting U=(m/q)². Smaller powers remain possible. This is an
ordinary argument with exact polynomial checks, outside Lean.

## Basic constraints

Use the elementary [two-power identities](twopowers.md). Write

    s=σ(U),  d=2U−s,  E=dp−2U,  L=2U(p−1)−Eq,
    F=(2Up³+2q)/(q²+q+1).

E is a local parameter. The actual excess of N is two.
If q≤10U then N≤30000U⁶ by the earlier result, so take q>10U.
The previous proof then supplies positive integers d,E,L,F with

    p³≤4Uq,    q<2Up,    E<2Up/q,    F≤10U²/q<U.
    Lp³=qs+F(p−1),    Fq²=s(1+p+p²+p³)+2(q−1),
    L(E(p²+p+1)+d)=2Us+EF.

In particular p<q/2, d<3U/p and LE<d², since
2Us+EF<(2U+E)²=d²p². These facts require only q>10U.
Put r=E/d. As d>2U/p, we have r<p²/q.

## When r≥1

Now q<p². From the last identity and d²−LE≥1, the estimate
in the cube-square section of twopowers gives

    p² ≤ 18U²/p + 8U²p/q + 4U²p²/q² + 27U³/p³.

Indeed it uses just d<3U/p, E<2Up/q, LE<d² and L≤d².
Multiply by p. Since p²>q>10U and p/q<1/2, the result is
p³≤31U²p²/q, or pq≤31U². Thus q³≤(pq)²≤961U⁴ and
p⁴≤4Upq≤124U³. Hence N=U(pq)²p≤3844 U^(23/4), which suffices.

## When 0<r≤1

We prove p⁵≤10⁵ U³. This gives q≤2Up≤20U^(8/5) and
N≤4U³p⁵ as claimed. For p<100 use 2U=dp−E≥p−1 and
8p⁵≤10⁵(p−1)³ for 3≤p<100. If p³<1000U the claim follows
by raising to the power 5/3. We may therefore assume p≥100
and p³≥1000U.

The key integer is

    I=F(d²+(2d+E)L)−2dE(d+E).

We show 0<I<24d³/p². Consequently 1≤I<648U³/p⁵ and the
claimed estimate follows. Use variables

    t=1/p,   z=EL/d²,   g=Fd/E²,   y=1/d,
    s₀=1−(1+r)t=s/(dp),    b=r²qt².

The first formula for L and the two equations for Lp³ and Fq²
give respectively

    b = r s₀ + (r²−z)t²,
    Z = b s₀ + r⁴g t²(1−t) = r z,
    R = s₀(1+t+t²+t³) r² + 2y(b−r²t²)t² = g b².

Here 0<z<1 and t²/r≤d/p²≤3/1000. Thus
.97<b/r≤1 (the upper bound uses r<p²/q), and z≥(b/r)s₀>.95.
Also 0<g<2 by the formula for R, since
R/r²≤1+t+t²+t³+2t²/r and (b/r)²>.97².

Form the polynomial

    V=(r²+(2+r)Z)R−2r(1+r)b² = b² I/d³.

In the expansion use the displayed polynomial expressions for
b,Z,R, treating z and g as independent variables. Both constant
and linear terms in t vanish identically. The quadratic term
divided by r²t² is

    r⁵g + 2r⁴g + r⁴ − r³ − r² + 3rz + 4ry + 2z + 4y.

This is at least 1.9 since 3rz≥r³+r², and at most 20.
The remaining terms after division by r²t² have total absolute
value below .7. Here is the finite calculation. For each monomial
v r^i t^j z^k g^h y^l with j≥3 put a=max(2−i,0). In every case
j≥2+2a. An upper bound after division is therefore

    |v| 2^h (3/1000)^a (1/100)^(j−2−2a).

[Exact expansion](cubeshift.py) sums these bounds to
3410394021/5000000000. It follows that V>0 and
I/d³≤20.7t²/.97²<24t². This proves the result.

## Checks and limits

Run python3 -B cubeshift.py with python-flint and assertions enabled.
The [output](cubeshift.log) checks the polynomial cancellation,
the remainder bound and finite numerical comparisons. The underlying
divisor identities are also covered by [twopowers.py](twopowers.py).
These checks are not an independent verification of the entire proof.
The exponent six here concerns h=3,a=2 specifically. This argument
does not extend it to every h≥4 paired with a square.
