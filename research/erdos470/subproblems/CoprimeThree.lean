import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace OddWeird

/-- The limiting divisor-sum ratio of powers of a prime `p`. -/
def primeSaturationRatio (p : ℕ) : ℚ := 1 + 1 / ((p : ℚ) - 1)

private theorem primeSaturationRatio_one_le {p : ℕ} (hp : 1 < p) :
    1 ≤ primeSaturationRatio p := by
  have hp' : (1 : ℚ) < p := by exact_mod_cast hp
  have hinv : (0 : ℚ) ≤ 1 / ((p : ℚ) - 1) := by positivity
  unfold primeSaturationRatio
  linarith

private theorem primeSaturationRatio_antitone {a b : ℕ} (ha : 1 < a) (hab : a ≤ b) :
    primeSaturationRatio b ≤ primeSaturationRatio a := by
  have ha' : (1 : ℚ) < a := by exact_mod_cast ha
  have hab' : (a : ℚ) ≤ b := by exact_mod_cast hab
  simpa only [primeSaturationRatio, add_comm] using add_le_add_left
    (one_div_le_one_div_of_le (sub_pos.mpr ha') (sub_le_sub_right hab' 1)) 1

/-- Bound the product by spacing the factors two apart from the lower bound `b`. -/
private theorem primeSaturationRatio_prod_le (k : ℕ) (S : Finset ℕ) (b : ℕ) (hb : 1 < b)
    (hcard : S.card = k) (hS : ∀ p ∈ S, Odd p ∧ b ≤ p) :
    (∏ p ∈ S, primeSaturationRatio p) ≤
      ∏ i ∈ Finset.range k, primeSaturationRatio (b + 2 * i) := by
  induction k generalizing S b with
  | zero => simp [Finset.card_eq_zero.mp hcard]
  | succ k ih =>
    have hne : S.Nonempty := Finset.card_pos.mp (by omega)
    let p := S.min' hne
    have hp : p ∈ S := Finset.min'_mem S hne
    have htail (q : ℕ) (hq : q ∈ S.erase p) : Odd q ∧ b + 2 ≤ q := by
      obtain ⟨hqne, hqS⟩ := Finset.mem_erase.mp hq
      have hpq : p ≤ q := Finset.min'_le S q hqS
      obtain ⟨hpo, hbp⟩ := hS p hp
      obtain ⟨hqo, _⟩ := hS q hqS
      refine ⟨hqo, ?_⟩
      rcases hpo with ⟨a, ha⟩
      rcases hqo with ⟨c, hc⟩
      omega
    have hc : (S.erase p).card = k := by rw [Finset.card_erase_of_mem hp, hcard]; omega
    have htailLe := ih (S.erase p) (b + 2) (by omega) hc htail
    rw [← Finset.prod_erase_mul S primeSaturationRatio hp,
      Finset.prod_range_succ', Nat.mul_zero, Nat.add_zero]
    have hshift : ∏ i ∈ Finset.range k, primeSaturationRatio (b + 2 + 2 * i) =
        ∏ i ∈ Finset.range k, primeSaturationRatio (b + 2 * (i + 1)) := by
      refine Finset.prod_congr rfl fun i _ => ?_
      congr 1
      omega
    refine mul_le_mul (htailLe.trans_eq hshift) (primeSaturationRatio_antitone hb (hS p hp).2)
      (zero_le_one.trans (primeSaturationRatio_one_le (hb.trans_le (hS p hp).2))) ?_
    exact Finset.prod_nonneg fun i _ => zero_le_one.trans (primeSaturationRatio_one_le (by omega))

private theorem geomRatio_le_primeSaturationRatio (p a : ℕ) (hp : 1 < p) :
    (∑ i ∈ Finset.range (a + 1), (p : ℚ) ^ i) / (p : ℚ) ^ a ≤ primeSaturationRatio p := by
  have hp' : (1 : ℚ) < p := by exact_mod_cast hp
  have hm : (0 : ℚ) < (p : ℚ) - 1 := sub_pos.mpr hp'
  have hpow : (0 : ℚ) < (p : ℚ) ^ a := by positivity
  have hr : primeSaturationRatio p = (p : ℚ) / ((p : ℚ) - 1) := by
    unfold primeSaturationRatio
    apply (eq_div_iff hm.ne').mpr
    rw [add_mul, one_mul, div_mul_cancel₀ _ hm.ne']
    ring
  rw [hr, div_le_div_iff₀ hpow hm, geom_sum_mul, pow_succ]
  linarith

private theorem abundancyIndex_eq_factorization_product {n : ℕ} (hn : n ≠ 0) :
    n.abundancyIndex = ∏ p ∈ n.primeFactors,
      (∑ i ∈ Finset.range (n.factorization p + 1), (p : ℚ) ^ i) / (p : ℚ) ^ n.factorization p := by
  have hsigma := ArithmeticFunction.sigma_eq_prod_primeFactors_sum_range_factorization_pow_mul
    (k := 1) hn
  rw [ArithmeticFunction.sigma_one_apply] at hsigma
  simp only [mul_one] at hsigma
  have hpow := Nat.prod_primeFactors_pow_factorization hn
  rw [Nat.abundancyIndex, hsigma]
  conv_lhs =>
    arg 2
    rw [hpow]
  simp only [Nat.cast_prod, Nat.cast_sum, Nat.cast_pow, ← Finset.prod_div_distrib]

/-- Keep the exact abundancy factors for the exceptional primes in `E` and
bound the remaining factors using `b, b + 2, b + 4, …`. -/
theorem abundancyIndex_le_of_odd_of_primeFactors_sdiff_card_le {n b k : ℕ} {E : Finset ℕ}
    (hodd : Odd n) (hb : 1 < b) (hcard : (n.primeFactors \ E).card ≤ k)
    (hmin : ∀ p ∈ n.primeFactors \ E, b ≤ p) :
    n.abundancyIndex ≤
      (∏ p ∈ n.primeFactors ∩ E,
        (∑ i ∈ Finset.range (n.factorization p + 1), (p : ℚ) ^ i) / (p : ℚ) ^ n.factorization p) *
      ∏ i ∈ Finset.range k, primeSaturationRatio (b + 2 * i) := by
  have hn : n ≠ 0 := by
    rcases hodd with ⟨a, ha⟩
    omega
  let S := n.primeFactors \ E
  let R (p : ℕ) :=
    (∑ i ∈ Finset.range (n.factorization p + 1), (p : ℚ) ^ i) / (p : ℚ) ^ n.factorization p
  have hR (p : ℕ) : 0 ≤ R p := by
    unfold R
    positivity
  have hS (p : ℕ) (hp : p ∈ S) : Odd p ∧ b ≤ p :=
    ⟨hodd.of_dvd_nat (Nat.dvd_of_mem_primeFactors (Finset.mem_sdiff.mp hp).1), hmin p hp⟩
  have hproduct : (∏ p ∈ S, R p) ≤ ∏ i ∈ Finset.range k, primeSaturationRatio (b + 2 * i) := by
    calc
      _ ≤ ∏ p ∈ S, primeSaturationRatio p :=
        Finset.prod_le_prod (fun p _ => hR p) (fun p hp =>
          geomRatio_le_primeSaturationRatio p _ (hb.trans_le (hmin p hp)))
      _ ≤ ∏ i ∈ Finset.range S.card, primeSaturationRatio (b + 2 * i) :=
        primeSaturationRatio_prod_le _ S b hb rfl hS
      _ ≤ ∏ i ∈ Finset.range k, primeSaturationRatio (b + 2 * i) :=
        Finset.prod_le_prod_of_subset_of_one_le (Finset.range_mono hcard)
          (fun i _ => zero_le_one.trans (primeSaturationRatio_one_le (by omega)))
          (fun i _ _ => primeSaturationRatio_one_le (by omega))
  rw [abundancyIndex_eq_factorization_product hn]
  change (∏ p ∈ n.primeFactors, R p) ≤ (∏ p ∈ n.primeFactors ∩ E, R p) * _
  conv_lhs =>
    rw [← Finset.sdiff_union_inter n.primeFactors E,
      Finset.prod_union (Finset.disjoint_sdiff_inter n.primeFactors E),
      mul_comm (∏ p ∈ S, R p)]
  exact mul_le_mul_of_nonneg_left hproduct (Finset.prod_nonneg fun p _ => hR p)

/-- Every odd integer with at most five distinct prime factors and no factor
of three is deficient, independently of the prime exponents. -/
theorem deficient_of_odd_of_primeFactors_card_le_five_of_not_three_dvd {n : ℕ}
    (hodd : Odd n) (hcard : n.primeFactors.card ≤ 5) (hthree : ¬ 3 ∣ n) : n.Deficient := by
  have hn : n ≠ 0 := by
    rintro rfl
    exact hthree (dvd_zero 3)
  have hS (p : ℕ) (hp : p ∈ n.primeFactors) : 5 ≤ p := by
    have hpn := Nat.dvd_of_mem_primeFactors hp
    have hpo := hodd.of_dvd_nat hpn
    have hp3 : p ≠ 3 := fun h => hthree (h ▸ hpn)
    have hp1 := (Nat.prime_of_mem_primeFactors hp).one_lt
    rcases hpo with ⟨a, ha⟩
    omega
  have hindex : n.abundancyIndex ≤ ∏ i ∈ Finset.range 5, primeSaturationRatio (5 + 2 * i) := by
    simpa using abundancyIndex_le_of_odd_of_primeFactors_sdiff_card_le (E := ∅) (k := 5)
      hodd (b := 5) (by decide) (by simpa using hcard) (fun p hp => hS p (by simpa using hp))
  have h := hindex.trans_lt (show (∏ i ∈ Finset.range 5, primeSaturationRatio (5 + 2 * i)) < 2 by
    norm_num [Finset.prod_range_succ, primeSaturationRatio])
  have hn' : (0 : ℚ) < n := by exact_mod_cast Nat.pos_of_ne_zero hn
  rw [Nat.abundancyIndex, div_lt_iff₀ hn'] at h
  have hsum : ∑ d ∈ n.divisors, d < 2 * n := by exact_mod_cast h
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hsum
  unfold Nat.Deficient
  omega

end OddWeird
