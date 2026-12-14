import CofactorStrideLift
import LastGapBudget
import Mathlib.Algebra.Ring.GeomSum

namespace OddWeird

open Finset

private theorem geomSumTimesPredLe {p : ℕ} (hp : 1 < p) (a : ℕ) :
    (∑ j ∈ range (a + 1), p ^ j) * (p - 1) ≤ p * p ^ a := by
  have hpred : p - 1 + 1 = p := Nat.sub_add_cancel hp.le
  have h := geom_sum_mul_add (p - 1) (a + 1)
  rw [hpred, pow_succ'] at h
  omega

private theorem primeCoprimeOfLt {p q : ℕ} (hp : 0 < p) (hq : q.Prime) (hpq : p < q) :
    p.Coprime q :=
  (hq.coprime_iff_not_dvd.mpr (fun hd => hpq.not_ge (Nat.le_of_dvd hp hd))).symm

/-- Two distinct fresh prime powers can make the core abundant only if
its normalized deficiency is less than four times the normalized core divided
by the smaller prime. -/
theorem twoPrimePowerAbundanceDeficiencyBound {m g F H p q a b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hmp : m.Coprime p) (hmq : m.Coprime q)
    (hm : m = g * F) (hσm : (∑ d ∈ m.divisors, d) = g * (F + H))
    (hab : (m * p ^ a * q ^ b).Abundant) :
    p * (F - H) < 4 * F := by
  have hpcq := primeCoprimeOfLt hp.pos hq hpq
  let P := p ^ a
  let Q := q ^ b
  let A := ∑ j ∈ range (a + 1), p ^ j
  let B := ∑ j ∈ range (b + 1), q ^ j
  have hσ := Nat.abundant_iff_sum_divisors.mp hab
  rw [((hmq.mul_left (hpcq.pow_left a)).pow_right b).sum_divisors_mul,
    (hmp.pow_right a).sum_divisors_mul, hσm, Nat.sum_divisors_prime_pow hp,
    Nat.sum_divisors_prime_pow hq] at hσ
  have h : 2 * F * P * Q < (F + H) * A * B := by
    apply Nat.lt_of_mul_lt_mul_left (a := g)
    calc
      _ = 2 * (m * p ^ a * q ^ b) := by dsimp [P,Q]; rw [hm]; ring
      _ < _ := hσ
      _ = _ := by dsimp [A,B]; ring
  have h₁ := Nat.mul_lt_mul_of_pos_right
    (Nat.mul_lt_mul_of_pos_right h (show 0 < p - 1 by have := hp.one_lt; omega))
    (show 0 < q - 1 by have := hq.one_lt; omega)
  have h₂ : (2 * F * (p - 1) * (q - 1)) * (P * Q) <
      ((F + H) * p * q) * (P * Q) := by
    calc
      _ = (2 * F * P * Q) * (p - 1) * (q - 1) := by ring
      _ < ((F + H) * A * B) * (p - 1) * (q - 1) := h₁
      _ = (F + H) * ((A * (p - 1)) * (B * (q - 1))) := by ring
      _ ≤ (F + H) * ((p * P) * (q * Q)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul (geomSumTimesPredLe hp.one_lt a)
          (geomSumTimesPredLe hq.one_lt b))
      _ = _ := by ring
  have hstrict := Nat.lt_of_mul_lt_mul_right h₂
  have hsmall : (p - 2) * q ≤ (p - 1) * (q - 1) := by
    have hp' : p - 2 + 1 = p - 1 := by have := hp.two_le; omega
    have hq' : q - 1 + 1 = q := Nat.sub_add_cancel hq.one_lt.le
    have h1 := congrArg ((p - 2) * ·) hq'
    have h2 := congrArg (· * (q - 1)) hp'
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one] at h1 h2
    omega
  have hsimpleScaled : (2 * F * (p - 2)) * q < ((F + H) * p) * q := by
    calc
      _ = (2 * F) * ((p - 2) * q) := by ring
      _ ≤ (2 * F) * ((p - 1) * (q - 1)) := Nat.mul_le_mul_left _ hsmall
      _ = _ := by ring
      _ < _ := hstrict
  have hsimple := Nat.lt_of_mul_lt_mul_right hsimpleScaled
  by_cases hHF : H ≤ F
  · have hD := congrArg (p * ·) (Nat.sub_add_cancel hHF)
    have hp' := congrArg ((2 * F) * ·) (Nat.sub_add_cancel hp.two_le)
    simp only [Nat.mul_add] at hD hp'
    rw [Nat.add_mul] at hsimple
    nlinarith only [hD, hp', hsimple]
  · have hF : 0 < F := by
      have hpos := Nat.pos_of_mul_pos_right (Nat.pos_of_mul_pos_right hab.pos)
      exact Nat.pos_of_mul_pos_left (hm ▸ hpos)
    rw [Nat.sub_eq_zero_of_le (Nat.le_of_lt (Nat.lt_of_not_ge hHF)), Nat.mul_zero]
    positivity

/-- If the smaller fresh prime exceeds the digit budget and `H ≥ 10`,
the two-prime abundance bound leaves deficiency at most four. -/
theorem smallDeficiencyOfTwoLastGaps {F H p : ℕ} (hHF : H ≤ F)
    (hH : 10 ≤ H) (hgap : H + 1 < p) (hbound : p * (F - H) < 4 * F) :
    F - H ≤ 4 := by
  let D := F - H
  have hD : D + H = F := Nat.sub_add_cancel hHF
  by_contra! hlarge
  change 4 < D at hlarge
  have hd2 : 2 * D ≤ 10 * (D - 4) := by omega
  have hHd : 10 * (D - 4) ≤ H * (D - 4) := Nat.mul_le_mul_right _ hH
  have hpd : (H + 2) * D ≤ p * D := Nat.mul_le_mul_right _ (by omega)
  have hsplit : H * (D - 4) + H * 4 = H * D := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (by omega : 4 ≤ D)]
  rw [Nat.add_mul] at hpd
  change p * D < 4 * F at hbound
  omega

