import FangAnchorSupportTransfer
import PrimeCoordinates

/-! Excluding the loss of a factor of three in the six-prime 315 sector. -/

namespace OddWeirdSubproblems

private theorem anchor315TailWitness {p : ℕ} {ds : List ℕ}
    (hv : PrimeCoordinates [(3, 2), (5, 1), (7, 1), (p, 1)])
    (hok : divisorListOk (315 * p) ds = true)
    (hs : divisorSum [(3, 2), (5, 1), (7, 1), (p, 1)] = 2 * (315 * p) + ds.sum) :
    (315 * p).Pseudoperfect := by
  have hn : number [(3, 2), (5, 1), (7, 1), (p, 1)] = 315 * p := by
    simp [number, ← Nat.mul_assoc]
  obtain ⟨hnd, hproper⟩ := divisorListOk_sound hok
  apply pseudoperfect_of_excess_list (hn ▸ number_pos hv.1) hnd
  · intro d hd
    exact Nat.mem_properDivisors.mp (hproper (List.mem_toFinset.mpr hd))
  · rwa [← hn, ← divisorSum_eq hv, hn]

private theorem smallAnchor315TailPrime {p : ℕ} (hp : p.Prime) (hlo : 8 ≤ p)
    (hhi : p < 37) :
    p = 11 ∨ p = 13 ∨ p = 17 ∨ p = 19 ∨ p = 23 ∨ p = 29 ∨ p = 31 := by
  have h : ∀ q : Fin 37, q.val.Prime → 8 ≤ q.val →
      q.val = 11 ∨ q.val = 13 ∨ q.val = 17 ∨ q.val = 19 ∨ q.val = 23 ∨
        q.val = 29 ∨ q.val = 31 := by decide
  exact h ⟨p, hhi⟩ hp hlo

/-- Every prime from 11 through 31 gives a pseudoperfect multiple of 315. -/
theorem pseudoperfect_315_mul_prime_lt_37 {p : ℕ} (hp : p.Prime)
    (hlo : 8 ≤ p) (hhi : p < 37) : (315 * p).Pseudoperfect := by
  have hv : PrimeCoordinates [(3, 2), (5, 1), (7, 1), (p, 1)] := by
    constructor
    · intro x hx
      simp at hx
      rcases hx with rfl | rfl | rfl | rfl
      · decide
      · decide
      · decide
      · exact hp
    · simp [List.pairwise_cons, show 3 < p by omega, show 5 < p by omega,
        show 7 < p by omega]
  rcases smallAnchor315TailPrime hp hlo hhi with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact anchor315TailWitness (ds := [63, 495]) hv (by decide) (by decide)
  · exact anchor315TailWitness (ds := [91, 455]) hv (by decide) (by decide)
  · exact anchor315TailWitness (ds := [1, 45, 119, 357]) hv (by decide) (by decide)
  · exact anchor315TailWitness (ds := [1, 5, 105, 399]) hv (by decide) (by decide)
  · exact anchor315TailWitness (ds := [3, 483]) hv (by decide) (by decide)
  · exact anchor315TailWitness (ds := [15, 435]) hv (by decide) (by decide)
  · exact anchor315TailWitness (ds := [1, 3, 155, 279]) hv (by decide) (by decide)

/-- Every new prime of a weird multiple of 315 is at least 37. -/
theorem weird315_tail_prime_ge_37 {n p : ℕ} (hw : n.Weird) (h315 : 315 ∣ n)
    (hp : p ∈ n.primeFactors) (hlo : 8 ≤ p) : 37 ≤ p := by
  by_contra! hhi
  obtain ⟨hprime, hdvd, _⟩ := Nat.mem_primeFactors.mp hp
  have hc : (315 : ℕ).Coprime p := by
    rcases smallAnchor315TailPrime hprime hlo hhi with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      decide
  exact hw.2 (pseudoperfectOfDvd hw.1.pos (hc.mul_dvd_of_dvd_of_dvd h315 hdvd)
    (pseudoperfect_315_mul_prime_lt_37 hprime hlo hhi))

