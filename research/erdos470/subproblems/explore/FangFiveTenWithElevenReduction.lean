import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1

/-! Separate support ten with eleven by the next small prime divisibility tests. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H2_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 10 → 11 ∣ n → ¬ 7 ∣ n → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 10 → 11 ∣ n → 7 ∣ n → ¬ 13 ∣ n → ¬ 17 ∣ n →
    n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 10 → 11 ∣ n → 7 ∣ n → ¬ 13 ∣ n → 17 ∣ n →
    n.Pseudoperfect

def H4 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 10 → 11 ∣ n → 7 ∣ n → 13 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1.H2 := by
  intro h1 h2 h3 h4 n hn ho ha hp h3nd hc d11
  by_cases d7 : 7 ∣ n
  · by_cases d13 : 13 ∣ n
    · exact h4 n hn ho ha hp h3nd hc d11 d7 d13
    · by_cases d17 : 17 ∣ n
      · exact h3 n hn ho ha hp h3nd hc d11 d7 d13 d17
      · exact h2 n hn ho ha hp h3nd hc d11 d7 d13 d17
  · exact h1 n hn ho ha hp h3nd hc d11 d7

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H2_R1
