import DivisorIntervals
import FirstGapLayers
import Excess

namespace OddWeird

private theorem attainsZero (xs : List ℕ) : Attains xs 0 := by
  induction xs with
  | nil => exact .empty
  | cons w _ ih => exact .skip w ih

/-- A weight two below the old total can bridge the failed overlap test.
The sums in the seam use the new weight, the new weight plus one, and
all old weights. -/
theorem extendIntervalAtTotalSubTwo {xs : List ℕ} {w : ℕ}
    (hc : Covers xs 3) (h1 : Attains xs 1) (hw : w + 2 = xs.sum) :
    Covers (w :: xs) 3 := by
  intro x hlow hhigh
  simp only [List.sum_cons] at hhigh
  by_cases hleft : x + 3 ≤ xs.sum
  · exact .skip w (hc x hlow hleft)
  by_cases hright : w + 3 ≤ x
  · have h := Attains.take w (hc (x - w) (by omega) (by omega))
    rwa [show w + (x - w) = x by omega] at h
  have hx : x = w ∨ x = w + 1 ∨ x = xs.sum := by omega
  rcases hx with hx | hx | hx
  · rw [hx]
    simpa using Attains.take w (attainsZero xs)
  · rw [hx]
    exact .take w h1
  · obtain ⟨z, hz, hsum⟩ := complement (attainsZero xs)
    simp only [zero_add] at hsum
    rw [hx]
    exact .skip w (hsum ▸ hz)

private theorem properDivisorsSubsetDivisors {m : ℕ} (hm : 0 < m) :
    m.properDivisors ⊆ m.divisors := by
  intro d hd
  exact Nat.mem_divisors.mpr ⟨(Nat.mem_properDivisors.mp hd).1, hm.ne'⟩

/-- At a covered odd core with both totals congruent to three modulo six,
the only missing multiples of six through the full total are strictly
between the proper-divisor total and the core itself. -/
theorem firstBreakCoreMultipleAttained {m S e : ℕ} (hm : 0 < m)
    (hS : ∑ d ∈ m.properDivisors, d = S) (hm6 : m % 6 = 3) (hS6 : S % 6 = 3)
    (he6 : e % 6 = 0) (he : e ≤ m + S)
    (hc : ∀ x, 3 ≤ x → x + 3 ≤ S →
      ∃ t ⊆ m.properDivisors, ∑ d ∈ t, d = x) :
    (∃ t ⊆ m.divisors, ∑ d ∈ t, d = e) ↔ e ≤ S ∨ m ≤ e := by
  constructor
  · rintro ⟨t, ht, hsum⟩
    by_cases hmem : m ∈ t
    · exact Or.inr (hsum ▸ Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hmem)
    · left
      have hproper : t ⊆ m.properDivisors := by
        intro d hd
        have hdm := (Nat.mem_divisors.mp (ht hd)).1
        exact Nat.mem_properDivisors.mpr
          ⟨hdm, lt_of_le_of_ne (Nat.le_of_dvd hm hdm) (fun h => hmem (h ▸ hd))⟩
      rw [← hsum, ← hS]
      exact Finset.sum_le_sum_of_subset hproper
  · rintro (hsmall | hlarge)
    · by_cases hzero : e = 0
      · exact ⟨∅, Finset.empty_subset _, by simp [hzero]⟩
      · obtain ⟨t, ht, hsum⟩ := hc e (by omega) (by omega)
        exact ⟨t, ht.trans (properDivisorsSubsetDivisors hm), hsum⟩
    · by_cases htotal : e = m + S
      · exact ⟨m.divisors, Finset.Subset.rfl, by
          rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, hS, htotal, add_comm]⟩
      · obtain ⟨t, ht, hsum⟩ := hc (e - m) (by omega) (by omega)
        have hnot : m ∉ t := fun h => by
          have := (Nat.mem_properDivisors.mp (ht h)).2
          omega
        refine ⟨insert m t, Finset.insert_subset ?_ (ht.trans (properDivisorsSubsetDivisors hm)), ?_⟩
        · exact Nat.mem_divisors.mpr ⟨dvd_rfl, hm.ne'⟩
        · rw [Finset.sum_insert hnot, hsum]
          omega

