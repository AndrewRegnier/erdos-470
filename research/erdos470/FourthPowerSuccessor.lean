import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.ZMod.Basic

namespace OddWeird

/-- Complementary divisors of a number equal to two modulo three have
opposite residues modulo three. -/
theorem threeDvdDivisorSumOfModThree {m : ℕ} (hm : m % 3 = 2) :
    3 ∣ ∑ d ∈ m.divisors, d := by
  let f (d : ℕ) := (d : ZMod 3)
  have hm' : (m : ZMod 3) = 2 := by
    have h := (ZMod.natCast_mod m 3)
    rw [hm] at h
    simpa using h.symm
  have hpair (d : ℕ) (hd : d ∈ m.divisors) : f d + f (m / d) = 0 := by
    have h := congrArg f (Nat.mul_div_cancel' (Nat.mem_divisors.mp hd).1)
    change ((d * (m / d) : ℕ) : ZMod 3) = m at h
    push_cast at h
    rw [hm'] at h
    exact (by decide : ∀ a b : ZMod 3, a * b = 2 → a + b = 0) _ _ h
  have hz := Finset.sum_eq_zero hpair
  rw [Finset.sum_add_distrib, Nat.sum_div_divisors] at hz
  have hs := (by decide : ∀ x : ZMod 3, x + x = 0 → x = 0) _ hz
  apply (ZMod.natCast_eq_zero_iff _ 3).mp
  push_cast
  exact hs

/-- The square root of the successor of an odd number of excess two
cannot be one modulo three. -/
theorem squareRootModThreeOfExcessTwo {n y : ℕ} (ho : Odd n) (hy : n + 1 = y^2)
    (he : ∑ d ∈ n.divisors, d = 2 * n + 2) : y % 3 ≠ 1 := by
  intro hy3
  have hypos : 0 < y := by
    by_contra! hh
    have : y = 0 := by omega
    simp [this] at hy
  have hpred : y - 1 + 1 = y := by omega
  have hn : n = (y-1)*(y+1) := by
    have h := congrArg (· * (y+1)) hpred
    nlinarith
  have heven : Even y := by
    rcases Nat.even_or_odd y with h | h
    · exact h
    · obtain ⟨a,ha⟩ := ho
      obtain ⟨b,hb⟩ := h.pow (n := 2)
      omega
  have hmod : (y+1)%2 = 1 := by
    obtain ⟨a,ha⟩ := heven
    omega
  have hc : (y-1).Coprime (y+1) := by
    apply Nat.coprime_of_dvd
    intro p hp hleft hright
    have hdiff := Nat.dvd_sub hright hleft
    rw [show y+1-(y-1)=2 by omega] at hdiff
    have := Nat.le_of_dvd (by decide : 0 < 2) hdiff
    have hp2 := hp.two_le
    have : p=2 := by omega
    subst p
    omega
  have hd := threeDvdDivisorSumOfModThree (m := y+1) (by omega)
  rw [hn, hc.sum_divisors_mul] at he
  have hd' := dvd_mul_of_dvd_right hd (∑ d ∈ (y-1).divisors, d)
  rw [he, ← hn, show 2*n+2=2*(n+1) by omega, hy] at hd'
  rcases Nat.prime_three.dvd_mul.mp hd' with h | h
  · omega
  · have := Nat.prime_three.dvd_of_dvd_pow h
    omega

/-- If an odd number of excess two has a fourth-power successor, that
successor must be divisible by three. -/
theorem threeDvdFourthRootOfExcessTwo {n x : ℕ} (ho : Odd n) (hx : n + 1 = x ^ 4)
    (he : ∑ d ∈ n.divisors, d = 2 * n + 2) : 3 ∣ x := by
  have h := squareRootModThreeOfExcessTwo (y := x^2) ho (by rw [hx]; ring) he
  by_contra h3
  have h0 := Nat.dvd_iff_mod_eq_zero.mpr.mt h3
  have hm := Nat.pow_mod x 2 3
  rcases (show x % 3 = 1 ∨ x % 3 = 2 by omega) with h1 | h1 <;>
    norm_num [h1] at hm <;> omega

end OddWeird
