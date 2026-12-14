import Excess

namespace OddWeird

/-- A common divisor of an abundant integer and its divisor sum puts its
positive excess above the same lower bound. Covered excesses give
pseudoperfectness by complementation. -/
theorem pseudoperfectOfCoveredExcessInterval {n e R U D : ℕ} (hn : 0 < n)
    (he : 0 < e) (hexcess : (∑ x ∈ n.divisors, x) = 2 * n + e)
    (hDn : D ∣ n) (hDsum : D ∣ (∑ x ∈ n.divisors, x))
    (hRD : R ≤ D) (heU : e ≤ U)
    (hcover : ∀ x : ℕ, R ≤ x → x ≤ U →
      ∃ s ⊆ n.properDivisors, ∑ d ∈ s, d = x) :
    n.Pseudoperfect := by
  have hDtwice : D ∣ 2 * n := Nat.dvd_mul_left_of_dvd hDn 2
  rw [hexcess] at hDsum
  have hDe := (Nat.dvd_add_iff_right hDtwice).mpr hDsum
  obtain ⟨s, hs, hsum⟩ := hcover e (hRD.trans (Nat.le_of_dvd he hDe)) heU
  exact pseudoperfectOfRepresentedExcess hn hexcess hs hsum

/-- A deficient cofactor leaves at least the whole band size between the
positive excess and the total weight of the proper-band component. -/
theorem excessLeBandUpperOfDeficient {m v e R : ℕ} (hc : m.Coprime v)
    (hv : v.Deficient) (hRm : R ≤ m)
    (hexcess : (∑ x ∈ (m * v).divisors, x) = 2 * (m * v) + e) :
    e ≤ (∑ d ∈ m.properDivisors, d) * (∑ d ∈ v.divisors, d) - R := by
  let S := ∑ d ∈ v.divisors, d
  let T := ∑ d ∈ m.properDivisors, d
  have hdef : S < 2 * v := by
    unfold Nat.Deficient at hv
    dsimp [S]
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self]
    omega
  have hmargin : m * S + m ≤ 2 * (m * v) := calc
    m * S + m = m * (S + 1) := by rw [Nat.mul_add, Nat.mul_one]
    _ ≤ m * (2 * v) := Nat.mul_le_mul_left m (by omega)
    _ = 2 * (m * v) := by ac_rfl
  rw [hc.sum_divisors_mul, Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m)]
    at hexcess
  change (T + m) * S = 2 * (m * v) + e at hexcess
  rw [Nat.add_mul] at hexcess
  change e ≤ T * S - R
  omega

/-- A covered proper-band interval and a sufficiently large common divisor
force the product to be pseudoperfect when its complementary factor is
deficient. -/
theorem pseudoperfectOfDeficientBandAndCommonDivisor {m v e R D : ℕ}
    (hm : 0 < m) (hv : 0 < v) (hc : m.Coprime v) (hdef : v.Deficient)
    (he : 0 < e) (hexcess : (∑ x ∈ (m * v).divisors, x) = 2 * (m * v) + e)
    (hRm : R ≤ m) (hRD : R ≤ D)
    (hDn : D ∣ m * v) (hDsum : D ∣ (∑ x ∈ (m * v).divisors, x))
    (hcover : ∀ x : ℕ, R ≤ x →
        x ≤ (∑ d ∈ m.properDivisors, d) * (∑ d ∈ v.divisors, d) - R →
      ∃ s ⊆ (m * v).properDivisors, ∑ d ∈ s, d = x) :
    (m * v).Pseudoperfect :=
  pseudoperfectOfCoveredExcessInterval (Nat.mul_pos hm hv) he hexcess hDn hDsum
    hRD (excessLeBandUpperOfDeficient hc hdef hRm hexcess) hcover

end OddWeird
