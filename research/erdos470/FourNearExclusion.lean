import FourNearBounds
import PrimePowerDeficiency

namespace OddWeird

private structure RatioEnvelope (s k l n u v : ℤ) : Prop where
  sumNonneg : 0 ≤ s
  lowNumNonneg : 0 ≤ l
  highNumNonneg : 0 ≤ u
  lowDenPos : 0 < n
  highDenPos : 0 < v
  lowDenLe : n ≤ k
  lower : k * l ≤ n * s
  upper : v * s ≤ k * u

private theorem RatioEnvelope.mul {s k l n u v s' k' l' n' u' v' : ℤ}
    (h : RatioEnvelope s k l n u v) (h' : RatioEnvelope s' k' l' n' u' v') :
    RatioEnvelope (s * s') (k * k') (l * l') (n * n') (u * u') (v * v') := by
  refine ⟨mul_nonneg h.sumNonneg h'.sumNonneg, mul_nonneg h.lowNumNonneg h'.lowNumNonneg,
    mul_nonneg h.highNumNonneg h'.highNumNonneg, mul_pos h.lowDenPos h'.lowDenPos,
    mul_pos h.highDenPos h'.highDenPos,
    mul_le_mul h.lowDenLe h'.lowDenLe h'.lowDenPos.le (h.lowDenPos.le.trans h.lowDenLe), ?_, ?_⟩
  · calc
      (k * k') * (l * l') = (k * l) * (k' * l') := by ring
      _ ≤ (n * s) * (n' * s') := mul_le_mul h.lower h'.lower
        (mul_nonneg (h'.lowDenPos.le.trans h'.lowDenLe) h'.lowNumNonneg)
        (mul_nonneg h.lowDenPos.le h.sumNonneg)
      _ = (n * n') * (s * s') := by ring
  · calc
      (v * v') * (s * s') = (v * s) * (v' * s') := by ring
      _ ≤ (k * u) * (k' * u') := mul_le_mul h.upper h'.upper
        (mul_nonneg h'.highDenPos.le h'.sumNonneg)
        (mul_nonneg (h.lowDenPos.le.trans h.lowDenLe) h.highNumNonneg)
      _ = (k * k') * (u * u') := by ring

private theorem primeFactorEnvelope {p a : ℕ} (hp : p.Prime) (ha : 1 ≤ a) :
    let q : ℤ := p
    let high := decide (2 ≤ a)
    RatioEnvelope (∑ d ∈ (p ^ a).divisors, (d : ℤ)) (q ^ a)
      (if high then q ^ 2 + q + 1 else q + 1) (if high then q ^ 2 else q)
      (if high then q else q + 1) (if high then q - 1 else q) := by
  have hp' : 1 < (p : ℤ) := by exact_mod_cast hp.one_lt
  dsimp only
  by_cases h₂ : 2 ≤ a
  · simp only [h₂, decide_true, if_true]
    obtain ⟨hl, hu⟩ := primePowerDivisorSumEnvelope hp h₂
    have hsq : (∑ d ∈ (p ^ 2).divisors, d) = p ^ 2 + p + 1 := by
      rw [Nat.sum_divisors_prime_pow hp, geom_sum_succ', geom_sum_two]
      ring
    rw [hsq] at hl
    have hl' : (p : ℤ) ^ a * ((p : ℤ) ^ 2 + p + 1) ≤
        (p : ℤ) ^ 2 * ∑ d ∈ (p ^ a).divisors, (d : ℤ) := by
      have hc := Int.ofNat_le.mpr hl
      push_cast at hc
      exact hc
    have hu' : ((p : ℤ) - 1) * (∑ d ∈ (p ^ a).divisors, (d : ℤ)) ≤
        (p : ℤ) ^ a * (p : ℤ) := by
      have hc := Int.ofNat_lt.mpr hu
      push_cast [Nat.cast_sub hp.one_lt.le] at hc
      simpa only [mul_comm (p : ℤ) ((p : ℤ) ^ a)] using hc.le
    exact ⟨by positivity, by positivity, by positivity, by positivity, by omega,
      pow_le_pow_right₀ hp'.le h₂, hl', hu'⟩
  · have h₁ : a = 1 := by omega
    subst a
    have hs := congrArg (fun t : ℕ => (t : ℤ)) (primeDivisorSumExact hp)
    push_cast at hs
    simp only [show ¬ (2 ≤ (1 : ℕ)) by decide, decide_false, pow_one, hs]
    exact ⟨by positivity, by positivity, by positivity, by positivity, by positivity,
      le_rfl, le_rfl, le_rfl⟩

/-- Four prime powers at the intrinsic offsets cannot give the target excess
`m + x` from a core of divisor sum `2 * m - 6`. The equation uses the product
of their actual divisor sums and assumes each exponent is positive. -/
theorem fourNearExcessImpossible {m x a b c d : ℕ} (hm : 9 ≤ m) (ho : Odd m)
    (hgap : 4 < x - m) (hdvd : 4 ∣ x - m)
    (hp₁ : (x - 2).Prime) (hp₂ : (x + 2).Prime) (hp₃ : (x + 4).Prime)
    (hp₄ : (x + 8).Prime) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hd : 1 ≤ d) :
    let k := (x - 2) ^ a * (x + 2) ^ b * (x + 4) ^ c * (x + 8) ^ d
    let s := (∑ t ∈ ((x - 2) ^ a).divisors, t) * (∑ t ∈ ((x + 2) ^ b).divisors, t) *
      (∑ t ∈ ((x + 4) ^ c).divisors, t) * (∑ t ∈ ((x + 8) ^ d).divisors, t)
    (2 * (m : ℤ) - 6) * (s : ℤ) ≠ 2 * (m : ℤ) * (k : ℤ) + (m : ℤ) + (x : ℤ) := by
  intro k s heq
  let profile : FourNearProfile := ⟨decide (2 ≤ a), decide (2 ≤ b), decide (2 ≤ c), decide (2 ≤ d)⟩
  let X : ℤ := x
  let K : ℤ := (X - 2) ^ a * (X + 2) ^ b * (X + 4) ^ c * (X + 8) ^ d
  let S : ℤ := (∑ t ∈ ((x - 2) ^ a).divisors, (t : ℤ)) * (∑ t ∈ ((x + 2) ^ b).divisors, (t : ℤ)) *
    (∑ t ∈ ((x + 4) ^ c).divisors, (t : ℤ)) * (∑ t ∈ ((x + 8) ^ d).divisors, (t : ℤ))
  have hx : 15 ≤ x := by
    obtain ⟨j, hj⟩ := hdvd
    omega
  have hx₂ : 2 ≤ x := by omega
  have hk : (k : ℤ) = K := by
    dsimp only [k, K, X]
    push_cast [Nat.cast_sub hx₂]
    rfl
  have hs : (s : ℤ) = S := by
    dsimp only [s, S]
    push_cast
    rfl
  rw [hk, hs] at heq
  change (2 * (m : ℤ) - 6) * S = 2 * (m : ℤ) * K + (m : ℤ) + X at heq
  have hEnv := (((primeFactorEnvelope hp₁ ha).mul (primeFactorEnvelope hp₂ hb)).mul
    (primeFactorEnvelope hp₃ hc)).mul (primeFactorEnvelope hp₄ hd)
  push_cast [Nat.cast_sub hx₂] at hEnv
  change RatioEnvelope S K (profile.lowNum X) (profile.lowDen X)
    (profile.highNum X) (profile.highDen X) at hEnv
  have hBounds : (4 * (m : ℤ) - 12) * profile.highNum X ≤ 4 * (m : ℤ) * profile.highDen X ∨
      4 * (m : ℤ) + 4 * X <
        2 * ((4 * (m : ℤ) - 12) * profile.lowNum X - 4 * (m : ℤ) * profile.lowDen X) := by
    by_cases hsmall : x < 256
    · exact profile.excessBoundsSmall hm ho hx hsmall hgap hdvd hp₁ hp₂ hp₃ hp₄
    · have hlarge : 256 ≤ (x : ℤ) := by exact_mod_cast (le_of_not_gt hsmall)
      exact profile.excessBounds hlarge (4 * (m : ℤ))
  have hm' : 9 ≤ (m : ℤ) := by exact_mod_cast hm
  have hx' : 15 ≤ (x : ℤ) := by exact_mod_cast hx
  have hcoef : 0 ≤ 4 * (m : ℤ) - 12 := by omega
  have hepos : 0 < (m : ℤ) + X := by dsimp only [X]; omega
  have hkpos := hEnv.lowDenPos.trans_le hEnv.lowDenLe
  rcases hBounds with hupper | hlower
  · have h₁ := mul_le_mul_of_nonneg_left hEnv.upper hcoef
    have h₂ := mul_le_mul_of_nonneg_right hupper hkpos.le
    have h₃ := mul_pos hepos hEnv.highDenPos
    have h₄ := congrArg (fun z : ℤ => z * profile.highDen X) heq
    nlinarith only [h₁, h₂, h₃, h₄]
  · have h₁ := mul_le_mul_of_nonneg_left hEnv.lower hcoef
    have h₂ := mul_lt_mul_of_pos_right hlower hkpos
    have h₃ := mul_le_mul_of_nonneg_left hEnv.lowDenLe hepos.le
    have h₄ := congrArg (fun z : ℤ => z * profile.lowDen X) heq
    nlinarith only [h₁, h₂, h₃, h₄]

/-- A deficiency-six odd core multiplied by the four intrinsic nearby prime
powers cannot have excess `m + x`. Freshness and shift divisibility follow
from the prime, gap, and divisor-sum hypotheses. -/
theorem fourNearDivisorSumImpossible {m x a b c d : ℕ} (hm : 9 ≤ m) (ho : Odd m)
    (hgap : 4 < x - m) (hcore : (∑ t ∈ m.divisors, t) + 6 = 2 * m)
    (hp₁ : (x - 2).Prime) (hp₂ : (x + 2).Prime) (hp₃ : (x + 4).Prime)
    (hp₄ : (x + 8).Prime) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hd : 1 ≤ d) :
    let k := (x - 2) ^ a * (x + 2) ^ b * (x + 4) ^ c * (x + 8) ^ d
    (∑ t ∈ (m * k).divisors, t) ≠ 2 * (m * k) + m + x := by
  intro k heq
  let s := (∑ t ∈ ((x - 2) ^ a).divisors, t) * (∑ t ∈ ((x + 2) ^ b).divisors, t) *
    (∑ t ∈ ((x + 4) ^ c).divisors, t) * (∑ t ∈ ((x + 8) ^ d).divisors, t)
  have coprimeOfLt {u p : ℕ} (hu : 0 < u) (hp : p.Prime) (hlt : u < p) : u.Coprime p :=
    (hp.coprime_iff_not_dvd.mpr (fun h => hlt.not_ge (Nat.le_of_dvd hu h))).symm
  have hcop₁ : m.Coprime (x - 2) := coprimeOfLt (by omega) hp₁ (by omega)
  have hcop₂ : (m * (x - 2) ^ a).Coprime (x + 2) :=
    (coprimeOfLt (by omega) hp₂ (by omega)).mul_left
      ((coprimeOfLt hp₁.pos hp₂ (by omega)).pow_left a)
  have hcop₃ : (m * (x - 2) ^ a * (x + 2) ^ b).Coprime (x + 4) :=
    ((coprimeOfLt (by omega) hp₃ (by omega)).mul_left
      ((coprimeOfLt hp₁.pos hp₃ (by omega)).pow_left a)).mul_left
      ((coprimeOfLt hp₂.pos hp₃ (by omega)).pow_left b)
  have hcop₄ : (m * (x - 2) ^ a * (x + 2) ^ b * (x + 4) ^ c).Coprime (x + 8) :=
    (((coprimeOfLt (by omega) hp₄ (by omega)).mul_left
      ((coprimeOfLt hp₁.pos hp₄ (by omega)).pow_left a)).mul_left
      ((coprimeOfLt hp₂.pos hp₄ (by omega)).pow_left b)).mul_left
      ((coprimeOfLt hp₃.pos hp₄ (by omega)).pow_left c)
  have hprod : (∑ t ∈ (m * k).divisors, t) = (∑ t ∈ m.divisors, t) * s := by
    rw [show m * k = m * (x - 2) ^ a * (x + 2) ^ b * (x + 4) ^ c * (x + 8) ^ d by
          simp only [k, Nat.mul_assoc],
      (hcop₄.pow_right d).sum_divisors_mul, (hcop₃.pow_right c).sum_divisors_mul,
      (hcop₂.pow_right b).sum_divisors_mul, (hcop₁.pow_right a).sum_divisors_mul]
    simp only [s, Nat.mul_assoc]
  have hdivCore : 4 ∣ (∑ t ∈ m.divisors, t) := by
    obtain ⟨j, hj⟩ := ho
    omega
  have hdivProd : 4 ∣ (∑ t ∈ (m * k).divisors, t) :=
    hprod ▸ dvd_mul_of_dvd_left hdivCore s
  have hoddProd : Odd (m * k) := by
    have ho₁ : Odd ((x - 2) ^ a) := (hp₁.odd_of_ne_two (by omega)).pow
    have ho₂ : Odd ((x + 2) ^ b) := (hp₂.odd_of_ne_two (by omega)).pow
    have ho₃ : Odd ((x + 4) ^ c) := (hp₃.odd_of_ne_two (by omega)).pow
    have ho₄ : Odd ((x + 8) ^ d) := (hp₄.odd_of_ne_two (by omega)).pow
    exact ho.mul (((ho₁.mul ho₂).mul ho₃).mul ho₄)
  have hdivGap : 4 ∣ x - m := by
    obtain ⟨i, hi⟩ := ho
    obtain ⟨j, hj⟩ := hoddProd
    omega
  have hcore' : (∑ t ∈ m.divisors, (t : ℤ)) = 2 * (m : ℤ) - 6 := by
    have h := congrArg (fun n : ℕ => (n : ℤ)) hcore
    push_cast at h
    omega
  have heq' := congrArg (fun n : ℕ => (n : ℤ)) (hprod.symm.trans heq)
  push_cast at heq'
  rw [hcore'] at heq'
  exact fourNearExcessImpossible hm ho hgap hdivGap hp₁ hp₂ hp₃ hp₄ ha hb hc hd (by
    simpa only [s, k, Int.natCast_mul, mul_assoc] using heq')

end OddWeird
