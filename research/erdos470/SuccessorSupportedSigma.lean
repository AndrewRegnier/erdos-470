import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.Ring

namespace OddWeird

private def geom (p n : ℕ) : ℕ := ∑ i ∈ Finset.range n, p ^ i

private theorem geom_dvd_of_length_dvd {p m n : ℕ} (h : m ∣ n) :
    geom p m ∣ geom p n := by
  obtain ⟨k, rfl⟩ := h
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    unfold geom at *
    rw [Nat.mul_succ, Finset.sum_range_add]
    simp_rw [pow_add, ← Finset.mul_sum]
    exact dvd_add ih (dvd_mul_left _ _)

private theorem geom_gt_one {p n : ℕ} (hp : 1 < p) (hn : 1 < n) :
    1 < geom p n := by
  have h := Finset.single_le_sum (f := fun i : ℕ => p ^ i) (fun i _ => Nat.zero_le _)
    (Finset.mem_range.mpr hn)
  exact hp.trans_le (by simpa only [geom, pow_one] using h)

private theorem geom_odd_length {p : ℕ} (k : ℕ) :
    ∃ u, geom p (2*k+1) = (p+1)*u + 1 := by
  induction k with
  | zero => exact ⟨0, by simp [geom]⟩
  | succ k ih =>
    obtain ⟨u, hu⟩ := ih
    unfold geom at *
    rw [show 2*(k+1)+1 = ((2*k+1)+1)+1 by omega, geom_sum_succ, geom_sum_succ, hu]
    exact ⟨p^2*u+p, by ring⟩

private theorem geom_odd_length_has_fresh_prime {p k : ℕ} (hp : 1 < p)
    (hk : 0 < k) : ∃ q, q.Prime ∧ q ∣ geom p (2*k+1) ∧ ¬q ∣ p+1 := by
  have hgt := geom_gt_one hp (n := 2*k+1) (by omega)
  obtain ⟨q, hq, hdiv⟩ := Nat.exists_prime_and_dvd hgt.ne'
  refine ⟨q, hq, hdiv, ?_⟩
  intro hqp
  obtain ⟨u, hu⟩ := geom_odd_length (p := p) k
  rw [hu] at hdiv
  have h := Nat.dvd_sub hdiv (dvd_mul_of_dvd_left hqp u)
  simp at h
  exact hq.ne_one h

private theorem geom_four_has_fresh_prime {p : ℕ} (hp : 1 < p) (ho : Odd p) :
    ∃ q, q.Prime ∧ q ∣ geom p 4 ∧ ¬q ∣ p+1 := by
  obtain ⟨t, ht⟩ := ho
  let d := 2*t*(t+1)+1
  have hd : 1 < d := by
    have ht0 : 0 < t := by omega
    have : 0 < (2*t)*(t+1) := Nat.mul_pos (by omega) (Nat.succ_pos t)
    omega
  have hodd : Odd d := ⟨t*(t+1), by dsimp [d]; ring⟩
  have hsquare : p^2+1 = 2*d := by rw [ht]; dsimp [d]; ring
  have hfour : geom p 4 = (p+1)*(p^2+1) := by
    unfold geom
    rw [geom_sum_succ (n := 3), geom_sum_succ (n := 2), geom_sum_succ (n := 1),
      geom_sum_succ (n := 0)]
    simp
    ring
  obtain ⟨q, hq, hqd⟩ := Nat.exists_prime_and_dvd hd.ne'
  have hqsquare : q ∣ p^2+1 := hsquare ▸ dvd_mul_of_dvd_right hqd 2
  refine ⟨q, hq, ?_, ?_⟩
  · rw [hfour]
    exact dvd_mul_of_dvd_right hqsquare (p+1)
  · intro hqp
    have heq : p^2 + 1 = (p-1)*(p+1) + 2 := by
      have hpred : p-1 = 2*t := by omega
      rw [hpred, ht]
      ring
    rw [heq] at hqsquare
    have hq2 := Nat.dvd_sub hqsquare (dvd_mul_of_dvd_right hqp (p-1))
    have hqd2 : q ∣ 2 := by simpa using hq2
    have hqe := (Nat.prime_dvd_prime_iff_eq hq Nat.prime_two).mp hqd2
    subst q
    exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hqd)

/-- A positive power of an odd prime has a divisor sum supported on the prime
successor only at exponent one. -/
theorem primePowerExponent_eq_one_of_successorSupport {p a : ℕ}
    (hp : p.Prime) (ho : Odd p) (ha : 0 < a)
    (hs : ∀ q : ℕ, q.Prime → q ∣ (∑ d ∈ (p ^ a).divisors, d) → q ∣ p+1) :
    a = 1 := by
  simp only [Nat.sum_divisors_prime_pow hp] at hs
  change ∀ q : ℕ, q.Prime → q ∣ geom p (a+1) → q ∣ p+1 at hs
  by_contra hne
  rcases Nat.even_or_odd a with he | hodd
  · obtain ⟨k, hk⟩ := he
    have hkpos : 0 < k := by omega
    have hlen : a+1 = 2*k+1 := by omega
    obtain ⟨q, hq, hdiv, hnot⟩ := geom_odd_length_has_fresh_prime hp.one_lt hkpos
    exact hnot (hs q hq (hlen ▸ hdiv))
  · obtain ⟨k, hk⟩ := hodd
    have hlen : a+1 = 2*(k+1) := by omega
    rcases Nat.even_or_odd (k+1) with hm | hm
    · obtain ⟨j, hj⟩ := hm
      have h4 : 4 ∣ a+1 := ⟨j, by omega⟩
      obtain ⟨q, hq, hdiv, hnot⟩ := geom_four_has_fresh_prime hp.one_lt ho
      exact hnot (hs q hq (hdiv.trans (geom_dvd_of_length_dvd h4)))
    · obtain ⟨j, hj⟩ := hm
      have hjpos : 0 < j := by omega
      have hd : 2*j+1 ∣ a+1 := ⟨2, by omega⟩
      obtain ⟨q, hq, hdiv, hnot⟩ := geom_odd_length_has_fresh_prime hp.one_lt hjpos
      exact hnot (hs q hq (hdiv.trans (geom_dvd_of_length_dvd hd)))

end OddWeird
