import SquareClass
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination

namespace OddWeird

private theorem oddQuotientPrimePowerSum {p : ℕ} (hp : p.Prime) (ho : Odd p) (b : ℕ) :
    ∃ u : ℕ, Odd u ∧ (∑ d ∈ (p ^ (4 * b + 1)).divisors, d) = (p + 1) * u := by
  induction b with
  | zero =>
    refine ⟨1, by decide, ?_⟩
    simp [hp.sum_divisors]
  | succ b ih =>
    obtain ⟨u, hu, h⟩ := ih
    refine ⟨p ^ 4 * u + (p ^ 2 + 1), (ho.pow.mul hu).add_even (ho.pow.add_odd (by decide)), ?_⟩
    rw [Nat.sum_divisors_prime_pow hp] at h ⊢
    rw [show 4 * (b + 1) + 1 + 1 = 4 * b + 1 + 1 + 1 + 1 + 1 + 1 by omega,
      geom_sum_succ, geom_sum_succ, geom_sum_succ, geom_sum_succ, h]
    ring

/-- For odd t, an odd number with exactly one prime occurring to an odd
exponent congruent to one modulo four can have excess 2t² only when that
prime is fifteen modulo sixteen. -/
theorem primeModSixteenOfSquareExcess {p y t : ℕ} (hp : p.Prime) (ho : Odd p)
    (hy : Odd y) (ht : Odd t) (hc : p.Coprime y) (b : ℕ)
    (he : (∑ d ∈ (p ^ (4 * b + 1) * y ^ 2).divisors, d) =
      2 * (p ^ (4 * b + 1) * y ^ 2) + 2 * t ^ 2) : p % 16 = 15 := by
  rw [(hc.pow (4 * b + 1) 2).sum_divisors_mul] at he
  obtain ⟨u, hu, hsum⟩ := oddQuotientPrimePowerSum hp ho b
  rw [hsum, mul_assoc] at he
  have hodd := hu.mul (oddSumDivisorsSquare hy)
  obtain ⟨w, hw⟩ := hodd
  rw [hw] at he
  let x := p ^ (2 * b) * y
  have hx : Odd x := ho.pow.mul hy
  have hfactor : p ^ (4 * b + 1) * y ^ 2 = p * x ^ 2 := by
    dsimp [x]
    rw [mul_pow, ← pow_mul, pow_succ']
    rw [show 2 * b * 2 = 4 * b by omega, mul_assoc]
  rw [hfactor] at he
  obtain ⟨v, hv⟩ := hx
  obtain ⟨j, hj⟩ := ht
  rw [hv, hj] at he
  have hz := congrArg (fun k : ℕ => (k : ZMod 16)) he
  push_cast at hz
  have hs : ∀ a : ZMod 16, 2 * (2 * a + 1) ^ 2 = 2 := by decide
  have hred : ((p : ZMod 16) + 1) * (2 * w + 1) = 2 * (p + 1) := by
    rw [hz]
    linear_combination (p : ZMod 16) * hs v + hs j
  have hcancel : ∀ a k : ZMod 16, (a+1)*(2*k+1)=2*(a+1) → a+1=0 := by decide
  have hd := (ZMod.natCast_eq_zero_iff (p + 1) 16).mp (by
    push_cast
    exact hcancel p w hred)
  omega

end OddWeird