private theorem anchor105Coordinates {d : ℕ} (ho : Odd d) (h3 : d.factorization 3 = 1)
    (h5 : 5 ∣ d) (he5 : d.factorization 5 = 1) (h7 : 7 ∣ d)
    (he7 : d.factorization 7 = 1) :
    ∃ xs : Coordinates, primeCoordinates d = (3, 1) :: (5, 1) :: (7, 1) :: xs ∧
      ∀ x ∈ xs, 8 ≤ x.1 := by
  obtain ⟨ys, he, _, hmin⟩ := primeCoordinates_three_one_five ho h3 h5
  rw [he5] at he
  have hm7 : (7, 1) ∈ primeCoordinates d :=
    mem_primeCoordinates.mpr ⟨Nat.mem_primeFactors.mpr ⟨by decide, h7, ho.pos.ne'⟩, he7.symm⟩
  have hsorted := primeCoordinates_pairwise d
  rw [he, List.pairwise_cons, List.pairwise_cons] at hsorted
  rw [he, List.mem_cons, List.mem_cons] at hm7
  have hy := (hm7.resolve_left (by decide)).resolve_left (by decide)
  cases ys with
  | nil => simp at hy
  | cons y xs =>
    have hlo := hmin y (List.mem_cons_self)
    obtain ⟨hfirst, _⟩ := List.pairwise_cons.mp hsorted.2.2
    rcases List.mem_cons.mp hy with rfl | hy'
    · exact ⟨xs, he, fun x hx => hfirst x hx⟩
    · have hlt := hfirst (7, 1) hy'
      change y.1 < 7 at hlt
      omega

