import PrimitiveReduction
import ProperPowerCoverage
import Mathlib.Data.Nat.Factorization.Basic

namespace OddWeird

open Finset

/-- A base has a gap at a multiple of the gcd of the base and its divisor sum. -/
def HasProperGcdStrideGap (m : ℕ) : Prop :=
  let g := m.gcd (∑ d ∈ m.divisors, d)
  ∃ i, g * i ≤ ∑ d ∈ m.properDivisors, d ∧
    ¬ AttainedSum m.properDivisors (g * i)

/-- Every full prime-power deletion from a primitive weird number leaves
a deficient base with a missing gcd-stride sum. -/
theorem primitiveWeirdPrimePowerDeletionGap {n : ℕ} (hw : n.Weird)
    (hprimitive : ∀ d ∈ n.properDivisors, d.Deficient)
    {p : ℕ} (hp : p.Prime) (hpn : p ∣ n) :
    let m := ordCompl[p] n
    m.Deficient ∧ HasProperGcdStrideGap m := by
  let m := ordCompl[p] n
  let a := n.factorization p
  have hn := hw.1.pos
  have hm : 0 < m := Nat.ordCompl_pos p hn.ne'
  have ha : 1 ≤ a := (hp.dvd_iff_one_le_factorization hn.ne').mp hpn
  have hP : 1 < p ^ a := one_lt_pow₀ hp.one_lt (by omega : a ≠ 0)
  have heq : m * p ^ a = n := by
    rw [mul_comm]
    exact Nat.ordProj_mul_ordCompl_eq_self n p
  have hmlt : m < n := by
    rw [← heq]
    simpa only [mul_one] using Nat.mul_lt_mul_of_pos_left hP hm
  have hdef := hprimitive m (Nat.mem_properDivisors.mpr ⟨Nat.ordCompl_dvd n p, hmlt⟩)
  exact ⟨hdef, missingProperMultipleOfWeirdFreshPrimePow hp (Nat.coprime_ordCompl hp hn.ne').symm
    hdef (heq ▸ hw)⟩

/-- A least odd weird candidate simultaneously satisfies the deletion-gap
criterion at every prime in its support. -/
theorem leastOddWeirdPrimePowerDeletionGaps {n : ℕ} (hn : n.Weird ∧ Odd n)
    (hleast : ∀ k < n, ¬ (k.Weird ∧ Odd k)) :
    ∀ p : ℕ, p.Prime → p ∣ n →
      let m := ordCompl[p] n
      m.Deficient ∧ HasProperGcdStrideGap m := by
  intro p hp hpn
  exact primitiveWeirdPrimePowerDeletionGap hn.1
    (fun _ hd => deficientDivisorsOfLeast hn hleast hd) hp hpn

/-- The existence question is equivalent to finding an odd primitive
abundant number whose target sum is missing and whose prime-power deletions
all have gcd-stride gaps. -/
theorem oddWeirdIffPrimitiveCarryGaps :
    (∃ n : ℕ, n.Weird ∧ Odd n) ↔
    ∃ n : ℕ, Odd n ∧ n.Abundant ∧
      (∀ d ∈ n.properDivisors, d.Deficient) ∧
      (¬ AttainedSum n.properDivisors n) ∧
      (∀ p : ℕ, p.Prime → p ∣ n → HasProperGcdStrideGap (ordCompl[p] n)) := by
  constructor
  · intro h
    obtain ⟨n, hw, ho, hprimitive⟩ := primitiveReduction.mp h
    refine ⟨n, ho, hw.1, hprimitive, fun hs => hw.2 ⟨hw.1.pos, hs⟩, ?_⟩
    intro p hp hpn
    exact (primitiveWeirdPrimePowerDeletionGap hw hprimitive hp hpn).2
  · rintro ⟨n, ho, hab, _, hmissing, _⟩
    exact ⟨n, ⟨hab, fun h => hmissing h.2⟩, ho⟩

end OddWeird
