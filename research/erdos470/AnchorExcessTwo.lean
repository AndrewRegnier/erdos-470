import Excess
import FangAnchorIncrements

namespace OddWeird

private theorem ne_excess_two_of_three_dvd_and_five_once {n : ℕ} (hn : n ≠ 0)
    (h3 : 3 ∣ n) (h5 : n.factorization 5 = 1) :
    (∑ d ∈ n.divisors, d) ≠ 2 * n + 2 := by
  let m := ordCompl[5] n
  have hp : Nat.Prime 5 := by decide
  have hsplit : 5 * m = n := by
    simpa only [m, h5, pow_one] using Nat.ordProj_mul_ordCompl_eq_self n 5
  have hcop : Nat.Coprime 5 m := Nat.coprime_ordCompl hp hn
  have hlocal : (∑ d ∈ (5 : ℕ).divisors, d) = 6 := by decide
  have hsigma : 3 ∣ ∑ d ∈ n.divisors, d := by
    rw [← hsplit, hcop.sum_divisors_mul, hlocal]
    exact (by decide : 3 ∣ 6).trans (dvd_mul_right _ _)
  intro he
  rw [he] at hsigma
  omega

/-- Every odd multiple of 315 is excluded from divisor-sum excess two. -/
theorem ne_excess_two_of_odd_of_315_dvd {n : ℕ} (ho : Odd n) (hd : 315 ∣ n) :
    (∑ d ∈ n.divisors, d) ≠ 2 * n + 2 := by
  intro he
  have hw := (oddWeirdOfExcessTwo ho he).1
  have h5 := (OddWeirdSubproblems.weird315_exact_anchor hw hd).2.1
  exact ne_excess_two_of_three_dvd_and_five_once hw.1.pos.ne'
    ((by decide : 3 ∣ 315).trans hd) h5 he

/-- Every odd multiple of 1155 is excluded from divisor-sum excess two. -/
theorem ne_excess_two_of_odd_of_1155_dvd {n : ℕ} (ho : Odd n) (hd : 1155 ∣ n) :
    (∑ d ∈ n.divisors, d) ≠ 2 * n + 2 := by
  intro he
  have hw := (oddWeirdOfExcessTwo ho he).1
  have h5 := (OddWeirdSubproblems.weird1155_exact_anchor hw hd).2.1
  exact ne_excess_two_of_three_dvd_and_five_once hw.1.pos.ne'
    ((by decide : 3 ∣ 1155).trans hd) h5 he

end OddWeird
