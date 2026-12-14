import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OddWeird

/-- A positive excess cannot lie below its short residue modulo the tail's
proper-divisor sum. Here S is the full tail divisor sum, k is the tail,
and D is the deficiency of the core m. -/
theorem excessLowerOfShortTailResidue {m D S k t A e : ℤ}
    (ht : 0 < t) (he : 0 < e) (hS : 0 < S-k)
    (hval : e = (2*m-D)*S - 2*m*k)
    (hrem : D*(A*(S-k)-t*k) < S-k) :
    D*(A*(S-k)-t*k) ≤ t*e := by
  have hid : t*e = (2*t*m-D*(t+A))*(S-k) + D*(A*(S-k)-t*k) := by
    rw [hval]
    ring
  by_cases h : 0 ≤ 2*t*m-D*(t+A)
  · have hv := mul_nonneg h hS.le
    omega
  · have hn : 2*t*m-D*(t+A) ≤ -1 := by omega
    have hv := mul_le_mul_of_nonneg_right hn hS.le
    have hp := mul_pos ht he
    simp only [neg_one_mul] at hv
    omega

/-- The pairwise spread of four numbers is at least twice the squared
endpoint distance. This supplies the strict sign in the expansion. -/
theorem fourOffsetsSpread (a b c d : ℤ) :
    2*(d-a)^2 ≤ (b-a)^2+(c-a)^2+(d-a)^2+(c-b)^2+(d-b)^2+(d-c)^2 := by
  nlinarith only [sq_nonneg (2*b-a-d), sq_nonneg (2*c-a-d), sq_nonneg (c-b)]

end OddWeird
