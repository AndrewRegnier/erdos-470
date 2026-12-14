import PrimeFloor
import CoprimeThree
import ThreeOnceReplay
import NineDivisor
import NineThroughFourCertificate
import PrimitiveDivisor
import Mathlib.Tactic.IntervalCases

namespace OddWeirdSubproblems

theorem fifteen_dvd_of_not_nine {n : ℕ} (ho : Odd n) (ha : n.Abundant)
    (hc : n.primeFactors.card ≤ 5) (h9 : ¬ 9 ∣ n) : 15 ∣ n := by
  have h3 : 3 ∣ n := by
    by_contra h
    have hd := OddWeird.deficient_of_odd_of_primeFactors_card_le_five_of_not_three_dvd ho hc h
    exact (not_lt_of_gt ha) hd
  suffices h5 : 5 ∣ n by
    exact (show Nat.Coprime 3 5 by decide).mul_dvd_of_dvd_of_dvd h3 h5
  by_contra h5
  have hp3 : Nat.Prime 3 := by decide
  have hlo := hp3.factorization_pos_of_dvd ho.pos.ne' h3
  have hhi : ¬ 2 ≤ n.factorization 3 :=
    fun h => h9 ((hp3.pow_dvd_iff_le_factorization ho.pos.ne').mpr h)
  have he : n.factorization 3 = 1 := by omega
  obtain ⟨xs, hx, hmin⟩ := primeCoordinates_three ho h3
  have hlen := primeCoordinates_length n
  rw [hx, List.length_cons] at hlen
  have hlen' : xs.length ≤ 4 := by omega
  have hlocal (x : ℕ × ℕ) (hx' : x ∈ xs) : x.1.Prime ∧ Odd x.1 ∧ 0 < x.2 := by
    have hm : x ∈ primeCoordinates n := hx.symm ▸ List.mem_cons_of_mem _ hx'
    exact ⟨(primeCoordinates_prime_pos hm).1, primeCoordinates_odd ho hm,
      (primeCoordinates_prime_pos hm).2⟩
  have hpw := primeCoordinates_pairwise n
  rw [hx, List.pairwise_cons] at hpw
  have ht : TailFits 7 xs := by
    apply tailFits_of_sorted (by decide : 2 < 7) _ hlocal hpw.2
    intro x hx'
    obtain ⟨q, e⟩ := x
    have hmem : (q, e) ∈ primeCoordinates n := hx.symm ▸ List.mem_cons_of_mem _ hx'
    have hd := Nat.dvd_of_mem_primeFactors (mem_primeCoordinates.mp hmem).1
    have hn5 : q ≠ 5 := fun hh => h5 (hh ▸ hd)
    obtain ⟨a, hab⟩ := (hlocal (q, e) hx').2.1
    have hq := hmin (q, e) hx'
    omega
  have hf : RankFloor [7, 11, 13, 17] xs := rankFloor_of_steps (by decide +kernel) ht
  have hb := floorIndex_upper hf hlen' (by
    intro p hp
    simp at hp
    rcases hp with rfl | rfl | rfl | rfl <;> decide)
  have hwhole :
      ((primeCoordinates n).map fun x => index x.1 x.2).prod < 2 := by
    rw [hx, he, List.map_cons, List.prod_cons]
    refine (mul_le_mul_of_nonneg_left hb (index_nonneg _ _)).trans_lt ?_
    decide +kernel
  have hcoords : PrimeCoordinates (primeCoordinates n) :=
    ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
  have hn : number (primeCoordinates n) = n := primeCoordinates_prod ho.pos.ne'
  rw [coordinate_index_eq, divisorSum_eq hcoords, hn, ← Nat.abundancyIndex] at hwhole
  exact (Nat.abundant_iff_two_lt_abundancyIndex.mp ha).not_ge hwhole.le

theorem noPrimitiveWeird_throughFiveOfNineRoots
    (roots : ∀ r ≤ 4, (⟨[⟨3, 2, false⟩], 5, r⟩ : Box).Closed)
    (n : ℕ) (ho : Odd n) (ha : n.Abundant) (hc : n.primeFactors.card ≤ 5)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) : n.Pseudoperfect := by
  by_cases h9 : 9 ∣ n
  · by_contra hnp
    exact noPrimitiveWeird_nine_of_roots roots ho ⟨ha, hnp⟩ hc hproper h9
  · exact primitiveAbundant_fifteen_not_nine n ho ha hc hproper
      (fifteen_dvd_of_not_nine ho ha hc h9) h9

theorem oddWeird_primeDivisorNcard_ge_five (n : ℕ) (ho : Odd n) (hw : n.Weird) :
    5 ≤ {p : ℕ | p ∈ n.divisors ∧ p.Prime}.ncard := by
  rw [primeDivisorNcard]
  by_contra! hc
  obtain ⟨d, hd, hdw, hprim⟩ := primitiveWeirdDivisor hw
  have hcard := Finset.card_le_card (Nat.primeFactors_mono hd hw.1.pos.ne')
  have hodd := ho.of_dvd_nat hd
  by_cases h9 : 9 ∣ d
  · apply noPrimitiveWeird_nine_of_roots (k := 3) _ hodd hdw (by omega) hprim h9
    intro r hr
    interval_cases r
    · exact nineSmallComputed0
    · exact nineSmallComputed1
    · exact nineSmallComputed2
    · exact nineSmallComputed3
  · have h15 := fifteen_dvd_of_not_nine hodd hdw.1 (by omega) h9
    exact hdw.2 (primitiveAbundant_fifteen_not_nine d hodd hdw.1 (by omega) hprim h15 h9)

end OddWeirdSubproblems
