import Floor209

namespace Floor209

def under (n b : ℕ) := n.divisors.filter (· < b)

theorem sides {C t a b g : ℕ} (p : t.Prime) (_odd : Odd t) (oc : Odd C)
    (f : ¬ t ∣ C) (pos : 0<C) (dv : b ∣ C*t^(a+1)) (lt : b<C*t^(a+1))
    (step : g + (∑ d ∈ under (C*t^(a+1)) b, d) ≤ b)
    (mini : ∀ n, n ∣ C*t^(a+1) → n<C*t^(a+1) →
      ∀ u, u ∣ n → u<n → 2*u ≤ D n + 2*(∑ d ∈ under n u, d)) :
    (b < C → 2*g ≤ D C ∨
      ∃ x : ℕ, g + C + x ≤ D C + b ∧
        (b = t*x ∨ ∃ j : ℕ, Odd j ∧ t < j ∧ b*j = t*C)) ∧
    (C < b → 2*(g + sig C) ≤ t*D (C*t^a)) := by
  have top : C*t^(a+1) = t*(C*t^a) := by rw [pow_succ]; ring
  have nz : C*t^(a+1) ≠ 0 := by omega
  have sub : C ∣ C*t^(a+1) := dvd_mul_right _ _
  have scaled (h : ¬ b ∣ C) : ∃ x, b = t*x ∧ x ∣ C*t^a ∧ x < C*t^a := by
    have tb : t ∣ b := by
      by_contra nh
      exact h (((p.coprime_iff_not_dvd.mpr nh).symm.pow_right _).dvd_of_dvd_mul_right dv)
    obtain ⟨x, hx⟩ := tb
    rw [top, hx] at dv lt
    exact ⟨x, hx, Nat.dvd_of_mul_dvd_mul_left p.pos dv, (Nat.mul_lt_mul_left p.pos).mp lt⟩
  have incl {d : ℕ} (dc : d ∣ C) (db : d < b) : d ∈ under (C*t^(a+1)) b :=
    Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dc.trans sub, nz⟩, db⟩
  constructor
  · intro small
    let s := C.properDivisors.filter (b ≤ ·)
    by_cases hn : s.Nonempty
    · left
      let u := s.min' hn
      obtain ⟨mem, bu⟩ := Finset.mem_filter.mp (s.min'_mem hn)
      obtain ⟨uc, lo⟩ := Nat.mem_properDivisors.mp mem
      have lc : C < C*t^(a+1) := by
        exact lt_mul_of_one_lt_right pos (one_lt_pow₀ p.one_lt (by omega))
      have bound := mini C sub lc u uc lo
      have ss : under C u ⊆ under (C*t^(a+1)) b := by
        intro d hd
        obtain ⟨dd, du⟩ := Finset.mem_filter.mp hd
        have dc := (Nat.mem_divisors.mp dd).1
        apply incl dc
        by_contra! bd
        exact du.not_ge (s.min'_le d (Finset.mem_filter.mpr
          ⟨Nat.mem_properDivisors.mpr ⟨dc, du.trans lo⟩, bd⟩))
      have := Finset.sum_le_sum_of_subset (f := id) ss
      simp only [id_eq] at this
      change b ≤ u at bu
      omega
    right
    have below {d : ℕ} (hd : d ∈ C.properDivisors) : d < b := by
      by_contra! bd
      exact hn ⟨d, Finset.mem_filter.mpr ⟨hd, bd⟩⟩
    have ss : C.properDivisors ⊆ under (C*t^(a+1)) b :=
      fun _ hd => incl (Nat.mem_properDivisors.mp hd).1 (below hd)
    obtain ⟨x, hx, dx, _⟩ := scaled (fun bc =>
      (lt_irrefl b) (below (Nat.mem_properDivisors.mpr ⟨bc, small⟩)))
    have hs : sig C = (∑ d ∈ C.properDivisors, d) + C :=
      Nat.sum_divisors_eq_sum_properDivisors_add_self
    by_cases xc : x ∣ C
    · obtain ⟨j, hj⟩ := xc
      have bj : b*j = t*C := by rw [hx, mul_assoc, ← hj]
      have tj : t < j := by
        apply (Nat.mul_lt_mul_right pos).mp
        rw [← bj, mul_comm j]
        exact Nat.mul_lt_mul_of_pos_right small (Nat.pos_of_dvd_of_pos
          (show j ∣ C from ⟨x, by rw [mul_comm, ← hj]⟩) pos)
      refine ⟨0, ?_, .inr ⟨j, oc.of_dvd_nat ⟨x, by rw [mul_comm, ← hj]⟩, tj, bj⟩⟩
      have := Finset.sum_le_sum_of_subset (f := fun d => d) ss
      unfold D
      omega
    refine ⟨x, ?_, .inl hx⟩
    have xm : x ∈ under (C*t^(a+1)) b := by
      have xb : x ∣ b := ⟨t, by rw [mul_comm, ← hx]⟩
      have xp := Nat.pos_of_dvd_of_pos (xb.trans dv) (by omega)
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨xb.trans dv, nz⟩,
        by rw [hx]; exact lt_mul_of_one_lt_left xp p.one_lt⟩
    have h := Finset.sum_le_sum_of_subset (f := fun d => d) (Finset.insert_subset xm ss)
    rw [Finset.sum_insert (fun h => xc (Nat.mem_properDivisors.mp h).1)] at h
    unfold D
    omega
  · intro large
    obtain ⟨x, hx, dx, lx⟩ := scaled (fun bc => large.not_ge (Nat.le_of_dvd pos bc))
    have prev : C*t^a ∣ C*t^(a+1) := by rw [top]; exact dvd_mul_left _ _
    have lp : C*t^a < C*t^(a+1) := by
      rw [top]
      exact lt_mul_of_one_lt_left (by omega) p.one_lt
    have bound := Nat.mul_le_mul_left t (mini _ prev lp x dx lx)
    let r := (under (C*t^a) x).image (t*·)
    have dis : Disjoint C.divisors r := by
      apply Finset.disjoint_left.mpr
      intro d hc hr
      obtain ⟨z, _, rfl⟩ := Finset.mem_image.mp hr
      exact f ((dvd_mul_right t z).trans (Nat.mem_divisors.mp hc).1)
    have ss : C.divisors ∪ r ⊆ under (C*t^(a+1)) b := by
      intro d hd
      rcases Finset.mem_union.mp hd with hc | hr
      · have dc := (Nat.mem_divisors.mp hc).1
        exact incl dc ((Nat.le_of_dvd pos dc).trans_lt large)
      obtain ⟨z, hm, rfl⟩ := Finset.mem_image.mp hr
      obtain ⟨zd, zl⟩ := Finset.mem_filter.mp hm
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨by
        rw [top]; exact Nat.mul_dvd_mul_left t (Nat.mem_divisors.mp zd).1, nz⟩,
        by rw [hx]; exact (Nat.mul_lt_mul_left p.pos).mpr zl⟩
    have h := Finset.sum_le_sum_of_subset (f := fun d => d) ss
    rw [Finset.sum_union dis, show (∑ d ∈ r, d) = t*(∑ d ∈ under (C*t^a) x, d) by
      unfold r
      rw [Finset.sum_image (fun _ _ _ _ e => Nat.mul_left_cancel p.pos e), Finset.mul_sum]] at h
    unfold sig
    rw [mul_add, mul_left_comm t 2, mul_left_comm t 2, ← hx] at bound
    omega

end Floor209
