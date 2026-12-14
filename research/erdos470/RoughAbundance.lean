import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.SumPrimeReciprocals

namespace OddWeird

private theorem existsPrimeReciprocalSumBeyond (B : ℕ) (R : ℝ) :
    ∃ S : Finset Nat.Primes, (∀ p ∈ S, B < (p : ℕ)) ∧
      R < ∑ p ∈ S, (1 : ℝ) / (p : ℕ) := by
  by_contra! h
  apply Nat.Primes.not_summable_one_div
  apply summable_of_sum_le (c := R + (B + 1 : ℕ)) (fun p => by positivity)
  intro S
  let far := S.filter (fun p : Nat.Primes => B < (p : ℕ))
  let near := S.filter (fun p : Nat.Primes => ¬ B < (p : ℕ))
  have hfar : ∑ p ∈ far, (1 : ℝ) / (p : ℕ) ≤ R := h far (fun p hp => (Finset.mem_filter.mp hp).2)
  have hnearCard : near.card ≤ B + 1 := by
    rw [← Finset.card_range (B + 1)]
    apply Finset.card_le_card_of_injOn (fun p : Nat.Primes => (p : ℕ))
    · intro p hp
      change (p : ℕ) ∈ Finset.range (B + 1)
      exact Finset.mem_range.mpr (Nat.lt_succ_of_le (le_of_not_gt (Finset.mem_filter.mp hp).2))
    · exact Subtype.val_injective.injOn
  have hnear : ∑ p ∈ near, (1 : ℝ) / (p : ℕ) ≤ (B + 1 : ℕ) := by
    calc
      _ ≤ ∑ _p ∈ near, (1 : ℝ) := Finset.sum_le_sum (fun p _ => by
        have hp : 0 < ((p : ℕ) : ℝ) := by exact_mod_cast p.prop.pos
        have hp' : (1 : ℝ) ≤ ((p : ℕ) : ℝ) := by exact_mod_cast p.prop.one_lt.le
        exact (div_le_iff₀ hp).mpr (by simpa using hp'))
      _ ≤ (B + 1 : ℕ) := by simpa using (show (near.card : ℝ) ≤ (B + 1 : ℕ) by
        exact_mod_cast hnearCard)
  rw [← Finset.sum_filter_add_sum_filter_not S (fun p : Nat.Primes => B < (p : ℕ))]
  exact add_le_add hfar hnear

/-- Odd squarefree integers with all prime factors above any prescribed
bound can have arbitrarily large proper-divisor sum relative to themselves. -/
theorem existsRoughSquarefreeLargeDivisorSum (B : ℕ) (R : ℝ) :
    ∃ n : ℕ, Odd n ∧ Squarefree n ∧ 0 < n ∧
      (∀ p : ℕ, p.Prime → p ∣ n → B < p) ∧
      R * (n : ℝ) < ((∑ d ∈ n.properDivisors, d : ℕ) : ℝ) := by
  obtain ⟨S, hS, hrecip⟩ := existsPrimeReciprocalSumBeyond (max B 2) R
  let n := ∏ p ∈ S, (p : ℕ)
  have hn : 0 < n := Finset.prod_pos (fun p _ => p.prop.pos)
  have hrough (p : ℕ) (hp : p.Prime) (hd : p ∣ n) : max B 2 < p := by
    obtain ⟨q, hq, hpq⟩ := (hp.prime.dvd_finsetProd_iff (fun q : Nat.Primes => (q : ℕ))).mp hd
    have heq : (q : ℕ) = p := (q.prop.dvd_iff_eq hp.ne_one).mp hpq
    exact heq ▸ hS q hq
  have hodd : Odd n := Nat.coprime_two_left.mp (Nat.prime_two.coprime_iff_not_dvd.mpr
    (fun hd => (not_lt_of_ge (le_max_right B 2)) (hrough 2 Nat.prime_two hd)))
  have hsq : Squarefree n := by
    apply Finset.squarefree_prod_of_pairwise_isCoprime
    · intro p _ q _ hpq
      exact Nat.coprime_iff_isRelPrime.mp ((Nat.coprime_primes p.prop q.prop).mpr
        (fun h => hpq (Subtype.ext h)))
    · exact fun p _ => p.prop.squarefree
  let f (p : Nat.Primes) := n / (p : ℕ)
  have hdvd {p : Nat.Primes} (hp : p ∈ S) : (p : ℕ) ∣ n :=
    Finset.dvd_prod_of_mem (fun p : Nat.Primes => (p : ℕ)) hp
  have hprod {p : Nat.Primes} (hp : p ∈ S) : f p * (p : ℕ) = n := Nat.div_mul_cancel (hdvd hp)
  have hfpos {p : Nat.Primes} (hp : p ∈ S) : 0 < f p := Nat.div_pos (Nat.le_of_dvd hn (hdvd hp)) p.prop.pos
  have hsub : S.image f ⊆ n.properDivisors := by
    intro d hd
    obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hd
    exact Nat.mem_properDivisors.mpr ⟨⟨p, (hprod hp).symm⟩, Nat.div_lt_self hn p.prop.one_lt⟩
  have hinj {p : Nat.Primes} (hp : p ∈ S) {q : Nat.Primes} (hq : q ∈ S) (h : f p = f q) : p = q := by
    apply Subtype.ext
    exact Nat.eq_of_mul_eq_mul_left (hfpos hp) ((hprod hp).trans (h ▸ hprod hq).symm)
  have hsum : (∑ p ∈ S, f p) ≤ ∑ d ∈ n.properDivisors, d := by
    rw [← Finset.sum_image (f := fun d : ℕ => d) (fun _ hp _ hq h => hinj hp hq h)]
    exact Finset.sum_le_sum_of_subset_of_nonneg hsub (fun d _ _ => d.zero_le)
  have hfrac : ∑ p ∈ S, (1 : ℝ) / (p : ℕ) = ∑ p ∈ S, (f p : ℝ) / n := by
    apply Finset.sum_congr rfl
    intro p hp
    have hp' : 0 < ((p : ℕ) : ℝ) := by exact_mod_cast p.prop.pos
    have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
    apply (div_eq_div_iff hp'.ne' hn'.ne').mpr
    have he : (f p : ℝ) * ((p : ℕ) : ℝ) = (n : ℝ) := by exact_mod_cast hprod hp
    simpa using he.symm
  simp_rw [hfrac, div_eq_mul_inv, ← Finset.sum_mul, ← Nat.cast_sum, ← div_eq_mul_inv] at hrecip
  have hstrict := (lt_div_iff₀ (show 0 < (n : ℝ) by exact_mod_cast hn)).mp hrecip
  exact ⟨n, hodd, hsq, hn, fun p hp hd => (le_max_left B 2).trans_lt (hrough p hp hd),
    hstrict.trans_le (by exact_mod_cast hsum)⟩

/-- A positive prescribed modulus can be avoided even by an odd squarefree
abundant integer. -/
theorem existsOddSquarefreeAbundantCoprime {D : ℕ} (hD : 0 < D) :
    ∃ n : ℕ, Odd n ∧ Squarefree n ∧ n.Abundant ∧ n.Coprime D := by
  obtain ⟨n, hodd, hsq, _, hrough, hlarge⟩ := existsRoughSquarefreeLargeDivisorSum D 1
  have hab : n.Abundant := by
    change n < ∑ d ∈ n.properDivisors, d
    rw [one_mul] at hlarge
    exact_mod_cast hlarge
  have hcop : n.Coprime D := by
    by_contra h
    obtain ⟨p, hp, hpn, hpD⟩ := Nat.Prime.not_coprime_iff_dvd.mp h
    exact (not_lt_of_ge (Nat.le_of_dvd hD hpD)) (hrough p hp hpn)
  exact ⟨n, hodd, hsq, hab, hcop⟩

/-- A positive even modulus admits a whole arithmetic progression of odd
abundant integers coprime to that modulus. -/
theorem existsOddAbundantCoprimeProgression {D : ℕ} (hD : 0 < D) (hEven : Even D) :
    ∃ m : ℕ, 0 < m ∧ ∀ j : ℕ, let n := m * (1 + D * j)
      Odd n ∧ n.Abundant ∧ n.Coprime D := by
  obtain ⟨m, hodd, _, hab, hcop⟩ := existsOddSquarefreeAbundantCoprime hD
  refine ⟨m, hab.pos, fun j => ?_⟩
  have hk : (1 + D * j).Coprime D := by simp
  have hoddK : Odd (1 + D * j) := (by decide : Odd (1 : ℕ)).add_even (hEven.mul_right j)
  refine ⟨hodd.mul hoddK, hab.of_dvd (dvd_mul_right _ _) (Nat.mul_ne_zero hab.pos.ne' (by omega)), ?_⟩
  exact Nat.Coprime.mul_left hcop hk

/-- Avoiding finitely many divisors greater than one still leaves a full
arithmetic progression of odd abundant integers. -/
theorem existsOddAbundantProgressionAvoiding (F : Finset ℕ) :
    ∃ m D : ℕ, 0 < m ∧ 0 < D ∧ ∀ j : ℕ, let n := m * (1 + D * j)
      Odd n ∧ n.Abundant ∧ ∀ d ∈ F, 1 < d → ¬ d ∣ n := by
  let P := ∏ d ∈ F, max d 1
  let D := 2 * P
  have hP : 0 < P := Finset.prod_pos (fun d _ => lt_of_lt_of_le Nat.zero_lt_one (le_max_right d 1))
  have hD : 0 < D := Nat.mul_pos (by decide) hP
  have hEven : Even D := ⟨P, two_mul P⟩
  obtain ⟨m, hm, hprog⟩ := existsOddAbundantCoprimeProgression hD hEven
  refine ⟨m, D, hm, hD, fun j => ?_⟩
  obtain ⟨hodd, hab, hcop⟩ := hprog j
  refine ⟨hodd, hab, fun d hd hdgt hdvd => ?_⟩
  have hdP := Finset.dvd_prod_of_mem (fun d => max d 1) hd
  rw [max_eq_left hdgt.le] at hdP
  have hdD : d ∣ D := hdP.trans (dvd_mul_left _ _)
  have hdg := Nat.dvd_gcd hdvd hdD
  have hd1 : d ∣ 1 := hcop ▸ hdg
  exact (ne_of_gt hdgt) (Nat.dvd_one.mp hd1)

end OddWeird
