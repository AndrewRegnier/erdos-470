# Four distinct prime divisors above 13

Every odd weird number would have at least four distinct prime divisors greater than 13. This is an ordinary proof using exhaustive integer searches, the earlier prime-rank results, and their published inputs, including the lower bound through 10²¹. The primes and their exponents have no imposed upper cutoffs.

Assume a counterexample of least size within the class having at most three prime divisors above 13. A perfect or pseudoperfect proper divisor would scale a representation. A weird proper divisor would remain in this class. Hence every proper divisor is deficient. By the [third-largest bound](third_largest19.md) and [second-largest bound](symbolic_prime.md) exactly three primes exceed 13, and in increasing order their lower bounds are 23, 47 and 53. The [six-prime exclusion](six_distinct.md) requires at least four small primes.

Enumerate subsets of size four or five of 3,5,7,11,13. The squarefree small product must be deficient. Even the product of the saturated abundancy factors at the small support and at the three lower bounds must exceed two. The exact comparisons in the [driver](fourth_largest13.py) leave only (3,5,7,11), (3,5,7,13), (3,5,11,13), and (3,7,11,13). In either of the first two cases raising any of the first three exponents already gives an abundant proper divisor. Otherwise adjoining the fourth prime power to 105 establishes the covered prefix and the [three-tail theorem](anchor105_three_gaps.md) applies.

For the other two supports the complete traversals had respectively 1,520,335 and 1,057,087 nodes. All 191,626 and 113,572 large leaf candidates were certified. Both stacks ended empty. A second traversal from empty input checkpoints omitted every ranked-stride shortcut and enabled the existing variable-digit interval test for a single last prime. This took 456,639 and 427,039 nodes, respectively. All 11,903 and 540 large leaves were certified. This second traversal uses the same underlying exponent tree and external inputs, but does not rely on the ranked-stride rule.

From a fresh checkpoint directory, run each index 0 and 1 with the cached python-flint interpreter, for example:

~~~sh
python fourth_largest13.py 0 /tmp/erdos470-fresh-fourth13-0.json --without-stride
python fourth_largest13.py 1 /tmp/erdos470-fresh-fourth13-1.json --without-stride
~~~

Each output must have pending zero, with the count of fast certificates equal to the count of large leaves. The family with four or more primes above 13 escapes this exclusion. [Variable digits](variable_digit_boxes.md) · [Underlying exponent tree](six_distinct.md)
