import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1
import Mathlib.Data.Nat.Factorization.Basic

/-! Split the high-valuation step into disjoint sectors at three. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1_H4_R1

def H1 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) →
    n.factorization 3 = 9 → n.Pseudoperfect

def H2 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) →
    n.factorization 3 = 10 → n.Pseudoperfect

def H3 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) →
    11 ≤ n.factorization 3 → n.factorization 3 ≤ 12 → n.Pseudoperfect

def H4 : Prop :=
  ∀ n : ℕ, Odd n → n.Abundant → n.primeFactors.card = 5 →
    (∀ d ∈ n.properDivisors, d.Deficient) →
    13 ≤ n.factorization 3 → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1.H4 := by
  intro h1 h2 h3 h4 n ho ha hc hp h9
  by_cases hval9 : n.factorization 3 = 9
  · exact h1 n ho ha hc hp hval9
  by_cases hval10 : n.factorization 3 = 10
  · exact h2 n ho ha hc hp hval10
  by_cases hmid : n.factorization 3 ≤ 12
  · exact h3 n ho ha hc hp (by omega) hmid
  · exact h4 n ho ha hc hp (by omega)

end OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1_H4_R1
