import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2
import Mathlib.Data.Nat.Factorization.Basic

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1

/-- Primitive abundant multiples of nine with at most four distinct primes. -/
def H1 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card ≤ 4 →
    (∀ d ∈ n.properDivisors, d.Deficient) → 9 ∣ n → n.Pseudoperfect

/-- Five distinct primes, with exponent two through five at three. -/
def H2 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) → 2 ≤ n.factorization 3 →
    n.factorization 3 ≤ 5 → n.Pseudoperfect

/-- Five distinct primes, with exponent six through eight at three. -/
def H3 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) → 6 ≤ n.factorization 3 →
    n.factorization 3 ≤ 8 → n.Pseudoperfect

/-- Five distinct primes, with exponent at least nine at three. -/
def H4 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) → 9 ≤ n.factorization 3 → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2.H2 := by
  intro h1 h2 h3 h4 n ho ha hc hp h9
  by_cases hsmall : n.primeFactors.card ≤ 4
  · exact h1 n ho ha hsmall hp h9
  have hcard : n.primeFactors.card = 5 := by omega
  have hs : 2 ≤ n.factorization 3 :=
    (Nat.prime_three.pow_dvd_iff_le_factorization ho.pos.ne').mp h9
  by_cases hlow : n.factorization 3 ≤ 5
  · exact h2 n ho ha hcard hp hs hlow
  by_cases hmid : n.factorization 3 ≤ 8
  · exact h3 n ho ha hcard hp (by omega) hmid
  · exact h4 n ho ha hcard hp (by omega)

end OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1
