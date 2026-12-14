import CarryLayers
import DivisorLayerDigits

namespace OddWeird

open Finset

/-- All sums of distinct elements of `D`, with duplicates discarded. -/
def subsetSumDigits (D : Finset ℕ) : Finset ℕ :=
  D.powerset.image (fun S => ∑ d ∈ S, d)

@[simp] theorem memSubsetSumDigits {D : Finset ℕ} {x : ℕ} :
    x ∈ subsetSumDigits D ↔ AttainedSum D x := by
  simp only [subsetSumDigits, mem_image, mem_powerset, AttainedSum]

theorem zeroMemSubsetSumDigits (D : Finset ℕ) : 0 ∈ subsetSumDigits D :=
  memSubsetSumDigits.mpr ⟨∅, empty_subset _, sum_empty⟩

theorem subsetSumDigitLeSum {D : Finset ℕ} {x : ℕ} (hx : x ∈ subsetSumDigits D) :
    x ≤ ∑ d ∈ D, d := by
  obtain ⟨S, hS, rfl⟩ := memSubsetSumDigits.mp hx
  exact sum_le_sum_of_subset hS

/-- Separate the coefficient of the lowest power of the radix. -/
theorem radixLayerSumConsIff {A : Finset ℕ} {p a z : ℕ} :
    RadixLayerSum A p (a + 1) z ↔
      ∃ d y, d ∈ A ∧ RadixLayerSum A p a y ∧ z = d + p * y := by
  constructor
  · induction a generalizing z with
    | zero =>
      intro h
      cases h with
      | next hlow hd =>
        cases hlow
        exact ⟨_, 0, hd, RadixLayerSum.zero, by simp⟩
    | succ a ih =>
      intro h
      cases h with
      | @next _ x d hlow hd =>
        obtain ⟨low, y, hlowDigit, hy, rfl⟩ := ih hlow
        refine ⟨low, _, hlowDigit, RadixLayerSum.next hy hd, ?_⟩
        rw [pow_succ]
        ring
  · rintro ⟨d, y, hd, hy, rfl⟩
    induction hy with
    | zero => simpa using RadixLayerSum.next (RadixLayerSum.zero (A := A) (q := p)) hd
    | @next a y e _ he ih =>
      have h := RadixLayerSum.next ih he
      rw [show d + p * (y + e * p ^ a) = (d + p * y) + e * p ^ (a + 1) by
        rw [pow_succ]
        ring]
      exact h

/-- The lower `a` layers use all divisors of `m`. The coefficient of
`p ^ a` uses only proper divisors of `m`. -/
theorem attainedProperDivisorSumIffLayers {m p : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hpm : ¬ p ∣ m) (a z : ℕ) :
    AttainedSum (m * p ^ a).properDivisors z ↔
      ∃ y t, RadixLayerSum (subsetSumDigits m.divisors) p a y ∧
        AttainedSum m.properDivisors t ∧ z = y + t * p ^ a := by
  induction a generalizing z with
  | zero =>
    simp only [pow_zero, mul_one]
    constructor
    · intro h
      exact ⟨0, z, RadixLayerSum.zero, h, by simp⟩
    · rintro ⟨y, t, hy, ht, rfl⟩
      cases hy
      simpa using ht
  | succ a ih =>
    rw [attainedProperDivisorSumMulPrimePowSucc hm hp hpm a z]
    constructor
    · rintro ⟨d, u, hd, hu, rfl⟩
      obtain ⟨y, t, hy, ht, rfl⟩ := (ih u).mp hu
      have hlow := (radixLayerSumConsIff (a := a)).mpr
        ⟨d, y, memSubsetSumDigits.mpr hd, hy, rfl⟩
      refine ⟨d + p * y, t, hlow, ht, ?_⟩
      rw [pow_succ]
      ring
    · rintro ⟨y, t, hy, ht, rfl⟩
      obtain ⟨d, u, hd, hu, rfl⟩ := radixLayerSumConsIff.mp hy
      refine ⟨d, u + t * p ^ a, memSubsetSumDigits.mp hd,
        (ih _).mpr ⟨u, t, hu, ht, rfl⟩, ?_⟩
      rw [pow_succ]
      ring

/-- A prime-power extension is pseudoperfect precisely when a reachable
carry can be completed by a sum of distinct proper divisors of the base. -/
theorem pseudoperfectIffCarry {m p : ℕ} (hm : 0 < m) (hp : p.Prime) (hpm : ¬ p ∣ m)
    (a : ℕ) :
    (m * p ^ a).Pseudoperfect ↔
      ∃ c t, RadixCarry (subsetSumDigits m.divisors) p a c ∧
        AttainedSum m.properDivisors t ∧ c + t = m := by
  have hpow : 0 < p ^ a := pow_pos hp.pos _
  change (0 < m * p ^ a ∧ AttainedSum (m * p ^ a).properDivisors (m * p ^ a)) ↔ _
  rw [and_iff_right (Nat.mul_pos hm hpow), attainedProperDivisorSumIffLayers hm hp hpm]
  constructor
  · rintro ⟨y, t, hy, ht, heq⟩
    have htm : t ≤ m := Nat.le_of_mul_le_mul_right (by omega) hpow
    have hcomp : m - t + t = m := Nat.sub_add_cancel htm
    have hcompMul := congrArg (· * p ^ a) hcomp
    rw [Nat.add_mul] at hcompMul
    have hy' : y = (m - t) * p ^ a := by omega
    exact ⟨m - t, t, hy.toCarry hp.pos hy', ht, hcomp⟩
  · rintro ⟨c, t, hc, ht, heq⟩
    exact ⟨c * p ^ a, t, hc.toLayerSum, ht, by rw [← Nat.add_mul, heq]⟩

/-- Pseudoperfectness along the prime-power extension stabilizes once the
exponent reaches the bound on the reachable carry values. -/
theorem pseudoperfectMulPrimePowStabilizes {m p : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hpm : ¬ p ∣ m) {a : ℕ} (ha : (∑ d ∈ m.divisors, d) / (p - 1) ≤ a) :
    let B := (∑ d ∈ m.divisors, d) / (p - 1)
    (m * p ^ a).Pseudoperfect ↔ (m * p ^ B).Pseudoperfect := by
  dsimp only
  rw [pseudoperfectIffCarry hm hp hpm, pseudoperfectIffCarry hm hp hpm]
  have hcarry (c : ℕ) := radixCarrySaturates hp.two_le (zeroMemSubsetSumDigits m.divisors)
    (fun _ hd => subsetSumDigitLeSum hd) ha (c := c)
  simp only [hcarry]

end OddWeird
