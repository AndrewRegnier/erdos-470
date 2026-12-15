# Run 236 — Cubic and quadratic tests at the least prime

Let N be weird with least prime P≥440000 and greatest prime Q.
Take n=⌈6P^(2/3)⌉. The following sufficient conditions allow
arbitrary exponents.

* If [P,2P) contains at least n+1 support primes and
  **log Q≤5P^(2/3) log P**, then **E<P³**.
* If [P,2P) contains at least n support primes and
  [P^(3/2),2P^(3/2)) contains at least ⌈P⌉ support primes, then
  **E<P²** provided **log Q≤P log P**. In fact only ⌈5√P⌉ primes
  are needed in the second band if log Q≤5P^(2/3) log P.

These are tests on prime supply, not claims that abundance forces
either supply. Each cap on Q can be replaced by the successive
insertion criterion below. The second band is used only as a set
of individual digits, with no new loss at the ends.

## The first interval

Use n primes in [P,2P). We record the changes to the [audited
progression proof](eight234.md) because P can be below 2·10⁶.
For R=P/n we have R>12, n≥216R² and log P≤1.04R. Indeed
R≥P^(1/3)/6.01 and the log comparison is tightest at 440000.
The adjacent even gaps up to 2R give at least (n/2−1)/(2R)
disjoint equal-gap pairs, more than ⌈8R⌉. Take the latter
number with common difference d≤2R. The same bin trades until
span P and extreme-residue trades until span (2d+4)P require
in total at most

    8R+3+(8R+1)·1.04R+(4R+4)R/.49 < 19R²

pairs including the start. This validates the n/2 unused reserve,
since n/2−d≥.49n. Write c for the sum of the smaller endpoints
and H for the mass of d−1 unused residue digits. As in
[the endpoint check](audit236.md), L=c+H is an integer radius.
It is below (38R²+4R)P<.18nP. After all n primes the interval
therefore has span above .64nP. In particular L<P² since
n≤6.01P^(2/3).

## Building the initial divisor

In the first case reserve one extra prime b in the first band.
Use its scaled copy of the n digits as in Run 234. The radius
B=(1+b)L is below 3P·.18nP<P³ and the span exceeds 4P².
In the second case instead append the second-band primes one
at a time. Each is below 2P^(3/2)<.64nP, and their sum is at
least 5P². This gives span above 4P² with **B=L**.

Let m consist of the full prime powers in the chosen bands.
The starting digits are distinct proper divisors of m. In either
construction the span exceeds .64 times their mass. Append every
remaining proper digit in increasing order. For z≥4P², the
complement m/z is at least P. Apply the [exchanges](bound232.md)
using the n first-band primes, X=P and largest prime of m below
2P^(3/2). The degree is at most 3+log(2P^(3/2))/log P<n/16.
The earlier mass divided by z is at least n²/(128P)>20,
so each digit fits. Smaller digits fit from the outset. This
proves full coverage on m with radius B. No inference about
the index of a deficient seed is needed for this step.

## Paying the remaining primes

For the current full-power product w starting at m, we have

    R(w)/w = I(w)−1 ≥ n/(2P),      R(w)=σ(w)−w.

In particular qR(w)>w for every unprocessed prime q≥P. The
[successive test](run236.md) qB+2B≤R(w)+1 therefore propagates
the same radius through all copies of q. It is enough to have
(Q+2)P³≤m n/(2P). Indeed m≥P^n, which proves this under the
first log Q cap by taking logs, since P^(2/3)≥6 and n≥6P^(2/3).
With at least P primes in the second band m≥P^(3P/2), proving
the same inequality under the second cap. At N the window
would represent E if E≥B, proving the tests.
