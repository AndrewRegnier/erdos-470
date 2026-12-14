import CofactorCoverage
import ProperPowerCoverage

namespace OddWeird

open Finset

/-- Adding weights no larger than the initial interval length preserves
coverage up to the total of the selected weight set and the initial interval. -/
private theorem fullIntervalWithOptionalWeights {B : ℕ} {D : Finset ℕ} {w : ℕ → ℕ}
    (hfit : ∀ d ∈ D, w d ≤ B + 1) {z : ℕ} (hz : z ≤ B + ∑ d ∈ D, w d) :
    ∃ i ≤ B, ∃ S ⊆ D, z = i + ∑ d ∈ S, w d := by
  induction D using Finset.induction_on generalizing z with
  | empty => exact ⟨z, by simpa using hz, ∅, empty_subset _, by simp⟩
  | insert d D hd ih =>
    have hfitD : ∀ e ∈ D, w e ≤ B + 1 := fun e he => hfit e (mem_insert_of_mem he)
    by_cases hsmall : z ≤ B + ∑ e ∈ D, w e
    · obtain ⟨i, hi, S, hS, he⟩ := ih hfitD hsmall
      exact ⟨i, hi, S, hS.trans (subset_insert _ _), he⟩
    · have hdle := hfit d (mem_insert_self _ _)
      have hwz : w d ≤ z := by omega
      have hrem : z - w d ≤ B + ∑ e ∈ D, w e := by rw [sum_insert hd] at hz; omega
      obtain ⟨i, hi, S, hS, he⟩ := ih hfitD hrem
      refine ⟨i, hi, insert d S, insert_subset_insert _ hS, ?_⟩
      rw [sum_insert (fun hdS => hd (hS hdS))]
      omega

