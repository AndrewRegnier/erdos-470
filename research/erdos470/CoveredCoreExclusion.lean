import CofactorCoverage
import LastGapBudget
import Mathlib.Algebra.Ring.GeomSum

namespace OddWeird

open Finset

/-- Bounded cofactor digits give attainable proper-divisor sums when every
digit is supplied by a subset of the proper divisors of the base. -/
private theorem attainedCoveredCofactorDigits {f u g H z : ℕ} (hf : 0 < f) (hu : 0 < u)
    (hfu : f.Coprime u) (hbase : ∀ i ≤ H, AttainedSum f.properDivisors (g * i))
    (hcover : ∀ i ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = i)
    (hz : z ≤ H * (∑ t ∈ u.divisors, t)) :
    AttainedSum (f * u).properDivisors (g * z) := by
  classical
  obtain ⟨c, hc, hsum⟩ := hcover z hz
  have hgot (d : ℕ) (hd : d ∈ u.divisors) :
      ∃ S ⊆ f.properDivisors, ∑ x ∈ S, x = g * c d :=
    hbase (c d) (hc d hd)
  let S (d : ℕ) : Finset ℕ := if hd : d ∈ u.divisors then (hgot d hd).choose else ∅
  have hS (d : ℕ) (hd : d ∈ u.divisors) :
      S d ⊆ f.properDivisors ∧ (∑ x ∈ S d, x) = g * c d := by
    simpa only [S, dif_pos hd] using (hgot d hd).choose_spec
  have hrep := attainedCoprimeDivisorLayers hf hu hfu S
    (fun d hd => (hS d hd).1.trans Nat.properDivisors_subset_divisors)
    (fun h => Nat.self_notMem_properDivisors
      ((hS u (Nat.mem_divisors_self u hu.ne')).1 h))
  have heq : (∑ d ∈ u.divisors, d * ∑ x ∈ S d, x) = g * z := by
    rw [← hsum, mul_sum]
    exact sum_congr rfl fun d hd => by rw [(hS d hd).2]; ac_rfl
  exact heq ▸ hrep

/-- The deficiency of the prefix `f * u * q ^ b` in units of the common
stride, when `f = g * F` and its divisor sum is `g * (F + H)`. -/
def normalizedCoveredCoreDeficiency (F H u q b : ℕ) : ℕ :=
  2 * F * u * q ^ b - (F + H) * (∑ t ∈ u.divisors, t) * ∑ j ∈ range (b + 1), q ^ j

private theorem coveredCoreDivisorSum {f u q g F H : ℕ}
    (hq : q.Prime) (hfu : f.Coprime u) (hfq : f.Coprime q) (huq : u.Coprime q)
    (hσf : (∑ t ∈ f.divisors, t) = g * (F + H)) (a : ℕ) :
    (∑ t ∈ (f * u * q ^ a).divisors, t) =
      g * ((F + H) * (∑ t ∈ u.divisors, t) * ∑ j ∈ range (a + 1), q ^ j) := by
  rw [((hfq.mul_left huq).pow_right a).sum_divisors_mul, hfu.sum_divisors_mul,
    Nat.sum_divisors_prime_pow hq, hσf]
  ring

private theorem coveredCoreDouble {f u q g F : ℕ} (hF : f = g * F) (a : ℕ) :
    2 * (f * u * q ^ a) = g * (2 * F * u * q ^ a) := by
  rw [hF]
  ring

private theorem coveredCoreNormalizedStrict {f u q b g F H : ℕ}
    (hf : 0 < f) (hq : q.Prime) (hfu : f.Coprime u) (hfq : f.Coprime q)
    (huq : u.Coprime q) (hF : f = g * F)
    (hσf : (∑ t ∈ f.divisors, t) = g * (F + H)) (hprev : (f * u * q ^ b).Deficient) :
    (F + H) * (∑ t ∈ u.divisors, t) * (∑ j ∈ range (b + 1), q ^ j) <
      2 * F * u * q ^ b := by
  have hproper : (∑ t ∈ (f * u * q ^ b).properDivisors, t) < f * u * q ^ b := hprev
  have hs := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := f * u * q ^ b)
  have hg : 0 < g := Nat.pos_of_mul_pos_right (hF ▸ hf)
  apply (Nat.mul_lt_mul_left hg).mp
  rw [← coveredCoreDivisorSum hq hfu hfq huq hσf, ← coveredCoreDouble hF, hs]
  omega

/-- Two deficient cofactors suffice for pseudoperfectness whenever the
covered base fits the normalized deficiency of the previous prefix.
The hypotheses require deficiency only after deleting the base `f` and
after deleting one copy of the last prime `q`. -/
theorem pseudoperfectOfCoveredCoreDeficiency {f u q b g F H : ℕ}
    (hf : 0 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * F) (hσf : (∑ t ∈ f.divisors, t) = g * (F + H))
    (hthreshold : F ≤ normalizedCoveredCoreDeficiency F H u q b * H)
    (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hcofactor : (u * q ^ (b + 1)).Deficient) (hprev : (f * u * q ^ b).Deficient)
    (habundant : (f * u * q ^ (b + 1)).Abundant) :
    (f * u * q ^ (b + 1)).Pseudoperfect := by
  let U := ∑ t ∈ u.divisors, t
  let V := (F + H) * U
  let n := f * u * q ^ (b + 1)
  let G (a : ℕ) := ∑ j ∈ range (a + 1), q ^ j
  have hg : 0 < g := Nat.pos_of_mul_pos_right (hF ▸ hf)
  have hu : 0 < u := Nat.pos_of_mul_pos_right hcofactor.pos
  have hH : (∑ t ∈ f.properDivisors, t) = g * H := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, Nat.mul_add, ← hF] at hσf
    omega
  have hcov (i : ℕ) (hi : i ≤ H) : AttainedSum f.properDivisors (g * i) :=
    hbase i (hH.symm ▸ Nat.mul_le_mul_left g hi)
  by_cases hfit : q ≤ H * U + 1
  · have hfc := hfu.mul_right (hfq.pow_right (b + 1))
    have hfull := limitedDivisorDigitsMulPrimePow hu hq huq hfit hcover (b + 1)
    rw [Nat.mul_assoc] at habundant ⊢
    exact pseudoperfectOfCofactorCoverage hf hfc ⟨F, hF⟩ hH hcov hfull hcofactor habundant
  have hgap : H * U < q := by omega
  let D := normalizedCoveredCoreDeficiency F H u q b
  have hpbound : V * G b < 2 * F * u * q ^ b :=
    coveredCoreNormalizedStrict hf hq hfu hfq huq hF hσf hprev
  have hD : V * G b + D = 2 * F * u * q ^ b := Nat.add_sub_of_le hpbound.le
  have hG : G (b + 1) = G b * q + 1 := by
    dsimp [G]
    simpa only [mul_comm q] using (geom_sum_succ (x := q) (n := b + 1))
  let E := V * G (b + 1) - 2 * F * u * q ^ (b + 1)
  have hab := Nat.abundant_iff_sum_divisors.mp habundant
  rw [coveredCoreDivisorSum hq hfu hfq huq hσf, coveredCoreDouble hF] at hab
  have hab' : 2 * F * u * q ^ (b + 1) < V * G (b + 1) := (Nat.mul_lt_mul_left hg).mp hab
  have hE : 2 * F * u * q ^ (b + 1) + E = V * G (b + 1) := Nat.add_sub_of_le hab'.le
  have hbudget : E ≤ H * U := by
    have hrec := hE
    rw [hG, Nat.mul_add, Nat.mul_one, pow_succ, ← Nat.mul_assoc (2 * F * u), ← hD,
      Nat.add_mul, ← Nat.mul_assoc V] at hrec
    have hresidual : D * q + E = V := by omega
    have hFU : F * U ≤ D * q := by
      calc
        _ ≤ (D * H) * U := Nat.mul_le_mul_right U hthreshold
        _ = D * (H * U) := Nat.mul_assoc _ _ _
        _ ≤ _ := Nat.mul_le_mul_left D hgap.le
    dsimp only [V] at hresidual
    rw [Nat.add_mul] at hresidual
    omega
  obtain ⟨S, hS, hsum⟩ := attainedCoveredCofactorDigits hf hu hfu hcov hcover hbudget
  have hn : 0 < n := habundant.pos
  have hmdvd : f * u ∣ n := dvd_mul_right _ _
  have hsub : S ⊆ n.properDivisors := by
    intro t ht
    obtain ⟨htdvd, htlt⟩ := Nat.mem_properDivisors.mp (hS ht)
    exact Nat.mem_properDivisors.mpr ⟨htdvd.trans hmdvd,
      htlt.trans_le (Nat.le_of_dvd hn hmdvd)⟩
  have hσn := coveredCoreDivisorSum hq hfu hfq huq hσf (b + 1)
  change (∑ t ∈ n.divisors, t) = g * (V * G (b + 1)) at hσn
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, ← hE, Nat.mul_add,
    ← coveredCoreDouble hF] at hσn
  change (∑ t ∈ n.properDivisors, t) + n = 2 * n + g * E at hσn
  have hsumComplement := sum_sdiff (f := fun t : ℕ => t) hsub
  refine ⟨hn, n.properDivisors \ S, sdiff_subset, ?_⟩
  change (∑ t ∈ n.properDivisors \ S, t) = n
  omega

/-- If the normalized divisor sum of `f * u` is even and `F ≤ 2 * H`,
the two deficient cofactors rule out weirdness. -/
theorem noWeirdOfEvenCoveredCore {f u q b g F H : ℕ}
    (hf : 0 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * F) (hσf : (∑ t ∈ f.divisors, t) = g * (F + H))
    (hFH : F ≤ 2 * H) (heven : Even ((F + H) * (∑ t ∈ u.divisors, t)))
    (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hcofactor : (u * q ^ (b + 1)).Deficient) (hprev : (f * u * q ^ b).Deficient) :
    ¬ (f * u * q ^ (b + 1)).Weird := by
  intro hw
  have hpbound := coveredCoreNormalizedStrict hf hq hfu hfq huq hF hσf hprev
  have hDpos : 0 < normalizedCoveredCoreDeficiency F H u q b := Nat.sub_pos_of_lt hpbound
  have hDeven : Even (normalizedCoveredCoreDeficiency F H u q b) :=
    (((even_two_mul F).mul_right u).mul_right (q ^ b)).tsub
      (heven.mul_right (∑ j ∈ range (b + 1), q ^ j))
  obtain ⟨k, hk⟩ := hDeven
  have hDtwo : 2 ≤ normalizedCoveredCoreDeficiency F H u q b := by omega
  exact hw.2 (pseudoperfectOfCoveredCoreDeficiency hf hq hfu hfq huq hF hσf
    (hFH.trans (Nat.mul_le_mul_right H hDtwo)) hbase hcover hcofactor hprev hw.1)

/-- An even normalized divisor sum of the base and `F ≤ 2 * H` exclude
a primitive weird extension by a positive power of a fresh prime. -/
theorem noPrimitiveWeirdOfEvenCoveredCore {f u q b g F H : ℕ}
    (hf : 1 < f) (hq : q.Prime) (hfu : f.Coprime u)
    (hfq : f.Coprime q) (huq : u.Coprime q)
    (hF : f = g * F) (hσf : (∑ t ∈ f.divisors, t) = g * (F + H))
    (hFH : F ≤ 2 * H) (heven : Even (F + H))
    (hbase : CoversProperMultiples f g)
    (hcover : ∀ z ≤ H * (∑ t ∈ u.divisors, t), ∃ c : ℕ → ℕ,
      (∀ t ∈ u.divisors, c t ≤ H) ∧ (∑ t ∈ u.divisors, t * c t) = z)
    (hprimitive : ∀ t ∈ (f * u * q ^ (b + 1)).properDivisors, t.Deficient) :
    ¬ (f * u * q ^ (b + 1)).Weird := by
  intro hw
  have hn := hw.1.pos
  have hcofactor : (u * q ^ (b + 1)).Deficient := by
    apply hprimitive
    rw [Nat.mul_assoc]
    exact Nat.mem_properDivisors.mpr ⟨dvd_mul_left _ _, by
      have hk := Nat.pos_of_mul_pos_left (by simpa only [Nat.mul_assoc] using hn :
        0 < f * (u * q ^ (b + 1)))
      simpa only [one_mul] using Nat.mul_lt_mul_of_pos_right hf hk⟩
  have hprev : (f * u * q ^ b).Deficient := by
    apply hprimitive
    rw [pow_succ, ← Nat.mul_assoc]
    exact Nat.mem_properDivisors.mpr ⟨dvd_mul_right _ _, by
      have hpos := Nat.pos_of_mul_pos_right (by simpa only [pow_succ, ← Nat.mul_assoc] using hn :
        0 < (f * u * q ^ b) * q)
      simpa only [mul_one] using Nat.mul_lt_mul_of_pos_left hq.one_lt hpos⟩
  exact noWeirdOfEvenCoveredCore hf.bot_lt hq hfu hfq huq hF hσf hFH
    (heven.mul_right _) hbase hcover hcofactor hprev hw

end OddWeird
