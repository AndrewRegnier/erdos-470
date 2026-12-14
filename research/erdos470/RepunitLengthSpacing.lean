import Mathlib.RingTheory.RootsOfUnity.Basic
import Mathlib.RingTheory.ZMod.UnitsCyclic

/-! Spacing of prime bases whose equal-length geometric sums are powers of one prime. -/

namespace OddWeird

private theorem exists_pow_eq_of_orderOf_eq {G : Type*} [Group G] [Fintype G]
    [IsCyclic G] {x y : G} {n : ℕ} (hn : 0 < n) (hx : orderOf x = n) (hy : y ^ n = 1) :
    ∃ i < n, x ^ i = y := by
  classical
  let powers := (Finset.range n).image (x ^ ·)
  let roots := Finset.univ.filter fun z : G => z ^ n = 1
  have hcard : powers.card = n := by
    rw [Finset.card_image_of_injOn, Finset.card_range]
    simpa only [← hx, Finset.coe_range] using (pow_injOn_Iio_orderOf (x := x))
  have hsubset : powers ⊆ roots := by
    intro z hz
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hz
    have hpow : x ^ n = 1 := hx ▸ pow_orderOf_eq_one x
    simp [roots, pow_right_comm x i n, hpow]
  have hroots : roots.card ≤ n := IsCyclic.card_pow_eq_one_le hn
  have heq := Finset.eq_of_subset_of_card_le hsubset (hcard ▸ hroots)
  have hymem : y ∈ powers := heq ▸ (Finset.mem_filter.mpr ⟨Finset.mem_univ y, hy⟩)
  obtain ⟨i, hi, hiy⟩ := Finset.mem_image.mp hymem
  exact ⟨i, Finset.mem_range.mp hi, hiy⟩

private theorem pow_lt_geom_sum {p l i : ℕ} (hp : 0 < p) (hl : 1 < l) (hi : i < l) :
    p ^ i < ∑ j ∈ Finset.range l, p ^ j := by
  obtain rfl | hi0 := eq_or_ne i 0
  · exact Finset.single_lt_sum (by decide : 1 ≠ 0)
      (Finset.mem_range.mpr (Nat.zero_lt_of_lt hl)) (Finset.mem_range.mpr hl)
      (pow_pos hp _) (fun _ _ _ => Nat.zero_le _)
  · exact Finset.single_lt_sum hi0.symm (Finset.mem_range.mpr hi)
      (Finset.mem_range.mpr (Nat.zero_lt_of_lt hl)) (pow_pos hp _)
      (fun _ _ _ => Nat.zero_le _)

private theorem zmod_pow_eq_one_of_dvd_geom_sum {m p l : ℕ}
    (h : m ∣ ∑ i ∈ Finset.range l, p ^ i) : (p : ZMod m) ^ l = 1 := by
  have hc : (∑ i ∈ Finset.range l, (p : ZMod m) ^ i) = 0 := by
    rw [← ZMod.natCast_eq_zero_iff] at h
    exact_mod_cast h
  have hs := geom_sum_mul (p : ZMod m) l
  rw [hc, zero_mul, eq_comm, sub_eq_zero] at hs
  exact hs

/-- If two distinct primes have geometric sums of the same prime length that are powers
of one odd prime, the smaller geometric sum lies strictly below the larger base. -/
theorem geomSum_lt_next_prime_of_same_length {p r q l a b : ℕ}
    (hp : p.Prime) (hr : r.Prime) (hpr : p < r) (hq : q.Prime) (hodd : Odd q)
    (hl : l.Prime) (hpa : (∑ i ∈ Finset.range l, p ^ i) = q ^ a)
    (hrb : (∑ i ∈ Finset.range l, r ^ i) = q ^ b) :
    (∑ i ∈ Finset.range l, p ^ i) < r := by
  classical
  let m := q ^ a
  have hpm : p < m := by simpa only [m, ← hpa, pow_one] using
    (pow_lt_geom_sum hp.pos hl.one_lt hl.one_lt)
  have hm : 1 < m := hp.one_lt.trans hpm
  have : NeZero m := ⟨(Nat.zero_lt_of_lt hm).ne'⟩
  have : Nontrivial (ZMod m) := ZMod.nontrivial_iff.mpr hm.ne'
  have : Fact l.Prime := ⟨hl⟩
  have : NeZero l := ⟨hl.ne_zero⟩
  have : IsCyclic (ZMod m)ˣ :=
    ZMod.isCyclic_units_of_prime_pow q hq (hodd.ne_two_of_dvd_nat dvd_rfl) a
  have hab : a ≤ b := by
    apply (pow_right_strictMono₀ hq.one_lt).le_iff_le.mp
    rw [← hpa, ← hrb]
    exact Finset.sum_le_sum fun i _ => Nat.pow_le_pow_left hpr.le i
  have hpPow : (p : ZMod m) ^ l = 1 :=
    zmod_pow_eq_one_of_dvd_geom_sum (hpa ▸ dvd_rfl)
  have hrPow : (r : ZMod m) ^ l = 1 :=
    zmod_pow_eq_one_of_dvd_geom_sum (hrb ▸ pow_dvd_pow q hab)
  let x : (ZMod m)ˣ := rootsOfUnity.mkOfPowEq (p : ZMod m) hpPow
  let y : (ZMod m)ˣ := rootsOfUnity.mkOfPowEq (r : ZMod m) hrPow
  have hx : x ^ l = 1 := (rootsOfUnity.mkOfPowEq _ hpPow).property
  have hy : y ^ l = 1 := (rootsOfUnity.mkOfPowEq _ hrPow).property
  have hx1 : x ≠ 1 := by
    intro hx1
    have he : (p : ZMod m) = (1 : ℕ) := by
      simpa [x] using congrArg (fun u : (ZMod m)ˣ => (u : ZMod m)) hx1
    have hh := (ZMod.natCast_eq_natCast_iff' p 1 m).mp he
    rw [Nat.mod_eq_of_lt hpm, Nat.mod_eq_of_lt hm] at hh
    exact hp.ne_one hh
  obtain ⟨i, hi, he⟩ := exists_pow_eq_of_orderOf_eq hl.pos (orderOf_eq_prime hx hx1) hy
  have hmod : (p ^ i : ℕ) % m = r % m := by
    apply (ZMod.natCast_eq_natCast_iff' _ _ _).mp
    simpa [x, y] using congrArg (fun u : (ZMod m)ˣ => (u : ZMod m)) he
  rw [hpa]
  by_contra! hle
  have hrm : r < m := by
    refine lt_of_le_of_ne hle fun heq => ?_
    have hz : (r : ZMod m) = 0 := heq ▸ ZMod.natCast_self m
    rw [hz, zero_pow hl.ne_zero] at hrPow
    exact zero_ne_one hrPow
  have hip : p ^ i < m := by
    simpa only [m, ← hpa] using pow_lt_geom_sum hp.pos hl.one_lt hi
  rw [Nat.mod_eq_of_lt hip, Nat.mod_eq_of_lt hrm] at hmod
  have hi0 : i ≠ 0 := by
    intro h
    simp [h, hr.ne_one.symm] at hmod
  have hd : p ∣ r := hmod ▸ dvd_pow_self p hi0
  exact hpr.ne ((Nat.prime_dvd_prime_iff_eq hp hr).mp hd)

end OddWeird
