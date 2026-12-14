import Excess
import Mathlib.Algebra.Ring.GeomSum

namespace OddWeird

/-- The cofactor of `p` in `(p + 1)^k - 1`. -/
def successorPowerCofactor (p k : ℕ) : ℕ := ∑ i ∈ Finset.range k, (p + 1)^i

theorem successorPowerCofactor_mul_add_one (p k : ℕ) :
    p * successorPowerCofactor p k + 1 = (p + 1)^k := by
  rw [Nat.mul_comm p]
  exact geom_sum_mul_add p k

theorem successorPowerCofactor_mul (p k : ℕ) :
    p * successorPowerCofactor p k = (p + 1)^k - 1 := by
  have h := successorPowerCofactor_mul_add_one p k
  omega

theorem successorPowerCofactor_modEq (p k : ℕ) :
    successorPowerCofactor p k ≡ k [MOD p] := by
  apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
  simp [successorPowerCofactor]

theorem successorPowerCofactor_odd {p k : ℕ} (ho : Odd p) (hk : 0 < k) :
    Odd (successorPowerCofactor p k) := by
  have he : Even (p + 1) := by
    obtain ⟨a, ha⟩ := ho
    exact ⟨a + 1, by omega⟩
  have he' : Even (p * successorPowerCofactor p k + 1) := by
    rw [successorPowerCofactor_mul_add_one]
    exact Nat.even_pow.mpr ⟨he, hk.ne'⟩
  exact (Nat.odd_mul.mp (Nat.not_even_iff_odd.mp (Nat.even_add_one.mp he'))).2

/-- Multiplying the geometric cofactor by `p` gives excess two exactly when
the cofactor divisor sum is `2 * (p + 1)^(k - 1)`. -/
theorem successorPowerExcessTwoIff {p k : ℕ} (hp : p.Prime) (hk : 2 ≤ k)
    (hpk : ¬p ∣ k) :
    let m := successorPowerCofactor p k
    (∑ d ∈ m.divisors, d) = 2 * (p + 1)^(k - 1) ↔
      (∑ d ∈ (p * m).divisors, d) = 2 * (p * m + 1) := by
  dsimp only
  have hc : p.Coprime (successorPowerCofactor p k) := by
    apply hp.coprime_iff_not_dvd.mpr
    intro hm
    have hmod := successorPowerCofactor_modEq p k
    exact hpk (Nat.modEq_zero_iff_dvd.mp (hmod.symm.trans (Nat.modEq_zero_iff_dvd.mpr hm)))
  have hsp : ∑ d ∈ p.divisors, d = p + 1 := by
    rw [hp.divisors]
    simp [hp.ne_one.symm, add_comm]
  have hpow : 2 * (p + 1)^k = (p + 1) * (2 * (p + 1)^(k - 1)) := by
    calc
      2 * (p + 1)^k = 2 * ((p + 1)^(k - 1) * (p + 1)) := by
        rw [← pow_succ, show k - 1 + 1 = k by omega]
      _ = _ := by ac_rfl
  rw [hc.sum_divisors_mul, hsp, successorPowerCofactor_mul_add_one, hpow]
  exact ⟨congrArg ((p + 1) * ·), Nat.eq_of_mul_eq_mul_left (by omega)⟩

/-- A matching divisor sum for the geometric cofactor gives an odd weird
number at `(p + 1)^k - 1`. -/
theorem oddWeirdOfSuccessorPower {p k : ℕ} (hp : p.Prime) (ho : Odd p) (hk : 2 ≤ k)
    (hpk : ¬p ∣ k)
    (hs : ∑ d ∈ (successorPowerCofactor p k).divisors, d = 2 * (p + 1)^(k - 1)) :
    ((p + 1)^k - 1).Weird ∧ Odd ((p + 1)^k - 1) := by
  rw [← successorPowerCofactor_mul]
  apply oddWeirdOfExcessTwo (ho.mul (successorPowerCofactor_odd ho (by omega)))
  simpa [Nat.mul_add] using (successorPowerExcessTwoIff hp hk hpk).mp hs

end OddWeird
