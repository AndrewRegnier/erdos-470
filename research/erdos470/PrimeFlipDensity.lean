import DensityReduction
import PrimitiveReduction

namespace OddWeird

/-- Count odd weird numbers for which every prescribed multiplier yields
a pseudoperfect number. -/
noncomputable def countWithPseudoperfectMultiples (K : Finset ℕ) (x : ℕ) : ℕ :=
  countWith (fun n => ∀ k ∈ K, (n * k).Pseudoperfect) x

/-- Simultaneous pseudoperfect extensions persist on the density-producing
multiples of any odd weird base with those extensions. -/
theorem countWithPseudoperfectMultiplesLower {K : Finset ℕ} {w : ℕ}
    (hw : w.Weird) (ho : Odd w) (hf : ∀ k ∈ K, (w * k).Pseudoperfect) (x : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    x < (16 * w * s) * countWithPseudoperfectMultiples K x + w * (16 * s ^ 2).factorial := by
  apply countWithLowerWithAdditiveError hw ho
  intro m hm k hk
  simpa only [mul_right_comm w k m] using scalePseudoperfect (hf k hk) hm

/-- A zero lower-density bound for one prescribed family of simultaneous
pseudoperfect extensions precludes an odd weird number with all those extensions. -/
theorem noPrescribedPrimeCrossingOfSmallCounts {K : Finset ℕ}
    (hupper : ∀ c B : ℕ, 0 < c → ∃ x > B, c * countWithPseudoperfectMultiples K x < x) :
    ¬ ∃ w : ℕ, w.Weird ∧ Odd w ∧ ∀ k ∈ K, (w * k).Pseudoperfect := by
  rintro ⟨w, hw, ho, hf⟩
  let s := ∑ d ∈ w.divisors, d
  let C := 16 * w * s
  let A := w * (16 * s ^ 2).factorial
  have hws : w ≤ s := Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _)
    (Nat.mem_divisors_self _ hw.1.pos.ne')
  have hC : 0 < C := Nat.mul_pos (Nat.mul_pos (by decide) hw.1.pos) (hw.1.pos.trans_le hws)
  obtain ⟨x, hx, hsmall⟩ := hupper (2 * C) (2 * A) (by positivity)
  have hlo := countWithPseudoperfectMultiplesLower hw ho hf x
  change x < C * countWithPseudoperfectMultiples K x + A at hlo
  rw [mul_assoc] at hsmall
  omega

end OddWeird
