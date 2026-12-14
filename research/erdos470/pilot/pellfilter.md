# A common-index sieve and 330 trillion large primes

Assume n=pm is odd, p is prime with p>m>1, σ(n)=2n+2, and q is
prime with q² exactly dividing m. Then either **2m>51q⁴**, or m has
more than **330,000,000,000,000 distinct prime factors above 10¹⁰**
and **n>10^21600000000000000**. This strengthens [the earlier
bound](pellthree.md). It is a computer-assisted argument for review,
outside Lean. It leaves arbitrary ranks and other constructions open.

## The local sieve

Use the earlier reduction, including the small q check. In the second
case to be analyzed, j=3, m=q²y², q>100000, p=2m−3 and
σ(y²)=3q²+q−1. For some signed integer i write

    A_i+B_i√6 = (−1+√6)(5+2√6)^i,    B_i=y.

Since A_i ≡ −(−1)^i modulo 3 and 3q+2 is congruent to −1,
3q+2=(−1)^i A_i. The sign matters even for a purely modular test.

Take L=720720. Modulo 72 the pair determines q modulo 24. Require
q≡2 modulo 3, q≡5 or 7 modulo 8 and 3∤y. For each prime
5,19,23,29,53,71,73 require q and p nonzero modulo the prime.
When 2 is a nonsquare require 2m−1 nonzero too, since m is square.
For every modulus the pair returns to the seed after L steps.
Thus these tests apply unchanged at negative indices. They leave
141336 classes and none is 3 modulo 4, so 7∤y by the cycle modulo 7.

For a possible prime r|y through 10⁷ use the earlier order d of
β=5+2√6 modulo r. Put D=d/gcd(2,d), g=gcd(D,L), h=D/g.
The power β^D is scalar since it equals its conjugate (its inverse).
For j₀=i mod g we therefore require

    (A_{j₀}+B_{j₀}√6)^h scalar modulo r.

Indeed h(i−j₀) is divisible by D. This tests the period up to
a scalar, which can be half the full order. Only necessity is used.
The same integer weight bounds as before give at most
0.265832393817450 for the sum of 1/(r−1) through 10⁷.
Adding the previous segmented sieve through B=10¹⁰ gives
0.444155802866364. The maximum is over the surviving classes.

## Bounding the rest without extending the sieve

Let Θ(x) sum log r over primes up to x in classes 1,3,7,9 modulo
20. These include every prime divisor of y. By Bennett, Martin,
O’Bryant and Rechnitzer, [Theorem 1.2 and (1.10)–(1.11)](https://arxiv.org/pdf/1802.00085v3),
each class differs from x/8 by less than x/(840 log x) for x≥B.
Hence b x < Θ(x) < a x for b=.49979, a=.50021.

Set C=25·10¹⁵. Partial summation with f(t)=1/(t log t) gives

    ∑_{B<r≤C in the classes} 1/r
      = Θ(C)f(C)−Θ(B)f(B)−∫_B^C Θ(t)f'(t)dt
      ≤ a log(log C/log B)+(a−b)/log B.

Multiply by B/(B−1) to bound the sum of 1/(r−1).
Even with all these primes and the earlier contribution the total
is below .693, while log(σ(y²)/y²)>.693. Each prime contributes
less than 1/(r−1) to this logarithm, regardless of exponent.

If y had at most as many distinct primes above B as there are
eligible primes in (B,C], replacing them in order by the first
eligible primes would only increase the reciprocal bound. Thus it
has strictly more. The interval contains at least
(bC−aB)/log C > 330·10¹² such primes, and by the same ordering
log y > Θ(C)−Θ(B) > bC−aB. Since n>y⁴ this proves both claims.

## An additional restriction independent of the tail estimate

If 23|y, write e=v₂₃(y). Neither 3 nor 5 divides 2e+1.
Otherwise σ(23²) or σ(23⁴) would divide σ(y²), forcing respectively
7 or 292561 to divide 3q²+q−1. The signed cycles of lengths 8 and
29256 exclude both. Hence e≥3. Modulo 23² the zeros of B_i occur
exactly at i≡9 modulo 253. Modulo 47 they occur at i≡9 modulo 23.
Thus **23|y implies 47|y**. This implication is not used in the count.

## Reproduction

Keep the original pellthree logs from its replay, including the
segmented tail. Run with assertions enabled in this directory.

    c++ -O3 -std=c++17 pellfilter.cpp -o /tmp/470filter
    /tmp/470filter >pellfilter.log
    python3 -B pellfilter.py >pellfilterchecks.log

[Integer sieve](pellfilter.cpp) · [result](pellfilter.log) ·
[rational bounds and independent cycles](pellfilter.py) ·
[checks](pellfilterchecks.log). The Python replay compares the projected
sets with direct orbits for 148 eligible primes through 2000. It imports
the earlier checks and relies on the compiled counts above that range.
