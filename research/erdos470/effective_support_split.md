# A finite-depth search for odd primitive nondeficient integers

Dickson's theorem gives finiteness at each fixed number of distinct primes. The following elementary proof yields a concrete decision tree of depth 2r for rank r, including independent finite upper bounds at every branch. For r≥1 it gives the coarse global bound n≤(2r+1)^(4ʳ−1). These are bounds for **primitive** nondeficient odd numbers, meaning every proper divisor is deficient. They do not impose a uniform bound on r. [Dickson](https://doi.org/10.2307/2370405) · [Small replay](effective_support_split.py)

At any stage, a prime is unseen, opened (value p known, exponent unsettled), or fixed with its full power w=pᵃ. The baseline inverse index β=A/B uses w/σ(w) at fixed coordinates, (p−1)/p at opened coordinates, and 1 at unseen coordinates. Take B to be the product of σ(w) at fixed coordinates times the opened primes; cancellation is optional. Let k be the number of unsettled coordinates, and T the minimum among their unknown quantities: p for an unseen prime and w for an opened prime.

If k>0, β is never 1/2 for a viable odd primitive candidate. With no opened primes the fixed product is a deficient proper divisor. Otherwise the largest opened prime divides B. It cannot divide 2A, whose factors consist of 2, the fixed prime powers and the opened primes minus one. Thus the gap |β−1/2| is at least 1/(2B).

Let γ=n/σ(n). Each factor of β and γ belongs to [0,1]. An unseen prime changes its inverse factor by at most 1/p; an open prime changes it by exactly 1/(pσ(w)). Telescoping the product gives |β−γ|≤k/T. Also 0≤1/2−γ<1/(2T). Indeed choose any unsettled prime p of actual power w. Deleting one copy gives a deficient proper divisor, whose inverse index exceeds 1/2. Restoring the copy multiplies that inverse by (σ(w)−1)/σ(w), so γ>(1−1/σ(w))/2 and σ(w)≥w≥T. This also handles a perfect n.

It follows that
\[
 T ≤ (2k+1)B/|2A-B|.
\]
Make one event for each actual prime's discovery and one for fixing its exponent. Sorting events by these quantities gives a unique path; different prime powers cannot tie, and at exponent one the discovery precedes the fixation. At a node branch over each permitted next prime, or over fixing each opened prime to a power below the displayed bound, with events nondecreasing along the path. This enumerates every primitive n of rank r. Its depth is exactly 2r. An upper bound B′≤(2r+1)B² holds at either event: discovery multiplies B by p≤(2r+1)B; fixation replaces the factor p by σ(w)<pw for odd p. Induction starting at B=1 proves B≤(2r+1)^(2ʲ−1) after j events. At the leaf n≤σ(n)=B.

The [checker](effective_support_split.py) also discards a nondeficient proper prefix and any insufficient saturated upper index. Independent enumeration through rank four gave zero primitive nondeficient numbers at ranks one and two, eight at rank three, and 576 at rank four. At rank three they are 945, 1575, 2205, 7425, 78975, 131625, 342225 and 570375. This calculation uses neither Fang, Liddy, nor the earlier exponent-box traversal. The final subset-sum test in this small replay checks positive excesses by distinct proper divisors. Rank five and larger use the separate [interval tree](up_to_five.py); their full explicit enumeration is not claimed by this run.

The [sign-sensitive refinement](rank_event_error.md) improves the global size bound and is used by the current replay.
