import MagicSquareOfSquares.CoverDescentTable
import MagicSquareOfSquares.ClassLocal
import MagicSquareOfSquares.SecondDescentIdentities
import MagicSquareOfSquares.CensusCertificates

/-!
# The local step at four ratios open in release 0.7.0: the class of `v⁴·Q_b(−iu/v)` from a certificate

Written by an AI model (L4), not read by a person. Targets T1–T7 of review z43
(`LEAN_TARGETS_LOCAL_STEP.md`, run 16).

`CoverDescent.lean` folds lines `(p, k)` over boxes of candidate classes for the four forms
(`line4`, `exists_foldl_line4`); `entryOk4` asks that no box is left. Here the boxes that are left
are allowed, and the check asks instead that for every pair `(d0, d8)` of classes of `P0`, `P8` in
a box, `C·d0·d8` is a square (`boxesSqW`, with the roots supplied). With `C = 2(m² + n²)·c`
this gives the class `c` of `v⁴·Q_b(−iu/v)`, `Q_b = L1·L3·L5·L6`, whose integer coordinates are
`Vb m n u v = P0·conj(P8)·(u² + v²)`.

* `boxesSqW`, `sq_of_boxesSqW` (T1); `entryCls4` (T2); `forms_ne_zero` (T3: the four pairs are not
  `(0, 0)` at coprime `u, v`, with no hypothesis `v ≠ 0`, `u + v ≠ 0`).
* `cls_of_entryCls4` (T4): **for coprime `u, v` at which the four norms are squares, the classes
  `d0, d8` of `exists_classes4` have `C·d0·d8` a square.**
* `Vb`, `Vb_eq_gm`, `Vb_eq_coords` (`= SecondDescentIdentities.coords_quartic_b`), `gsq_Vb`,
  `gsq_Vb_class` (T5); `class_of_entryCls4`: T4 and T5 together.
* `e195_ok`, `e440_ok`, `e223_ok`, `e719_ok` (T6, `decide +kernel`) and `class_195_28`,
  `class_440_279`, `class_223_167`, `class_719_161`: **at coprime `u, v` with the five norms
  squares, `c·Vb` is a Gaussian square, `c = 1, 1, 37241, 115759`.**
* `class_195_28_of_fullSquares`, … (T7): the same from a rational solution `t` of
  `G1.FullSquares`, at the coprime `(u, V)` of `G1.exists_coprime_squares_full` (with
  `u / V = |t|` in `CensusLink.lean`).

This is the class step only: nothing about the curve of class `c` or its points is here. The
certificates are z43's (moduli 8, 25, 13, 17, 5, all in `masks`); the kernel decides them.
No `native_decide`.
-/

namespace MagicSquareOfSquares.CoverDescent

/-! ### T1. The final check on the boxes -/

/-- Every pair `x ∈ b.1`, `y ∈ b.2.1` of every box has a listed root: `C·x·y = r²`. -/
def boxesSqW (C : ℕ) (ws : List (ℕ × ℕ × ℕ)) (boxes : List Box) : Bool :=
  boxes.all fun b => b.1.all fun x => b.2.1.all fun y =>
    ws.any fun w => w.1 == x && w.2.1 == y && C * x * y == w.2.2 * w.2.2

theorem sq_of_boxesSqW {C : ℕ} {ws : List (ℕ × ℕ × ℕ)} {boxes : List Box}
    (h : boxesSqW C ws boxes = true) {t : ℕ × ℕ × ℕ × ℕ} (ht : ∃ b ∈ boxes, In4 t b) :
    ∃ r : ℕ, C * t.1 * t.2.1 = r ^ 2 := by
  obtain ⟨b, hb, h1, h2, _, _⟩ := ht
  unfold boxesSqW at h
  have hb' := List.all_eq_true.mp h b hb
  have hx := List.all_eq_true.mp hb' t.1 h1
  have hy := List.all_eq_true.mp hx t.2.1 h2
  obtain ⟨w, _, hw⟩ := List.any_eq_true.mp hy
  simp only [Bool.and_eq_true, beq_iff_eq] at hw
  exact ⟨w.2.2, by rw [hw.2, sq]⟩

/-! ### T2. The entry -/

