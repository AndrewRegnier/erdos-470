# A quantitative alternative for exact reciprocal cutoffs

Use T_n(x)=∑_{t|n,t≤x}1/t, H_n(t)=T_n(t)+1/t at divisors,
I(n)=σ(n)/n and D(n)=2n−σ(n). A maximum gap is the largest
difference between consecutive attainable sums of distinct divisors.
A step at v|n is v minus the total of all smaller divisors.
Its width is n(H_n(n/v)−I(n)). The maximum step equals the maximum
gap by successively adding the digits. Here are three consequences.

* For odd deficient n, if k>1 is the first nontrivial divisor with
  H_n(k)≥2, the lcm R of its divisors through k satisfies

      R ≤ k^(7/4+o(1)).

* Instead let k be the first **strict** crossing H_n(k)>2. Along
  any sequence with R≥k^(7/4+ε), ε>0 fixed and k→∞, eventually

      R=AC,  A prime,  A≥k^(3/4+ε),  C≤k,
      k=Az,  1<z|C,  H_C(z)=2,  D(C)<2z.

  The exceptional equality has at least three distinct primes in z.
  In particular the 7/4 estimate applies when ω(k)≤3 without
  requiring divisibility minimality of n.

* In [the primitive odd weird application](barrier202.md), with
  R=N and first cutoff at M=I(N)+δ/N for the width δ surrounding
  the missing excess, the same large-R hypothesis forces R=AC
  and H_C(z)=2 with 1<z|C, ω(z)≥3, z≤k/A. Here k=C or k=Az.

The estimate is asymptotic and has no claimed numerical onset.
It does not exclude the exceptional equality. This proof uses
the comparison, small-power lemma and subsequence construction of
[quadratic packing](packing200.md). In that notation an overflow is
a divisor above the cutoff and w is limiting log to base k. A lock
is a divisor b≤k involving boundedly many prime bases whose weight
plus the least residual weight of p^(a_p−i+1) for p^i∥b exceeds one.
Two locks cannot have lcm of weight above one. A weight-one overflow
is divisible by every lock.

## Either a single large prime, or at most 7/4

Pass to subsequences as in quadratic packing. Group prime copies by
equal positive weight x in decreasing order, retaining a product B.
Let j be the most copies of the current group that fit with B, and
r the number omitted. All j-selections fit. We first treat terminal
decisions **before** any omissions.

In these terminal cases, if the selection locks, remove one fully selected prime copy y from
a base for which no unselected copies remain. Choose it from B
if nonempty, otherwise from the whole current group in the
all-fitting case. The other terminal cases in quadratic packing
(repeated base alone or with a singleton and at least two omissions)
require B nonempty, since every full prime power fits. Start with
the locking selection divided by y and append all unused copies in
descending order. If there is an overflow c, it avoids the lock and
has weight above one. Its last prime t therefore has positive weight
at most w(y). The divisor c/t locks since all its primes have weight
at least w(t), and its lcm with the old lock weighs at least w(c).
This contradiction proves R/y≤k. The same deletion in the vanishing
array cases is justified in the section “Prime bases of vanishing
weight” of quadratic packing. If the frozen prefix is empty the
bound there is at most one, and with infinitely many groups take
successively longer frozen prefixes as there. Consequently a weight
above 7/4 in a terminal case requires a prime A of weight above 3/4
with C=R/A≤k.

Now suppose a first nonterminal omission occurs. The current group
has at least two bases and r=1 or 2. The remaining capacity is x
because w(B)+(j+1)x=1. Choose the largest j copies. There is a
weight-one overflow c₀ formed with B and j+1 copies. Later locks
involving new primes are impossible. The vanishing array thus costs
at most its residual capacity, as in quadratic packing. For clarity,
the following refinements bound the weight of all later omissions.

For r=2 at any group, write b for the selected product including B
and P for the fully selected bases **of this group**. If P is empty,
b locks. Otherwise for each p in P, replace one p by the two omitted
copies u,v. The product c_p=buv/p exceeds k, with 1/c_p≥1/(bp).
Its multiples avoiding b cost at least
I(R)(1−O(k^(−γ)))/(bp) for some γ>0. Indeed removing c_p loses
only a power-small fraction of index, and intersections with multiples
of b or any other c_q are power-small relative to the relevant
mass by the lcm bound. Every prime involved has positive weight,
and the number of bases here is bounded. The outside allowance from
(1) of quadratic packing is at most

    I(R) ∑_{p in P} 1/(bp) + O(k^(−1−γ)),

decreasing γ as necessary, since earlier bases have weight above x
and partially used ones have residual at least 2x. Thus after these
multiples there is no room for even one additional weight-one
overflow avoiding b and all c_p.

