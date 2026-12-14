# Extending the four-factor range to any coefficient below 5.15625

In both statements of fouralign.md replace 5.04 by any fixed
coefficient below 165/32. Explicitly, take A=2^.5577, B sufficiently
large and 5.04<C<165/32. Let U>1 be odd. Assume either

* all prime factors of U are ≥B and log U≤C A B², or
* U=wh with w the entire part below B, h>1, w deficient, maximum
  successive gap of its proper-divisor subset sums <2w−σ(w) (zero
  gap at w=1), Y=B^(2w/σ(w))≥B(log B)³ and log U≤C Y.

If 0<d=2U−σ(U)≤2U^(1/18), the missing count H(U) for sums of
distinct divisors including U is o(U^(14/15)). Hence an odd weird
N=U p^i q^j with every proper divisor deficient and p,q distinct
fresh primes, i,j positive, satisfies N≤10⁶ U^(26/3) without
assuming a bound on d, by fourdigits.md and carryholes.md.

## Proof

Choose C−5<θ<5/32 and (5+θ)/15<β<1/2−θ. Apply the prefix argument
of fouralign.md. The comparison budgets still fit since (165/32)A<8
and 165/32<6. Unless already finished this gives U=mv,
s=σ(m), D=2m−s>0, H(m),D=O(B), B=m^o(1), U≤m^(5+θ)
with a fixed power to spare, and all prime factors of v at least
m^(1−o(1)) and coprime to m. In particular d≪m^.287.
One and two remaining factors are unchanged, and with three or
four D is even since 8>(165/32)A and 8>165/32.

For three factors r≤t≤l the argument in fouralign.md for l≤m^1.9
is unchanged. For l>m^1.9 we now have t≤m^1.26 and l≤m^2.16.
The same insertions work. In detail D≥2 gives r≤s+O(m^.1) by
D≤2s/r+s/l+O(B²/m)+d/v. If t=r the two-base estimate gives r<s.
Start with 1,r, then t if distinct, then rt since (r−s)t≤sr.
Add l since l=o(srt), then rl by (r−s)l≤srt, then tl if distinct
since t=o(sr), and finally rtl since Dv−d≥v. The sparse translate
estimate of holegrid.md gives missing fraction O(m^(−.4)) or better.

For four factors r=min prime of v, v/r⁴≤m^θ. Use rationalcover.md
with this θ and β. The mesh and coverage steps only require β>θ,
β<1/2 and θ<1/2. In particular CJ=o(rs) in its mesh notation
(where C there is a sum of primes), and the number of insertions
is bounded. Verify the polynomial step separately. If the mesh
fails then W>D, since β<1/2. With at most four bases k_i≥B'
forces the common denominator B'=1 by W>2. With K=∏k_i^e_i
we have K≪m^θ. The rounding error times (KW)² is

    O(m^(2θ+2β−1)+m^(2θ+.287−3))=o(1).

Thus s=s₀(r) exactly. As in rationalcover.md the variance error
is absorbed since KM/r=o(1) and d/r²=o(1). The integer polynomial
(KW)² f then has coefficients O(m^(3.5θ)) and value O(m^(2θ+.287))
at r>m. Both exponents are strictly below one. It must be constant,
contrary to alignall.md. Hence H(U)/U≤m^(−β+o(1))=o(U^(−1/15)).
This establishes the asserted extension using the earlier analytic
inputs. It gives no effective starting threshold or Lean verification.
