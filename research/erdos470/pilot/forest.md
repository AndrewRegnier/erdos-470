# Deficient odd integers that force many new primes

There are arbitrarily large deficient odd integers b for which **every odd
weird multiple** has at least

    b^(1 − O(log log log b / log log b))

distinct prime factors outside b. In particular for each ε>0 one can
force more than b^(1−ε) new primes. No assumption about exponents in
the multiple is needed. The constructed b are themselves deficient,
so the result cannot be explained by a pseudoperfect divisor of b.
It does not assert that any weird multiple exists, nor that all
deficient integers work. This is an ordinary proof, not Lean verified.

The idea is to arrange that almost all the logarithmic size of b comes
from primes dividing σ(b). A small change in any exponent responsible
for these factors must already introduce a pseudoperfect divisor.
The rest of the exponents can change freely.

## A sufficient numerical test

Take C=3^a 11² 13² 17² with a≥2. Let b be odd and deficient,
with exactly those four valuations at the primes of C. Suppose
all remaining prime bases of b are ≤C/40. Let H be some of those
remaining primes, each to exponent one in b. Assume

    g | b,    g | ∏_{r in H}(r+1),    g≥36,    b>7000(g+800),
    σ(br)−2br ≥ 36 for every r in H.

Then at least ceil(g/5) further distinct primes are needed.

Indeed, the [fringe checks](fringe.md) at {3,11,13,17} give c=36,
G=5. Raising any seed exponents and adjoining full powers of any
other bases of b preserves the central interval and the two fringes
in the proof there. Each fresh prime passes because width ≥2/5
of the current product. In particular the excess at br belongs
to its interval, since subtracting it from the proper divisor sum
leaves br. Thus br is pseudoperfect. Consequently each r in H must
occur just once in a weird multiple. Start at the full part supported
on b in that multiple. Now g divides both the prefix and its divisor
sum and continues to do so on adding fresh full powers. Any covered
nondeficient prefix represents its excess, either zero or ≥36.
The first failed step therefore gives the claimed count by the
counting argument of fringe.md, which only uses these divisibilities,
the interval data, and the stated size inequalities.

[forest.py](forest.py) gives a finite example using eight chains
of length five. Each prime except the last in a chain divides one
plus its successor. The [exact data](forest.log) give a 256-digit b
and a minimum exceeding 1.45 × 10^166 fresh primes. Replay with
python-flint and assertions enabled using python3 -B forest.py.
The example verifies the numerical test independently of the
asymptotic construction below, using the same seed check.

## Growing trees of prime divisors

All logarithms here are natural. Let X be large, L=log X, u=log L,
d=floor(u/(10 log u)), and set

    Y_i = exp(L/u^(5i)),    0≤i≤d,    Y=Y_d≥exp(√L).

Start with a prime in [X,2X]. At step i from 1 to d give each parent
p all prime factors of p+1 above Y_i as children. A child is strictly
smaller than its parent because p+1 is even. We will choose
K=ceil(L²) disjoint trees with no repeated labels, no repeated
large factor within one p+1, and with the part of each p+1 supported
on primes ≤Y_i having logarithm at most (log Y_{i−1})/u.

Here are details proving that the selection is possible. Measure
sets by the sum of reciprocals of their labels, counting repetitions
when taking upper bounds. For modulus t≥2, the sum of reciprocals
of integers 2≤p≤2X with t dividing p+1 is at most CL/t
for an absolute constant C, by summing over p=jt−1. In this
section C denotes a constant only. Thus lifting bad labels to
possible parents costs at most CL at each step. Root primes have
total reciprocal mass ≫1/L by the prime number theorem.

* At step i a bad small part supplies a divisor s of p+1 supported
  on primes ≤Y_i with log s>u⁴ log Y_i. Sum CL/s over those s.
  With δ=1/log Y_i the result is bounded by

      CL exp(−u⁴) ∏_{ℓ prime ≤Y_i}(1−ℓ^(−1+δ))^(−1)
        ≤ exp(−u⁴+O(u)).

  Indeed ℓ^δ≤exp(1), δ tends uniformly to zero, and the sum
  of prime reciprocals through Y_i is O(log log Y_i) by Mertens.
* A square of a prime t>Y dividing p+1 costs at most
  CL ∑_{t>Y}1/t²=O(L/Y).
* If two paths meet after splitting at a parent p, write t>Y
  for their common endpoint, a and b' for their distinct first
  children and i,j≥1 for the path lengths from p to t. For fixed
  t the sum of 1/a over its possible paths back to a is at most
  (CL)^(i−1)/t, and likewise for b'. Since a and b' are distinct
  primes, ab' divides p+1. The total reciprocal mass of such
  parents is at most (CL)^(i+j−1) ∑_{t>Y}1/t². One path cannot
  be a proper initial segment of the other with equal endpoints
  because the labels decrease.

Lifting to roots and summing over depths multiplies these error
bounds by at most exp(O(d log L))=exp(O(u²)), harmless in each
case. Each acceptable tree has O(dL) labels, since at every
generation the product of children of p is at most (p+1)/2<p.
After choosing fewer than K trees, exclude roots whose trees
would contain any already used label, including as root. The
cost is at most O(KdL)(d+1)(CL)^d/Y=o(1/L). Hence the greedy
selection succeeds.

Let V be the product of all labels and g the product of all
nonroot labels. At each generation a parent contributes child
logarithms totaling at least (1−1/u)log p, since p≥Y_{i−1}.
Thus each generation has total logarithm between
(1−1/u)^d KL and K log(2X). In particular

    log V ≍ (d+1)KL,     log(V/g) ≤ K log(2X).

The product g divides the product of p+1 over all internal nodes,
which will be H. Also V has O(dKL) prime factors, each >Y, so
σ(V)/V=1+o(1).

## Making exponent increases impossible

Choose a minimal with 3^a≥1000 X², and start at b=CV with C
again the four-prime seed. Write S=σ(b) and z=S/(2b−S).
Initially S/b tends to

    (3/2)(133/121)(183/169)(307/289) ≈ 1.89654,

so b is deficient and z>17. While z≤10X² append a fresh prime
p strictly between z and 2z. For z≤Y/2 Bertrand's postulate
applied to floor(z) suffices. For larger z the prime number
theorem gives ≫z/log z choices, far more than O(dKL) forbidden
tree labels. All prior appended primes lie below the new z since

    z_new = z(p+1)/(p−z) > 2z.

In particular deficiency persists. This costs O(L) primes ≤20X²,
hence O(L²) in log b. Every added prime and tree prime fits C/40.

At termination and for each internal node r≤2X,

    σ(br)−2br = S/(r+1) − r(2b−S)
              = S/(r+1) (1−r(r+1)/z) > 36

for large X. The numerical test now applies since b/g includes
all roots, g tends to infinity, and the trees ensure the required
divisibility. Finally log b ≍ (d+1)KL and log(b/g)=O(KL).
Hence log(g/5)/log b ≥ 1−O(1/d), giving the stated bound
because log log b ≍ u. No enumeration beyond the fixed seed
is used in this existence proof.
