import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Arithmetic identities and the primitive residue obstruction for the fifth quartic. -/

namespace OddWeird

/-- The rational substitution takes the fifth cyclotomic equation to an even quartic. -/
theorem mixedFifthQuarticMobius {p y : ℚ} (hp : p ≠ 1)
    (h : p ^ 4 + p ^ 3 + p ^ 2 + p + 1 = 5 * y ^ 2) :
    let u := (p + 1) / (p - 1)
    let v := 5 * (u - 1) ^ 2 * y
    v ^ 2 = 25 * u ^ 4 + 50 * u ^ 2 + 5 := by
  let u := (p + 1) / (p - 1)
  change (5 * (u - 1) ^ 2 * y) ^ 2 = 25 * u ^ 4 + 50 * u ^ 2 + 5
  have hp₀ : p - 1 ≠ 0 := sub_ne_zero.mpr hp
  have hclear : (u - 1) ^ 4 * (p ^ 4 + p ^ 3 + p ^ 2 + p + 1) =
      5 * u ^ 4 + 10 * u ^ 2 + 1 := by
    dsimp [u]
    field_simp [hp₀]
    ring
  rw [h] at hclear
  linear_combination 5 * hclear

/-- The even quartic maps to the cubic using `X = 25 * u^2` and `Y = 25 * u * v`. -/
theorem mixedFifthQuarticToCubic {R : Type*} [CommRing R] {u v : R}
    (h : v ^ 2 = 25 * u ^ 4 + 50 * u ^ 2 + 5) :
    (25 * u * v) ^ 2 =
      (25 * u ^ 2) * ((25 * u ^ 2) ^ 2 + 50 * (25 * u ^ 2) + 125) := by
  linear_combination 625 * u ^ 2 * h

private def mixedFifthSquareClass {R : Type*} [Ring R] (a b : R) : R :=
  -a ^ 4 + 50 * a ^ 2 * b ^ 2 - 125 * b ^ 4

private theorem mixedFifthSquareClassCast {m : ℕ} {a b w : ℤ}
    (h : w ^ 2 = mixedFifthSquareClass a b) :
    (w : ZMod m) ^ 2 = mixedFifthSquareClass (a : ZMod m) (b : ZMod m) := by
  have hc := congrArg (fun z : ℤ => (z : ZMod m)) h
  simpa only [mixedFifthSquareClass, Int.cast_pow, Int.cast_neg, Int.cast_add,
    Int.cast_mul, Int.cast_sub, Int.cast_ofNat] using hc

/-- The square-class obstruction forces both inputs to be even. -/
theorem mixedFifthSquareClass_forces_even {a b w : ℤ}
    (h : w ^ 2 = -a ^ 4 + 50 * a ^ 2 * b ^ 2 - 125 * b ^ 4) :
    (2 : ℤ) ∣ a ∧ (2 : ℤ) ∣ b := by
  change w ^ 2 = mixedFifthSquareClass a b at h
  have hoddOdd : ∀ i j : ZMod 32,
      mixedFifthSquareClass (2 * i + 1) (2 * j + 1) = 20 := by
    decide
  have hoddEven : ∀ i j : ZMod 8,
      mixedFifthSquareClass (2 * i + 1) (2 * j) = 7 := by decide
  have hevenOdd : ∀ i j : ZMod 8,
      mixedFifthSquareClass (2 * i) (2 * j + 1) = 3 := by decide
  have hno20 : ∀ z : ZMod 32, z ^ 2 ≠ 20 := by decide
  have hno7 : ∀ z : ZMod 8, z ^ 2 ≠ 7 := by decide
  have hno3 : ∀ z : ZMod 8, z ^ 2 ≠ 3 := by decide
  have ha : a % 2 = 0 ∨ a % 2 = 1 := by omega
  have hb : b % 2 = 0 ∨ b % 2 = 1 := by omega
  rcases ha with ha | ha <;> rcases hb with hb | hb
  · exact ⟨by omega, by omega⟩
  · have ha' : a = 2 * (a / 2) := by omega
    have hb' : b = 2 * (b / 2) + 1 := by omega
    have hc := mixedFifthSquareClassCast (m := 8) h
    rw [ha', hb'] at hc
    simp only [Int.cast_add, Int.cast_mul, Int.cast_ofNat, Int.cast_one] at hc
    exact (hno3 _ (hc.trans (hevenOdd _ _))).elim
  · have ha' : a = 2 * (a / 2) + 1 := by omega
    have hb' : b = 2 * (b / 2) := by omega
    have hc := mixedFifthSquareClassCast (m := 8) h
    rw [ha', hb'] at hc
    simp only [Int.cast_add, Int.cast_mul, Int.cast_ofNat, Int.cast_one] at hc
    exact (hno7 _ (hc.trans (hoddEven _ _))).elim
  · have ha' : a = 2 * (a / 2) + 1 := by omega
    have hb' : b = 2 * (b / 2) + 1 := by omega
    have hc := mixedFifthSquareClassCast (m := 32) h
    rw [ha', hb'] at hc
    simp only [Int.cast_add, Int.cast_mul, Int.cast_ofNat, Int.cast_one] at hc
    exact (hno20 _ (hc.trans (hoddOdd _ _))).elim

/-- The homogeneous square-class quartic has no primitive integer solution. -/
theorem mixedFifthPrimitiveSquareClassObstruction {a b w : ℤ} (hg : a.gcd b = 1) :
    w ^ 2 ≠ -a ^ 4 + 50 * a ^ 2 * b ^ 2 - 125 * b ^ 4 := by
  intro h
  obtain ⟨ha, hb⟩ := mixedFifthSquareClass_forces_even h
  have hd := Int.dvd_gcd (c := 2) ha hb
  simpa [hg] using hd

end OddWeird
