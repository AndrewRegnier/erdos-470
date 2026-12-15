import Cyclo223
open Internal470
namespace Receiver240
variable {v z w p C a l : ℕ}

private theorem residues (x y t : ℕ) (h : 2*x^2=y*t+1)
    (ht : t%8=1 ∨ t%8=7) : y%8=1 ∨ y%8=7 := by
  have small : ∀ i j k : Fin 8, (2*i.val^2)%8=(j.val*k.val+1)%8 →
      k.val=1 ∨ k.val=7 → j.val=1 ∨ j.val=7 := by decide
  apply small ⟨x%8,by omega⟩ ⟨y%8,by omega⟩ ⟨t%8,by omega⟩ _ ht
  change 2*(x%8)^2%8=(y%8*(t%8)+1)%8
  have eq := congrArg (· % 8) h
  rw [Nat.mul_mod, Nat.pow_mod, Nat.add_mod, Nat.mul_mod y] at eq
  rw [Nat.mul_mod 2, Nat.add_mod, Nat.mul_mod (y%8), Nat.mod_mod, Nat.mod_mod,
    Nat.pow_mod (x%8), Nat.mod_mod]
  exact eq

theorem norm (dv : v ∣ w) (eq : w+1=2*z^2) : v%8=1 ∨ v%8=7 := by
  induction v using Nat.strong_induction_on generalizing w z with
  | h v ih =>
    obtain ⟨c,rfl⟩ := dv
    have pos : 0<v := by
      by_contra! bad
      rw [show v=0 by omega, zero_mul] at eq
      omega
    by_cases one : v=1
    · omega
    let r := z%v
    have rv : r<v := Nat.mod_lt _ pos
    have er : (2*r^2)%v=1 := by
      unfold r
      rw [Nat.mul_mod, Nat.pow_mod, Nat.mod_mod, ← Nat.pow_mod, ← Nat.mul_mod,
        ← eq, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega : 1<v)]
    obtain ⟨x,half,hx⟩ : ∃ x : ℕ, 2*x≤v ∧ (2*x^2)%v=1 := by
      by_cases sm : 2*r≤v
      · exact ⟨r,sm,er⟩
      refine ⟨v-r,by omega,?_⟩
      have e : 2*(v-r)^2+v*(4*r)=2*r^2+v*(2*v) := by
        have g := Nat.sub_add_cancel rv.le
        nlinarith only [congrArg (fun u : ℕ => u^2) g,
          congrArg (fun u : ℕ => u*r) g]
      have g := congrArg (· % v) e
      rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left] at g
      exact g.trans er
    let t := 2*x^2/v
    have et : 2*x^2=v*t+1 := by
      have g := Nat.mod_add_div (2*x^2) v
      rw [hx] at g
      unfold t
      omega
    have tv : t<v := by
      apply Nat.lt_of_mul_lt_mul_left (a:=v)
      nlinarith only [et,Nat.mul_le_mul_right x half,
        Nat.mul_le_mul_left v (show x≤v by omega)]
    apply residues x v t et
    exact ih t tv (dvd_mul_left t v) et.symm

theorem noThree (eq : w+1=2*z^2) : ¬3 ∣ w := by
  intro dv
  have := norm dv eq
  omega

theorem factor (hp : p.Prime) (fr : ¬p ∣ C) (hl : l ∣ 2*a+1) :
    (∑ i ∈ Finset.range l, p^i) ∣ sig (p^(2*a)) ∧
    sig (p^(2*a)) ∣ sig (C*p^(2*a)) := by
  have f := sigPow hp (show ¬p ∣ 1 from hp.not_dvd_one) (2*a)
  simp only [one_mul, show sig 1=1 by simp [sig]] at f
  rw [sigPow hp fr,f]
  exact ⟨Cyclo223.block hl,dvd_mul_left _ _⟩

theorem exclude (hp : p.Prime) (fr : ¬p ∣ C) (hl : l ∣ 2*a+1)
    (eq : sig (C*p^(2*a))+1=2*z^2) (bad : v%8=3 ∨ v%8=5) :
    ¬v ∣ ∑ i ∈ Finset.range l, p^i := by
  intro dv
  obtain ⟨g,h⟩ := factor hp fr hl
  have := norm ((dv.trans g).trans h) eq
  omega

theorem classes (hp : p.Prime) (fr : ¬p ∣ C) (large : 3<p)
    (eq : sig (C*p^2)+1=2*z^2) : p%24=5 ∨ p%24=23 := by
  have dv : p^2+p+1 ∣ sig (C*p^2) := by
    rw [sigPow hp fr]
    apply dvd_mul_of_dvd_right
    simp [Finset.sum_range_succ]
    exact dvd_of_eq (by ring)
  have eight := norm dv eq
  have three : ¬3 ∣ p^2+p+1 := fun h => noThree eq (h.trans dv)
  have np : ¬3 ∣ p := fun h => by
    rcases (Nat.dvd_prime hp).mp h with h|h <;> omega
  have odd := Nat.odd_iff.mp (hp.odd_of_ne_two (by omega))
  have aux : ∀ i : Fin 24, i.val%2=1 → i.val%3≠0 →
      (i.val^2+i.val+1)%3≠0 →
      ((i.val^2+i.val+1)%8=1 ∨ (i.val^2+i.val+1)%8=7) →
      i.val=5 ∨ i.val=23 := by decide
  have red (n : ℕ) (h : n ∣ 24) :
      ((p%24)^2+p%24+1)%n=(p^2+p+1)%n := by
    rw [Nat.add_mod, Nat.add_mod ((p%24)^2), Nat.pow_mod, Nat.mod_mod_of_dvd _ h,
      ← Nat.pow_mod, ← Nat.add_mod (p^2) p n, ← Nat.add_mod]
  apply aux ⟨p%24,by omega⟩ (by dsimp; omega) (by dsimp; omega)
  · dsimp
    rw [red 3 (by decide)]
    omega
  · dsimp
    rw [red 8 (by decide)]
    exact eight
end Receiver240