/-- The normalized divisor sum of the 105 core is a multiple of 64.
For odd `u`, the deficiency is congruent to two modulo four. -/
theorem anchor105UnitEquationOfSmallDeficiency {u H : ℕ} (ho : Odd u)
    (hσ : 35 * u + H = 64 * (∑ d ∈ u.divisors, d)) (hdef : H < 35 * u)
    (hsmall : 35 * u - H ≤ 4) :
    35 * u = 32 * (∑ d ∈ u.divisors, d) + 1 := by
  obtain ⟨k, hk⟩ := ho
  omega

/-- A covered core with an odd next prime fitting the digit budget stays
covered after adjoining that prime power. Thus a weird two-prime extension
requires a gap at the smaller prime if the intermediate prefix is deficient. -/
theorem twoPrimePowerWeirdForcesSmallerGap {m g F H p q a b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpo : Odd p) (hpq : p < q)
    (hmp : m.Coprime p) (hmq : m.Coprime q)
    (hm : m = g * F) (hσm : (∑ d ∈ m.divisors, d) = g * (F + H))
    (hFH : F ≤ 3 * H) (hcover : CoversProperMultiples m g)
    (hdef : (m * p ^ a).Deficient) (hw : (m * p ^ a * q ^ b).Weird) :
    H + 1 < p := by
  by_contra! hfit
  have hmpos : 0 < m := Nat.pos_of_mul_pos_right hdef.pos
  have hg : 0 < g := Nat.pos_of_mul_pos_right (hm ▸ hmpos)
  have hH : (∑ d ∈ m.properDivisors, d) = g * H := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, Nat.mul_add, ← hm] at hσm
    omega
  have hOne : ∀ z ≤ H * (∑ d ∈ (1 : ℕ).divisors, d), ∃ c : ℕ → ℕ,
      (∀ d ∈ (1 : ℕ).divisors, c d ≤ H) ∧
        (∑ d ∈ (1 : ℕ).divisors, d * c d) = z := by
    intro z hz
    have hz' : z ≤ H := by simpa using hz
    exact ⟨fun _ => z, fun _ _ => hz', by simp⟩
  have hpow := limitedDivisorDigitsMulPrimePow Nat.one_pos hp (Nat.coprime_one_left p)
    (by simpa using hfit) hOne a
  have hcov : ∀ z ≤ H * (∑ d ∈ (p ^ a).divisors, d), ∃ c : ℕ → ℕ,
      (∀ d ∈ (p ^ a).divisors, c d ≤ H) ∧ (∑ d ∈ (p ^ a).divisors, d * c d) = z := by
    simpa only [one_mul] using hpow
  have hpcq := primeCoprimeOfLt hp.pos hq hpq
  exact hw.2 (pseudoperfectFreshPrimePowOfCoveredOddCofactor hmpos hpo.pow hg
    (hmp.pow_right a) hm hH hFH hcover hcov hq (hmq.mul_left (hpcq.pow_left a)) hdef hw.1)

