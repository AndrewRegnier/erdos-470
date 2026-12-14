import WideReplay
import NineDivisor
import Mathlib.Tactic.IntervalCases

namespace OddWeirdSubproblems

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem nineRoughRoot_closed (r : ℕ) (hr : r ≤ 4) :
    (⟨[⟨3, 2, false⟩], 11, r⟩ : Box).Closed := by
  have root {k : ℕ} (hk : wideReplay (fun _ => []) (fun _ => false) 100
      ⟨[⟨3, 2, false⟩], 11, k⟩ = true) :
      (⟨[⟨3, 2, false⟩], 11, k⟩ : Box).Closed :=
    wideReplay_closes (by simp) (show 1 < 11 by decide) ⟨5, rfl⟩ hk
  interval_cases r <;> exact root (by decide +kernel)

theorem noPrimitiveWeird_nine_coprime35 {n : ℕ} (ho : Odd n) (hw : n.Weird)
    (hc : n.primeFactors.card ≤ 5) (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (h9 : 9 ∣ n) (h5 : ¬ 5 ∣ n) (h7 : ¬ 7 ∣ n) : False := by
  have h3 : 3 ∣ n := (by decide : 3 ∣ 9).trans h9
  obtain ⟨ys, hys, hmin⟩ := primeCoordinates_three ho h3
  let xs : Coordinates := [(3, n.factorization 3)]
  have hcat : primeCoordinates n = xs ++ ys := hys
  have hn : number (xs ++ ys) = n := by
    rw [← hcat]
    exact primeCoordinates_prod ho.pos.ne'
  have hpw : (xs ++ ys).Pairwise (fun x y => x.1 < y.1) := hcat ▸ primeCoordinates_pairwise n
  have hprime (x : ℕ × ℕ) (hx : x ∈ xs ++ ys) : x.1.Prime ∧ 0 < x.2 :=
    primeCoordinates_prime_pos (hcat.symm ▸ hx)
  have hlen := primeCoordinates_length n
  rw [hcat] at hlen
  simp only [xs, List.cons_append, List.nil_append, List.length_cons] at hlen
  have hlen' : ys.length ≤ 4 := by omega
  have hval : 2 ≤ n.factorization 3 :=
    ((by decide : Nat.Prime 3).pow_dvd_iff_le_factorization ho.pos.ne').mp h9
  have ht : TailFits 11 ys := by
    apply tailFits_of_sorted (by decide : 2 < 11) _ _ (List.pairwise_append.mp hpw).2.1
    · intro x hx
      obtain ⟨q, e⟩ := x
      have hx' : (q, e) ∈ primeCoordinates n :=
        hcat.symm ▸ List.mem_append_right _ hx
      have hd := Nat.dvd_of_mem_primeFactors (mem_primeCoordinates.mp hx').1
      have hq := hmin (q, e) hx
      have hoq := primeCoordinates_odd ho hx'
      have hq5 : q ≠ 5 := fun h => h5 (h ▸ hd)
      have hq7 : q ≠ 7 := fun h => h7 (h ▸ hd)
      have hq9 : q ≠ 9 := fun h =>
        (by decide : ¬ Nat.Prime 9) (h ▸ (primeCoordinates_prime_pos hx').1)
      obtain ⟨k, rfl⟩ := hoq
      omega
    · intro x hx
      have hxmem : x ∈ xs ++ ys := List.mem_append_right _ hx
      exact ⟨(hprime x hxmem).1, primeCoordinates_odd ho (hcat.symm ▸ hxmem),
        (hprime x hxmem).2⟩
  have hfit : List.Forall₂ Slot.Fits [⟨3, 2, false⟩] xs :=
    .cons ⟨show Nat.Prime 3 by decide, rfl, hval, by simp⟩ .nil
  exact nineRoughRoot_closed ys.length hlen' xs ys ⟨hfit, ht, rfl⟩
    ⟨fun x hx => (hprime x hx).1, hpw⟩ (hn.symm ▸ hw) (hn.symm ▸ hproper)

end OddWeirdSubproblems
