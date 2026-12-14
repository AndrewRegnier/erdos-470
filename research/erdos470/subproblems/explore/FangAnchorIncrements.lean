import IntervalReplay
import PrimitiveDivisor

namespace OddWeirdSubproblems

open Finset

private theorem anchorWitness {fs : Coordinates} {ds : List ℕ}
    (hv : PrimeCoordinates fs) (hok : divisorListOk (number fs) ds = true)
    (hs : divisorSum fs = 2 * number fs + ds.sum) : (number fs).Pseudoperfect := by
  obtain ⟨hnd, hproper⟩ := divisorListOk_sound hok
  apply pseudoperfect_of_excess_list (number_pos hv.1) hnd
  · intro d hd
    exact Nat.mem_properDivisors.mp (hproper (List.mem_toFinset.mpr hd))
  · rwa [← divisorSum_eq hv]

private theorem anchorCoordinates {fs : Coordinates}
    (hp : (fs.map Prod.fst).all (fun q => decide q.Prime) = true)
    (hs : tightlySorted (fs.map Prod.fst) = true) : PrimeCoordinates fs := by
  simp only [List.all_eq_true, List.mem_map, decide_eq_true_eq] at hp
  exact ⟨fun x hx => hp x.1 ⟨x, hx, rfl⟩,
    (List.pairwise_map.mp (tightlySorted_pairwise hs))⟩

private theorem pp945 : (945 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 3), (5, 1), (7, 1)]) (ds := [3, 27])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

private theorem pp1575 : (1575 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 2), (5, 2), (7, 1)]) (ds := [1, 3, 7, 63])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

private theorem pp2205 : (2205 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 2), (5, 1), (7, 2)]) (ds := [1, 35])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

theorem anchor315_times_eleven_pseudoperfect : (3465 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 2), (5, 1), (7, 1), (11, 1)]) (ds := [63, 495])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

private theorem pp5775 : (5775 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 1), (5, 2), (7, 1), (11, 1)]) (ds := [1, 3, 75, 275])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

private theorem pp8085 : (8085 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 1), (5, 1), (7, 2), (11, 1)]) (ds := [1, 245])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

private theorem pp12705 : (12705 : ℕ).Pseudoperfect :=
  anchorWitness (fs := [(3, 1), (5, 1), (7, 1), (11, 2)]) (ds := [5, 121])
    (anchorCoordinates (by decide) (by decide)) (by decide) (by decide)

private theorem exactExponentOfAnchor {m n p a : ℕ} (hw : n.Weird) (hm : m ∣ n)
    (hp : p.Prime) (hd : p ^ a ∣ m) (hc : p.Coprime (m / p ^ a))
    (hnew : (m * p).Pseudoperfect) : n.factorization p = a := by
  have hlo := (hp.pow_dvd_iff_le_factorization hw.1.pos.ne').mp (hd.trans hm)
  by_contra! he
  have hpow := (hp.pow_dvd_iff_le_factorization hw.1.pos.ne').mpr
    (show a + 1 ≤ n.factorization p by omega)
  have hquot := (Nat.div_dvd_of_dvd hd).trans hm
  have hdiv := (hc.pow_left (a + 1)).mul_dvd_of_dvd_of_dvd hpow hquot
  have heq : p ^ (a + 1) * (m / p ^ a) = m * p := by
    rw [pow_succ, mul_right_comm, Nat.mul_div_cancel' hd]
  rw [heq] at hdiv
  exact hw.2 (pseudoperfectOfDvd hw.1.pos hdiv hnew)

/-- A weird multiple of 315 has the same exponents at 3, 5 and 7. -/
theorem weird315_exact_anchor {n : ℕ} (hw : n.Weird) (h : 315 ∣ n) :
    n.factorization 3 = 2 ∧ n.factorization 5 = 1 ∧ n.factorization 7 = 1 := by
  exact ⟨exactExponentOfAnchor hw h (by decide) (by decide) (by decide) pp945,
    exactExponentOfAnchor hw h (by decide) (by decide) (by decide) pp1575,
    exactExponentOfAnchor hw h (by decide) (by decide) (by decide) pp2205⟩

/-- A weird multiple of 1155 has the same exponents at all four anchor primes. -/
theorem weird1155_exact_anchor {n : ℕ} (hw : n.Weird) (h : 1155 ∣ n) :
    n.factorization 3 = 1 ∧ n.factorization 5 = 1 ∧ n.factorization 7 = 1 ∧
      n.factorization 11 = 1 := by
  exact ⟨exactExponentOfAnchor hw h (by decide) (by decide) (by decide) anchor315_times_eleven_pseudoperfect,
    exactExponentOfAnchor hw h (by decide) (by decide) (by decide) pp5775,
    exactExponentOfAnchor hw h (by decide) (by decide) (by decide) pp8085,
    exactExponentOfAnchor hw h (by decide) (by decide) (by decide) pp12705⟩

#print axioms weird315_exact_anchor
#print axioms weird1155_exact_anchor

end OddWeirdSubproblems
