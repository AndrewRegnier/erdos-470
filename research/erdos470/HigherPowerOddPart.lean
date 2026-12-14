import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.Multiplicity

namespace OddWeird

private theorem geomSum_mod_two {p : ℕ} (hp : Odd p) (n : ℕ) :
    (∑ i ∈ Finset.range n, p ^ i) % 2 = n % 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Nat.add_mod, ih, Nat.odd_iff.mp (hp.pow (n := n))]
    omega

private theorem succ_le_two_pow (k : ℕ) : k + 1 ≤ (2 : ℕ) ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Nat.mul_two]
    have hpos : 0 < (2 : ℕ) ^ k := Nat.pow_pos (by decide)
    omega

/-- An even-length geometric sum at an odd base has the valuation of the successor
of the base plus the valuation of the half-length. -/
theorem padicValNatTwoGeomSumEvenLength {p m : ℕ} (hp : 1 < p) (ho : Odd p)
    (hm : 0 < m) :
    padicValNat 2 (∑ i ∈ Finset.range (2*m), p ^ i) =
      padicValNat 2 (p+1) + padicValNat 2 m := by
  have hsum : (∑ i ∈ Finset.range (2*m), p ^ i) ≠ 0 := by
    have hmem : 0 ∈ Finset.range (2*m) := Finset.mem_range.mpr (by omega)
    have := Finset.single_le_sum (f := fun i : ℕ => p ^ i) (fun i _ => Nat.zero_le _) hmem
    simpa using (show 0 < (∑ i ∈ Finset.range (2*m), p ^ i) from
      (by decide : 0 < 1).trans_le (by simpa only [pow_zero] using this)).ne'
  have hpred : p - 1 ≠ 0 := by omega
  have hm0 := hm.ne'
  have hn0 : 2*m ≠ 0 := by omega
  have he : Even (2*m) := ⟨m, by omega⟩
  have hnd : ¬2 ∣ p := fun h => (Nat.not_even_iff_odd.mpr ho) (even_iff_two_dvd.mpr h)
  have h := padicValNat.pow_two_sub_one hp hnd hn0 he
  rw [← geom_sum_mul_of_one_le (by omega : 1 ≤ p), padicValNat.mul hsum hpred,
    padicValNat.mul (by decide : (2 : ℕ) ≠ 0) hm0, padicValNat_self] at h
  omega

/-- For an odd prime to exponent at least two, the cube of the odd part of its
divisor sum is at least the prime power itself. -/
theorem primePower_le_oddPart_divisorSum_cube {p a v c : ℕ} (hp : p.Prime) (ho : Odd p)
    (ha : 2 ≤ a) (hc : Odd c)
    (h : (∑ d ∈ (p ^ a).divisors, d) = 2^v*c) :
    p ^ a ≤ c ^ 3 := by
  rw [Nat.sum_divisors_prime_pow hp] at h
  have hcpos : 0 < c := by
    rw [Nat.odd_iff] at hc
    omega
  have hcnd : ¬2 ∣ c := fun h => (Nat.not_even_iff_odd.mpr hc) (even_iff_two_dvd.mpr h)
  have hval : padicValNat 2 (∑ i ∈ Finset.range (a+1), p ^ i) = v := by
    rw [h, padicValNat.mul (pow_ne_zero _ (by decide)) hcpos.ne',
      padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd hcnd, add_zero]
  by_cases he : Even a
  · have hodd : Odd (a+1) := he.add_odd odd_one
    have hsodd : Odd (∑ i ∈ Finset.range (a+1), p ^ i) := by
      rw [Nat.odd_iff, geomSum_mod_two ho, Nat.odd_iff.mp hodd]
    have hval_zero : padicValNat 2 (∑ i ∈ Finset.range (a+1), p ^ i) = 0 :=
      padicValNat.eq_zero_of_not_dvd (fun h =>
        (Nat.not_even_iff_odd.mpr hsodd) (even_iff_two_dvd.mpr h))
    have hv : v = 0 := hval.symm.trans hval_zero
    rw [hv, pow_zero, one_mul, Finset.sum_range_succ] at h
    have hpc : p^a ≤ c := by omega
    have hcc : c ≤ c^3 := by
      simpa only [pow_one] using Nat.pow_le_pow_right hcpos (by decide : 1 ≤ 3)
    exact hpc.trans hcc
  · obtain ⟨k, hak⟩ := Nat.not_even_iff_odd.mp he
    subst a
    have hlen : 2*k+1+1 = 2*(k+1) := by omega
    rw [hlen, padicValNatTwoGeomSumEvenLength hp.one_lt ho (Nat.succ_pos k)] at hval
    have h2v : 2^v ≤ (p+1)*(k+1) := by
      rw [← hval, pow_add]
      exact Nat.mul_le_mul
        (Nat.le_of_dvd (Nat.succ_pos p) pow_padicValNat_dvd)
        (Nat.le_of_dvd (Nat.succ_pos k) pow_padicValNat_dvd)
    have hlast : (p+1)*p^(2*k) ≤ ∑ i ∈ Finset.range (2*k+1+1), p^i := by
      rw [Finset.sum_range_succ, Finset.sum_range_succ, pow_succ', Nat.add_mul, one_mul]
      omega
    have hmul := hlast.trans (h ▸ Nat.mul_le_mul_right c h2v)
    rw [mul_assoc] at hmul
    have hsmall := Nat.le_of_mul_le_mul_left hmul (Nat.succ_pos p)
    have hk : k + 1 ≤ p ^ k := (succ_le_two_pow k).trans (Nat.pow_le_pow_left hp.two_le k)
    have hsq := hsmall.trans (Nat.mul_le_mul_right c hk)
    rw [mul_comm 2 k, pow_mul, pow_two] at hsq
    have hpc := Nat.le_of_mul_le_mul_left hsq (Nat.pow_pos hp.pos)
    calc
      p ^ (2*k+1) ≤ p ^ (k*3) := Nat.pow_le_pow_right hp.pos (by omega)
      _ = (p^k)^3 := pow_mul p k 3
      _ ≤ c^3 := Nat.pow_le_pow_left hpc 3

end OddWeird