/-- `entryOk4` with the emptiness test replaced by `boxesSqW`. -/
def entryCls4 (masks : List (ℕ × ℕ × ℕ)) (e : ℕ × ℕ × List ℕ × List (ℕ × ℕ)) (C : ℕ)
    (ws : List (ℕ × ℕ × ℕ)) : Bool :=
  decide (0 < e.2.1) && decide (e.2.1 < e.1) && decide (Nat.Coprime e.1 e.2.1) &&
    e.2.2.1.all isPrime &&
    decide (2 * e.1 * e.2.1 * (e.1 - e.2.1) * (e.1 + e.2.1) ∣ e.2.2.1.prod ^ 64) &&
    boxesSqW C ws (e.2.2.2.foldl
      (line4 masks (e.1 : ℤ) (e.2.1 : ℤ) (candA e.1 e.2.1 e.2.2.1) (candB e.1 e.2.1 e.2.2.1))
      [(candA e.1 e.2.1 e.2.2.1, candA e.1 e.2.1 e.2.2.1, candB e.1 e.2.1 e.2.2.1,
        candB e.1 e.2.1 e.2.2.1)])

/-! ### T3. Non-vanishing from coprimality alone -/

theorem forms_ne_zero {m n u v : ℤ} (hm : m ≠ 0) (hn : n ≠ 0) (hmn : m - n ≠ 0) (hpn : m + n ≠ 0)
    (hcop : IsCoprime u v) :
    ((P0 m n u v).1 ≠ 0 ∨ (P0 m n u v).2 ≠ 0) ∧ ((P8 m n u v).1 ≠ 0 ∨ (P8 m n u v).2 ≠ 0) ∧
    ((PL m n u v).1 ≠ 0 ∨ (PL m n u v).2 ≠ 0) ∧ ((PU m n u v).1 ≠ 0 ∨ (PU m n u v).2 ≠ 0) := by
  have huv : u ≠ 0 ∨ v ≠ 0 := by
    by_contra h
    rw [not_or, not_not, not_not] at h
    obtain ⟨a, b, hab⟩ := hcop
    rw [h.1, h.2, mul_zero, mul_zero, add_zero] at hab
    exact zero_ne_one hab
  have huv2 : u - v ≠ 0 ∨ u + v ≠ 0 := by
    by_contra h
    rw [not_or, not_not, not_not] at h
    obtain ⟨h1, h2⟩ := h
    rcases huv with h' | h'
    · exact h' (by omega)
    · exact h' (by omega)
  refine ⟨?_, ?_, ?_, ?_⟩
  · dsimp only [P0]
    rcases huv with h | h
    · exact Or.inr (mul_ne_zero hn h)
    · exact Or.inl (mul_ne_zero hm h)
  · dsimp only [P8]
    rcases huv with h | h
    · exact Or.inr (mul_ne_zero hm h)
    · exact Or.inl (mul_ne_zero hn h)
  · dsimp only [PL]
    rcases huv2 with h | h
    · exact Or.inl (mul_ne_zero hpn h)
    · exact Or.inr (mul_ne_zero hmn h)
  · dsimp only [PU]
    rcases huv2 with h | h
    · exact Or.inl (mul_ne_zero hmn h)
    · exact Or.inr (mul_ne_zero hpn h)

/-! ### T4. The terminal theorem -/

