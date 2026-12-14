# A square-root congruence for fixed odd offsets

Fix a nonzero odd integer e, positive or negative. The number of odd n≤X satisfying

    σ(n) = 2n + e

is at most **X^(3/14+o(1))**. In particular this applies to odd almost-perfect numbers (e=−1) and to all odd weird numbers of any one fixed odd excess. The solutions have to be squares by parity. The bound does not cover even offsets such as excess two directly. It is an ordinary argument for review, with no claim of priority.

For the [dominant-prime case](oneprime.md) N=pn, p>n, σ(N)=2N+2, the identities p=2n−3 and σ(n)=2n−1 give at most **X^(3/28+o(1))** possibilities N≤X.

## Counting with a prescribed divisor

Work on Y≤n<2Y as Y tends to infinity. Write n=u v² with u a product of full prime powers, so gcd(u,v)=1. Fix u. Necessarily

    2u v² ≡ −e  (mod σ(u)).

This leaves Y^o(1) residue classes for v modulo σ(u), uniformly. Indeed gcd(2u,σ(u)) divides e, and after removing this bounded common divisor the coefficient is invertible. The right side after inversion has gcd with the reduced modulus at most |e|. At odd prime powers the unit square-root count is at most two, and a valuation j>0 costs at most a further p^(j/2) by extracting the common square power, including when the residue is zero. The modulus is odd since u is an odd square. Apply the Chinese remainder theorem and 2^ω(σ(u))=Y^o(1), using σ(u)≤σ(n)=O(Y). Restoring the original modulus costs at most |e|. Thus for u in [U,2U) there are at most

    Y^o(1) (1 + √Y / U^(3/2))

choices per u, since σ(u)≥u. There are O(√U) possible u, so the desired exponent follows whenever

    Y^(2/7−o(1)) ≤ U ≤ Y^(3/7+o(1)).

Also, if u consists only of powers of exponent at least four, there are at most Y^(1/7+o(1)) possibilities with u≤Y^(4/7). This follows by summing u^(−1/4−ε) over all such integers, a convergent Euler product for each ε>0. The counting argument therefore also works for these u in [Y^(2/7),Y^(4/7)].

## Finding the divisor

If any full power of exponent at least four exceeds Y^(4/7), the complementary factor is a square ≤2Y^(3/7). Fix that factor and the exponent. The divisor-sum equation is a nonzero polynomial in the missing prime (the linear coefficient is positive), with degree at most log₂(2Y). This costs only Y^(3/14+o(1)). A power between Y^(2/7) and Y^(4/7) was handled above. If all higher powers are smaller but together reach Y^(2/7), multiply them until first reaching that threshold. The product is below Y^(4/7), again sufficient.

Hence their entire product H is below Y^(2/7). Any exact square p² in the middle range [Y^(2/7),Y^(3/7)] suffices on its own. Call exact squares above that range large. For an exact square p² with n=m p²,

    p²+p+1 divides 2m+ep,

by multiplying the equation by p. The right side is odd, hence nonzero, giving p²≤2m+|e|p and thus p²=O_e(√Y). There cannot be two large squares. Indeed, for a prime p with full smaller-prime prefix w, we have p≪_e w log Y. To see this for large p, the tail t=n/w≥p² forces σ(w)<2w, since equality is impossible by parity and abundance would give e≥t. Now

    1/w ≤ 2−I(w) ≤ |e|/n + 2 ∑_{r|t prime} 1/r

by saturation, proving the claim. For the smaller of two large bases we would have p>Y^(3/14) but w≤2Y^(1/7), impossible.

Remove the possible single large square. The retained product is ≫_e √Y. Order its full powers by increasing base and visit their subproducts in binary counting order, the smallest base being the least significant bit. Stop at the first product u reaching Y^(2/7). In the last step some power p^a turns on and all its smaller powers (meaning the full powers at smaller bases) turn off. Write w for the product turned off, and R for the unchanged factors. Thus

    Rw < Y^(2/7) ≤ u = R p^a.

When a=2 the removed large square cannot have smaller base, so w is the entire smaller-prime prefix. Hence p≪_e w log Y. Since p<Y^(1/7), we obtain u≪Y^(3/7) log Y, as needed.

When a≥4 we have R<Y^(2/7) and p^a<Y^(2/7). If u≤Y^(3/7) the ordinary estimate suffices. Otherwise there are Y^o(1) completions per u. There are O(Y^(1/7)) choices for the square R, O(Y^(1/14)) choices for p, and O(log Y) choices for a. This costs at most Y^(3/14+o(1)). This argument also works if the removed large square has smaller base than p, since no prefix estimate is used in this case.

