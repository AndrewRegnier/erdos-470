import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Data.Nat.Squarefree
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.FieldTheory.Finite.Basic

namespace OddWeird

private abbrev residue (l n : ℕ) : ZMod l := (∑ d ∈ n.divisors, d : ℕ)

private theorem primeResidue {l p : ℕ} (hl : l.Prime) (hp : p.Prime) (k : ℕ) :
    residue l (p^(k*(l-1))) = if (p : ZMod l) = 1 then 1-(k : ZMod l) else 1 := by
  let : Fact l.Prime := ⟨hl⟩
  have hv : ((l-1 : ℕ) : ZMod l) = -1 := by
    rw [Nat.cast_sub (by have := hl.one_lt; omega), ZMod.natCast_self, Nat.cast_one, zero_sub]
  unfold residue
  rw [Nat.sum_divisors_prime_pow hp]
  push_cast
  split_ifs with h
  · simp [h, hv, sub_eq_add_neg, add_comm]
  · by_cases hz : (p : ZMod l) = 0
    · simp [hz, geom_sum_succ]
    have hg := geom_sum_mul (p : ZMod l) (k*(l-1)+1)
    rw [pow_succ, Nat.mul_comm k, pow_mul, ZMod.pow_card_sub_one_eq_one hz,
      one_pow, one_mul] at hg
    rw [Nat.mul_comm k]
    exact mul_right_cancel₀ (sub_ne_zero.mpr h) (hg.trans (one_mul _).symm)

private theorem squarefreeResidue {l : ℕ} (hl : l.Prime) (k : ℕ)
    (hk : k = 1 ∨ k = 2) (x : ℕ) (hx : Squarefree x) :
    residue l (x^(k*(l-1))) = 0 ∨ (residue l (x^(k*(l-1))))^2 = 1 := by
  revert hx
  induction x using Nat.recOnPrimeCoprime with
  | zero => simp
  | prime_pow p a hp =>
    intro hx
    by_cases ha : a = 0
    · simp [ha, residue]
    obtain ⟨_, rfl⟩ := (Nat.squarefree_pow_iff hp.ne_one ha).mp hx
    rw [pow_one, primeResidue hl hp]
    rcases hk with rfl | rfl <;> split_ifs <;> norm_num
  | coprime a b ha hb hc ih1 ih2 =>
    intro hx
    have h₁ := ih1 (hx.squarefree_of_dvd (dvd_mul_right a b))
    have h₂ := ih2 (hx.squarefree_of_dvd (dvd_mul_left b a))
    rw [mul_pow]
    unfold residue at *
    rw [(hc.pow _ _).sum_divisors_mul, Nat.cast_mul, mul_pow]
    rcases h₁ with h | h <;> rcases h₂ with j | j <;> simp only [h, j, zero_mul, mul_zero, one_mul, true_or, or_true]

/-- For an odd prime at least five, an excess divisible by that prime
is impossible on these powers of cube-free, coprime-to-the-prime bases. -/
theorem noPrimeExcessCubeFreeRoot {l y z e : ℕ} (hl : l.Prime) (hl5 : 5 ≤ l)
    (hy : Squarefree y) (hz : Squarefree z) (hc : y.Coprime z)
    (hn : ¬l ∣ y*z^2) (he : l ∣ e) :
    (∑ d ∈ ((y*z^2)^(l-1)).divisors, d) ≠ 2*(y*z^2)^(l-1)+e := by
  let : Fact l.Prime := ⟨hl⟩
  intro h
  have a := squarefreeResidue hl 1 (Or.inl rfl) y hy
  have b := squarefreeResidue hl 2 (Or.inr rfl) z hz
  rw [one_mul] at a
  have hn' := (ZMod.natCast_eq_zero_iff (y*z^2) l).not.mpr hn
  have he' := (ZMod.natCast_eq_zero_iff e l).2 he
  have H : residue l ((y*z^2)^(l-1)) = 2 := by
    unfold residue
    rw [h, Nat.cast_add, Nat.cast_mul, Nat.cast_pow,
      ZMod.pow_card_sub_one_eq_one hn', he']
    norm_num
  unfold residue at a b H
  rw [mul_pow, ← pow_mul, (hc.pow _ _).sum_divisors_mul] at H
  rw [Nat.cast_mul] at H
  have two : (2 : ZMod l) ≠ 0 := by
    change ((2 : ℕ) : ZMod l) ≠ 0
    rw [Ne, ZMod.natCast_eq_zero_iff]
    exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega)
  have three : (3 : ZMod l) ≠ 0 := by
    change ((3 : ℕ) : ZMod l) ≠ 0
    rw [Ne, ZMod.natCast_eq_zero_iff]
    exact Nat.not_dvd_of_pos_of_lt (by decide) (by omega)
  rcases a with h | h <;> rcases b with j | j
  · rw [h, zero_mul] at H; exact two H.symm
  · rw [h, zero_mul] at H; exact two H.symm
  · rw [j, mul_zero] at H; exact two H.symm
  · apply three
    have eq := congrArg (· ^ 2) H
    rw [mul_pow, h, j] at eq
    linear_combination -eq

/-- With exact prime excess, divisibility by the prime also gives an
explicit complement representing the number. -/
theorem notWeirdPrimeExcessCubeFreeRoot {l y z : ℕ} (hl : l.Prime) (hl5 : 5 ≤ l)
    (hy : Squarefree y) (hz : Squarefree z) (hc : y.Coprime z)
    (he : (∑ d ∈ ((y*z^2)^(l-1)).divisors, d) = 2*(y*z^2)^(l-1)+l) :
    ¬ ((y*z^2)^(l-1)).Weird := by
  by_cases hd : l ∣ y*z^2
  · let n := (y*z^2)^(l-1)
    change ¬ n.Weird
    change (∑ d ∈ n.divisors, d) = 2*n+l at he
    intro hw
    have hn : 0 < n := by
      by_contra! h
      have hh : n = 0 := by omega
      simp [hh] at he
      omega
    have he₁ : 0 < l-1 := by omega
    have hd' : l ∣ n := hd.trans (dvd_pow_self _ (by omega))
    have hlt : l < n := by
      have hle := Nat.le_of_dvd hn hd'
      by_contra! hu
      have hh : n = l := by omega
      rw [hh] at he
      rw [show (∑ d ∈ l.divisors, d) = l+1 by
        rw [hl.divisors]; simp [hl.ne_one.symm, Nat.add_comm]] at he
      omega
    have hs : {l} ⊆ n.properDivisors := by
      simpa using (Nat.mem_properDivisors.mpr ⟨hd',hlt⟩)
    have hsum := Finset.sum_sdiff (f := fun d : ℕ => d) hs
    simp only [Finset.sum_singleton] at hsum
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at he
    exact hw.2 ⟨hn, n.properDivisors \ {l}, Finset.sdiff_subset, by omega⟩
  · exact (noPrimeExcessCubeFreeRoot hl hl5 hy hz hc hd (dvd_refl l) he).elim

end OddWeird