/-- **The class of `d0·d8`, from a certificate.** For coprime `u, v` at which the four norms are
squares, the classes `d0, d8` of `exists_classes4` have `C·d0·d8` a square. -/
theorem cls_of_entryCls4 {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks)
    {e : ℕ × ℕ × List ℕ × List (ℕ × ℕ)} {C : ℕ} {ws : List (ℕ × ℕ × ℕ)}
    (he : entryCls4 masks e C ws = true) {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 e.1 e.2.1 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 e.1 e.2.1 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL e.1 e.2.1 u v) = w ^ 2) (hU : ∃ w, nrm (PU e.1 e.2.1 u v) = w ^ 2) :
    ∃ d0 d8 r : ℕ, 0 < d0 ∧ 0 < d8 ∧ GSqP d0 (P0 e.1 e.2.1 u v) ∧ GSqP d8 (P8 e.1 e.2.1 u v) ∧
      C * d0 * d8 = r ^ 2 := by
  obtain ⟨m, n, ps, cert⟩ := e
  unfold entryCls4 at he
  simp only [Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at he
  obtain ⟨⟨⟨⟨⟨hn, hnm⟩, hmn⟩, hps⟩, hdvd⟩, hsq⟩ := he
  dsimp only at h0 h8 hL hU hsq ⊢
  have hps' : ∀ p ∈ ps, p.Prime := fun p hp => prime_of_isPrime (hps p hp)
  have hm0 : (m : ℤ) ≠ 0 := by
    have : 0 < m := by omega
    exact_mod_cast this.ne'
  have hn0 : (n : ℤ) ≠ 0 := by exact_mod_cast hn.ne'
  have hmn0 : (m : ℤ) - n ≠ 0 := by
    have : (n : ℤ) < m := by exact_mod_cast hnm
    intro h
    omega
  have hpn0 : (m : ℤ) + n ≠ 0 := by
    have : (0 : ℤ) < (m : ℤ) + n := by positivity
    exact this.ne'
  have hbad : ∀ q : ℕ, q.Prime → (q : ℤ) ∣ 2 * (m : ℤ) * n * (m - n) * (m + n) → q ∈ ps := by
    intro q hq hdiv
    have e1 : (2 * (m : ℤ) * n * (m - n) * (m + n)) = ((2 * m * n * (m - n) * (m + n) : ℕ) : ℤ) := by
      push_cast [Nat.cast_sub hnm.le]
      ring
    rw [e1] at hdiv
    have h1 : q ∣ 2 * m * n * (m - n) * (m + n) := Int.natCast_dvd_natCast.mp hdiv
    exact mem_of_prime_dvd_prod hps' hq (hq.dvd_of_dvd_pow (dvd_trans h1 hdvd))
  obtain ⟨n0, n8, nL, nU⟩ := forms_ne_zero hm0 hn0 hmn0 hpn0 hcop
  obtain ⟨d0, d8, dL, dU, ⟨hd0, hs0, g0, t0⟩, ⟨hd8, hs8, g8, t8⟩, ⟨hdL, hsL, gL, tL⟩,
      ⟨hdU, hsU, gU, tU⟩⟩ :=
    exists_classes4 (Nat.isCoprime_iff_coprime.mpr hmn) hcop h0 h8 hL hU n0 n8 nL nU
  have hA : ∀ d : ℕ, 0 < d → NoSq d → (∀ p : ℕ, p.Prime → p ∣ d →
      (p = 2 ∨ p % 8 = 1 ∨ p % 8 = 7) ∧ (p : ℤ) ∣ 2 * ((m : ℤ) * n)) → d ∈ candA m n ps := by
    intro d hd hns ht
    unfold candA
    refine mem_prods _ (fun p hp => hps' p (List.mem_filter.mp hp).1) d hd hns (fun q hq hqd => ?_)
    obtain ⟨h8', hdv⟩ := ht q hq hqd
    refine List.mem_filter.mpr ⟨hbad q hq ?_, ?_⟩
    · have e2 : 2 * (m : ℤ) * n * (m - n) * (m + n) = (2 * ((m : ℤ) * n)) * ((m - n) * (m + n)) := by
        ring
      rw [e2]
      exact Dvd.dvd.mul_right hdv _
    · have hnat : q ∣ 2 * (m * n) := by exact_mod_cast hdv
      rw [Bool.and_eq_true, decide_eq_true_eq]
      refine ⟨?_, hnat⟩
      unfold keep8
      rcases h8' with h | h | h <;> simp [h]
  have hB : ∀ d : ℕ, 0 < d → NoSq d → (∀ p : ℕ, p.Prime → p ∣ d →
      (p = 2 ∨ p % 8 = 1 ∨ p % 8 = 7) ∧ (p : ℤ) ∣ 2 * (((m : ℤ) + n) * (m - n))) →
      d ∈ candB m n ps := by
    intro d hd hns ht
    unfold candB
    refine mem_prods _ (fun p hp => hps' p (List.mem_filter.mp hp).1) d hd hns (fun q hq hqd => ?_)
    obtain ⟨h8', hdv⟩ := ht q hq hqd
    refine List.mem_filter.mpr ⟨hbad q hq ?_, ?_⟩
    · have e2 : 2 * (m : ℤ) * n * (m - n) * (m + n) = (2 * (((m : ℤ) + n) * (m - n))) * (m * n) := by
        ring
      rw [e2]
      exact Dvd.dvd.mul_right hdv _
    · have e3 : ((2 * ((m + n) * (m - n)) : ℕ) : ℤ) = 2 * (((m : ℤ) + n) * (m - n)) := by
        push_cast [Nat.cast_sub hnm.le]
        ring
      have hnat : q ∣ 2 * ((m + n) * (m - n)) := by
        rw [← e3] at hdv
        exact Int.natCast_dvd_natCast.mp hdv
      rw [Bool.and_eq_true, decide_eq_true_eq]
      refine ⟨?_, hnat⟩
      unfold keep8
      rcases h8' with h | h | h <;> simp [h]
  have hfin := exists_foldl_line4 hmasks hcop h0 h8 hL hU g0 g8 gL gU (hA d0 hd0 hs0 t0)
    (hA d8 hd8 hs8 t8) (hB dL hdL hsL tL) (hB dU hdU hsU tU) cert
    [(candA m n ps, candA m n ps, candB m n ps, candB m n ps)]
    ⟨(candA m n ps, candA m n ps, candB m n ps, candB m n ps), List.mem_singleton.mpr rfl,
      hA d0 hd0 hs0 t0, hA d8 hd8 hs8 t8, hB dL hdL hsL tL, hB dU hdU hsU tU⟩
  obtain ⟨r, hr⟩ := sq_of_boxesSqW hsq hfin
  exact ⟨d0, d8, r, hd0, hd8, g0, g8, hr⟩

/-! ### T5. The bridge to `v⁴·Q_b(−iu/v)` -/

/-- `v⁴·Q_b(−iu/v)` in integer coordinates, `Q_b = L1·L3·L5·L6`: the right side of
`SecondDescentIdentities.coords_quartic_b`, factored. -/
def Vb (m n u v : ℤ) : ℤ × ℤ :=
  (m * n * (u ^ 2 + v ^ 2) ^ 2, -((m ^ 2 - n ^ 2) * u * v * (u ^ 2 + v ^ 2)))

theorem Vb_eq_gm (m n u v : ℤ) :
    Vb m n u v = gm (gm (P0 m n u v) (cj (P8 m n u v))) (u ^ 2 + v ^ 2, 0) := by
  simp only [Vb, gm, cj, P0, P8, Prod.mk.injEq]
  constructor <;> ring

theorem Vb_eq_coords (m n u v : ℤ) :
    (⟨(Vb m n u v).1, (Vb m n u v).2⟩ : GaussianInt)
      = ⟨m * v, n * u⟩ * ⟨n * v, -(m * u)⟩ * ⟨u ^ 2 + v ^ 2, 0⟩ := by
  rw [SecondDescentIdentities.coords_quartic_b]
  apply Zsqrtd.ext <;> simp only [Vb] <;> ring

theorem GSq.of_mul_eq_sq {s x w : ℤ} (h : s * x = w ^ 2) : GSq s x 0 :=
  ⟨w, 0, by linear_combination h, by ring⟩

theorem gsq_Vb {m n u v s w : ℤ} {d0 d8 : ℕ} (g0 : GSqP d0 (P0 m n u v))
    (g8 : GSqP d8 (P8 m n u v)) (h4 : s * (u ^ 2 + v ^ 2) = w ^ 2) :
    GSqP ((d0 : ℤ) * d8 * s) (Vb m n u v) := by
  rw [Vb_eq_gm]
  exact GSqP.gm (GSqP.gm g0 (GSqP.cj g8)) (GSq.of_mul_eq_sq h4 : GSqP s (u ^ 2 + v ^ 2, 0))

theorem gsq_Vb_class {m n u v w c : ℤ} {d0 d8 r : ℕ} (hr : 0 < r)
    (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v))
    (h4 : 2 * (m ^ 2 + n ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2)
    (hC : 2 * (m ^ 2 + n ^ 2) * c * d0 * d8 = (r : ℤ) ^ 2) : GSqP c (Vb m n u v) := by
  have h1 : GSqP ((d0 : ℤ) * d8 * (2 * (m ^ 2 + n ^ 2))) (Vb m n u v) := gsq_Vb g0 g8 h4
  have h2 := GSq.scale2 c h1
  have e : c ^ 2 * ((d0 : ℤ) * d8 * (2 * (m ^ 2 + n ^ 2))) = c * (r : ℤ) ^ 2 := by
    linear_combination c * hC
  rw [e] at h2
  exact GSq.reduce r hr c _ _ h2

/-- **T4 and T5 together**: with `C = 2(m² + n²)·c`, the class of `v⁴·Q_b(−iu/v)` is `c`. -/
theorem class_of_entryCls4 {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks) {m n : ℕ}
    {ps : List ℕ} {cert : List (ℕ × ℕ)} {C c : ℕ} {ws : List (ℕ × ℕ × ℕ)}
    (he : entryCls4 masks (m, n, ps, cert) C ws = true)
    (hC : (C : ℤ) = 2 * ((m : ℤ) ^ 2 + (n : ℤ) ^ 2) * c) (hCpos : 0 < C) {u v w : ℤ}
    (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 m n u v) = w ^ 2) (h8 : ∃ w, nrm (P8 m n u v) = w ^ 2)
    (hL : ∃ w, nrm (PL m n u v) = w ^ 2) (hU : ∃ w, nrm (PU m n u v) = w ^ 2)
    (h4 : 2 * ((m : ℤ) ^ 2 + (n : ℤ) ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2) :
    GSqP c (Vb m n u v) := by
  obtain ⟨d0, d8, r, hd0, hd8, g0, g8, hr⟩ : ∃ d0 d8 r : ℕ, 0 < d0 ∧ 0 < d8 ∧
      GSqP d0 (P0 m n u v) ∧ GSqP d8 (P8 m n u v) ∧ C * d0 * d8 = r ^ 2 :=
    cls_of_entryCls4 hmasks he hcop h0 h8 hL hU
  have hrpos : 0 < r := by
    have hpos : 0 < C * d0 * d8 := Nat.mul_pos (Nat.mul_pos hCpos hd0) hd8
    rw [hr] at hpos
    exact Nat.pos_of_ne_zero (by rintro rfl; norm_num at hpos)
  refine gsq_Vb_class hrpos g0 g8 h4 ?_
  have h := congrArg (fun x : ℕ => (x : ℤ)) hr
  push_cast at h
  rw [hC] at h
  linear_combination h

/-! ### T6. The four ratios -/

abbrev e195 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) := (195, 28, [2, 3, 5, 7, 13, 167, 223], [(2, 3), (5, 2)])

abbrev e440 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) :=
  (440, 279, [2, 3, 5, 7, 11, 23, 31, 719], [(2, 3), (13, 1)])

abbrev e223 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) :=
  (223, 167, [2, 3, 5, 7, 13, 167, 223], [(2, 3), (17, 1), (5, 2)])

