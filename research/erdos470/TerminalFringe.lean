import Mathlib.Tactic.Linarith

namespace OddWeird

/-- Subtracting the divisor of weight `3*q` places the excess in the
central interval of the prefix. -/
theorem terminalFringeRemainder {M R q e : ℤ}
    (hR : 0 ≤ R) (hM : 48 ≤ M) (hradius : 32 * R ≤ M)
    (hprimeLower : M ≤ 8 * q) (hprimeUpper : 3 * q < M)
    (hexcess : e = 2 * M - 6 - 6 * q) (hfringe : M - 6 - R < e) :
    R ≤ e - 3 * q ∧ e - 3 * q ≤ M - 6 - R := by
  constructor <;> omega

/-- A sufficiently large terminal prime forces positive deficiency six
when the deficiency is six modulo twelve. -/
theorem terminalFringeDeficiencySix {M q D : ℤ}
    (hM : 0 < M) (hD : 0 < D) (hresidue : D % 12 = 6)
    (hprime : M ≤ 8 * q) (hcompletion : q * D < 2 * M) :
    D = 6 := by
  by_contra hne
  have hq : 0 ≤ q := by omega
  have hlarge : 18 ≤ D := by omega
  have hproduct := mul_le_mul_of_nonneg_left hlarge hq
  omega

end OddWeird
