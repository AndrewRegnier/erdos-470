import FangLastPrimeExcess

namespace OddWeird

private theorem power_in_band_unique {p a b H s E F : ℕ} (hp : 1 < p)
    (hE : E < s) (hF : F < s)
    (ha : H * p^a = s + E*(p-1)) (hb : H * p^b = s + F*(p-1)) :
    a = b := by
  have gap {i j x y : ℕ} (hij : i < j) (hy : y < s)
      (hi : H * p^i = s + x*(p-1)) (hj : H * p^j = s + y*(p-1)) : False := by
    have hpow := Nat.pow_le_pow_right (by omega : 0 < p) (show i+1 ≤ j by omega)
    have hscale := Nat.mul_le_mul_left H hpow
    rw [pow_succ, ← Nat.mul_assoc, hi, hj] at hscale
    have hbase := Nat.mul_le_mul_right p (Nat.le_add_right s (x*(p-1)))
    have hstrict := Nat.mul_lt_mul_of_pos_right hy (by omega : 0 < p-1)
    have hsub : p-1+1=p := by omega
    have hexpand : s*(p-1)+s = s*p := by rw [← Nat.mul_succ]; exact congrArg (s * ·) hsub
    omega
  exact le_antisymm (le_of_not_gt (fun h => gap h hE hb ha))
    (le_of_not_gt (fun h => gap h hF ha hb))

/-- A deficient cofactor has at most one fresh prime and repeated exponent
with nonnegative excess below its divisor sum, even when the two candidate
excesses are different. -/
theorem uniqueRepeatedCompletionBelowSigma {u p q a b E F : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hcp : u.Coprime p) (hcq : u.Coprime q)
    (ha : 2 ≤ a) (hb : 2 ≤ b) (hd : u.Deficient)
    (hE : E < ∑ d ∈ u.divisors, d) (hF : F < ∑ d ∈ u.divisors, d)
    (he : (∑ d ∈ (u*p^a).divisors, d) = 2*(u*p^a)+E)
    (hf : (∑ d ∈ (u*q^b).divisors, d) = 2*(u*q^b)+F) :
    p=q ∧ a=b ∧ E=F := by
  obtain ⟨h1, h2⟩ := OddWeirdSubproblems.lastPrime_forced_of_small_excess hp hcp ha hd hE he
  obtain ⟨h3, h4⟩ := OddWeirdSubproblems.lastPrime_forced_of_small_excess hq hcq hb hd hF hf
  have hpq := h1.trans h3.symm
  cases hpq
  have hab := power_in_band_unique hp.one_lt hE hF h2 h4
  cases hab
  exact ⟨rfl, rfl, by omega⟩

end OddWeird