abbrev e719 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) :=
  (719, 161, [2, 3, 5, 7, 11, 23, 31, 719], [(2, 3), (5, 1), (13, 1), (17, 1)])

/-- The roots at `223 : 167`: `C·d0·d8 = r²` for the pairs of the boxes. -/
def ws223 : List (ℕ × ℕ × ℕ) :=
  [(1, 37241, 14672954), (2, 74482, 29345908), (167, 223, 14672954), (223, 167, 14672954),
    (334, 446, 29345908), (446, 334, 29345908), (37241, 1, 14672954), (74482, 2, 29345908)]

/-- The roots at `719 : 161`. -/
def ws719 : List (ℕ × ℕ × ℕ) :=
  [(1, 115759, 120620878), (2, 231518, 241241756), (7, 16537, 120620878),
    (14, 33074, 241241756), (23, 5033, 120620878), (46, 10066, 241241756),
    (161, 719, 120620878), (322, 1438, 241241756), (719, 161, 120620878),
    (1438, 322, 241241756), (5033, 23, 120620878), (10066, 46, 241241756),
    (16537, 7, 120620878), (33074, 14, 241241756), (115759, 1, 120620878),
    (231518, 2, 241241756)]

theorem e195_ok : entryCls4 masks e195 77618 [(1, 2, 394), (7, 14, 2758)] = true := by
  decide +kernel

