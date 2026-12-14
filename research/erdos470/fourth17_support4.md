# A paired low-excess shortcut for fourth17 support 4

**The continuation completed with no pending frame.** It concerns the smooth support $(3,7,13,17)$ in the [fourth17 traversal](fourth_largest17.py). It starts from the existing exact checkpoint and applies a new sufficient test to boxes with two unassigned prime values. Failure of the test leaves the original box available to the ordinary traversal. [Replay checker](fourth17_support4.py)

Let $n_0,S_0$ be the minimum prefix product and its divisor sum, and $U/V$ the upper index after saturating its open coordinates. For the two missing primes $p<q$, let $p\ge l$. If $l(2V-U)>2V$, the prefix remains deficient even after saturating $p$. Put $\delta=2V-U$. The saturated bound requires $U p^2>2V(p-1)^2$ and hence
\[
 p\le \left\lfloor\frac{2V+\lfloor\sqrt{2VU}\rfloor}{\delta}\right\rfloor.
\]
For fixed $p$, strict abundance requires
\[
 q\le \left\lfloor\frac{2V(p-1)-1}{2V(p-1)-Up}\right\rfloor.
\]
This upper bound is nonincreasing with $p$. In particular its value at $l$ bounds every possible $q$.

Use the same variable-digit rectangles as [the two-prime interval certificate](variable_digit_pair.py), appending the two unknown primes in increasing order. The width tests use the two upper bounds above. They certify every excess at least the digit radius when the completion is primitive. The upper endpoint test uses that a primitive completion's excess is smaller than twice its value divided by its largest actual prime power. This follows by removing one copy of that prime and applying the exact excess recurrence to the deficient proper divisor. Only the missing low digits are passed to the arithmetic test. They can be filtered using the frozen divisor sum and the divisors of the minimum prefix.

Write $n,S,D$ for the actual prefix after adjoining $p$ to its actual exponent. Let $H$ bound the remaining small targets, and assume $S>H$. For last exponent one the exact equation gives $q=(S-e)/D$. For an exponent of at least two the geometric formula forces $q>S/D$, because otherwise $e\ge S$. The actual index before $q$ is at least the index of $n_0p$ with exponent one on $p$, so
\[
 S/D\ge\frac{S_0(p+1)}{2n_0p-S_0(p+1)}.
\]
Also $D\ge n_0p(2V(p-1)-Up)/(V(p-1))$, using saturation and the minimum product. Thus the two-prime test has a narrow lower bound for $q$ as well as the upper bound. For short intervals it tests each prime by exact exponent boxes. For longer intervals it calls the [symbolic small-excess checker](fringe_equation.py), which splits exponents before explicitly enumerating the remaining $q$ values. That latter check is allowed to enlarge an even-exponent coordinate to arbitrary exponents, which can only make certification harder.

A tested support box stops once its minimum is nondeficient. At that minimum any positive target is tested for primitivity directly. Every strict higher exponent vector has excess larger than $H$, because raising an exponent at prime $p$ sends the excess $e$ to $pe+\sigma(u)$, with $u$ the part coprime to $p$, and the frozen divisor sum exceeds $H$. Budgets or an arithmetic candidate return control to the ordinary traversal.

On the original top frame the admissible first-prime window was $4\,374\,421\le p\le5\,350\,457$. Its second-prime window usually contained only three or four integers for each $p$. The shortcut closed the entire first-prime window in one box. The replay uses the repository's python-flint environment for the existing fringe routines.


## Partitioning the surviving three-prime frame

For a frame with three missing primes and a saturated prefix index $U/V<2$, choose the first prime $p$ explicitly. Its squarefree minimum must remain deficient by primitivity. This gives $p>S_0/(2n_0-S_0)$ independently of the eventual smooth exponents. The reciprocal bound gives $p(2V-U)<6V$. For each prime in this interval, the necessary condition $Up^3>2V(p-1)^3$ follows by replacing the three fresh factors with the largest possible factor $p/(p-1)$. The retained frames are disjoint, with the chosen $p$ open at exponent one and the next prime strictly larger than $p$.

After the early continuation, the only nontrivial three-prime frame at 6,600,000 nodes projected to 1,857 possible first primes from 8867 through 27011. The checker distributes these among four independent partitions and saves the other frames in a fifth. The partition mode reproduces this division.

## Completed continuation

The original stopped checkpoint had 6,550,000 visited boxes and six pending frames. The intermediate checkpoint at 6,600,000 boxes preserved the exact remaining work. The other frames and four projected prime partitions closed in 11, 2,975, 3,333, 3,145 and 3,198 boxes respectively. The merged result has 6,612,662 boxes, including 4,732 paired low-fringe certifications. All 68,443 individually tested large primitive endpoints had verified representations.

The original checkpoint and the exact partition inputs and outputs are preserved in the local cache directory support-4-fringe alongside the merged support-4 checkpoint. The latter records the input hashes. To replay the continuation from an existing checkpoint, pass it as the source and a new file as the output. The python-flint environment used by the earlier traversal is sufficient.

```sh
python3 research/erdos470/fourth17_support4.py SOURCE.json OUTPUT.json
```

The same command resumes from the output checkpoint when it already exists. For parallel replay, pass the partition flag and a fresh directory as the output. Then use each numbered input as the source of a regular continuation, writing to a separate output file. The preserved replay verified that the numbered inputs were reproduced byte for byte.
