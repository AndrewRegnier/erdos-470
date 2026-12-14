import PrimePowerCarry

namespace OddWeird

/-- Carries below the upper boundary are all reachable when each has a
smaller predecessor. Only that predecessor and one allowed digit are used. -/
theorem radixCarryOfSmallerPredecessors {A : Finset ℕ} {p B c L : ℕ}
    (hc : c ≤ B) (hseed : ∀ t ≤ L, ∃ a ≤ t + L, RadixCarry A p a t)
    (hstep : ∀ t, L < t → t ≤ B → ∃ b d, b < t ∧ d ∈ A ∧ b + d = p * t) :
    ∃ a ≤ c + L, RadixCarry A p a c := by
  induction c using Nat.strong_induction_on with
  | h c ih =>
    by_cases hz : c ≤ L
    · exact hseed c hz
    · obtain ⟨b, d, hbc, hd, he⟩ := hstep c (Nat.lt_of_not_ge hz) hc
      obtain ⟨a, ha, hb⟩ := ih b hbc (hbc.le.trans hc)
      exact ⟨a + 1, by omega, .next hb hd he⟩

/-- Any missing carry forces a missing interval of digits at some positive
carry no larger than itself. This captures strict descent independently of
how the divisor digits are constructed. -/
theorem missingDigitIntervalOfMissingCarry {A : Finset ℕ} {p c : ℕ}
    (hp : 1 ≤ p) (hc : ∀ a, ¬ RadixCarry A p a c) :
    ∃ t, 0 < t ∧ t ≤ c ∧ ∀ d ∈ A, d ≤ (p - 1) * t ∨ p * t < d := by
  by_contra! h
  have hstep (t : ℕ) (ht : 0 < t) (htc : t ≤ c) :
      ∃ b d, b < t ∧ d ∈ A ∧ b + d = p * t := by
    obtain ⟨d, hd, hlo, hhi⟩ := h t ht htc
    have he : (p - 1) * t + t = p * t := by
      conv_lhs => arg 2; rw [← Nat.one_mul t]
      rw [← Nat.add_mul, Nat.sub_add_cancel hp]
    exact ⟨p * t - d, d, by omega, hd, by omega⟩
  have hseed (t : ℕ) (ht : t ≤ 0) : ∃ a ≤ t + 0, RadixCarry A p a t := by
    have : t = 0 := by omega
    subst t
    exact ⟨0, by simp, .zero⟩
  obtain ⟨a, _, ha⟩ := radixCarryOfSmallerPredecessors (le_refl c) hseed hstep
  exact hc a ha

/-- If the full strict carry interval is reachable, a deficient cofactor whose
limiting prime-power extension is abundant has a finite pseudoperfect completion. -/
theorem pseudoperfectPrimePowerOfStrictCarryCoverage {m p : ℕ}
    (hm : 0 < m) (hp : p.Prime) (hpm : ¬ p ∣ m) (hdef : m.Deficient)
    (hlim : 2 * m * (p - 1) < p * ∑ d ∈ m.divisors, d)
    (hcover : ∀ c, c * (p - 1) < ∑ d ∈ m.divisors, d →
      ∃ a, RadixCarry (subsetSumDigits m.divisors) p a c) :
    ∃ a, (m * p ^ a).Pseudoperfect := by
  let t := ∑ d ∈ m.properDivisors, d
  let c := m - t
  have ht : t < m := hdef
  have hct : c + t = m := Nat.sub_add_cancel ht.le
  have hs : (∑ d ∈ m.divisors, d) = t + m :=
    Nat.sum_divisors_eq_sum_properDivisors_add_self
  have hc : c * (p - 1) < ∑ d ∈ m.divisors, d := by
    rw [hs] at hlim ⊢
    have hx : (c + (t + m)) * (p - 1) = 2 * m * (p - 1) := by
      congr 1
      omega
    have hy : p * (t + m) = (t + m) * (p - 1) + (t + m) := by
      conv_rhs => arg 2; rw [← Nat.mul_one (t + m)]
      rw [← Nat.mul_add, Nat.sub_add_cancel hp.one_lt.le, mul_comm]
    rw [Nat.add_mul] at hx
    omega
  obtain ⟨a, ha⟩ := hcover c hc
  exact ⟨a, (pseudoperfectIffCarry hm hp hpm a).mpr
    ⟨c, t, ha, ⟨m.properDivisors, Finset.Subset.rfl, rfl⟩, hct⟩⟩

end OddWeird