theorem e440_ok : entryCls4 masks e440 542882 [(2, 1, 1042), (62, 31, 32302)] = true := by
  decide +kernel

theorem e223_ok : entryCls4 masks e223 5781143876 ws223 = true := by
  decide +kernel

theorem e719_ok : entryCls4 masks e719 125686954876 ws719 = true := by
  decide +kernel

/-- **R2 at `195 : 28`**: at coprime `u, v` with the five norms squares, `v⁴·Q_b(−iu/v)` is a
Gaussian square (class `1`). -/
theorem class_195_28 {u v w : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 195 28 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 195 28 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 195 28 u v) = w ^ 2) (hU : ∃ w, nrm (PU 195 28 u v) = w ^ 2)
    (h4 : 2 * (195 ^ 2 + 28 ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2) : GSqP 1 (Vb 195 28 u v) := by
  have k := class_of_entryCls4 (m := 195) (n := 28) (c := 1) masks_ok e195_ok (by norm_num)
    (by norm_num) hcop (by exact_mod_cast h0) (by exact_mod_cast h8) (by exact_mod_cast hL)
    (by exact_mod_cast hU) (by exact_mod_cast h4)
  exact_mod_cast k

/-- **R2 at `440 : 279`** (class `1`). -/
theorem class_440_279 {u v w : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 440 279 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 440 279 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 440 279 u v) = w ^ 2) (hU : ∃ w, nrm (PU 440 279 u v) = w ^ 2)
    (h4 : 2 * (440 ^ 2 + 279 ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2) : GSqP 1 (Vb 440 279 u v) := by
  have k := class_of_entryCls4 (m := 440) (n := 279) (c := 1) masks_ok e440_ok (by norm_num)
    (by norm_num) hcop (by exact_mod_cast h0) (by exact_mod_cast h8) (by exact_mod_cast hL)
    (by exact_mod_cast hU) (by exact_mod_cast h4)
  exact_mod_cast k

/-- **The class at `223 : 167` is `37241 = 167·223`** (class of `Vb`). -/
theorem class_223_167 {u v w : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 223 167 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 223 167 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 223 167 u v) = w ^ 2) (hU : ∃ w, nrm (PU 223 167 u v) = w ^ 2)
    (h4 : 2 * (223 ^ 2 + 167 ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2) : GSqP 37241 (Vb 223 167 u v) := by
  have k := class_of_entryCls4 (m := 223) (n := 167) (c := 37241) masks_ok e223_ok (by norm_num)
    (by norm_num) hcop (by exact_mod_cast h0) (by exact_mod_cast h8) (by exact_mod_cast hL)
    (by exact_mod_cast hU) (by exact_mod_cast h4)
  exact_mod_cast k

/-- **The class at `719 : 161` is `115759 = 161·719`** (class of `Vb`). -/
theorem class_719_161 {u v w : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 719 161 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 719 161 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 719 161 u v) = w ^ 2) (hU : ∃ w, nrm (PU 719 161 u v) = w ^ 2)
    (h4 : 2 * (719 ^ 2 + 161 ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2) :
    GSqP 115759 (Vb 719 161 u v) := by
  have k := class_of_entryCls4 (m := 719) (n := 161) (c := 115759) masks_ok e719_ok
    (by norm_num) (by norm_num) hcop (by exact_mod_cast h0) (by exact_mod_cast h8)
    (by exact_mod_cast hL) (by exact_mod_cast hU) (by exact_mod_cast h4)
  exact_mod_cast k

/-! ### T7. From a rational solution of the five-form system -/

/-- The five hypotheses of `class_…` at `(u, V)` from `G1.exists_coprime_squares_full`. -/
theorem norms5_of_full {m n u V : ℕ}
    (h0 : IsSquare ((m : ℤ) * m * V * V + n * n * (u * u)))
    (h4 : IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V)))
    (h8 : IsSquare ((n : ℤ) * n * V * V + m * m * (u * u)))
    (hL : IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V) - 8 * m * n * u * V))
    (hU : IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V) + 8 * m * n * u * V)) :
    (∃ w, nrm (P0 m n u V) = w ^ 2) ∧ (∃ w, nrm (P8 m n u V) = w ^ 2) ∧
      (∃ w, nrm (PL m n u V) = w ^ 2) ∧ (∃ w, nrm (PU m n u V) = w ^ 2) ∧
      ∃ w : ℤ, 2 * ((m : ℤ) ^ 2 + (n : ℤ) ^ 2) * ((u : ℤ) ^ 2 + (V : ℤ) ^ 2) = w ^ 2 := by
  obtain ⟨n0, n8, nL, nU⟩ := norms_of_full h0 h8 hL hU
  obtain ⟨r4, hr4⟩ := h4
  exact ⟨n0, n8, nL, nU, r4, by linear_combination hr4⟩

