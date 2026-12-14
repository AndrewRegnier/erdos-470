import CofactorCoverage
import LastGapBudget
import Mathlib.Algebra.Ring.GeomSum

namespace OddWeird

open Finset

/-- For an abundant fresh-prime extension, the normalized deficiency before
adjoining that prime is bounded by the normalized divisor sum. -/
private theorem normalizedDeficiencyLt {p S d a : ℕ} (hp : 1 < p)
    (h : (S + d) * p ^ a < S * ∑ j ∈ range (a + 1), p ^ j) :
    (p - 1) * d < S := by
  let P := p ^ a
  let G := ∑ j ∈ range (a + 1), p ^ j
  have hpred : p - 1 + 1 = p := Nat.sub_add_cancel hp.le
  have hgeom : G * (p - 1) + 1 = p * P := by
    simpa only [G, P, hpred, pow_succ'] using geom_sum_mul_add (p - 1) (a + 1)
  have hscaled := Nat.mul_lt_mul_of_pos_right h (show 0 < p - 1 by omega)
  change ((S + d) * P) * (p - 1) < (S * G) * (p - 1) at hscaled
  have hleft : ((S + d) * P) * (p - 1) = (S * (p - 1)) * P + ((p - 1) * d) * P := by
    ring
  have hright : (S * G) * (p - 1) + S = (S * (p - 1)) * P + S * P := by
    calc
      _ = S * (G * (p - 1) + 1) := by ring
      _ = S * (p * P) := by rw [hgeom]
      _ = S * ((p - 1 + 1) * P) := by rw [hpred]
      _ = _ := by ring
  rw [hleft] at hscaled
  exact Nat.lt_of_mul_lt_mul_right
    (show ((p - 1) * d) * P < S * P by omega)

/-- A primitive weird number cannot extend a covered cofactor by a prime
within its digit budget. The uncovered first step then bounds the deficiency
of the prefix `f*u`. -/
theorem primitiveLastGapDeficiencyBound {f u q a g F H d : ℕ}
    (hf : 1 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * F) (hσf : (∑ t ∈ f.divisors, t) = g * (F + H))
    (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hd : (F + H) * (∑ t ∈ u.divisors, t) + d = 2 * F * u)
    (hw : (f * u * q ^ a).Weird)
    (hprimitive : ∀ t ∈ (f * u * q ^ a).properDivisors, t.Deficient) :
    let U := ∑ t ∈ u.divisors, t
    H * U + 1 < q ∧ H * d < F + H := by
  let U := ∑ t ∈ u.divisors, t
  let k := u * q ^ a
  have hw' : (f * k).Weird := by simpa only [k, Nat.mul_assoc] using hw
  have hk : 0 < k := Nat.pos_of_mul_pos_left hw'.1.pos
  have hu : 0 < u := Nat.pos_of_mul_pos_right hk
  have hfc : f.Coprime k := hfu.mul_right (hfq.pow_right a)
  have hkc : k.Deficient := by
    apply hprimitive k
    rw [Nat.mul_assoc]
    exact Nat.mem_properDivisors.mpr ⟨dvd_mul_left k f, by
      simpa only [one_mul] using Nat.mul_lt_mul_of_pos_right hf hk⟩
  have hH : (∑ t ∈ f.properDivisors, t) = g * H := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, Nat.mul_add, ← hF] at hσf
    omega
  have hgap : H * U + 1 < q := by
    by_contra! hfit
    have hfull := limitedDivisorDigitsMulPrimePow hu hq huq hfit hcover a
    apply hw'.2
    exact pseudoperfectOfCofactorCoverage (by omega) hfc ⟨F, hF⟩ hH
      (fun z hz => hbase z (hH.symm ▸ Nat.mul_le_mul_left g hz))
      hfull hkc hw'.1
  refine ⟨hgap, lastGapDeficiencyBound (q := q) (U := U) ?_ hgap⟩
  apply normalizedDeficiencyLt (a := a) hq.one_lt
  have hab := Nat.abundant_iff_sum_divisors.mp hw'.1
  rw [hfc.sum_divisors_mul, show k = u * q ^ a from rfl,
    (huq.pow_right a).sum_divisors_mul, Nat.sum_divisors_prime_pow hq, hσf] at hab
  change 2 * (f * (u * q ^ a)) < g * (F + H) *
    (U * ∑ j ∈ range (a + 1), q ^ j) at hab
  have hab' : g * ((2 * F * u) * q ^ a) <
      g * (((F + H) * U) * ∑ j ∈ range (a + 1), q ^ j) := by
    calc
      _ = 2 * (f * (u * q ^ a)) := by rw [hF]; ring
      _ < _ := hab
      _ = _ := by ring
  exact hd ▸ Nat.lt_of_mul_lt_mul_left hab'

end OddWeird
