import PrimePowerDeficiency
import DivisorLayerDigits

namespace OddWeird

/-- The first abundance crossing along powers of three has a positive
excess at most the divisor sum of the fixed cofactor. -/
theorem ternaryFirstCrossingExcess {m a : ℕ} (hm : m.Coprime 3)
    (hdef : (m * 3^a).Deficient) (hab : (m * 3^(a+1)).Abundant) :
    let s := ∑ d ∈ m.divisors, d
    let e := (∑ d ∈ (m * 3^(a+1)).divisors, d) - 2 * (m * 3^(a+1))
    0 < e ∧ e + 3 ≤ s := by
  let s := ∑ d ∈ m.divisors, d
  let n := m * 3^a
  let N := m * 3^(a+1)
  let S := ∑ d ∈ n.divisors, d
  let T := ∑ d ∈ N.divisors, d
  let e := T - 2 * N
  have hp : Nat.Prime 3 := by decide
  have hd : S < 2 * n := by
    dsimp [S, n]
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self]
    change (∑ d ∈ (m * 3^a).properDivisors, d) < _ at hdef
    omega
  have hT : T = 3 * S + s := by
    dsimp [T, S, N, n, s]
    rw [(hm.pow_right (a+1)).sum_divisors_mul, (hm.pow_right a).sum_divisors_mul,
      Nat.sum_divisors_prime_pow hp, Nat.sum_divisors_prime_pow hp, geom_sum_succ]
    ring
  have hn : N = 3 * n := by dsimp [N, n]; rw [pow_succ]; ring
  have hpos : 2 * N < T := Nat.abundant_iff_sum_divisors.mp hab
  change 0 < e ∧ e + 3 ≤ s
  dsimp [e]
  omega

/-- Only divisors of the cofactor whose scaled weight fits the actual excess
can enter the top layer of an excess representation. -/
theorem ternaryTopDivisorBound {m a d e : ℕ}
    (hm : m.Coprime 3) (hex : (∑ k ∈ (m * 3^(a+1)).divisors, k) = 2 * (m * 3^(a+1)) + e)
    (hle : d * 3^(a+1) ≤ e) :
    2 * d * 3^(a+1) + (∑ k ∈ m.divisors, k) ≤
      (3 * (∑ k ∈ m.divisors, k) - 4 * m) * 3^(a+1) := by
  let s := ∑ k ∈ m.divisors, k
  let Q := 3^(a+1)
  have H : 0 < Q := by dsimp [Q]; positivity
  have hp : Nat.Prime 3 := by decide
  have hgeom := geom_sum_mul_add (x := 2) (a + 1 + 1)
  have hgeom' : 2 * (∑ i ∈ Finset.range (a+1+1), (3 : ℕ)^i) + 1 = 3 * Q := by
    simpa [Q, pow_succ, Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using hgeom
  rw [(hm.pow_right (a+1)).sum_divisors_mul, Nat.sum_divisors_prime_pow hp] at hex
  change s * (∑ i ∈ Finset.range (a+1+1), (3 : ℕ)^i) = 2 * (m * Q) + e at hex
  have hmul := congrArg (s * ·) hgeom'
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm s 2, Nat.mul_assoc, hex] at hmul
  have hh : 4 * m ≤ 3 * s := by
    by_contra! h
    have hlt := Nat.mul_lt_mul_of_pos_right h H
    nlinarith only [hmul, hlt]
  have hsub := Nat.sub_add_cancel hh
  have hsplit := congrArg (· * Q) hsub
  rw [Nat.add_mul] at hsplit
  change 2 * d * Q + s ≤ (3 * s - 4 * m) * Q
  change d * Q ≤ e at hle
  nlinarith only [hmul, hsplit, hle]

/-- The missing top layer leaves too little total weight to realize the
residue of a target modulo a new prime larger than the residue. -/
theorem noAttainedDivisorSumOfLargePrimeResidue {u q e s : ℕ}
    (hu : 0 < u) (hq : q.Prime) (hqu : ¬ q ∣ u)
    (hsmall : (∑ d ∈ u.divisors, d) < s) (hs : s < q)
    (he : e % q = s) :
    ¬ AttainedSum (u*q).divisors e := by
  intro h
  have h' : AttainedSum (u * q ^ (0 + 1)).divisors e := by simpa using h
  obtain ⟨x, y, ⟨A, hA, rfl⟩, _, hsum⟩ :=
    (attainedDivisorSumMulPrimePowSucc hu hq hqu 0 e).mp h'
  have hle := Finset.sum_le_sum_of_subset hA (f := fun d : ℕ => d)
  have hx : (∑ d ∈ A, d) < q := hle.trans_lt (hsmall.trans hs)
  rw [hsum, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hx] at he
  omega

end OddWeird