/-- **R2 at `195 : 28` from a rational solution `t`.** -/
theorem class_195_28_of_fullSquares {t : ℚ} (h : G1.FullSquares 195 28 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ GSqP 1 (Vb 195 28 u V) := by
  obtain ⟨u, V, hV, hcop, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  refine ⟨u, V, hV, hcop, ?_⟩
  exact class_195_28 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU) (w := w)
    (by exact_mod_cast hw)

/-- **R2 at `440 : 279` from a rational solution `t`.** -/
theorem class_440_279_of_fullSquares {t : ℚ} (h : G1.FullSquares 440 279 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ GSqP 1 (Vb 440 279 u V) := by
  obtain ⟨u, V, hV, hcop, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  refine ⟨u, V, hV, hcop, ?_⟩
  exact class_440_279 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU) (w := w)
    (by exact_mod_cast hw)

/-- **The class at `223 : 167` from a rational solution `t`.** -/
theorem class_223_167_of_fullSquares {t : ℚ} (h : G1.FullSquares 223 167 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧
      GSqP 37241 (Vb 223 167 u V) := by
  obtain ⟨u, V, hV, hcop, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  refine ⟨u, V, hV, hcop, ?_⟩
  exact class_223_167 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU) (w := w)
    (by exact_mod_cast hw)

