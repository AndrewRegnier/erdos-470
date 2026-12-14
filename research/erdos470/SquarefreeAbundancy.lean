import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.Nat.Squarefree
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring

namespace OddWeird

open ArithmeticFunction

private theorem primeNotDvdSigmaOfLe {p n : ℕ} (hp : p.Prime) (hpo : Odd p)
    (hn : Squarefree n) (hno : Odd n) (hle : ∀ q ∈ n.primeFactors, q ≤ p) :
    ¬ p ∣ sigma 1 n := by
  rw [← isMultiplicative_sigma.prod_primeFactors hn]
  refine hp.prime.not_dvd_finsetProd fun q hq hdiv => ?_
  have hq' := Nat.prime_of_mem_primeFactors hq
  have hqo := Nat.odd_iff.mp (hno.of_dvd_nat (Nat.dvd_of_mem_primeFactors hq))
  rw [sigma_one_apply, hq'.sum_divisors] at hdiv
  obtain ⟨k, hk⟩ := hdiv
  have hqle := hle q hq
  have hp2 := hp.two_le
  -- Since q + 1 < 2 * p, the only possible positive multiple is p.
  have hk2 : k < 2 := by
    by_contra! h
    have hmul := Nat.mul_le_mul_left p h
    rw [← hk] at hmul
    omega
  have hk1 : k = 1 := by
    by_contra h
    have hz : k = 0 := by omega
    simp [hz] at hk
  have hpo' := Nat.odd_iff.mp hpo
  simp only [hk1, mul_one] at hk
  omega

private theorem eqOfCoprimeSigmaCrossMul {m n : ℕ} (hm : Squarefree m) (hn : Squarefree n)
    (hmo : Odd m) (hno : Odd n) (hcop : m.Coprime n)
    (h : sigma 1 m * n = sigma 1 n * m) : m = n := by
  let support := m.primeFactors ∪ n.primeFactors
  by_cases hs : support.Nonempty
  · let p := support.max' hs
    have hmem : p ∈ support := support.max'_mem hs
    have hmle : ∀ q ∈ m.primeFactors, q ≤ p := fun q hq =>
      support.le_max' q (Finset.mem_union_left _ hq)
    have hnle : ∀ q ∈ n.primeFactors, q ≤ p := fun q hq =>
      support.le_max' q (Finset.mem_union_right _ hq)
    have step {a b : ℕ} (ha : Squarefree a) (hao : Odd a) (hab : a.Coprime b)
        (hp_mem : p ∈ a.primeFactors) (hle : ∀ q ∈ a.primeFactors, q ≤ p)
        (heq : sigma 1 a * b = sigma 1 b * a) : False := by
      obtain ⟨hp, hpa, _⟩ := Nat.mem_primeFactors.mp hp_mem
      have hps := primeNotDvdSigmaOfLe hp (hao.of_dvd_nat hpa) ha hao hle
      have hpd : p ∣ sigma 1 a * b := heq ▸ dvd_mul_of_dvd_right hpa _
      have hpb := (hp.dvd_mul.mp hpd).resolve_left hps
      have hg := Nat.dvd_gcd hpa hpb
      rw [hab.gcd_eq_one] at hg
      exact hp.not_dvd_one hg
    exact (Finset.mem_union.mp hmem).elim
      (fun hp => (step hm hmo hcop hp hmle h).elim)
      (fun hp => (step hn hno hcop.symm hp hnle h.symm).elim)
  · have hempty := Finset.not_nonempty_iff_eq_empty.mp hs
    obtain ⟨hmEmpty, hnEmpty⟩ := Finset.union_eq_empty.mp hempty
    have hm1 := (Nat.primeFactors_eq_empty.mp hmEmpty).resolve_left hm.ne_zero
    have hn1 := (Nat.primeFactors_eq_empty.mp hnEmpty).resolve_left hn.ne_zero
    exact hm1.trans hn1.symm

/-- The abundancy index is injective on odd squarefree natural numbers. -/
theorem oddSquarefreeEqOfDivisorSumCrossMul {m n : ℕ}
    (hm : Squarefree m) (hn : Squarefree n) (hmo : Odd m) (hno : Odd n)
    (h : (∑ d ∈ m.divisors, d) * n = (∑ d ∈ n.divisors, d) * m) : m = n := by
  let d := m.gcd n
  let a := m / d
  let b := n / d
  have hda : a * d = m := Nat.div_mul_cancel (Nat.gcd_dvd_left m n)
  have hdb : b * d = n := Nat.div_mul_cancel (Nat.gcd_dvd_right m n)
  have hd : 0 < d := Nat.pos_of_ne_zero (Nat.gcd_ne_zero_left hm.ne_zero)
  obtain ⟨had, ha, _⟩ := Nat.squarefree_mul_iff.mp (hda.symm ▸ hm)
  obtain ⟨hbd, hb, _⟩ := Nat.squarefree_mul_iff.mp (hdb.symm ▸ hn)
  have hao := hmo.of_dvd_nat (hda ▸ dvd_mul_right a d)
  have hbo := hno.of_dvd_nat (hdb ▸ dvd_mul_right b d)
  have hcop : a.Coprime b := Nat.coprime_div_gcd_div_gcd hd
  simp only [← sigma_one_apply] at h
  rw [← hda, ← hdb, isMultiplicative_sigma.map_mul_of_coprime had,
    isMultiplicative_sigma.map_mul_of_coprime hbd] at h
  have heq : (sigma 1 d * d) * (sigma 1 a * b) = (sigma 1 d * d) * (sigma 1 b * a) := by
    ring_nf at h ⊢
    exact h
  have hab := Nat.eq_of_mul_eq_mul_left (Nat.mul_pos (sigma_pos_iff.mpr hd) hd) heq
  have h' := eqOfCoprimeSigmaCrossMul ha hb hao hbo hcop hab
  rw [← hda, ← hdb, h']

end OddWeird