There are only logarithmically many dyadic choices of Y and U. This finishes the proof.

## Uniform extension to excess two and any prescribed squarefree part

For each fixed positive e the same **X^(3/14+o(1))** upper bound holds for odd n≤X with σ(n)=2n+e and n=f v² for any one prescribed squarefree f, **uniformly even if f grows with X**. In particular taking the union over f≤X^δ gives X^(3/14+δ+o(1)) for this portion of the excess-two problem. This does not control the sum over unrestricted f.

In the counting step, any unitary factor u has squarefree part f₁|f, with at most X^o(1) possibilities, so up to 2U it has O(X^o(1)√U) choices. The complementary factor is (f/f₁) times a square. In the congruence replace 2u by 2u(f/f₁). The common divisor with σ(u) still divides e. At a power of two the number of unit square roots is at most four, an immaterial change. Thus the same estimates hold, including the bound on the number of complementary factors when one even power exceeds Y^(4/7).

First take the product H₀ of all full powers at bases dividing f. For fixed f its exponents need not be enumerated simultaneously. If H₀≥Y^(2/7), take these powers in increasing base order through the first crossing. The product before crossing has ≤Y^(1/7+o(1)) possibilities by the unitary factor count, and the last power has only O(log² Y) choices from the bases of f and possible exponents (for n<2Y we require f≤2Y). The selected product has Y^o(1) completions. Otherwise retain H₀ as a fixed initial factor of all subproducts in the binary argument, allowing its value to vary over n.

Treat even powers of exponent ≥4 and size ≥Y^(2/7) separately as above, using the power itself or its complement. For the remaining even powers use the binary order with H₀ always present, discarding the possible one large exact square. The same bound on a large square follows since 2m+ep is positive. In the prefix argument a perfect proper prefix w would imply e=2w(σ(t)−t), impossible when t is divisible by a sufficiently large square. Here we need it only when t is divisible by the square p², so σ(t)−t≥p. Thus at most one large exact square is possible and the retained product still reaches the threshold. When an exact square turns on, the product turned off times H₀ contains every smaller full power, so the same jump bound holds. When a higher even power turns on, absorb H₀ into R, again giving at most Y^(1/7+o(1)) choices for R. This proves the extension.

[Finite controls](squaremesh.py) · [Output](squaremesh.log). These check exact factor selection and congruences on 2,499 odd squares and 24,999 odd integers, using each integer's own offset. Many varying-offset inputs fall outside the fixed-offset asymptotic argument and have too little mass after removing large squares. The script labels those inputs separately. It does not test an effective threshold or certify the counting theorem.

## Saving more when the prescribed squarefree part grows

For positive fixed e, on Y≤n<2Y put H equal to the product of all full powers on bases dividing f and h=log H/log Y. For each f there are Y^o(1) possible H. Indeed the number of bases is O(log Y/log log Y) by the factorial bound, and their exponents sum to O(log Y), so use the composition bound. For fixed H the congruence with u=H already gives at most

    Y^o(1) (1 + Y^(.5−1.5h)).

A second bound is Y^(θ+o(1)), where

    θ = max(3/16, (3−5h)/14).

To prove it, put l=.5−θ−1.5h. We may suppose l>0. Seek u=HV with V a product of even-exponent full powers outside H. On dyadic scales V≈Y^v the cost exponent is at most

    max(v/2, .5−1.5h−v),

by fixing the square V and counting complementary roots. Hence any l≤v≤2θ suffices. Notice 3l/2+h≤2θ.

Every even full power p^a is O_e(√Y) by the argument with 2m+ep above, now with m=n/p^a and p·p^a≡1 modulo σ(p^a). If a≥4 and p^a≥Y^l, choose V=p^a. Below the upper threshold the ordinary estimate applies. Above it there are at most Y^(1/8+o(1)) choices for V, with Y^o(1) completions each. We may thus assume all higher powers outside H are below Y^l.

By the [two-square determinant](squaresdet.md), at most one exact square exceeds C Y^(2θ), with C a sufficiently large fixed constant. This use requires e≤2r for a pair of large primes, automatic for large Y. Discard that possible square. The available product outside H is ≫_e Y^(.5−h), more than Y^l. We can suppose each remaining square is below Y^l, since a constant factor at the upper threshold is immaterial.