/-- A weird two-prime extension of a covered core in this range has
normalized core deficiency at most four. -/
theorem coveredCoreTwoPrimePowerDeficiencyLeFour {m g F H p q a b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpo : Odd p) (hpq : p < q)
    (hmp : m.Coprime p) (hmq : m.Coprime q)
    (hm : m = g * F) (hσm : (∑ d ∈ m.divisors, d) = g * (F + H))
    (hHF : H ≤ F) (hFH : F ≤ 3 * H) (hH : 10 ≤ H)
    (hcover : CoversProperMultiples m g) (hdef : (m * p ^ a).Deficient)
    (hw : (m * p ^ a * q ^ b).Weird) :
    H + 1 < p ∧ F - H ≤ 4 := by
  have hgap := twoPrimePowerWeirdForcesSmallerGap hp hq hpo hpq hmp hmq hm hσm hFH hcover hdef hw
  exact ⟨hgap, smallDeficiencyOfTwoLastGaps hHF hH hgap
    (twoPrimePowerAbundanceDeficiencyBound hp hq hpq hmp hmq hm hσm hw.1)⟩

/-- For a covered 105 core, the cofactor must solve the exact divisor-sum
equation if the two fresh prime powers give a weird completion. -/
theorem covered105TwoPrimePowerUnitEquation {u p q a b : ℕ} (hu : Odd u)
    (hcu : (105 : ℕ).Coprime u)
    (hp : p.Prime) (hq : q.Prime) (hpo : Odd p) (hpq : p < q)
    (hmp : (105 * u).Coprime p) (hmq : (105 * u).Coprime q)
    (hcover : CoversProperMultiples (105 * u) 3)
    (hdef : (105 * u * p ^ a).Deficient) (hw : (105 * u * p ^ a * q ^ b).Weird) :
    let H := 64 * (∑ d ∈ u.divisors, d) - 35 * u
    H + 1 < p ∧ 35 * u = 32 * (∑ d ∈ u.divisors, d) + 1 := by
  let U := ∑ d ∈ u.divisors, d
  let H := 64 * U - 35 * u
  have hupos : 0 < u := by obtain ⟨k, hk⟩ := hu; omega
  have huU : u ≤ U :=
    single_le_sum (fun t _ => Nat.zero_le t) (Nat.mem_divisors_self u hupos.ne')
  have hσ : 35 * u + H = 64 * U := by dsimp [H]; omega
  have hFH : 35 * u ≤ 3 * H := by omega
  have hH : 10 ≤ H := by omega
  have hm : 105 * u = 3 * (35 * u) := by ring
  have hσm : (∑ d ∈ (105 * u).divisors, d) = 3 * (35 * u + H) := by
    rw [hcu.sum_divisors_mul, hσ, show (∑ d ∈ (105 : ℕ).divisors, d) = 192 by decide]
    dsimp [U]
    ring
  have hHF : H < 35 * u := by
    have gh := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := 105 * u * p ^ a)
    have hprov : (∑ d ∈ (105 * u * p ^ a).properDivisors, d) < 105 * u * p ^ a := hdef
    have hlt : (∑ d ∈ (105 * u * p ^ a).divisors, d) < 2 * (105 * u * p ^ a) := by omega
    rw [(hmp.pow_right a).sum_divisors_mul, hσm] at hlt
    have hσp : p ^ a ≤ ∑ d ∈ (p ^ a).divisors, d :=
      single_le_sum (fun t _ => Nat.zero_le t)
        (Nat.mem_divisors_self (p ^ a) (pow_ne_zero a hp.ne_zero))
    have hs : (3 * (35 * u + H)) * (p ^ a) < (3 * (2 * (35 * u))) * (p ^ a) := by
      calc
        _ ≤ (3 * (35 * u + H)) * ∑ d ∈ (p ^ a).divisors, d := Nat.mul_le_mul_left _ hσp
        _ < _ := hlt
        _ = _ := by ring
    have hcancel := Nat.lt_of_mul_lt_mul_right hs
    omega
  obtain ⟨hgap, hsmall⟩ := coveredCoreTwoPrimePowerDeficiencyLeFour hp hq hpo hpq hmp
    hmq hm hσm hHF.le hFH hH hcover hdef hw
  exact ⟨hgap, anchor105UnitEquationOfSmallDeficiency hu hσ hHF hsmall⟩

end OddWeird
