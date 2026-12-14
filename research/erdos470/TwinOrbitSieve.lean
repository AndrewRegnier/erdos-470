import Mathlib.Data.ZMod.Basic

namespace OddWeird

/-- The coordinates `(y, x)` of the ordinary twin Pell orbit at odd index `2 * j + 1`. -/
def twinPellOddOrbit : ℕ → ℤ × ℤ
  | 0 => (1, 1)
  | j + 1 =>
      let (y, x) := twinPellOddOrbit j
      (5 * y + 4 * x, 6 * y + 5 * x)

private def reducedOrbit (m j : ℕ) : ZMod m × ZMod m :=
  ((twinPellOddOrbit j).1, (twinPellOddOrbit j).2)

private theorem reducedOrbit_succ (m j : ℕ) :
    reducedOrbit m (j + 1) =
      (5 * (reducedOrbit m j).1 + 4 * (reducedOrbit m j).2,
        6 * (reducedOrbit m j).1 + 5 * (reducedOrbit m j).2) := by
  simp [reducedOrbit, twinPellOddOrbit]

private theorem reducedOrbit_add_period {m p : ℕ}
    (h : reducedOrbit m p = reducedOrbit m 0) (j : ℕ) :
    reducedOrbit m (j + p) = reducedOrbit m j := by
  induction j with
  | zero => simpa only [Nat.zero_add] using h
  | succ j ih => rw [Nat.succ_add, reducedOrbit_succ, reducedOrbit_succ, ih]

private theorem reducedOrbit_mod_period {m p : ℕ}
    (h : reducedOrbit m p = reducedOrbit m 0) (j : ℕ) :
    reducedOrbit m j = reducedOrbit m (j % p) := by
  have hmultiples (k : ℕ) : reducedOrbit m (j % p + p * k) = reducedOrbit m (j % p) := by
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, reducedOrbit_add_period h, ih]
  simpa only [Nat.mod_add_div] using hmultiples (j / p)

/-- On the ordinary twin Pell orbit, a factor `7` of `3*y² - 2*y - 2`
forces a factor `5` of `3*y - 2`. -/
theorem twinPellOddOrbit_five_dvd_of_seven_dvd (j : ℕ)
    (h : (7 : ℤ) ∣ 3 * (twinPellOddOrbit j).1 ^ 2 - 2 * (twinPellOddOrbit j).1 - 2) :
    (5 : ℤ) ∣ 3 * (twinPellOddOrbit j).1 - 2 := by
  let y := (twinPellOddOrbit j).1
  have hscaled : (35 : ℤ) ∣ 5 * (3 * y ^ 2 - 2 * y - 2) :=
    mul_dvd_mul_left 5 h
  have hz := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 35).2 hscaled
  have hz' : 5 * (3 * (reducedOrbit 35 j).1 ^ 2 - 2 * (reducedOrbit 35 j).1 - 2) = 0 := by
    simpa [reducedOrbit, y] using hz
  have hperiod : reducedOrbit 35 j = reducedOrbit 35 (j % 8) :=
    reducedOrbit_mod_period (by decide : reducedOrbit 35 8 = reducedOrbit 35 0) j
  have hcycle : ∀ r : Fin 8,
      5 * (3 * (reducedOrbit 35 r).1 ^ 2 - 2 * (reducedOrbit 35 r).1 - 2) = 0 →
        7 * (3 * (reducedOrbit 35 r).1 - 2) = 0 := by
    decide
  rw [hperiod] at hz'
  have h5 := hcycle ⟨j % 8, Nat.mod_lt _ (by decide)⟩ hz'
  rw [← hperiod] at h5
  have hcast : ((7 * (3 * y - 2) : ℤ) : ZMod 35) = 0 := by
    simpa [reducedOrbit, y] using h5
  obtain ⟨k, hk⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 35).1 hcast
  change (5 : ℤ) ∣ 3 * y - 2
  exact ⟨k, by omega⟩

/-- If the ordinary odd Pell index is divisible by `7`, then `13` divides `3*y - 4`. -/
theorem twinPellOddOrbit_thirteen_dvd_of_seven_dvd_index (j : ℕ)
    (h : (7 : ℕ) ∣ 2 * j + 1) :
    (13 : ℤ) ∣ 3 * (twinPellOddOrbit j).1 - 4 := by
  have hj : j % 7 = 3 := by
    have := Nat.mod_eq_zero_of_dvd h
    omega
  have hperiod : reducedOrbit 13 j = reducedOrbit 13 (j % 7) :=
    reducedOrbit_mod_period (by decide : reducedOrbit 13 7 = reducedOrbit 13 0) j
  have hz : 3 * (reducedOrbit 13 j).1 - 4 = 0 := by
    rw [hperiod, hj]
    decide
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ 13).1
  simpa [reducedOrbit] using hz

end OddWeird