Run the binary traversal on these remaining powers, crossing Y^l for the first time, so Rw<Y^l≤V=Rp^a in the earlier notation, now excluding H from R and w. For a=2 we have p≪Hw log Y, giving V≪Y^(1.5l+h) log Y. Thus V≤Y^(2θ+o(1)), as required. For a≥4 we need only handle V>Y^(2θ), when there are Y^o(1) completions per V. The square R and the base p together cost at most Y^(l/2+l/4), and 3l/4≤θ. This proves the second bound.

For example f≤X^(1/4) gives at most **X^(7/16+o(1))** odd solutions of excess two through X, summed over all those squarefree parts. On each dyadic Y sum further on f≈Y^b. For b≤3/40 the total exponent on that scale is at most b+(3−5b)/14≤3/40+3/16, since H≥f. Above this, θ=3/16 and there are at most X^(1/4) choices. More generally for f≤X^δ, 3/40≤δ≤1/3, the same argument gives X^(δ+3/16+o(1)). Using the first bound for f≥X^(5/24) improves this to X^(19/48+o(1)) through δ=1/3, since

    ∑_{X^(5/24)≤f≤X^(1/3)} (1 + √X f^(−3/2)) ≪ X^(1/3) + X^(19/48).

Consequently for all f≤X^δ with 5/24≤δ≤1, the count is at most X^(max(δ,19/48)+o(1)). This includes composite squarefree parts. It saves over the square-root bound for every fixed δ<1/2 in this range.

## Unrestricted prime squarefree part

In particular **the count with f prime is at most X^(19/48+o(1)) with no cutoff on f**, for any fixed positive e including two. For f>X^(1/3) the exact exponent must be one, so n=f v² with v<X^(1/3). Each v determines at most one prime by

    f(2v²−σ(v²))=σ(v²)−e.

The coefficient is odd, hence nonzero. This costs only X^(1/3). The other primes are covered by the preceding sum.

A more general variant handles f having a prime factor p ≥ √f X^η for fixed η>0. On each dyadic scale P≤p<2P write n=p^a r with a odd and gcd(p,r)=1. Then r≤X/P has squarefree part f/p≤2P X^(−2η). The number of possible r is

    ≪ √(X/P) ∑_{d≤2P X^(−2η)} d^(−1/2) ≪ X^(1/2−η).

Given r and a the equation is a polynomial of degree at most a in p. If a>1 the linear coefficient is positive. If a=1 it could vanish identically only for σ(r)=2r=e. For **excess two** that would require r=1, which is not perfect. Thus for excess two this region costs X^(1/2−η+o(1)), and η=5/48 reproduces the 19/48 exponent. For other positive e the identically vanishing family must be removed. In the prime f argument r=v², so it never arises there.

## Two large kernel primes

For excess two the previous argument extends to **any two distinct primes p,q of f with pq≥√f X^η**. This gives the same X^(1/2−η+o(1)) bound. Write n=p^a q^b r with a,b odd, gcd(r,pq)=1. On dyadic scales P,Q for p,q the squarefree part of r is at most 4PQ X^(−2η).

If b≥3, enumerate q at cost O(Q) and count r≤X/(P Q³) by its squarefree part as above. This costs

    ≪ Q √(X/(P Q³)) √(PQ X^(−2η)) = X^(1/2−η).

Given r,q,a,b the remaining prime is determined up to a possibilities as before. The case a≥3 is symmetric. If a=b=1 there are O(X^(1/2−η)) choices for r≤X/(PQ). Write s=σ(r), d=2r−s. The equation implies

    (dp−s)(dq−s)=2rs−2d.

For r>1 the right side is positive since s≥r+1. Also d>0 because dpq=s(p+q+1)−2. Hence the divisor bound gives X^o(1) pairs. For r=1 the identity forces p or q to equal 1. This proves the claim after summing logarithmically many scales and exponents.

Consequently **at most X^(3/7+o(1)) odd solutions of excess two through X have at most three primes of odd exponent**, with no restriction on how many primes have even exponent. Indeed f≤X^(3/7) is covered by the aggregate estimate, while for larger f with two or three factors the largest two have product ≥f^(2/3)>√f X^(1/14). Prime f was handled separately. With at most two odd exponents the sharper X^(19/48+o(1)) holds by taking the cutoff X^(1/3) and η=5/48. Four comparable primes to exponent one are a limitation of this method.
