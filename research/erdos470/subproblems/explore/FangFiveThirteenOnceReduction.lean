import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H4_R1

/-! Separate the low exponent at five by the presence of the next small primes. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H4_R1_H2_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 13 → n.factorization 5 ≤ 1 →
    (¬ 7 ∣ n ∨ ¬ 11 ∣ n ∨ ¬ 13 ∣ n) → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 13 → n.factorization 5 ≤ 1 →
    (7 ∣ n ∧ 11 ∣ n ∧ 13 ∣ n ∧ ¬ 17 ∣ n) → n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 13 → n.factorization 5 ≤ 1 →
    (7 ∣ n ∧ 11 ∣ n ∧ 13 ∣ n ∧ 17 ∣ n ∧ ¬ 19 ∣ n) → n.Pseudoperfect

def H4 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 13 → n.factorization 5 ≤ 1 →
    (7 ∣ n ∧ 11 ∣ n ∧ 13 ∣ n ∧ 17 ∣ n ∧ 19 ∣ n) → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H4_R1.H2 := by
  intro h1 h2 h3 h4 n hn ho ha hp h3nd hc he
  by_cases d7 : 7 ∣ n
  · by_cases d11 : 11 ∣ n
    · by_cases d13 : 13 ∣ n
      · by_cases d17 : 17 ∣ n
        · by_cases d19 : 19 ∣ n
          · exact h4 n hn ho ha hp h3nd hc he ⟨d7, d11, d13, d17, d19⟩
          · exact h3 n hn ho ha hp h3nd hc he ⟨d7, d11, d13, d17, d19⟩
        · exact h2 n hn ho ha hp h3nd hc he ⟨d7, d11, d13, d17⟩
      · exact h1 n hn ho ha hp h3nd hc he (.inr (.inr d13))
    · exact h1 n hn ho ha hp h3nd hc he (.inr (.inl d11))
  · exact h1 n hn ho ha hp h3nd hc he (.inl d7)

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H4_R1_H2_R1
