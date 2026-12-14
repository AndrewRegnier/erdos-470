# Both outcomes at the critical exponent for consecutive primes

Fix a nonpseudoperfect positive integer w. Write S=σ(w), let g be the least undershoot of w by its proper-divisor subset sums, and put τ=1+g/S. For real X tending to infinity let

    h(X) = ∏_{X<p≤X^τ} p.

**At this exact critical exponent there are arbitrarily large X for which wh(X) is pseudoperfect and arbitrarily large X for which it is nonpseudoperfect.** On the latter sequence wh(X) is weird if w is weird, and deficient if w is deficient. In particular, taking w=1 gives infinitely many deficient and infinitely many pseudoperfect products of the primes between X and X².

This extends [the threshold result](../sharp_flip.md) to the critical value for freely varying starting points. It does not establish oscillation on a prescribed lacunary subsequence such as powers of two. Neither the existence of an odd weird base nor a new odd weird number is inferred.

## Telescoping the normalized product

Use the oscillation theorem (Theorem 1.1) of Diamond and Pintz, *Oscillation of Mertens' product formula*, Journal de Théorie des Nombres de Bordeaux 21 (2009), 523–533, [article](https://www.numdam.org/item/JTNB_2009__21_3_523_0/). It gives unbounded positive and negative values of

    √x ( ∏_{p≤x} (1−1/p)^(−1) − exp(γ) log x ).

Define A(x)=∏_{p≤x}(1+1/p) / ((exp(γ)/ζ(2)) log x). The correction factor ζ(2)∏_{p≤x}(1−1/p²) equals 1+O(1/x) by the convergent tail. Consequently A tends to one, and √x log x (A(x)−1) has both unbounded signs.

Set b(x)=1/(√x log x). There are arbitrarily large x with A(x^τ)−A(x)>b(x). Otherwise iterate the opposite inequality at x, x^τ, x^(τ²), … and take the limit. This gives 1−A(x)≤2b(x) eventually, since b(y^τ)/b(y)=y^((1−τ)/2)/τ≤1/2 for large y. That contradicts the negative oscillation. Reversing signs likewise gives arbitrarily large x with A(x^τ)−A(x)<−b(x). Crucially, no individual upper bound on the error at x^τ comparable to b(x) is required.

## Passing from the index to subset sums

The exact identity I(h(X))=τ A(X^τ)/A(X) gives deviations above and below τ of magnitude at least b(X)/2 on the two sequences. For large X all primes of h avoid w. On the negative sequence the lower layers weigh S(σ(h)−h)<gh, so no top subset can complete wh. If w is deficient then g=2w−S and I(wh)<2. If w is weird, abundance persists.

On the positive sequence I(wh)>F(w)+I(w)b(X)/2. This exceeds the upper bound on nonpseudoperfect extensions in [roughconstant.md](roughconstant.md), so wh is pseudoperfect. Equivalently one may use the earlier [fixed-base gap bound](../rough_fixed_gap.md) since its error is already o(b(X)). One can require X and X^τ both nonprime by arbitrarily small rightward perturbations, preserving the finite prime product. Integer starting points are possible as well: rounding X to the nearest integer changes the lower endpoint by O(1) and the upper by O_w(X^(τ−1)), hence the log-index by O_w(1/X)=o(b(X)). This also permits either convention on the interval endpoints.

## Oscillation of the first pseudoperfect product in prime count

In fact, let K(X) be the number of primes used at the first pseudoperfect extension of w by consecutive primes above X. This exists since eventually the index exceeds the fixed-base bound. Put H(X)=π(X^τ)−π(X). Then

    limsup (K(X)−H(X)) log X / X^(τ−1/2) = +∞,
    liminf (K(X)−H(X)) log X / X^(τ−1/2) = −∞.

Indeed the telescoping proof allows any fixed constant times b(X) in place of b(X), since both oscillations are unbounded. For fixed M>0, take floor(M X^τ b(X)) consecutive primes immediately before or after the endpoint. The prime number theorem puts these inside [X^τ/2,2X^τ] for all sufficiently large X, since the required count is o(X^τ/log X). Removing or adjoining such a block changes log I(h) by at most 2M b(X). Choose the oscillation constant large enough that the sign of log(I(h)/τ) persists with margin at least b(X) even after this change. On the positive sequence one may remove the whole block and still have pseudoperfectness. On the negative sequence even adjoining the whole block leaves the product nonpseudoperfect, and pseudoperfectness persists under multiplication. This proves both assertions, also for integer X by the same rounding argument.

In fact the first pseudoperfect extension is itself primitive for sufficiently large X. First, any primitive pseudoperfect divisor of it must contain w. If it omitted any part of w, write it d h′ with d a proper divisor of w and h′ a subproduct of the consecutive primes. The normalized undershoot g(d)/d is at least g(w)/w by nesting of the reciprocal divisor sums, and I(d)<I(w). Thus 1+g(d)/σ(d)>τ. The first crossing has multiplier index τ+o(1): before the last prime it is at most τ+o(1) by the fixed-base estimate, and the final factor is at most 1+1/X. This leaves h′ below the necessary threshold for d, a contradiction. For w=1 containment is automatic.


Let q be the last included prime. By the prime number theorem and Mertens' product formula the index through X^(τ+1) tends to τ+1, so the fixed-base estimate forces q≤X^(τ+1) eventually. Write h₀ for the multiplier before q. By minimality and the fixed-base estimate, I(h₀)≤τ+o(X^(−2τ−2)). Removing any earlier prime r from h₀q gives multiplier index

    I(h₀) (1+1/q)/(1+1/r)
      = I(h₀) (1−(q−r)/(q(r+1))) ≤ I(h₀) (1−1/q²) < τ.

It cannot be pseudoperfect after multiplying by w. Removing q itself gives the preceding nonpseudoperfect product. Thus no primitive pseudoperfect divisor can omit a multiplier prime either, proving primitivity.

Consequently if an odd weird w exists there are arbitrarily large odd primitive pseudoperfect multiples of w obtained directly at the first consecutive-prime crossing, on both sides of the predicted prime count by the margins above. This uses no assumption about which of the first two candidate products succeeds in the [local crossing test](../crossing.md).

For a quantitative extension allowing free choices of primes, see [manyprimitive.md](manyprimitive.md).

## Small examples

[crossingcheck.py](crossingcheck.py) directly computes proper-divisor subset sums for examples below three million. It tests primitivity by deleting each prime once, sufficient since representations scale. For w=70 and X=2 the first crossing gives 210, which has the pseudoperfect divisor 6. Thus the qualification about sufficiently large starting points cannot simply be dropped. At X=137 the first crossing is 70·139=9730, primitive. At X=139 it is 70·149·151=1574930, also primitive. These examples illustrate the finite mechanism only.
