import CoveredCoreExclusion
import UnitPrefixDeficiency

namespace OddWeird

open Finset

/-- When the normalized core has `F ≤ 2 * H`, a weird completion with
the two deficient cofactors has unit normalized prefix deficiency. -/
theorem unitDeficiencyOfCoveredCoreCompletion {f u q b g F H : ℕ}
    (hf : 0 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * F) (hσf : (∑ t ∈ f.divisors, t) = g * (F + H))
    (hFH : F ≤ 2 * H) (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hcofactor : (u * q ^ (b + 1)).Deficient) (hprev : (f * u * q ^ b).Deficient)
    (hw : (f * u * q ^ (b + 1)).Weird) :
    normalizedCoveredCoreDeficiency F H u q b = 1 ∧
      (F + H) * (∑ d ∈ (u * q ^ b).divisors, d) + 1 = 2 * F * (u * q ^ b) := by
  let t := u * q ^ b
  let S := (F + H) * ∑ d ∈ t.divisors, d
  let T := 2 * F * t
  let D := normalizedCoveredCoreDeficiency F H u q b
  have hD : D = T - S := by
    dsimp only [D, normalizedCoveredCoreDeficiency, S, T, t]
    rw [(huq.pow_right b).sum_divisors_mul, Nat.sum_divisors_prime_pow hq]
    rw [← Nat.mul_assoc (F + H), Nat.mul_assoc (2 * F)]
  have hfc : f.Coprime t := hfu.mul_right (hfq.pow_right b)
  have hσ : (∑ d ∈ (f * t).divisors, d) = g * S := by
    rw [hfc.sum_divisors_mul, hσf, mul_assoc]
  have hn : 2 * (f * t) = g * T := by
    dsimp only [T]
    rw [hF]
    ring
  have hproper : (∑ d ∈ (f * t).properDivisors, d) < f * t := by
    simpa only [Nat.Deficient, t, Nat.mul_assoc] using hprev
  have hsum := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := f * t)
  have hlt : S < T := by
    apply Nat.lt_of_mul_lt_mul_left (a := g)
    rw [← hσ, ← hn, hsum]
    omega
  have hDpos : 0 < D := by rw [hD]; omega
  have hDsmall : D < 2 := by
    by_contra! hlarge
    have hfit : F ≤ D * H := hFH.trans (Nat.mul_le_mul_right H hlarge)
    exact hw.2 (pseudoperfectOfCoveredCoreDeficiency hf hq hfu hfq huq hF hσf
      hfit hbase hcover hcofactor hprev hw.1)
  have hDOne : D = 1 := by omega
  refine ⟨hDOne, ?_⟩
  change S + 1 = T
  have hEq := Nat.add_sub_of_le hlt.le
  rw [← hD, hDOne] at hEq
  exact hEq

/-- An odd prefix cofactor is a square with the same root satisfying the
normalized congruence at every divisor of the normalized core divisor sum. -/
theorem coveredCorePrefixSquareCongruences {f u q b g F H : ℕ}
    (hf : 0 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * F) (hσf : (∑ t ∈ f.divisors, t) = g * (F + H))
    (hFH : F ≤ 2 * H) (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hcofactor : (u * q ^ (b + 1)).Deficient) (hprev : (f * u * q ^ b).Deficient)
    (hw : (f * u * q ^ (b + 1)).Weird) (hodd : Odd (u * q ^ b)) :
    normalizedCoveredCoreDeficiency F H u q b = 1 ∧
      ∃ x : ℕ, u * q ^ b = x ^ 2 ∧
        ∀ k : ℕ, k ∣ F + H → (2 * (F : ZMod k)) * (x : ZMod k)^2 = 1 := by
  obtain ⟨hD, heq⟩ := unitDeficiencyOfCoveredCoreCompletion hf hq hfu hfq huq hF hσf hFH
    hbase hcover hcofactor hprev hw
  obtain ⟨x, hx, _⟩ := unitPrefixSquareCongruence hodd (dvd_refl (F + H)) heq
  refine ⟨hD, x, by simpa only [pow_two] using hx, ?_⟩
  intro k hk
  obtain ⟨y, hy, hc⟩ := unitPrefixSquareCongruence hodd hk heq
  have hxy : x = y := (mul_self_inj (Nat.zero_le _) (Nat.zero_le _)).mp (hx.symm.trans hy)
  exact hxy.symm ▸ hc

/-- The normalized core parameters of `195 ^ 2` rule out a completion
with the stated coverage and deficiency hypotheses. -/
theorem noWeirdOfCoveredCore195Square {f u q b g : ℕ}
    (hf : 0 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * 975) (hσf : (∑ t ∈ f.divisors, t) = g * 1891)
    (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ 916 * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ 916) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hcofactor : (u * q ^ (b + 1)).Deficient) (hprev : (f * u * q ^ b).Deficient)
    (hodd : Odd (u * q ^ b)) :
    ¬ (f * u * q ^ (b + 1)).Weird := by
  intro hw
  have h := unitDeficiencyOfCoveredCoreCompletion (H := 916) hf hq hfu hfq huq hF hσf
    (by decide) hbase hcover hcofactor hprev hw
  exact noUnitPrefix195Square hodd h.2

end OddWeird
