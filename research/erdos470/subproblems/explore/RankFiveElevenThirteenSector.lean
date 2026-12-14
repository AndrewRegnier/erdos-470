import PrimeCoordinates
import SearchRules

namespace OddWeirdSubproblems

private theorem headPrime_eq_of_mem_of_le {p q a e : ℕ} {xs : Coordinates}
    (horder : ((q, e) :: xs).Pairwise (fun x y => x.1 < y.1))
    (hmem : (p, a) ∈ (q, e) :: xs) (hle : p ≤ q) : q = p := by
  rcases List.mem_cons.mp hmem with he | hm
  · exact (congrArg Prod.fst he).symm
  · exact ((List.pairwise_cons.mp horder).1 _ hm).not_ge hle |>.elim

/-- Root coverage for the multiples of 45 divisible by 11 or 13 and coprime to 7.
Take 11 when both small primes divide the input. -/
theorem primitiveAbundant_45_not_seven_eleven_or_thirteen
    (roots : ∀ p r : ℕ, (p = 11 ∨ p = 13) → r ≤ 2 →
      (⟨[⟨3, 2, false⟩, ⟨5, 1, false⟩, ⟨p, 1, false⟩], p + 2, r⟩ : Box).Closed)
    {n : ℕ} (ho : Odd n) (ha : n.Abundant) (hcard : n.primeFactors.card ≤ 5)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (h45 : 45 ∣ n) (h7 : ¬ 7 ∣ n) (hsmall : 11 ∣ n ∨ 13 ∣ n) : n.Pseudoperfect := by
  have h3 := (by decide : 3 ∣ 45).trans h45
  have h5 := (by decide : 5 ∣ 45).trans h45
  have hmem (p : ℕ) (hp : p.Prime) (hd : p ∣ n) :
      (p, n.factorization p) ∈ primeCoordinates n :=
    mem_primeCoordinates.mpr ⟨Nat.mem_primeFactors.mpr ⟨hp, hd, ho.pos.ne'⟩, rfl⟩
  obtain ⟨p, hp, hpd, hno11⟩ : ∃ p : ℕ, (p = 11 ∨ p = 13) ∧ p ∣ n ∧ (p = 13 → ¬ 11 ∣ n) := by
    by_cases h11 : 11 ∣ n
    · exact ⟨11, Or.inl rfl, h11, fun he => ((by decide : 11 ≠ 13) he).elim⟩
    · exact ⟨13, Or.inr rfl, hsmall.resolve_left h11, fun _ => h11⟩
  have hprime : p.Prime := by rcases hp with rfl | rfl <;> decide
  have hple : 11 ≤ p := by omega
  obtain ⟨ys, heq, hfloor⟩ := primeCoordinates_three ho h3
  have horder := primeCoordinates_pairwise n
  rw [heq, List.pairwise_cons] at horder
  have h5y : (5, n.factorization 5) ∈ ys := by
    have h := hmem 5 (by decide) h5
    rw [heq, List.mem_cons] at h
    exact h.resolve_left (by simp)
  cases ys with
  | nil => simp at h5y
  | cons head tail =>
    obtain ⟨q, a⟩ := head
    have hq := headPrime_eq_of_mem_of_le horder.2 h5y
      (hfloor (q, a) List.mem_cons_self)
    subst q
    have htailOrder := List.pairwise_cons.mp horder.2
    have hin (x : ℕ × ℕ) (hx : x ∈ tail) : x ∈ primeCoordinates n := by
      rw [heq]
      exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hx)
    have hlocal (x : ℕ × ℕ) (hx : x ∈ tail) : x.1.Prime ∧ Odd x.1 ∧ 0 < x.2 := by
      have h := primeCoordinates_prime_pos (hin x hx)
      exact ⟨h.1, primeCoordinates_odd ho (hin x hx), h.2⟩
    have hleast (x : ℕ × ℕ) (hx : x ∈ tail) : p ≤ x.1 := by
      obtain ⟨q, e⟩ := x
      have hqd := Nat.dvd_of_mem_primeFactors (mem_primeCoordinates.mp (hin _ hx)).1
      have hq7 : q ≠ 7 := fun h => h7 (h ▸ hqd)
      have hq9 : q ≠ 9 := fun h => (by decide : ¬ Nat.Prime 9) (h ▸ (hlocal _ hx).1)
      have hq11 (h : p = 13) : q ≠ 11 := fun he => hno11 h (he ▸ hqd)
      have hq5 : 5 < q := htailOrder.1 _ hx
      obtain ⟨i, hi⟩ := (hlocal _ hx).2.1
      have hq11le : 11 ≤ q := by omega
      rcases hp with rfl | rfl
      · exact hq11le
      · have hnot := hq11 rfl
        omega
    have hpTail : (p, n.factorization p) ∈ tail := by
      have h := hmem p hprime hpd
      rw [heq, List.mem_cons, List.mem_cons] at h
      refine (h.resolve_left (fun h' => ?_)).resolve_left (fun h' => ?_)
      · have hp3 := congrArg Prod.fst h'
        dsimp at hp3
        omega
      · have hp5 := congrArg Prod.fst h'
        dsimp at hp5
        omega
    cases tail with
    | nil => simp at hpTail
    | cons third rest =>
      obtain ⟨q, b⟩ := third
      have hq := headPrime_eq_of_mem_of_le htailOrder.2 hpTail
        (hleast (q, b) List.mem_cons_self)
      subst q
      have ht : TailFits p ((p, b) :: rest) :=
        tailFits_of_sorted (by omega) hleast hlocal htailOrder.2
      obtain ⟨_, _, _, _, hb, hrest⟩ := ht
      have h3exp := (Nat.prime_three.pow_dvd_iff_le_factorization ho.pos.ne').mp
        ((by decide : 3 ^ 2 ∣ 45).trans h45)
      have h5exp : 0 < a := by
        apply (primeCoordinates_prime_pos (n := n) (x := (5, a)) ?_).2
        rw [heq]
        simp
      have hf3 : Slot.Fits ⟨3, 2, false⟩ (3, n.factorization 3) :=
        ⟨Nat.prime_three, rfl, h3exp, by simp⟩
      have hf5 : Slot.Fits ⟨5, 1, false⟩ (5, a) := ⟨(by decide : Nat.Prime 5), rfl, h5exp, by simp⟩
      have hfp : Slot.Fits ⟨p, 1, false⟩ (p, b) := ⟨hprime, rfl, hb, by simp⟩
      let fs : Coordinates := [(3, n.factorization 3), (5, a), (p, b)]
      have he : primeCoordinates n = fs ++ rest := heq
      have hlen := primeCoordinates_length n
      rw [heq] at hlen
      simp only [List.length_cons] at hlen
      have hnum : number (fs ++ rest) = n := by
        rw [← he]
        exact primeCoordinates_prod ho.pos.ne'
      have hcoord : PrimeCoordinates (fs ++ rest) := by
        rw [← he]
        exact ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
      by_contra hnp
      exact roots p rest.length hp (by omega) fs rest
        ⟨.cons hf3 (.cons hf5 (.cons hfp .nil)), hrest, rfl⟩ hcoord
        (hnum.symm ▸ (show n.Weird from ⟨ha, hnp⟩)) (hnum.symm ▸ hproper)

end OddWeirdSubproblems