/-- Proper-divisor coverage on a common stride persists when a coprime
cofactor has full bounded-digit coverage and its optional weights fit. -/
theorem coversProperMultiplesMulCofactor {f u g F H : ℕ}
    (hf : 0 < f) (hu : 0 < u) (hg : 0 < g) (hfu : f.Coprime u)
    (hF : f = g * F) (hH : (∑ t ∈ f.properDivisors, t) = g * H)
    (hbase : CoversProperMultiples f g)
    (hdigits : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hfit : ∀ d ∈ u.properDivisors, F * d ≤ H * (∑ t ∈ u.divisors, t) + 1) :
    CoversProperMultiples (f * u) g := by
  classical
  let B := H * ∑ t ∈ u.divisors, t
  have htotal : (∑ t ∈ (f * u).properDivisors, t) =
      g * (B + ∑ d ∈ u.properDivisors, F * d) := by
    have hσf : (∑ t ∈ f.divisors, t) = g * H + g * F := by
      rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, hH, hF]
    have hσ := hfu.sum_divisors_mul
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self (n := f * u), hσf] at hσ
    rw [← mul_sum]
    dsimp only [B]
    have huSum := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := u)
    rw [huSum] at hσ ⊢
    have hshape : (g * H + g * F) * ((∑ t ∈ u.properDivisors, t) + u) =
        g * (H * ((∑ t ∈ u.properDivisors, t) + u) + F * ∑ t ∈ u.properDivisors, t) +
          f * u := by
      rw [hF]
      ring
    rw [hshape] at hσ
    omega
  intro z hz
  rw [htotal] at hz
  have hz' := Nat.le_of_mul_le_mul_left hz hg
  obtain ⟨i, hi, S, hS, he⟩ := fullIntervalWithOptionalWeights hfit hz'
  obtain ⟨c, hc, hcsum⟩ := hdigits i hi
  have hex (d : ℕ) (hd : d ∈ u.divisors) :
      ∃ T ⊆ f.properDivisors, ∑ t ∈ T, t = g * c d :=
    hbase (c d) (hH.symm ▸ Nat.mul_le_mul_left g (hc d hd))
  let T (d : ℕ) : Finset ℕ := if hd : d ∈ u.divisors then (hex d hd).choose else ∅
  have hT (d : ℕ) (hd : d ∈ u.divisors) :
      T d ⊆ f.properDivisors ∧ (∑ t ∈ T d, t) = g * c d := by
    simpa only [T, dif_pos hd] using (hex d hd).choose_spec
  have hfT (d : ℕ) (hd : d ∈ u.divisors) : f ∉ T d :=
    fun h => Nat.self_notMem_properDivisors ((hT d hd).1 h)
  let W (d : ℕ) : Finset ℕ := if d ∈ S then insert f (T d) else T d
  have hW (d : ℕ) (hd : d ∈ u.divisors) : W d ⊆ f.divisors := by
    have hs := (hT d hd).1.trans Nat.properDivisors_subset_divisors
    by_cases hdS : d ∈ S
    · simpa only [W, if_pos hdS] using insert_subset (Nat.mem_divisors_self f hf.ne') hs
    · simpa only [W, if_neg hdS] using hs
  have huS : u ∉ S := fun h => Nat.self_notMem_properDivisors (hS h)
  have hWu : f ∉ W u := by
    simpa only [W, if_neg huS] using hfT u (Nat.mem_divisors_self u hu.ne')
  have hval (d : ℕ) (hd : d ∈ u.divisors) :
      d * (∑ t ∈ W d, t) = g * (d * c d) + if d ∈ S then g * (F * d) else 0 := by
    by_cases hdS : d ∈ S
    · rw [show W d = insert f (T d) from if_pos hdS, if_pos hdS, sum_insert (hfT d hd),
        (hT d hd).2, hF]
      ring
    · rw [show W d = T d from if_neg hdS, if_neg hdS, (hT d hd).2, Nat.add_zero]
      ring
  have hsum : (∑ d ∈ u.divisors, d * ∑ t ∈ W d, t) = g * z := by
    rw [sum_congr rfl hval, sum_add_distrib, ← mul_sum, hcsum, ← sum_filter]
    have hfilter : u.divisors.filter (· ∈ S) = S := by
      ext d
      exact ⟨fun h => (mem_filter.mp h).2,
        fun h => mem_filter.mpr ⟨Nat.properDivisors_subset_divisors (hS h), h⟩⟩
    rw [hfilter, ← mul_sum, he, Nat.mul_add]
  exact hsum ▸ attainedCoprimeDivisorLayers hf hu hfu W hW hWu

/-- For an odd cofactor, the quotient by any proper divisor is at
least three. This ensures the optional weights fit when `F ≤ 3 * H`. -/
theorem coversProperMultiplesMulOddCofactor {f u g F H : ℕ}
    (hf : 0 < f) (ho : Odd u) (hg : 0 < g) (hfu : f.Coprime u)
    (hF : f = g * F) (hH : (∑ t ∈ f.properDivisors, t) = g * H)
    (hFH : F ≤ 3 * H) (hbase : CoversProperMultiples f g)
    (hdigits : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z) :
    CoversProperMultiples (f * u) g := by
  have hu : 0 < u := by obtain ⟨k, hk⟩ := ho; omega
  apply coversProperMultiplesMulCofactor hf hu hg hfu hF hH hbase hdigits
  intro d hd
  have hdu := (Nat.mem_properDivisors.mp hd).1
  have hQodd := ho.of_dvd_nat (Nat.div_dvd_of_dvd hdu)
  have hQgt := Nat.one_lt_div_of_mem_properDivisors hd
  have hQ : 3 ≤ u / d := by obtain ⟨k, hk⟩ := hQodd; omega
  have hdu3 : 3 * d ≤ u := by
    rw [← Nat.div_mul_cancel hdu]
    exact Nat.mul_le_mul_right _ hQ
  have huσ : u ≤ ∑ t ∈ u.divisors, t :=
    single_le_sum (fun x _ => Nat.zero_le x) (Nat.mem_divisors_self u hu.ne')
  calc
    F * d ≤ (3 * H) * d := Nat.mul_le_mul_right _ hFH
    _ = H * (3 * d) := by ring
    _ ≤ H * u := Nat.mul_le_mul_left _ hdu3
    _ ≤ H * (∑ t ∈ u.divisors, t) := Nat.mul_le_mul_left _ huσ
    _ ≤ _ := Nat.le_succ _

/-- An abundant fresh prime-power extension of a deficient odd-cofactor
product is pseudoperfect under the propagated coverage criterion. -/
theorem pseudoperfectFreshPrimePowOfCoveredOddCofactor {f u g F H p a : ℕ}
    (hf : 0 < f) (ho : Odd u) (hg : 0 < g) (hfu : f.Coprime u)
    (hF : f = g * F) (hH : (∑ t ∈ f.properDivisors, t) = g * H)
    (hFH : F ≤ 3 * H) (hbase : CoversProperMultiples f g)
    (hdigits : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hp : p.Prime) (hc : (f * u).Coprime p) (hdef : (f * u).Deficient)
    (hab : (f * u * p ^ a).Abundant) :
    (f * u * p ^ a).Pseudoperfect := by
  have hgF : g ∣ f := ⟨F, hF⟩
  have hgu : g ∣ f * u := dvd_mul_of_dvd_left hgF _
  have hgσ : g ∣ (∑ d ∈ (f * u).divisors, d) := by
    rw [hfu.sum_divisors_mul, Nat.sum_divisors_eq_sum_properDivisors_add_self (n := f),
      hH]
    exact dvd_mul_of_dvd_left (dvd_add (dvd_mul_right _ _) hgF) _
  exact pseudoperfectFreshPrimePowOfCoversProperMultiples hp hc hg hgu hgσ hdef hab
    (coversProperMultiplesMulOddCofactor hf ho hg hfu hF hH hFH hbase hdigits)

end OddWeird
