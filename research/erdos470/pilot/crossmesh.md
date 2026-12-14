# Recovering a factor from a prefix close to perfectness

For odd solutions of σ(n)=2n+2 through X, let f be the product of primes occurring to odd exponent and H the product of full prime powers of exponent at least two. The following are ordinary arguments for review.

* With **at most four primes of odd exponent**, the count is at most X^(12/25+o(1)). This includes four comparable primes occurring to exponent one.
* With arbitrary support, for 1≤Z≤√X the count with **H≥Z** is at most X^(1/2+o(1)) Z^(−3/40).

These bounds allow isolated examples. Every such odd solution would be weird, since an excess of two cannot be a sum of distinct positive odd divisors. Every proper divisor is deficient. Indeed a pseudoperfect divisor scales, and a proper abundant divisor would give excess at least three by scaling its proper divisors by the complementary factor.

## Two prefix estimates

Let V be a proper unitary divisor of a solution containing every full power on a base below P, with 2≤P≤X. By saturation of the omitted factors,

    0 < 2−I(V) ≤ 2 log₂ X / P,     I(V)=σ(V)/V.

Thus V≥P/(2 log₂ X). Each full prefix w just before a prime q similarly satisfies q≤2w log₂ X.

The number of distinct such V≤Y satisfies each applicable estimate:

    ≤ X^o(1) P^(−1/6) √(Y F)   if the squarefree part of V is ≤F,
    ≤ X^o(1) P^(−3/20) Y/√B   if its repeated part is in [B,2B).

Without the P saving, the first follows by summing √(Y/d) over squarefree d≤F. For the second, there are O(√T) powerful integers ≤T by writing each uniquely as a square times the cube of a squarefree integer. Thus removing a unitary factor A saves at least √A in either baseline count before reconstruction. In the first estimate one actually saves √(A C) when A has squarefree part C, since the remaining kernel is ≤F/C. In the second, if A has repeated part J≤A, the cost is O((Y/A)√(J/B)). Here and below sizes of removed parts can be put in dyadic bins, at polylogarithmic cost.

Put t=1/3 in the first estimate and t=.30 in the second. Assume P>(2 log₂ X)^10, the other case being immediate. Enumerate subproducts of the full powers of V in binary order, smallest prime as low bit. Stop at the first A≥P^t. Some q^a turns on, all smaller powers w turn off, and other selected powers R stay on. Hence Rw<P^t and A=R q^a. The full product of bases below P with their powers reaches P^t by the reciprocal bound applied to that prefix, which is proper because V is. It follows q<P and w is the full prefix before q in n, so q≤2w log₂ X.

If q^a≥P^t remove q^a alone. Given the remaining factor, I(q^a) lies in a fixed interval of length O(log X/P). For fixed a, the derivative of 1+1/x+…+1/x^a has magnitude at least 1/x², and q≤2P^t log₂ X. Hence only O(1) bases are possible. The exponent has O(log X) choices. This saves P^(t/2).

Otherwise remove A. If A≤2√P log₂ X, fixing V/A gives at most polylogarithmically many possible ratios I(A) by spacing of rationals of denominator at most A's dyadic upper bound. Each identifies A uniquely. Indeed gcd(n,σ(n))=gcd(n,2)=1, so for every unitary divisor A the reduced denominator of I(A) is A. This again suffices. For a≤2 this case always applies since A≤2P^(3t/2) log₂ X by q≤2w log₂ X and q^(a−1)≤P^(t/2).

For larger A and a≥3 guess q and a. Then R<P^t is recovered up to X^o(1) possibilities by the same spacing and denominator argument. The second estimate saves at least P^(.25−.10) since q≤P^.10. In the first estimate, if a≥4 we save at least P^(.25−1/12). When a=3, bin q dyadically and use C≥q in the first baseline. The net saving is at least √(A/q)≥P^(.25−1/18). This proves both estimates.

## Four odd exponents

By [squaremesh](squaremesh.md) the range f≤X^(12/25) already costs X^(12/25+o(1)), and at most three odd exponents are covered. Otherwise put f on scale K and let p≤q be its two largest primes, on scales P≤Q. Write n=p^a q^b V with both powers exact. Then V has squarefree part ≪K/(PQ), and contains all powers below P.

For a=b=1, a fixed V gives X^o(1) pairs by the two-prime factorization in squaremesh. For a≥3 enumerate p and solve the polynomial for q given V and both exponents. For b≥3 interchange the roles. The enumeration cost P or Q cancels against the square root of the extra P² or Q² in the denominator of the bound V≪X/(P^a Q^b). The first prefix estimate in all cases gives

    X^(1/2+o(1)) √K / (PQ P^(1/6)).

Now PQ≫√K and PQ≫K/P² since the other two primes are at most p. Splitting at P=K^(1/4) gives a bound X^(1/2+o(1)) K^(−1/24), sufficient since K≫X^(12/25). Dyadic choices and exponent pairs cost X^o(1).

## Arbitrary support

The range n≤√X costs X^(1/4+o(1)) by [radicalmesh](radicalmesh.md). For any unitary divisor V of n, knowing V leaves O(1+X/V²) possibilities for n because σ(V) divides 2V(n/V)+2 and gcd(2V,σ(V)) divides two.

For √X≤H≤X^.85, prescribe V=H. There are O(X^.425) powerful numbers up to X^.85 and each has O(1) completions. For H>X^.85 we have f≤(X/H)H^(1/3)≤X^(13/30), since the odd exponents in H are at least three. The aggregate count in squaremesh suffices. Both costs are below X^(1/2−3/80+o(1)).

Now Z≤H<√X<n. Start with H included, visiting subproducts of the primes of exponent one in binary order with smallest prime as low bit. At the first crossing of √X write the consecutive values as

    V₋=HRw < √X ≤ HRp=V₊,

where w contains all smaller linear primes than p and R is unchanged. The full prefix before p divides Hw, so p≤2Hw log₂ X. Crucially, V₋ contains every full prime power below p. Both V₋ and V₊ have repeated part H.

Fix dyadic scales B,L,U,P for H,V₋,V₊,p. Counting by V₋ using the second prefix estimate and then by V₊ using the baseline gives two bounds, up to X^o(1):

    X/(L √B P^(3/20)),       U/√B.

The geometric mean is ≪√(X/B) (U/L)^(1/2) P^(−3/40). Since U/L≪P and U/L≪B log X, this is at most X^(1/2+o(1)) B^(−3/40). Summing the bins proves the claim.

The case H=1 gets no power saving here. Nor does the result rule out integers with very many primes of exponent one and a small repeated part.

## Any fixed number of odd exponents

Let k be the number of primes occurring to odd exponent. There are at most k bases occurring to the first power. Starting with H, adjoin those bases in increasing order. Each new prime is at most L times the current product, L=2 log₂ X, since that product contains its entire smaller-prime prefix. The product after j steps is at most (LH)^(2^j)/L by induction. Thus on Y≤n<2Y,

    H ≥ Y^(1/2^k) / L.

Applying the unrestricted estimate on these intervals gives, for every fixed k≥1, at most

    X^(1/2−3/(40·2^k)+o(1))

odd solutions with at most k odd exponents. This covers five and higher fixed ranks as well, although the saving deteriorates exponentially. The four-prime estimate is stronger for k=4.
