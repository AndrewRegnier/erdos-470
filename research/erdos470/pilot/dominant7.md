# How large can a single exact prime power be?

Write S=σ(Q). Let N be odd, E=σ(N)−2N in {2,6,7,11,14,18,22,26}, and N=mQ with Q=p^a an exact prime power, a≥2, p≤10^9. The following bounds do **not** require any bound on the number of prime factors.

* For E=7 or 11, 2m ≥ 3σ(Q)−Ep.
* For the six even E, 2m ≥ 2σ(Q)−Ep.

Consequently if m>26³, then Q<m. Suppose instead Q≥m. For p≤26, Q/p>26²≥Ep. For p>26 with a≥3, Q/p≥p²>Ep. In either case 2S−Ep>2Q, impossible. At a=2 and p>26 we have Q>Ep. For even E a quotient of two would give m=S−(E/2)p even, impossible since E/2 is odd. Thus for both parities the quotient is at least three, giving 2m≥3S−Ep>2Q, again impossible.

## The quotient and its square obstruction

Put S=σ(Q). Multiplying S | 2mQ+E by p gives S | 2m+Ep. Write j=(2m+Ep)/S. This is positive and jS has the parity of E. For odd E this already implies j odd. If j=1,

    S−Ep = 2m,      σ(m)=Q−E(p−1).

The second equation follows from (p−1)S=pQ−1. Its right hand side is odd because Q is odd and p−1 is even. In either case m is an odd square. In particular 2 is a square modulo p since 2m≡1 there, so p≡1 or 7 modulo 8. Also a+1=2k+(E mod 2).

The finite sieve rules out j=1 by testing whether S−Ep is twice an odd square. For each eligible p, run through k modulo the nested periods 8, 24, 120, 360, 2520, 5040, 55440, 720720. At each stage lift every survivor into every class of the next period. For modulus r=16 or an odd prime through 1201 coprime to p, start with A=0, B=1 and advance by

    (A,B) ← (A+(1+p)B, p²B) modulo r.

Then S≡A+(E mod 2)B. The return to the initial state certifies the period. Only use a test if its period divides the current stage. Omitting other tests is conservative. The code independently verifies each mask with the geometric quotient or a direct sum and checks the full wrap. An odd root is required at 16. The complete sieve of Eratosthenes visits 25,422,922 eligible primes per E. See dominant7.log for counts first removed at each period and the final survivor count.

## Application to seven primes

Use the conditional inputs of rankseven.md. Removing the full power of any one prime leaves at least 3·5·7·11·13·17=255255. For a dominant prime with exponent one, p>m gives 0<2m−σ(m)=(2m−E)/(p+1)<2. The resulting deficiency one is excluded at the six-prime prefix by auditfive.md or sevenbranch.md since p is the largest prime. Thus any dominant prime power must have exponent at least two and prime base exceeding a billion.

For a seven-prime square, every exact power Q with p≤10^9 in fact satisfies 3Q<2m. Otherwise Q≥2m/3≥170170. For p≤26 or a≥3 we have Q/p>Ep as above (for p≤26 use 170170/26>26²), so the odd E inequality suffices. For a=2 and p>26 we have 3|m and E in {7,11}, both coprime to 3. Thus 3 does not divide 2m+Ep, excluding j=3. Hence j≥5 and 2m≥5S−Ep>3Q.

## Replay

Compile dominant7.cpp with C++17, optimization and assertions enabled. Run the executable with arguments 1000000000 and each of 2,6,7,11,14,18,22,26. Each successful run exits zero, has empty stdout and prints the row of counts on stderr. This is computational evidence combined with an ordinary proof. No Lean verification is claimed.

## Excluding exponents through 120 in the seven-prime case

Assume all inputs of rankseven.md, including the ranked bounds in both sectors. If Q>m, we now have p>10^9 and a≥2. Here j=1. Indeed for a≥3 we have 2S>2Q+Ep. For a=2 we have 3S>2Q+Ep and j=2 is impossible by parity as above. Thus m is a square on six primes. Write

    F(X)=1+X+…+X^a−EX,       T(X)=X^a−E(X−1).

Then F(p)=2m and T(p)=σ(m). The second identity follows exactly from 2mQ+E = SQ−E(pQ−1) = S(Q−E(p−1)).