/-- A divisor of a rank-six odd weird multiple of 315 with the same prime support
and valuation one at three is deficient. -/
theorem deficient_of_weird315_divisor_three_once {n d : ℕ} (ho : Odd n) (hw : n.Weird)
    (hc : n.primeFactors.card = 6) (h315 : 315 ∣ n) (hd : d ∣ n)
    (hs : d.primeFactors = n.primeFactors) (h3 : d.factorization 3 = 1) : d.Deficient := by
  have hodd := ho.of_dvd_nat hd
  have h5mem : 5 ∈ d.primeFactors := by
    rw [hs]
    exact Nat.mem_primeFactors.mpr ⟨by decide, (by decide : 5 ∣ 315).trans h315, hw.1.pos.ne'⟩
  have h7mem : 7 ∈ d.primeFactors := by
    rw [hs]
    exact Nat.mem_primeFactors.mpr ⟨by decide, (by decide : 7 ∣ 315).trans h315, hw.1.pos.ne'⟩
  have h5 := Nat.dvd_of_mem_primeFactors h5mem
  have h7 := Nat.dvd_of_mem_primeFactors h7mem
  obtain ⟨_, he5, he7⟩ := weird315_exact_anchor hw h315
  have hle := (Nat.factorization_le_iff_dvd hodd.pos.ne' hw.1.pos.ne').mpr hd
  have hcap (p : ℕ) : d.factorization p ≤ n.factorization p := hle p
  have h5pos := Nat.Prime.factorization_pos_of_dvd (by decide) hodd.pos.ne' h5
  have h7pos := Nat.Prime.factorization_pos_of_dvd (by decide) hodd.pos.ne' h7
  obtain ⟨xs, he, hlo⟩ := anchor105Coordinates hodd h3 h5
    (by have := hcap 5; omega) h7 (by have := hcap 7; omega)
  have hlen := primeCoordinates_length d
  rw [he, hs, hc] at hlen
  have hlen' : xs.length = 3 := by simp only [List.length_cons] at hlen; omega
  have hmem (x : ℕ × ℕ) (hx : x ∈ xs) : x ∈ primeCoordinates d := by simp [he, hx]
  have hf : TailFits 37 xs := by
    apply tailFits_of_sorted (by decide)
    · intro x hx
      obtain ⟨p, a⟩ := x
      have hp := (mem_primeCoordinates.mp (hmem (p, a) hx)).1
      rw [hs] at hp
      exact weird315_tail_prime_ge_37 hw h315 hp (hlo (p, a) hx)
    · intro x hx
      obtain ⟨hp, ha⟩ := primeCoordinates_prime_pos (hmem x hx)
      exact ⟨hp, primeCoordinates_odd hodd (hmem x hx), ha⟩
    · have hsort := primeCoordinates_pairwise d
      rw [he, List.pairwise_cons, List.pairwise_cons, List.pairwise_cons] at hsort
      exact hsort.2.2.2
  have hupper := tail_prod_upper (by decide : 1 < 37) hf
  rw [hlen'] at hupper
  have hbound : ((primeCoordinates d).map fun x => index x.1 x.2).prod < 2 := by
    rw [he]
    simp only [List.map_cons, List.prod_cons]
    calc
      _ ≤ index 3 1 * (index 5 1 * (index 7 1 * tailUpper 37 3)) := by
        gcongr <;> exact index_nonneg _ _
      _ < 2 := by norm_num [index, powerSum, tailUpper, limitingIndex]
  have hv : PrimeCoordinates (primeCoordinates d) :=
    ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise d⟩
  have hnum : number (primeCoordinates d) = d := primeCoordinates_prod hodd.pos.ne'
  rw [coordinate_index_eq] at hbound
  rw [← hnum]
  apply (deficient_iff_divisorSum_lt hv).mpr
  have hpos : (0 : ℚ) < ↑(number (primeCoordinates d)) := by exact_mod_cast number_pos hv.1
  exact_mod_cast (div_lt_iff₀ hpos).mp hbound

/-- No odd weird number with six distinct prime factors is divisible by 315. -/
theorem noOddWeird_six_of_315 {n : ℕ} (ho : Odd n) (hw : n.Weird)
    (hc : n.primeFactors.card = 6) (h315 : 315 ∣ n) : False := by
  obtain ⟨d, hd, hodd, hdw, hprim, hs⟩ :=
    primitiveWeirdDivisor_samePrimeFactors_of_odd_card_le_six ho hw hc.le
  have hdc : d.primeFactors.card = 6 := by rw [hs, hc]
  have hdiv (p : ℕ) (hp : p.Prime) (h : p ∣ 315) : p ∣ d := by
    apply Nat.dvd_of_mem_primeFactors
    rw [hs]
    exact Nat.mem_primeFactors.mpr ⟨hp, h.trans h315, hw.1.pos.ne'⟩
  have h3prime : (3 : ℕ).Prime := by decide
  have hd3 := hdiv 3 h3prime (by decide)
  have hd5 := hdiv 5 (by decide) (by decide)
  have hd7 := hdiv 7 (by decide) (by decide)
  have h3pos := h3prime.factorization_pos_of_dvd hdw.1.pos.ne' hd3
  have hcap := ((Nat.factorization_le_iff_dvd hdw.1.pos.ne' hw.1.pos.ne').mpr hd) 3
  rw [(weird315_exact_anchor hw h315).1] at hcap
  obtain h3 | h3 : d.factorization 3 = 1 ∨ d.factorization 3 = 2 := by omega
  · exact (not_lt_of_gt hdw.1) (deficient_of_weird315_divisor_three_once ho hw hc h315 hd hs h3)
  · have hd9 : 9 ∣ d :=
      (h3prime.pow_dvd_iff_le_factorization hdw.1.pos.ne').mpr h3.ge
    have hd45 : 45 ∣ d :=
      (show Nat.Coprime 9 5 by decide).mul_dvd_of_dvd_of_dvd hd9 hd5
    have hd315 : 315 ∣ d :=
      (show Nat.Coprime 45 7 by decide).mul_dvd_of_dvd_of_dvd hd45 hd7
    exact noPrimitiveOddWeird_six_of_315 hodd hdw hprim hdc hd315

#print axioms pseudoperfect_315_mul_prime_lt_37
#print axioms weird315_tail_prime_ge_37
#print axioms deficient_of_weird315_divisor_three_once
#print axioms noOddWeird_six_of_315

end OddWeirdSubproblems