/-- **The class at `719 : 161` from a rational solution `t`.** -/
theorem class_719_161_of_fullSquares {t : ℚ} (h : G1.FullSquares 719 161 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧
      GSqP 115759 (Vb 719 161 u V) := by
  obtain ⟨u, V, hV, hcop, h0, h4, h8, hL, hU⟩ := G1.exists_coprime_squares_full h
  obtain ⟨n0, n8, nL, nU, w, hw⟩ := norms5_of_full h0 h4 h8 hL hU
  refine ⟨u, V, hV, hcop, ?_⟩
  exact class_719_161 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU) (w := w)
    (by exact_mod_cast hw)

/-! ### Controls (review z43, §3): forged certificates are refused -/

example : entryCls4 masks (195, 28, [2, 3, 5, 7, 13, 167, 223], [(2, 3)]) 77618
    [(1, 2, 394), (7, 14, 2758)] = false := by decide +kernel
example : entryCls4 masks (195, 28, [2, 3, 5, 7, 13, 167, 223], [(2, 3), (5, 1)]) 77618
    [(1, 2, 394), (7, 14, 2758)] = false := by decide +kernel
example : entryCls4 masks (440, 279, [2, 3, 5, 7, 11, 23, 31, 719], [(13, 1)]) 542882
    [(2, 1, 1042), (62, 31, 32302)] = false := by decide +kernel
example : entryCls4 masks e195 77618 [(1, 2, 394)] = false := by decide +kernel
example : entryCls4 masks e195 77618 [(1, 2, 393), (7, 14, 2758)] = false := by decide +kernel
example : entryCls4 masks (195, 28, [2, 3, 5, 7, 167, 223], [(2, 3), (5, 2)]) 77618
    [(1, 2, 394), (7, 14, 2758)] = false := by decide +kernel

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.CoverDescent.sq_of_boxesSqW
#print axioms MagicSquareOfSquares.CoverDescent.forms_ne_zero
#print axioms MagicSquareOfSquares.CoverDescent.cls_of_entryCls4
#print axioms MagicSquareOfSquares.CoverDescent.Vb_eq_gm
#print axioms MagicSquareOfSquares.CoverDescent.Vb_eq_coords
#print axioms MagicSquareOfSquares.CoverDescent.GSq.of_mul_eq_sq
#print axioms MagicSquareOfSquares.CoverDescent.gsq_Vb
#print axioms MagicSquareOfSquares.CoverDescent.gsq_Vb_class
#print axioms MagicSquareOfSquares.CoverDescent.class_of_entryCls4
#print axioms MagicSquareOfSquares.CoverDescent.e195_ok
#print axioms MagicSquareOfSquares.CoverDescent.e440_ok
#print axioms MagicSquareOfSquares.CoverDescent.e223_ok
#print axioms MagicSquareOfSquares.CoverDescent.e719_ok
#print axioms MagicSquareOfSquares.CoverDescent.class_195_28
#print axioms MagicSquareOfSquares.CoverDescent.class_440_279
#print axioms MagicSquareOfSquares.CoverDescent.class_223_167
#print axioms MagicSquareOfSquares.CoverDescent.class_719_161
#print axioms MagicSquareOfSquares.CoverDescent.norms5_of_full
#print axioms MagicSquareOfSquares.CoverDescent.class_195_28_of_fullSquares
#print axioms MagicSquareOfSquares.CoverDescent.class_440_279_of_fullSquares
#print axioms MagicSquareOfSquares.CoverDescent.class_223_167_of_fullSquares
#print axioms MagicSquareOfSquares.CoverDescent.class_719_161_of_fullSquares
