import CofactorCoverage

namespace OddWeird

open Finset

/-- An excess represented by three low coprime divisor layers implies
pseudoperfectness. The layers of weights `1`, `p`, and `p * q` may freely use
the full base divisor `m` because each weight is a proper divisor of `p * q * r`. -/
theorem pseudoperfectOfMixedRadixExcess {m p q r b₀ b₁ b₂ : ℕ}
    (hm : 0 < m) (hp : 1 < p) (hq : 1 < q) (hr : 1 < r) (hc : m.Coprime (p * q * r))
    (hd₀ : AttainedSum m.divisors b₀) (hd₁ : AttainedSum m.divisors b₁)
    (hd₂ : AttainedSum m.divisors b₂)
    (he : (∑ d ∈ (m * (p * q * r)).divisors, d) =
      2 * (m * (p * q * r)) + (b₀ + p * b₁ + p * q * b₂)) :
    (m * (p * q * r)).Pseudoperfect := by
  classical
  let k := p * q * r
  have hpq : p < p * q := by
    simpa only [mul_one] using Nat.mul_lt_mul_of_pos_left hq (show 0 < p by omega)
  have hpk : p * q < k := by
    dsimp only [k]
    simpa only [mul_one] using Nat.mul_lt_mul_of_pos_left hr (show 0 < p * q by positivity)
  have hk : 0 < k := by omega
  obtain ⟨S₀, hS₀, hs₀⟩ := hd₀
  obtain ⟨S₁, hS₁, hs₁⟩ := hd₁
  obtain ⟨S₂, hS₂, hs₂⟩ := hd₂
  let C (d : ℕ) : Finset ℕ := if d = 1 then S₀ else if d = p then S₁ else if d = p * q then S₂ else ∅
  have h₀ : C 1 = S₀ := by simp [C]
  have h₁ : C p = S₁ := by simp [C, ne_of_gt hp]
  have h₂ : C (p * q) = S₂ := by simp [C, ne_of_gt (hp.trans hpq), ne_of_gt hpq]
  have hother (d : ℕ) (hd : d ∉ ({1, p, p * q} : Finset ℕ)) : C d = ∅ := by
    simp only [mem_insert, mem_singleton, not_or] at hd
    simp [C, hd.1, hd.2.1, hd.2.2]
  have hC (d : ℕ) (_ : d ∈ k.divisors) : C d ⊆ m.divisors := by
    by_cases hd : d ∈ ({1, p, p * q} : Finset ℕ)
    · simp only [mem_insert, mem_singleton] at hd
      rcases hd with (rfl | rfl | rfl)
      · exact h₀ ▸ hS₀
      · exact h₁ ▸ hS₁
      · exact h₂ ▸ hS₂
    · rw [hother d hd]
      exact empty_subset _
  have hCk : m ∉ C k := by
    rw [hother]
    · exact notMem_empty _
    · simp only [mem_insert, mem_singleton, not_or]
      exact ⟨ne_of_gt (hp.trans (hpq.trans hpk)), ne_of_gt (hpq.trans hpk), ne_of_gt hpk⟩
  have hlayers : ({1, p, p * q} : Finset ℕ) ⊆ k.divisors := by
    intro d hd
    apply Nat.mem_divisors.mpr
    refine ⟨?_, hk.ne'⟩
    simp only [mem_insert, mem_singleton] at hd
    rcases hd with (rfl | rfl | rfl)
    · exact one_dvd _
    · exact (dvd_mul_right _ q).trans (dvd_mul_right _ r)
    · exact dvd_mul_right (p * q) r
  have hs : (∑ d ∈ k.divisors, d * ∑ x ∈ C d, x) = b₀ + p * b₁ + p * q * b₂ := by
    rw [← sum_subset hlayers (fun d _ hd => by simp [hother d hd])]
    have h1mem : 1 ∉ ({p, p * q} : Finset ℕ) := by
      simp [Ne.symm (ne_of_gt hp), Ne.symm (ne_of_gt (hp.trans hpq))]
    have hpmem : p ∉ ({p * q} : Finset ℕ) := by simp [ne_of_lt hpq]
    rw [sum_insert h1mem, sum_insert hpmem, sum_singleton, h₀, h₁, h₂, hs₀, hs₁, hs₂]
    omega
  obtain ⟨S, hS, hsum⟩ := hs ▸ attainedCoprimeDivisorLayers hm hk hc C hC hCk
  change (∑ d ∈ (m * k).divisors, d) = 2 * (m * k) + (b₀ + p * b₁ + p * q * b₂) at he
  have htot := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m * k)
  have hcomplement := sum_sdiff (f := fun d : ℕ => d) hS
  refine ⟨Nat.mul_pos hm hk, (m * k).properDivisors \ S, sdiff_subset, ?_⟩
  change (∑ d ∈ (m * k).properDivisors \ S, d) = m * k
  omega

