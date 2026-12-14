import Excess
import Mathlib.Tactic.LinearCombination

namespace OddWeird

/-- Two fresh odd primes recovered from an exact factor pair give a witness. -/
theorem factorPairWitness {m p q s d : ℕ} (hm : Odd m) (hp : p.Prime) (hq : q.Prime)
    (hop : Odd p) (hoq : Odd q) (hc : m.Coprime p) (hcq : (m*p).Coprime q)
    (hs : ∑ i ∈ m.divisors, i = s) (hd : d+s=2*m) (hpos : 0<d)
    (hfac : ((d:ℤ)*p-s)*(d*q-s)=(s:ℤ)^2+d*(s-2)) :
    (m*p*q).Weird ∧ Odd (m*p*q) := by
  apply oddWeirdOfExcessTwo ((hm.mul hop).mul hoq)
  rw [hcq.sum_divisors_mul, hc.sum_divisors_mul, hs, hp.divisors, hq.divisors]
  simp [hp.ne_one.symm,hq.ne_one.symm]
  have hd' : (d:ℤ)+s=2*m := by exact_mod_cast hd
  have hz : (d:ℤ)*((s:ℤ)*(p+1)*(q+1)-(2*m*p*q+2))=0 := by
    linear_combination -hfac + (d:ℤ)*p*q*hd'
  have hz' := (mul_eq_zero.mp hz).resolve_left (by exact_mod_cast hpos.ne')
  zify
  linear_combination hz'

/-- Choosing factor two in the completion identity prescribes the
penultimate deficiency and the final prime. -/
theorem fixedTwoWitness {m p q d : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hoq : Odd q) (hc : m.Coprime p)
    (hd : d+(∑ i ∈ m.divisors, i)=2*m)
    (ht : d*(p+1)=2*(m+1)) (hfinal : q+2=m*p) :
    (q*(q+2)).Weird ∧ Odd (q*(q+2)) := by
  apply oddWeirdOfPrimeNeighborDeficiencyTwo hq hoq
  rw [hfinal,hc.sum_divisors_mul,hp.divisors]
  simp [hp.ne_one.symm]
  have h := congrArg (fun t : ℕ => t*(p+1)) hd
  nlinarith only [h, ht, hfinal]

/-- The discriminant test for a moving base b*r^a reduces to a fixed
factorization depending only on b and its divisor sum s. -/
theorem movingBaseSplitIdentity (b s r z : ℤ)
    (hz : z^2=((2*b-s)*r+b*(s-2))^2+4*b*s^2*r) :
    let d := 2*b-s
    let u := d*(d*r+b*(s-2))+2*b*s^2
    (u-d*z)*(u+d*z)=4*b^2*s^2*(s^2+d*(s-2)) := by
  dsimp
  linear_combination -(2*b-s)^2*hz

/-- After fixing the smaller completing prime, the denominator of the
linear fractional expression for q must divide a constant. -/
theorem movingBaseDenominator {h u v B R q : ℤ}
    (he : q*(h*R+B)=u*R-v) : h*R+B ∣ u*B+h*v := by
  use u-h*q
  linear_combination h*he

end OddWeird