At any **later** group with omissions, c₀ itself is just such an
overflow for r=2, because each replacement contains a current prime.
If P is empty the lock already contradicts c₀. At the **first**
omission with r=2, any subsequent group with omissions would give
a weight-one overflow by appending one more than its retained count.
Replace the earlier selected j copies at the first omission by a
different j-selection. The product still overflows, since an exchange
of ratio k^o(1) cannot cross the cutoff by (1). It avoids b and
every c_p since it has only j first-group copies. This is impossible
also when P is empty. Therefore a first omission of two is the
only omission. Here x≤1/3. Indeed j≥2 suffices, and for j=1 either
B is nonempty with w(B)>x or the exact three-prime comparison in
quadratic packing excludes it. The total is at most 1+2x≤5/3.

When the first omission has r=1, x≤1/2. All later omissions have
r=1 and j≥2. To recall the j=1 argument, write the later bases
p>q, with B now denoting the prior retained product. A repeated
base would lock. Let B′<B be obtained by changing only the initial
omission's j-selection. Then B′pq still overflows. Its multiples
avoiding Bp cost at least I(R)(1−O(k^(−γ)))/(Bp²), against an
allowance of at most I(R)(1+O(k^(−γ)))/(Bp²). Since Bp² has
weight one, c₀ cannot fit the remaining allowance. Hence every
later omission costs at most half its accepted group weight.
Their total cost is at most x/2, including the limit over finite
prefixes. The total weight is at most 1+3x/2≤7/4.

## Recovering a smaller exact equality

Suppose R≥k^(7/4+ε). The preceding argument supplies A,C with
A≥R/k and A∤C since every full power fits. Two primes of weight above 3/4 would both lock and have lcm
weight above one, which is impossible. Write h=M−2, zero
in the deficient settings and O(1/A) in the primitive setting.
As in [the earlier transfer](barrier202.md), k=C or k=Az where z
is the last divisor of C through k/A. Then

    0<D(C)/C≤1/k+2/A,    2−D(C)/C≤H_C(z)≤2+h.

In particular e=|H_C(z)−2|=O(1/A), z≤k^(1/4−ε). For bounded z
that already forces equality. Otherwise write X=lcm{d|C:d≤z}.
Then I(X)→2 and X is deficient. Let W be the reciprocal mass of
divisors of X above z and W(b) its portion on multiples of b|X,
1<b≤z. Earlier H_C values are ≤2+h. Thus

    W ≤ 1/z−(2−I(X))+e,
    W(b) ≥ 1/z−(2+h−I(X/b))/b,
    W−W(b) ≤ (I(X)−I(X/b))/b + O(1/A).

The last main term is at least 1/z² by losing a full power of
a prime in b. Hence the additive error changes the allowance by a
relative O(z^(−1)) at most. The proof of R≤k^(2+o(1)) in quadratic
packing applies with z,X in place of k,R. Here are the details
of the perturbation. The small-power band inequalities retain their
strict margins with a factor 1+O(1/z). Locks still have mass
(1+o(1))/z and the lcm and exchange comparisons are unchanged.
All leading-order replacement counts have the same limiting
constants. In the one exact comparison with three distinct linear
primes p>q>t of weight 1/2 and empty prefix, the extra O(1/A)
in the allowance gives

    p² ≤ (q+1)(t+1) + O(p^4/A).

The error tends to zero since p=z^(1/2+o(1)) and A≥z³.
The integer contradiction remains. No power-saving refinement
of the quadratic estimate is needed here. This proves X≤z^(2+o(1)).
Since z divides X, e is zero or at least 1/X, forcing e=0.

We spell out the final steps since the weights of C and z now
need not be one and zero. If z=1 and k=A≥C, all C-digits occur
before the A-layer. In the deficient setting C has maximum step
G(C)=D(C)≥2 by earlier values and oddness, whereas H_R(A)≥2
requires D(C)≤2C/A<2. In the primitive setting the step at C
implies δ≤D(C), while an earlier maximum C-step gives
G(C)<(σ(C)+δ)/A. This would force 2(A−1)<2C, impossible.
If z=1 and k=C>A the step at A is D(C)−(C−A)>0.
Since D(C)≤2C/A from H_C(1)=2, we get C/A→1 and D(C)≤2
eventually, contradicting C−A≥2.

Thus z>1 and H_C(z)=2, impossible in the first weak setting.
For the strict deficient case, k=C>A would give t=C/z>A
and a positive step at A equal to D(C)−(t−A), so
0<t−A<D(C)≤2zt/A. Hence t/A→1 and t−A=O(z).
Deficiency gives D(C)>2zt/(A+1). Both bounds on D(C) differ
from 2z by O(z²/A)=o(1). Thus D(C)=2z, which makes
D(R)=2z(A+1−t)<0. Therefore k=Az and D(C)≤2C/A<2z.

Finally X≤z^(2+o(1)) is o(A) even if z grows, and bounded otherwise.
Every nontrivial strict crossing on any divisor of X would produce
an earlier value of H_R at least 2+1/X>M. Thus the exclusions
for prime powers and two primes in [the earlier argument](barrier202.md)
apply, giving ω(z)≥3. The subsequence argument rules out failure
of any stated eventual conclusion by taking a failing subsequence.