/-- The three fresh prime shifts `m - 38`, `m - 32`, and `m - 26`
are certified by the mixed-radix digits `6370`, `1400`, and `180`. -/
theorem pseudoperfectOfCoveredThreePrimeShifts {m : ℕ} (hm : 6394 ≤ m)
    (hσ : (∑ d ∈ m.divisors, d) = 2 * m - 6)
    (hcover : ∀ x, 18 ≤ x → x ≤ m - 24 → AttainedSum m.properDivisors x)
    (hp : (m - 38).Prime) (hq : (m - 32).Prime) (hr : (m - 26).Prime)
    (hmp : m.Coprime (m - 38)) (hmq : m.Coprime (m - 32)) (hmr : m.Coprime (m - 26)) :
    (m * ((m - 38) * (m - 32) * (m - 26))).Pseudoperfect := by
  let p := m - 38
  let q := m - 32
  let r := m - 26
  have hpq : p < q := by dsimp [p, q]; omega
  have hqr : q < r := by dsimp [q, r]; omega
  have primeCoprime {a b : ℕ} (ha : 0 < a) (hb : b.Prime) (hab : a < b) : a.Coprime b :=
    (hb.coprime_iff_not_dvd.mpr fun hd => hab.not_ge (Nat.le_of_dvd ha hd)).symm
  have hpqc : p.Coprime q := primeCoprime hp.pos hq hpq
  have hprc : p.Coprime r := primeCoprime hp.pos hr (hpq.trans hqr)
  have hqrc : q.Coprime r := primeCoprime hq.pos hr hqr
  have hc : m.Coprime (p * q * r) := (hmp.mul_right hmq).mul_right hmr
  have sigPrime {a : ℕ} (ha : a.Prime) : (∑ d ∈ a.divisors, d) = a + 1 := by
    rw [ha.divisors, sum_insert (by simp [ha.ne_one.symm]), sum_singleton, add_comm]
  have hdigits (x : ℕ) (hx₀ : 18 ≤ x) (hx₁ : x ≤ m - 24) : AttainedSum m.divisors x := by
    obtain ⟨S, hS, hs⟩ := hcover x hx₀ hx₁
    exact ⟨S, hS.trans Nat.properDivisors_subset_divisors, hs⟩
  change (m * (p * q * r)).Pseudoperfect
  apply pseudoperfectOfMixedRadixExcess (by omega) hp.one_lt hq.one_lt hr.one_lt hc
    (hdigits 6370 (by decide) (by omega)) (hdigits 1400 (by decide) (by omega))
    (hdigits 180 (by decide) (by omega))
  rw [hc.sum_divisors_mul, (hprc.mul_left hqrc).sum_divisors_mul, hpqc.sum_divisors_mul,
    sigPrime hp, sigPrime hq, sigPrime hr, hσ]
  let t := m - 6394
  have ht : m = t + 6394 := by dsimp [t]; omega
  have hσt : 2 * m - 6 = 2 * t + 12782 := by omega
  have hpt : p = t + 6356 := by dsimp only [p]; omega
  have hqt : q = t + 6362 := by dsimp only [q]; omega
  have hrt : r = t + 6368 := by dsimp only [r]; omega
  change m - 38 = t + 6356 at hpt
  change m - 32 = t + 6362 at hqt
  change m - 26 = t + 6368 at hrt
  rw [hσt, hpt, hqt, hrt, ht]
  ring

end OddWeird
