# Uniqueness at fixed excess near the minimum tail size

Fix ε>0 and let B grow. Let w be any odd deficient integer supported
below B. Set τ=2w/σ(w) and Y=B^τ, assuming Y/B→∞. Consider all
odd N=wh with primes of h at least B, satisfying

    log h ≤ (4√2/5−ε)Y,    0 < e=σ(N)−2N ≤ exp(o(Y)).

Here the excess bound uses any one uniform subexponential envelope.
Eventually **all these numbers have the same divisor-sum ratio**.
In particular at most one can have any given excess, including two.
There is no hypothesis on gaps of w, support size, or primitivity.
Weirdness itself is not required.

If the excesses are all below B there is at most one number even
allowing the excess to vary. Indeed equality of ratios gives
e₁ h₂=e₂ h₁. The reduced ratio h₁/h₂ uses primes at least B,
whereas e₁/e₂ in this case has none.

## A shared divisor imposes an upper bound

For two candidates use m equal to the product of primes occurring
to exponent exactly one in both tails. Write h₁=ma, h₂=mb.
Then σ(m) divides both σ(N₁) and σ(N₂), so

    σ(m) | b e₁ − a e₂.

If the ratios differ the right side is nonzero. Since σ(m)≥m,
this gives an exact finite test

    m² ≤ h₂ e₁ + h₁ e₂.

In particular log m≤(C/2+o(1))Y for C=4√2/5−ε. This test
also works for any divisor m coprime to both residual factors and w.
Coincident ratios really can occur for distinct odd abundant numbers
outside this range.

## Two tails cannot fit that upper bound

Let U be the product of primes in the union of the two tail supports,
and V the product for the intersection. For a prime appearing once
in each, m contributes one extra copy. For a repeated prime in both
supports there are already at least three copies in the two tails
combined. Hence

    log U + 2 log V ≤ log h₁ + log h₂ + log m ≤ (5C/2+o(1))Y.

On the other hand let u(p)=log(p/(p−1)), X=√2 Y, λ=1/(X log X).
By saturation and abundance, writing R for the sum of u over a support,

    2 log τ < R(U)+R(V)
        ≤ λ(log U+2 log V)
          + Σ_{p≥B} (u(p)−λ log p)_+
          + Σ_{p≥B} (u(p)−2λ log p)_+.

For multiplier j=1,2, monotonicity cuts off the corresponding sum
at (1+o(1))X/j, well above B. By the prime number theorem with
classical remainder and partial summation it equals

    log(log(X/j)/log B) − 1/log X + o(1/log X)
    = log τ + (log(√2/j)−1)/log X + o(1/log X).

Indeed the reciprocal prime sum gives the first logarithm and the
log-weighted prime sum gives the subtraction. Moving either endpoint
X/j by relative o(1) costs o(1/log X). The two log(√2/j) terms
cancel. Thus log U+2 log V≥(2√2−o(1))Y, a contradiction.

## Application to all weird candidates with a fixed initial part

For fixed odd deficient w the excess bound holds automatically for
weird wh in this size range. Use the [small-part](smallpart.md)
interval argument as follows. The initial C there has log radical
≥(1−o(1))Y. Continue through all remaining primes of h retaining
the proper h interval, before attaching w. Every such prime has log
at most (4√2/5−1+o(1))Y, far below the initial log width even
after allowing a gap O(B). Proper h digits therefore cover a central
interval of radius R=O(B). In detail, for each prime power lift
independent copies of the old proper digits and append the old
full weight times each proper power of the new prime. The smallest
new prime is above B³ and the old proper total is ≫_w the old
number since I(C)≥τ−o(1). Thus the extra weights fit after lifting.

Now take all divisors of w times the proper divisors of h. Their
sums include [R,L−R] for L=σ(w)(σ(h)−h), since fixed scales join.
Here L−e=(2w−σ(w))h>R. Hence weirdness forces e<R. No gap
condition on w was used. Consequently there are O_w(B) candidates,
all of the same ratio. This does not exclude a lone witness or
numbers above the size ceiling.

[Arithmetic checks](tailpair.py) · [Results](tailpair.log).
The tests check the determinant on 8,911 pairs and 144 local exponent
cases. The proof is asymptotic and has no effective threshold or Lean
verification.
