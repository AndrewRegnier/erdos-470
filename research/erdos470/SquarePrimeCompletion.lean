import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination

namespace OddWeird

/-- Once the base divisor sum and desired excess are fixed, the deficiency
after multiplying by a prime square divides a fixed integer independent
of the two completing primes. -/
theorem squarePrimeResultant (m s q p c : ℤ) (hp : Odd p)
    (hs : s * (q^2 + q + 1) * (p + 1) = 2 * (m * q^2 * p + c)) :
    ((2*m - s)*q^2 - s*(q+1)) ∣
      (c*(2*m-s) - s*m)^2 - s^2*c*m := by
  obtain ⟨k, hk⟩ := hp
  subst p
  let D := 2*m-s
  let f := D*q^2-s*(q+1)
  let A := c*D-s*m
  have hg : m*q^2-c = f*(k+1) := by
    dsimp [f,D]
    ring_nf at hs ⊢
    omega
  change f ∣ A^2-s^2*c*m
  use m*(A+s*m*q) + (k+1)*(s^2*m-D*(A+s*m*q))
  have identity : A^2-s^2*c*m =
      f*m*(A+s*m*q)+(m*q^2-c)*(s^2*m-D*(A+s*m*q)) := by
    dsimp [A,f,D]
    ring
  rw [identity,hg]
  ring

/-- With two remaining prime squares, their product fixes their sum
through a quadratic equation. -/
theorem squarePairEquation (m s q r e : ℤ) :
    s * (q^2 + q + 1) * (r^2 + r + 1) = 2*m*(q*r)^2 + e ↔
      s * ((q+r)^2 + (q*r+1)*(q+r) + 1 - q*r) =
        (2*m-s)*(q*r)^2 + e := by
  constructor <;> intro h <;> linear_combination h

/-- Every divisor of the full divisor sum imposes a square-residue
condition on the squarefree part and the excess. -/
theorem squareResidueOfExcess {u x e q : ℕ}
    (h : q ∣ 2 * (u * x^2) + e) :
    IsSquare (-(2 * (u : ZMod q) * e)) := by
  have hz : ((2 * (u * x^2) + e : ℕ) : ZMod q) = 0 :=
    (ZMod.natCast_eq_zero_iff _ _).2 h
  push_cast at hz
  refine ⟨2 * u * x, ?_⟩
  linear_combination -2 * (u : ZMod q) * hz

end OddWeird
