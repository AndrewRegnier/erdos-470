import RangeSearch

namespace OddWeirdSubproblems

/-- If all introduced exponents are fixed, the saturated last-factor bound
leaves only a single possible prime above the squarefree sweep. -/
theorem last_prime_interval_width_one {m s q : ℕ} (hdef : s < 2 * m)
    (hlo : s < (2 * m - s) * q) (hhi : (2 * m - s) * q < 2 * m) :
    q = (s + (2 * m - s)) / (2 * m - s) := by
  let d := 2 * m - s
  have hd : 0 < d := Nat.sub_pos_of_lt hdef
  have hs : s + d = 2 * m := by dsimp [d]; omega
  have hqpos : 0 < q := by
    by_contra! h
    have hz : q = 0 := by omega
    simp [hz] at hlo
  change q = (s + d) / d
  apply le_antisymm
  · apply (Nat.le_div_iff_mul_le hd).mpr
    rw [Nat.mul_comm, hs]
    exact hhi.le
  · apply Nat.le_of_lt_succ
    apply (Nat.div_lt_iff_lt_mul hd).mpr
    have hz : s < d * q := hlo
    calc
      s + d < d * q + d := Nat.add_lt_add_right hz d
      _ = (q + 1) * d := by rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm d q]

theorem last_prime_saturated_necessary {xs : Coordinates} {q e : ℕ}
    (hxs : PrimeCoordinates (xs ++ [(q, e)]))
    (hq : q.Prime) (hab : (number (xs ++ [(q, e)])).Abundant) :
    (2 * number xs - divisorSum xs) * q < 2 * number xs := by
  have hpos : 0 < number xs := number_pos (primeCoordinates_left hxs).1
  have hsumpos : 0 ≤ (divisorSum xs : ℚ) / (number xs : ℚ) := by positivity
  have hq' : (1 : ℚ) < q := by exact_mod_cast hq.one_lt
  have hprod := Nat.abundant_iff_two_lt_abundancyIndex.mp hab
  rw [Nat.abundancyIndex, ← divisorSum_eq hxs, ← coordinate_index_eq,
    List.map_append, List.prod_append] at hprod
  simp only [List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one,
    coordinate_index_eq] at hprod
  have hindex : 2 < ((divisorSum xs : ℚ) / number xs) * limitingIndex q :=
    hprod.trans_le (mul_le_mul_of_nonneg_left (index_le_limitingIndex hq.one_lt) hsumpos)
  have hpos' : (0 : ℚ) < number xs := by exact_mod_cast hpos
  unfold limitingIndex at hindex
  rw [div_mul_div_comm, lt_div_iff₀ (mul_pos hpos' (sub_pos.mpr hq'))] at hindex
  have hh : 2 * number xs * (q - 1) < divisorSum xs * q := by
    have ht : (1 : ℕ) ≤ q := hq.one_lt.le
    exact_mod_cast (show (2 : ℚ) * number xs * ((q : ℚ) - 1) < divisorSum xs * q by
      nlinarith only [hindex])
  by_cases hdef : divisorSum xs ≤ 2 * number xs
  · have h₁ := congrArg (fun v : ℕ => v * q) (Nat.sub_add_cancel hdef)
    have h₂ := congrArg (fun v : ℕ => (2 * number xs) * v)
      (Nat.sub_add_cancel hq.one_lt.le)
    rw [Nat.add_mul] at h₁
    rw [Nat.mul_add, Nat.mul_one] at h₂
    omega
  · have heq : 2 * number xs - divisorSum xs = 0 := by omega
    rw [heq, Nat.zero_mul]
    omega

end OddWeirdSubproblems