The replay dominantreplay.py 100 alt visits 60 combinations of starting support and excess from rankseven.md and sevenbranch.md for each of 99 exponents. None of those starting primes can equal p. For each starting prime q require a unit root of F modulo q², since m is square. Require F(p)≡2 modulo 16 with p≡±1 modulo 8. Complete to six cofactor primes with the least possible successive primes admitting roots, relaxing primality and the root test at 251 and above for this preliminary upper bound. The product of saturated indices q/(q−1) times 1000000001/1000000000 must exceed two. This leaves 142 of 5,940 combinations.

### Restrictions from the other divisor sum

For any q^b exactly dividing m and any prime r dividing σ(q^b), there must be a root x of T modulo r with 2F(x) a square, allowing zero. Indeed x=p works. The alternative replay directly extracts all roots of T with FLINT and checks Euler's criterion. The default test instead takes L=gcd(T,X^r−X) and excludes the exponent when L is constant or (2F)^((r−1)/2)+1 vanishes modulo L. The latter means every root gives a nonsquare. All r are odd since b is even. Large local sums can skip the test, making the search less restrictive. New primes of m must admit a root of F modulo q, checked by polynomial gcd or the stronger direct test modulo q².

For the 5 sector with E in {2,7,11} in the replay, gcd(E,N)=1. Thus no prime in the support divides any fixed local sum, and no local sum has a prime factor in common with E. At odd E the square test of rankseven.md also applies. For a lower power w of a prime q in m, lift roots of F from modulus M=q through powers up to w. For each root x modulo M, the allowed next digits t solve

    F(x)/M + t F'(x) ≡ 0 modulo q.

Retain every solution, including all digits when the equation is identically zero. Stopping at an earlier modulus or skipping this step retains an upper set of candidates. The least integer ≥1000000001 in any surviving residue class gives a lower bound on p. Maximize these bounds over q to obtain P. The analogue without lifting uses P=1000000001.

### Search and endpoints

Each cofactor prime power is fixed or open with even exponents starting at its minimum. At each split freeze the minimum or raise it by two. Only individually excluded minima may be skipped. Let n,s be the minimum cofactor product so far and its divisor sum. All these divisors are deficient by primitivity. Use U/V for the upper index of this partial support, using exact fixed factors and saturated open factors. Put u/v=(U/V)P/(P−1).

If k cofactor primes remain, their least q exceeds s/(2n−s) since nq is proper and deficient. Enforce the fourth, fifth and sixth ranked floors 19,29,47. Removing the dominant base from the ordered list can only raise these entries. The upper index with all k remaining primes at the least allowed value must exceed two. When u<2v we require q(2v−u)<2kv by the reciprocal sum bound. Enumerate within the resulting finite range or split an open exponent.

With all six cofactor primes present require u>2v. If U<2V then

    p ≥ P,     p > s/(2n−s),     p(2V−U)<2V.

The strict lower bound uses the deficient proper divisor np because a≥2. The upper bound follows by saturating the p factor. Also n≤m<p^a. For a narrow interval enumerate every eligible prime p, require n to divide F(p)/2 and remove all six primes from that integer. Any unit remainder after those divisions would prompt a further check. No such candidate occurred. The search stops without a conclusion on any budget or range failure.

The alternative replay passed all 142 rows in 257,111 boxes. It uses dominantfloors.py, dominantfinish.py and dominantlift.py. The staged original route (dominantindex.py, dominantfinish.py, dominantlift.py) passed 107, 24 and 11 new rows respectively. A separate direct small-modulus version dominantdirect.py covers the 22 surviving rows below exponent 24. The alternative replay does not rely on any previous logs.

A further replay through exponent 120 tested 7,140 combinations and passed all 166 surviving rows in 314,561 boxes. Run python -B dominantreplay.py 120 with python-flint. The output in dominant120.log matches the 142 earlier alternative rows followed by all 24 completed rows from dominantreplay.py 160 alt 101. That last exploratory run stopped at E=2, a=121, prefix (3,5,17) after reaching the node limit. No exclusion is claimed there.

It follows that a≥121. Since S−Ep>Q for these exponents, N=mQ>Q²/2>5·10^2177. This is conditional on dominance. It gives no size lower bound for a seven-prime candidate with all exact prime powers below their complements.
