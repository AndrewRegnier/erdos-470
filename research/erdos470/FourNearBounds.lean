import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace OddWeird

/-- The four flags indicate exponents at least two at offsets `-2, 2, 4, 8`.
A false flag indicates exponent one. -/
structure FourNearProfile where
  minusTwo : Bool
  plusTwo : Bool
  plusFour : Bool
  plusEight : Bool

namespace FourNearProfile

private def fourFactors (a : FourNearProfile) (x : ℤ) (f : Bool → ℤ → ℤ) : ℤ :=
  f a.minusTwo (x - 2) * f a.plusTwo (x + 2) *
    f a.plusFour (x + 4) * f a.plusEight (x + 8)

/-- The numerator from using the least exponent in each exponent class. -/
def lowNum (a : FourNearProfile) (x : ℤ) : ℤ :=
  a.fourFactors x (fun high p => if high then p ^ 2 + p + 1 else p + 1)

/-- The denominator from using the least exponent in each exponent class. -/
def lowDen (a : FourNearProfile) (x : ℤ) : ℤ :=
  a.fourFactors x (fun high p => if high then p ^ 2 else p)

/-- The numerator using the geometric series limit for exponents at least two. -/
def highNum (a : FourNearProfile) (x : ℤ) : ℤ :=
  a.fourFactors x (fun high p => if high then p else p + 1)

/-- The denominator using the geometric series limit for exponents at least two. -/
def highDen (a : FourNearProfile) (x : ℤ) : ℤ :=
  a.fourFactors x (fun high p => if high then p - 1 else p)

private def cutoff (a : FourNearProfile) : ℤ :=
  match a.minusTwo.toNat + a.plusTwo.toNat + a.plusFour.toNat + a.plusEight.toNat with
  | 0 => -16
  | 1 => -15
  | 4 => -13
  | _ => -14

private theorem boundarySigns (a : FourNearProfile) (t : ℤ) (ht : 0 ≤ t) :
    let x := 256 + t
    let m4 := 3 * x - a.cutoff
    0 ≤ m4 * a.highDen x - (m4 - 12) * a.highNum x ∧
    0 < 2 * ((m4 - 11) * a.lowNum x - (m4 + 1) * a.lowDen x) - (m4 + 1 + 4 * x) ∧
    0 ≤ a.highNum x - a.highDen x ∧
    0 ≤ 2 * (a.lowNum x - a.lowDen x) - 1 := by
  rcases a with ⟨a, b, c, d⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    norm_num [cutoff, highDen, highNum, lowDen, lowNum, fourFactors, Bool.toNat] <;>
    (repeat' apply And.intro) <;>
    (first | rw [← sub_nonneg] | rw [← sub_pos]) <;> ring_nf <;> positivity

/-- For every integral center at least 256 and every integral core parameter
`m4` (four times the core size), the upper ratio gives nonpositive excess or
the lower ratio gives excess strictly greater than the core size plus the
center. The factors in each ratio are indexed by the four exponent classes. -/
theorem excessBounds (a : FourNearProfile) {x : ℤ} (hx : 256 ≤ x) (m4 : ℤ) :
    (m4 - 12) * a.highNum x ≤ m4 * a.highDen x ∨
    m4 + 4 * x < 2 * ((m4 - 12) * a.lowNum x - m4 * a.lowDen x) := by
  have ht : 0 ≤ x - 256 := sub_nonneg.mpr hx
  have hcenter : 256 + (x - 256) = x := by omega
  let pivot := 3 * x - a.cutoff
  have h := a.boundarySigns (x - 256) ht
  dsimp only at h
  rw [hcenter] at h
  change 0 ≤ pivot * a.highDen x - (pivot - 12) * a.highNum x ∧
    0 < 2 * ((pivot - 11) * a.lowNum x - (pivot + 1) * a.lowDen x) -
      (pivot + 1 + 4 * x) ∧
    0 ≤ a.highNum x - a.highDen x ∧
    0 ≤ 2 * (a.lowNum x - a.lowDen x) - 1 at h
  obtain ⟨hupper, hlower, huSlope, hlSlope⟩ := h
  by_cases hm : m4 ≤ pivot
  · left
    have hmonotone := mul_nonneg (sub_nonneg.mpr hm) huSlope
    nlinarith only [hupper, hmonotone]
  · right
    have hstep : pivot + 1 ≤ m4 := by omega
    have hmonotone := mul_nonneg (sub_nonneg.mpr hstep) hlSlope
    nlinarith only [hlower, hmonotone]

set_option maxRecDepth 4096 in
private theorem smallCenterCandidates :
    ∀ x : Fin 256, 15 ≤ x.val → (x.val - 2).Prime → (x.val + 2).Prime →
      (x.val + 4).Prime → (x.val + 8).Prime →
      x.val = 15 ∨ x.val = 39 ∨ x.val = 99 ∨ x.val = 105 ∨ x.val = 225 := by decide

set_option maxRecDepth 4096 in
private theorem smallEnvelopeCertificate (x : ℕ)
    (hx : x = 15 ∨ x = 39 ∨ x = 99 ∨ x = 105 ∨ x = 225) :
    ∀ m : Fin x, 9 ≤ m.val → m.val % 2 = 1 → 4 < x - m.val → 4 ∣ x - m.val →
      ∀ a b c d : Bool,
        let profile : FourNearProfile := ⟨a, b, c, d⟩
        let m4 : ℤ := 4 * m.val
        let x : ℤ := x
        (m4 - 12) * profile.highNum x ≤ m4 * profile.highDen x ∨
        m4 + 4 * x < 2 * ((m4 - 12) * profile.lowNum x - m4 * profile.lowDen x) := by
  rcases hx with rfl | rfl | rfl | rfl | rfl <;> decide

/-- The excess bounds for centers 15 through 255 with all four near primes,
an odd core of size at least nine, and a shift of more than four divisible by four. -/
theorem excessBoundsSmall (a : FourNearProfile) {m x : ℕ} (hm : 9 ≤ m) (ho : Odd m)
    (hx : 15 ≤ x) (hxs : x < 256) (hgap : 4 < x - m) (hdvd : 4 ∣ x - m)
    (hp₁ : (x - 2).Prime) (hp₂ : (x + 2).Prime) (hp₃ : (x + 4).Prime)
    (hp₄ : (x + 8).Prime) :
    let m4 : ℤ := 4 * m
    let x : ℤ := x
    (m4 - 12) * a.highNum x ≤ m4 * a.highDen x ∨
    m4 + 4 * x < 2 * ((m4 - 12) * a.lowNum x - m4 * a.lowDen x) := by
  have hc := smallCenterCandidates ⟨x, hxs⟩ hx hp₁ hp₂ hp₃ hp₄
  exact smallEnvelopeCertificate x hc ⟨m, by omega⟩ hm (Nat.odd_iff.mp ho) hgap hdvd
    a.minusTwo a.plusTwo a.plusFour a.plusEight

end FourNearProfile

end OddWeird
