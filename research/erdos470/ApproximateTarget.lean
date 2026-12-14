import MultiplierGap
import Multipliers

namespace OddWeird

/-- An odd-abundance theorem allowing an arbitrarily small relative
overshoot at large integers already decides the exact global target. -/
theorem noOddWeirdIffApproximateFromAbove :
    (¬ ∃ w : ℕ, w.Weird ∧ Odd w) ↔
    ∀ c : ℕ, 0 < c → ∃ H : ℕ, ∀ n : ℕ, H < n → Odd n → n.Abundant →
      ∃ t ⊆ n.properDivisors,
        n ≤ ∑ d ∈ t, d ∧ c*((∑ d ∈ t, d)-n) < n := by
  constructor
  · intro h c hc
    refine ⟨0, ?_⟩
    intro n hn ho ha
    have hp : n.Pseudoperfect := by
      by_contra hh
      exact h ⟨n, ⟨ha, hh⟩, ho⟩
    obtain ⟨_,t,ht,he⟩ := hp
    exact ⟨t,ht,he.ge,by simpa [he] using hn⟩
  · intro h
    rintro ⟨w, hw, how⟩
    have hwpos : 0 < w := Nat.pos_of_ne_zero (fun hz => Nat.not_weird_zero (hz ▸ hw))
    obtain ⟨H,hH⟩ := h w hwpos
    let s := ∑ d ∈ w.divisors, d
    obtain ⟨p,hbig,hp⟩ := Nat.exists_infinite_primes (H+w+s+3)
    have hc := (hp.coprime_iff_not_dvd.mpr
      (fun hd => (Nat.le_of_dvd hwpos hd).not_gt (by omega))).symm
    have hsmall : s * (∑ d ∈ p.properDivisors, d) < p := by
      rw [Nat.sum_properDivisors_eq_one_iff_prime.mpr hp, Nat.mul_one]
      omega
    have hy := weirdMultiply hw hp.pos hc hsmall
    have hsize := Nat.mul_le_mul_right p (show 1 ≤ w by omega)
    simp only [Nat.one_mul] at hsize
    obtain ⟨t,ht,hl,hu⟩ := hH (w*p) (by omega)
      (how.mul (hp.odd_of_ne_two (by omega))) hy.1
    have hne : (∑ d ∈ t,d) ≠ w*p := fun he =>
      hy.2 ⟨Nat.mul_pos hwpos hp.pos,t,ht,he⟩
    have hm := multiplierGapAbove hw hc hsmall t ht rfl (by omega : w*p < ∑ d ∈ t,d)
    have hdiff : p ≤ (∑ d ∈ t,d) - w*p := by omega
    exact hu.not_ge (Nat.mul_le_mul_left w hdiff)

end OddWeird