/-- Below all new primes, the core's middle gap and the region above its
full total are the exact obstructions for a positive multiple-of-six excess. -/
theorem firstBreakWeirdIffBelowTail {m tail S e : ℕ} (hm : 0 < m) (htail : 1 < tail)
    (hrough : ∀ p, p.Prime → p ∣ tail → e < p)
    (hS : ∑ d ∈ m.properDivisors, d = S) (hm6 : m % 6 = 3) (hS6 : S % 6 = 3)
    (he6 : e % 6 = 0) (he : 0 < e)
    (hσ : ∑ d ∈ (m * tail).divisors, d = 2 * (m * tail) + e)
    (hc : ∀ x, 3 ≤ x → x + 3 ≤ S →
      ∃ t ⊆ m.properDivisors, ∑ d ∈ t, d = x) :
    (m * tail).Weird ↔ (S < e ∧ e < m) ∨ m + S < e := by
  have hlocal := firstGapBelowRoughTail hm htail hrough
  have hrepresent : (∃ t ⊆ m.divisors, ∑ d ∈ t, d = e) ↔
      e ≤ m + S ∧ (e ≤ S ∨ m ≤ e) := by
    constructor
    · rintro ⟨t, ht, hsum⟩
      have hbound := Finset.sum_le_sum_of_subset (f := fun d => d) ht
      rw [hsum, Nat.sum_divisors_eq_sum_properDivisors_add_self, hS] at hbound
      have he' : e ≤ m + S := by omega
      exact ⟨he', (firstBreakCoreMultipleAttained hm hS hm6 hS6 he6 he' hc).mp ⟨t, ht, hsum⟩⟩
    · rintro ⟨he', hregion⟩
      exact (firstBreakCoreMultipleAttained hm hS hm6 hS6 he6 he' hc).mpr hregion
  constructor
  · intro hw
    by_contra! h
    obtain ⟨t, ht, hsum⟩ := hlocal.mpr (hrepresent.mpr (by omega))
    have hsumDif := Finset.sum_sdiff (f := fun d : ℕ => d) ht
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hσ
    exact hw.2 ⟨Nat.mul_pos hm (by omega), (m * tail).properDivisors \ t,
      Finset.sdiff_subset, by omega⟩
  · intro h
    apply weirdOfMissingExcess he hσ
    intro t ht hsum
    have := hrepresent.mp (hlocal.mp ⟨t, ht, hsum⟩)
    omega

/-- Below twice the least fresh prime, the only additional options are
translations by one fresh prime. This criterion has no tail-size bound. -/
theorem firstBreakBelowTwicePrime {m tail p e : ℕ} (hm₁ : 1 < m) (htail : 1 < tail)
    (hcp : m.Coprime tail) (hrough : ∀ q, q.Prime → q ∣ tail → p ≤ q)
    (he : e < 2 * p) :
    (∃ t ⊆ (m * tail).properDivisors, ∑ d ∈ t, d = e) ↔
      (∃ t ⊆ m.divisors, ∑ d ∈ t, d = e) ∨
      ∃ q, q.Prime ∧ q ∣ tail ∧ q ≤ e ∧ (∃ t ⊆ m.divisors, ∑ d ∈ t, d = e - q) := by
  have hm : 0 < m := by omega
  have hlt : m < m * tail := by simpa using Nat.mul_lt_mul_of_pos_left htail hm
  have hsub : m.divisors ⊆ (m * tail).properDivisors := by
    intro d hd
    have hdm := (Nat.mem_divisors.mp hd).1
    exact Nat.mem_properDivisors.mpr ⟨hdm.trans (dvd_mul_right m tail),
      (Nat.le_of_dvd hm hdm).trans_lt hlt⟩
  constructor
  · rintro ⟨t, ht, hsum⟩
    have hsingle (d : ℕ) (hd : d ∈ t) : d ≤ e :=
      hsum ▸ Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hd
    have houtside (d : ℕ) (hd : d ∈ t) (hn : d ∉ m.divisors) :
        d.Prime ∧ d ∣ tail ∧ p ≤ d := by
      have hnc : ¬d.Coprime tail := fun h => hn <| Nat.mem_divisors.mpr
        ⟨h.dvd_of_dvd_mul_right (Nat.mem_properDivisors.mp (ht hd)).1, hm.ne'⟩
      obtain ⟨q, hq, hqd, hqt⟩ := Nat.Prime.not_coprime_iff_dvd.mp hnc
      have hqp := hrough q hq hqt
      have hde := hsingle d hd
      obtain ⟨k, hk⟩ := hqd
      have hkle : k < 2 := by
        by_contra! h
        have := Nat.mul_le_mul_left q h
        rw [hk] at hde
        omega
      have hkn : k ≠ 0 := by
        rintro rfl
        simpa [hk] using Nat.pos_of_mem_properDivisors (ht hd)
      have hdq : d = q := by rw [hk, show k = 1 by omega, mul_one]
      exact hdq ▸ ⟨hq, hqt, hqp⟩
    by_cases hb : t ⊆ m.divisors
    · exact Or.inl ⟨t, hb, hsum⟩
    · obtain ⟨q, hqt, hqm⟩ := Finset.not_subset.mp hb
      obtain ⟨hq, hqd, hpq⟩ := houtside q hqt hqm
      have hsum' := Finset.sum_erase_add (f := fun d : ℕ => d) _ hqt
      rw [hsum] at hsum'
      refine Or.inr ⟨q, hq, hqd, hsingle q hqt, t.erase q, ?_, by omega⟩
      intro d hd
      by_contra h
      have hpd := (houtside d (Finset.mem_of_mem_erase hd) h).2.2
      have hle := Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hd
      omega
  · rintro (⟨t, ht, hs⟩ | ⟨q, hq, hqd, hqe, t, ht, hs⟩)
    · exact ⟨t, ht.trans hsub, hs⟩
    · have hqm : ¬ q ∣ m := fun h =>
        hq.not_dvd_one (hcp.gcd_eq_one ▸ Nat.dvd_gcd h hqd)
      have hqdiv : q ∣ m * tail := hqd.trans (dvd_mul_left tail m)
      have hqn : q < m * tail := (Nat.le_of_dvd (by omega) hqd).trans_lt (by
        simpa using Nat.mul_lt_mul_of_pos_right hm₁ (show 0 < tail by omega))
      have hnot : q ∉ t := fun h => hqm (Nat.mem_divisors.mp (ht h)).1
      refine ⟨insert q t, Finset.insert_subset (Nat.mem_properDivisors.mpr ⟨hqdiv, hqn⟩)
        (ht.trans hsub), ?_⟩
      rw [Finset.sum_insert hnot, hs]
      omega

private theorem oddDivisorsDoNotAttainTwo {m : ℕ} (hm : Odd m) :
    ¬ ∃ t ⊆ m.divisors, ∑ d ∈ t, d = 2 := by
  rintro ⟨t, ht, hsum⟩
  have hsub : t ⊆ ({1} : Finset ℕ) := by
    intro d hd
    have hle := Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hd
    obtain ⟨k, hk⟩ := hm.of_dvd_nat (Nat.mem_divisors.mp (ht hd)).1
    rw [hsum] at hle
    exact Finset.mem_singleton.mpr (by omega)
  have hle := Finset.sum_le_sum_of_subset (f := fun d : ℕ => d) hsub
  simp [hsum] at hle

/-- The old proper-divisor total minus two is permanently missing if every
fresh prime at or below it would leave the unattainable core digit two. -/
theorem firstBreakPermanentHole {m tail p S x : ℕ} (hm : 1 < m) (hodd : Odd m)
    (htail : 1 < tail) (hcp : m.Coprime tail)
    (hrough : ∀ q, q.Prime → q ∣ tail → p ≤ q)
    (hshift : ∀ q, q.Prime → q ∣ tail → q ≤ x → q + 2 = x)
    (hS : ∑ d ∈ m.properDivisors, d = S) (hdef : S < m)
    (hx : x + 2 = S) (hsmall : x < 2 * p) :
    ¬ ∃ t ⊆ (m * tail).properDivisors, ∑ d ∈ t, d = x := by
  intro h
  rcases (firstBreakBelowTwicePrime hm htail hcp hrough hsmall).mp h with h | h
  · obtain ⟨t, ht, hsum⟩ := h
    have hproper : t ⊆ m.properDivisors := by
      intro d hd
      have hle := Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hd
      rw [hsum] at hle
      exact Nat.mem_properDivisors.mpr ⟨(Nat.mem_divisors.mp (ht hd)).1, by omega⟩
    have hrest := Finset.sum_sdiff (f := fun d : ℕ => d) hproper
    rw [hS, hsum] at hrest
    exact oddDivisorsDoNotAttainTwo hodd ⟨m.properDivisors \ t,
      Finset.sdiff_subset.trans (properDivisorsSubsetDivisors (by omega)), by omega⟩
  · obtain ⟨q, hq, hqt, hqx, t, ht, hsum⟩ := h
    have hq2 := hshift q hq hqt hqx
    exact oddDivisorsDoNotAttainTwo hodd ⟨t, ht, by omega⟩

/-- If the deficiency is six and the full core total is divisible by eight,
the middle gap's unique multiple of six cannot be an excess of residue two
modulo four. -/
theorem firstBreakAboveFullTotalAtDeficiencySix {m S e : ℕ}
    (hD : m = S + 6) (hσ8 : (m + S) % 8 = 0)
    (hS6 : S % 6 = 3) (he6 : e % 6 = 0) (he4 : e % 4 = 2)
    (hgap : (S < e ∧ e < m) ∨ m + S < e) : m + S + 6 ≤ e := by
  omega

/-- A covered deficiency-six core represents every possible positive excess
through its full divisor sum, with no restriction on the fresh primes. -/
theorem firstBreakPseudoperfectAtSmallExcess {m tail S e : ℕ}
    (hm : 0 < m) (htail : 1 < tail) (hS : ∑ d ∈ m.properDivisors, d = S)
    (hD : m = S + 6) (hσ8 : (m + S) % 8 = 0)
    (hm6 : m % 6 = 3) (hS6 : S % 6 = 3) (he6 : e % 6 = 0) (he4 : e % 4 = 2)
    (he : e ≤ m + S) (hσ : ∑ d ∈ (m * tail).divisors, d = 2 * (m * tail) + e)
    (hc : ∀ x, 3 ≤ x → x + 3 ≤ S →
      ∃ t ⊆ m.properDivisors, ∑ d ∈ t, d = x) : (m * tail).Pseudoperfect := by
  have hregion : e ≤ S ∨ m ≤ e := by
    by_contra! hg
    have := firstBreakAboveFullTotalAtDeficiencySix hD hσ8 hS6 he6 he4 (Or.inl hg)
    omega
  obtain ⟨t, ht, hsum⟩ := (firstBreakCoreMultipleAttained hm hS hm6 hS6 he6 he hc).mpr hregion
  have hlt : m < m * tail := by simpa using Nat.mul_lt_mul_of_pos_left htail hm
  have hsub : t ⊆ (m * tail).properDivisors := by
    intro d hd
    have hdm := (Nat.mem_divisors.mp (ht hd)).1
    exact Nat.mem_properDivisors.mpr ⟨hdm.trans (dvd_mul_right m tail),
      (Nat.le_of_dvd hm hdm).trans_lt hlt⟩
  have hrest := Finset.sum_sdiff (f := fun d : ℕ => d) hsub
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hσ
  exact ⟨Nat.mul_pos hm (by omega), (m * tail).properDivisors \ t, Finset.sdiff_subset, by omega⟩

/-- Deficiency six persists as the only possible deficiency through eight
fresh primes when the deficient prefix has the anchor's congruence. -/
theorem firstBreakDeficiencySixAtMostEight {m D p k : ℕ}
    (hD : D % 12 = 6) (hwidth : 8 * m < 9 * p) (hk : k ≤ 8)
    (hbudget : p * D < 2 * m * k) : D = 6 := by
  by_contra h
  have hprod := Nat.mul_le_mul_left p (show 18 ≤ D by omega)
  have hcap := Nat.mul_le_mul_left (2 * m) hk
  omega

/-- At a failed width, the abundance budget for at most three fresh primes
forces deficiency six and exactly three distinct tail primes. -/
theorem firstBreakThreePrimeBudget {m S D p k : ℕ}
    (hm : 315 ≤ m) (hD : m = S + D) (hDpos : 0 < D) (hD6 : D % 6 = 0)
    (hm6 : m % 6 = 3) (hp : p % 2 = 1) (hgap : S < p + 5)
    (hhalf : m < 2 * p) (hk : k ≤ 3) (hbudget : p * D < 2 * m * k) :
    D = 6 ∧ k = 3 ∧ m ≤ p + 10 := by
  have hD' : D = 6 := by
    by_contra h
    have hprod := Nat.mul_le_mul_left p (show 12 ≤ D by omega)
    have hcap := Nat.mul_le_mul_left (2 * m) hk
    omega
  have hp' : m ≤ p + 10 := by omega
  have hk' : k = 3 := by
    by_contra h
    have hcap := Nat.mul_le_mul_left (2 * m) (show k ≤ 2 by omega)
    rw [hD'] at hbudget
    omega
  exact ⟨hD', hk', hp'⟩

/-- Clearing the denominators of `3/m < 2/(m-10) + 1/r`
leaves a uniform upper bound on the largest offset. -/
theorem firstBreakThreePrimeLargestBound {m r : ℕ} (hm : 315 ≤ m)
    (hmass : 3 * (m - 10) * r < m * (2 * r + (m - 10))) : r < m + 24 := by
  by_contra! h
  have hmul := Nat.mul_le_mul_left (m - 30) h
  zify [show 10 ≤ m by omega, show 30 ≤ m by omega] at hmul hmass hm
  nlinarith only [hmul, hmass, hm]

/-- Every odd full-core digit short of the upper fringe is attained,
with four possible exceptions at a covered deficiency-six core. -/
theorem firstBreakOddCoreDigit {m S x : ℕ} (hm : 1 < m) (hm2 : m % 2 = 1)
    (hD : m = S + 6) (hS : ∑ d ∈ m.properDivisors, d = S)
    (hx2 : x % 2 = 1) (hx : x + 3 ≤ m + S)
    (hc : ∀ y, 3 ≤ y → y + 3 ≤ S →
      ∃ t ⊆ m.properDivisors, ∑ d ∈ t, d = y) :
    (∃ t ⊆ m.divisors, ∑ d ∈ t, d = x) ∨ x + 8 = m ∨ x + 4 = m ∨
      x + 2 = m ∨ x = m + 2 := by
  have hsub := properDivisorsSubsetDivisors (show 0 < m by omega)
  have hmem : m ∈ m.divisors := Nat.mem_divisors.mpr ⟨dvd_rfl, by omega⟩
  by_cases hx1 : x = 1
  · exact Or.inl ⟨{1}, Finset.singleton_subset_iff.mpr (Nat.mem_divisors.mpr ⟨one_dvd _, by omega⟩),
      by simp [hx1]⟩
  by_cases hxS : x = S
  · exact Or.inl ⟨m.properDivisors, hsub, hS.trans hxS.symm⟩
  by_cases hxm : x = m
  · exact Or.inl ⟨{m}, Finset.singleton_subset_iff.mpr hmem, by simp [hxm]⟩
  by_cases hsmall : x + 3 ≤ S
  · obtain ⟨t, ht, hsum⟩ := hc x (by omega) hsmall
    exact Or.inl ⟨t, ht.trans hsub, hsum⟩
  by_cases hlarge : m + 3 ≤ x
  · obtain ⟨t, ht, hsum⟩ := hc (x - m) (by omega) (by omega)
    have hnot : m ∉ t := fun hd => (Nat.mem_properDivisors.mp (ht hd)).2.false
    refine Or.inl ⟨insert m t, Finset.insert_subset hmem (ht.trans hsub), ?_⟩
    rw [Finset.sum_insert hnot, hsum]
    omega
  omega

end OddWeird
