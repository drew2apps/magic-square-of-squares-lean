import MagicSquareOfSquares.CensusLocalStep

/-!
# The local step with five classes: the Gaussian class of the centre form `γ4 = u + iv`

Written by an AI model (k5, run 17), not read by a person. Run 17, the step that
finding F1 of `NR_LEMMA.md` asks for: the five-class step 3 of `SECOND_DESCENT_CHAIN.md`, as needed by the case split NR-1 of round 14
(`experiments/research-pairing/nine_ratios_routes/NR_LEMMA.md`, F1) for a twice-square ratio
(`m² + n² = 2k²`), where `N(γ4) = u² + v²` is itself a square.

`CensusLocalStep.lean` (L4) follows four classes, those of `P0, P8, PL, PU`; a quartic of the chain
that contains exactly one of `L5`, `L6` needs the class of `P4 = (u, v)` too (`v·L5 = i·conj γ4`,
`v·L6 = −i·γ4`). Here:

* `P4`, `class4_cases`: at coprime `u, v` with `u² + v²` a square, the class of `P4` is `1` or `2`
  (`2` is the class of `i` in `ℚ(i)*/ℚ(i)*²`, `2i = (1 + i)²`).
* `Box5`, `rec5`, `recs5`, `step5`, `line5`: the boxes of `CoverDescent.lean` with a fifth list, the
  candidates `cand4 = [1, 2]` for `P4`; `exists_rec5`, `exists_step5`, `exists_line5`,
  `exists_foldl_line5`: the classes of a solution stay in a box (the proofs of the four-class
  versions, with one more component).
* `Rule5`, `sel5`, `boxesCls5`: the final check. A rule `ρ` says: for the tuples
  `(d0, d8, d4, dL, dU)` of the boxes whose class of `P4` is `ρ.c4`, the product of the classes
  selected by `ρ.sel` (order `P0, P8, P4, PL, PU`) times `ρ.C` is a square; the square roots are
  listed (`roots`), the kernel only multiplies.
* `entryCls5`, **`cls_of_entryCls5`** (the interface): **for coprime `u, v` at which the five norms
  are squares, there are classes `d0, d8, d4, dL, dU` (positive, `d4 ∈ {1, 2}`) making the five pairs
  Gaussian squares, and every rule whose `c4` is `d4` holds for them.**
* `VQ`: the integer coordinates of `v⁴·Q(−iu/v)` for `Q = Σ q_k s^k`; the product lemmas
  `GSqP.I_mul`, `GSqP.neg`, `GSqP.of_two_mul`, `gsq_class_of_rule`, which turn a rule into the class
  of a quartic of the family (one identity per quartic, `2·VQ = unit·(product of the pairs)`; for
  `q₊`: `2·v²·q₊ = −i·conj(PL·PU)`, for `q₋`: `2·v²·q₋ = i·PL·PU`, checked with sympy by build agent K5; the script is not in the repository).

The certificates for particular ratios are in other files (`CensusLocalStep5At719.lean`,
`CensusLocalStep5At991.lean`). Part of the proofs of `NoMSS991Final.lean` and `NoMSS719.lean`, on which the
census counts `(991,263)`, `(627,364)`, `(719,161)`, `(440,279)` as closed since run 17 (`docs/DECISIONS.md`). No
`native_decide`; no `sorry`.
-/

namespace MagicSquareOfSquares.CoverDescent

/-! ### 1. The fifth pair and its class -/

/-- The centre form `γ4 = u + iv`, as a pair. -/
def P4 (u v : ℤ) : ℤ × ℤ := (u, v)

/-- **The class of `γ4`.** At coprime `u, v` with `u² + v²` a square, `d4·(u + iv)` is a Gaussian
square for `d4 = 1` or `d4 = 2`. -/
theorem class4_cases {u v w : ℤ} (hcop : IsCoprime u v) (h : nrm (P4 u v) = w ^ 2) :
    ∃ d4 : ℕ, (d4 = 1 ∨ d4 = 2) ∧ GSqP d4 (P4 u v) := by
  have hne : u ≠ 0 ∨ v ≠ 0 := by
    by_contra h0
    rw [not_or, not_not, not_not] at h0
    obtain ⟨a, b, hab⟩ := hcop
    rw [h0.1, h0.2, mul_zero, mul_zero, add_zero] at hab
    exact zero_ne_one hab
  have h' : u ^ 2 + v ^ 2 = w ^ 2 := h
  obtain ⟨d, hd, hns, hg, hsup⟩ := exists_class_nosq h' hne
  refine ⟨d, ?_, hg⟩
  have h2 : ∀ p : ℕ, p.Prime → p ∣ d → p = 2 := by
    intro p hp hpd
    rcases hsup p hp hpd with h2 | ⟨hu, hv⟩
    · exact h2
    · exact absurd (hcop.isUnit_of_dvd' hu hv) (Nat.prime_iff_prime_int.mp hp).not_isUnit
  by_cases h1 : d = 1
  · exact Or.inl h1
  · right
    obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd h1
    have hp2 := h2 p hp hpd
    subst hp2
    obtain ⟨d', rfl⟩ := hpd
    by_cases h1' : d' = 1
    · simp [h1']
    · exfalso
      obtain ⟨q, hq, hqd⟩ := Nat.exists_prime_and_dvd h1'
      have hq2 := h2 q hq (Dvd.dvd.mul_left hqd 2)
      subst hq2
      obtain ⟨d'', rfl⟩ := hqd
      exact hns 2 Nat.prime_two ⟨d'', by ring⟩

/-- **The class of `γ4` and the parity of `u`** (NR-1 (1)): if `u` is even, the class is `2` (that of
`i`): a class `1` would make `v = 2ab` even too. -/
theorem class4_two_of_even {u v : ℤ} (hcop : IsCoprime u v) {d4 : ℕ} (hd4 : d4 = 1 ∨ d4 = 2)
    (g4 : GSqP d4 (P4 u v)) (hu : 2 ∣ u) : d4 = 2 := by
  rcases hd4 with rfl | rfl
  · exfalso
    obtain ⟨a, b, -, hb⟩ := g4
    simp only [P4, Nat.cast_one, one_mul] at hb
    have hv : (2 : ℤ) ∣ v := ⟨a * b, by linear_combination hb⟩
    exact Int.prime_two.not_isUnit (hcop.isUnit_of_dvd' hu hv)
  · rfl

/-- … and if `v` is even, the class is `1`. -/
theorem class4_one_of_even {u v : ℤ} (hcop : IsCoprime u v) {d4 : ℕ} (hd4 : d4 = 1 ∨ d4 = 2)
    (g4 : GSqP d4 (P4 u v)) (hv : 2 ∣ v) : d4 = 1 := by
  rcases hd4 with rfl | rfl
  · rfl
  · exfalso
    obtain ⟨a, b, ha, -⟩ := g4
    simp only [P4, Nat.cast_ofNat] at ha
    -- `2u = a² − b²` with `v` even: then `a ≡ b (mod 2)`, so `4 ∣ 2u`, `u` even
    obtain ⟨k, hk⟩ := hv
    have hab : (2 : ℤ) ∣ a - b := by
      have h2 : (2 : ℤ) ∣ (a - b) * (a + b) := ⟨u, by linear_combination -ha⟩
      rcases Int.prime_two.dvd_or_dvd h2 with h | h
      · exact h
      · have : (2 : ℤ) ∣ (a + b) - 2 * b := dvd_sub h (dvd_mul_right 2 b)
        rwa [show a + b - 2 * b = a - b by ring] at this
    obtain ⟨j, hj⟩ := hab
    have hu : (2 : ℤ) ∣ u := by
      have h3 : 2 * u = 2 * (2 * (j * (b + j))) := by
        have h4 : 2 * u = (a - b) * (a + b) := by linear_combination ha
        rw [h4, hj, show a + b = 2 * j + 2 * b by linear_combination hj]
        ring
      exact ⟨j * (b + j), mul_left_cancel₀ two_ne_zero h3⟩
    exact Int.prime_two.not_isUnit (hcop.isUnit_of_dvd' hu ⟨k, hk⟩)

/-- From a rule to a class: `c·d` a square (`c, d > 0`) and `d·p` a Gaussian square give `c·p` a
Gaussian square. -/
theorem gsq_of_mul_sq {c d r : ℕ} (hc : 0 < c) (hd : 0 < d) {p : ℤ × ℤ} (g : GSqP (d : ℤ) p)
    (h : c * d = r ^ 2) : GSqP (c : ℤ) p := by
  have hr : 0 < r := by
    rcases Nat.eq_zero_or_pos r with h0 | h0
    · subst h0
      have : 0 < c * d := Nat.mul_pos hc hd
      rw [h] at this
      norm_num at this
    · exact h0
  have h2 := GSq.scale2 (c : ℤ) g
  have e : (c : ℤ) ^ 2 * d = c * (r : ℤ) ^ 2 := by
    have := congrArg (fun x : ℕ => (x : ℤ)) h
    push_cast at this
    linear_combination (c : ℤ) * this
  rw [e] at h2
  exact GSq.reduce r hr c _ _ h2

/-! ### 2. Boxes with five lists -/

/-- The candidates for the class of `P4`. -/
def cand4 : List ℕ := [1, 2]

/-- Five lists of classes, one for each form, in the order `P0, P8, P4, PL, PU`. -/
abbrev Box5 := List ℕ × List ℕ × List ℕ × List ℕ × List ℕ

/-- The tuple `t` has each of its five classes in the list of the box. -/
abbrev In5 (t : ℕ × ℕ × ℕ × ℕ × ℕ) (b : Box5) : Prop :=
  t.1 ∈ b.1 ∧ t.2.1 ∈ b.2.1 ∧ t.2.2.1 ∈ b.2.2.1 ∧ t.2.2.2.1 ∈ b.2.2.2.1 ∧ t.2.2.2.2 ∈ b.2.2.2.2

/-- `formsOk` and the fifth norm `u² + v²`. -/
def formsOk5 (m n : ℤ) (M S : ℕ) (u v : ℤ) : Bool :=
  formsOk m n M S u v && sqOk M S (nrm (P4 u v))

/-- The classes of the lists `A`, `A`, `cand4`, `B`, `B` that make the five pairs Gaussian squares
at the pair of residues `(u, v)` modulo `M`. -/
def rec5 (m n : ℤ) (M G : ℕ) (A B : List ℕ) (u v : ℤ) : Box5 :=
  (A.filter fun d => gOkN M G d (resQ M (P0 m n u v)),
   A.filter fun d => gOkN M G d (resQ M (P8 m n u v)),
   cand4.filter fun d => gOkN M G d (resQ M (P4 u v)),
   B.filter fun d => gOkN M G d (resQ M (PL m n u v)),
   B.filter fun d => gOkN M G d (resQ M (PU m n u v)))

/-- The same elements, without repetitions. -/
def dedup5 : List Box5 → List Box5
  | [] => []
  | x :: l => if (dedup5 l).contains x then dedup5 l else x :: dedup5 l

theorem mem_dedup5 {x : Box5} : ∀ {l : List Box5}, x ∈ l → x ∈ dedup5 l := by
  intro l
  induction l with
  | nil =>
    intro h
    exact h
  | cons y l ih =>
    intro h
    rw [dedup5]
    rcases List.mem_cons.mp h with rfl | h'
    · split
      · rename_i hc
        simpa using hc
      · exact List.mem_cons_self
    · split
      · exact ih h'
      · exact List.mem_cons_of_mem _ (ih h')

/-- The boxes of all pairs of residues `(u, v)` modulo `M`, a power of `p`, not both divisible by
`p`, at which the five forms are squares modulo `M`; each box once. -/
def recs5 (m n : ℤ) (M p S G : ℕ) (A B : List ℕ) : List Box5 :=
  dedup5 ((List.range M).flatMap fun u => (List.range M).filterMap fun v =>
    if !(u % p == 0 && v % p == 0) && formsOk5 m n M S u v then some (rec5 m n M G A B u v)
    else none)

theorem P4_congr {M : ℕ} {u v u' v' : ℤ} (hu : u ≡ u' [ZMOD M]) (hv : v ≡ v' [ZMOD M]) :
    nrm (P4 u v) ≡ nrm (P4 u' v') [ZMOD M] := by
  dsimp only [nrm, P4]
  gcongr

/-- The classes of a solution are in one of the boxes, modulo every prime power. -/
theorem exists_rec5 {m n : ℤ} {M p k : ℕ} (hp : p.Prime) (hpM : M = p ^ k) (hk0 : 0 < k)
    {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 m n u v) = w ^ 2) (h8 : ∃ w, nrm (P8 m n u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL m n u v) = w ^ 2) (hU : ∃ w, nrm (PU m n u v) = w ^ 2)
    {d0 d8 d4 dL dU : ℕ} (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v))
    (g4 : GSqP d4 (P4 u v)) (gL : GSqP dL (PL m n u v)) (gU : GSqP dU (PU m n u v))
    {A B : List ℕ} (hd0 : d0 ∈ A) (hd8 : d8 ∈ A) (hd4 : d4 ∈ cand4) (hdL : dL ∈ B)
    (hdU : dU ∈ B) :
    ∃ r ∈ recs5 m n M p (sMask M) (gMask M) A B, In5 (d0, d8, d4, dL, dU) r := by
  have hM : 0 < M := by
    rw [hpM]
    exact pow_pos hp.pos k
  have cu := res_cast hM u
  have cv := res_cast hM v
  obtain ⟨c0, c8, cL, cU⟩ := nrm_congr (m := m) (n := n) cu cv
  have c4 := P4_congr cu cv
  obtain ⟨⟨a0, b0⟩, ⟨a8, b8⟩, ⟨aL, bL⟩, ⟨aU, bU⟩⟩ := P_congr (m := m) (n := n) cu cv
  obtain ⟨w0, hw0⟩ := h0
  obtain ⟨w8, hw8⟩ := h8
  obtain ⟨w4, hw4⟩ := h4
  obtain ⟨wL, hwL⟩ := hL
  obtain ⟨wU, hwU⟩ := hU
  have f : formsOk5 m n M (sMask M) (res M u) (res M v) = true := by
    unfold formsOk5 formsOk
    rw [sqOk_of hM (w := w0) (hw0 ▸ c0), sqOk_of hM (w := w8) (hw8 ▸ c8),
      sqOk_of hM (w := wL) (hwL ▸ cL), sqOk_of hM (w := wU) (hwU ▸ cU),
      sqOk_of hM (w := w4) (hw4 ▸ c4)]
    rfl
  have hpi : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hpM' : (p : ℤ) ∣ (M : ℤ) := by
    rw [hpM]
    push_cast
    exact dvd_pow_self _ hk0.ne'
  have e : ∀ {x : ℤ}, ((res M x : ℕ) : ℤ) ≡ x [ZMOD (M : ℤ)] → res M x % p = 0 → (p : ℤ) ∣ x := by
    intro x hx h2
    have h3 : (p : ℤ) ∣ ((res M x : ℕ) : ℤ) := by exact_mod_cast Nat.dvd_of_mod_eq_zero h2
    have h4 : (M : ℤ) ∣ x - (res M x : ℕ) := Int.ModEq.dvd hx
    have h5 := dvd_add (dvd_trans hpM' h4) h3
    rwa [sub_add_cancel] at h5
  have nb : (res M u % p == 0 && res M v % p == 0) = false := by
    rw [Bool.eq_false_iff]
    intro h
    simp only [Bool.and_eq_true, beq_iff_eq] at h
    exact hpi.not_isUnit (hcop.isUnit_of_dvd' (e cu h.1) (e cv h.2))
  have hc : (!(res M u % p == 0 && res M v % p == 0) &&
      formsOk5 m n M (sMask M) (res M u) (res M v)) = true := by
    rw [nb, f]
    rfl
  refine ⟨rec5 m n M (gMask M) A B (res M u) (res M v), ?_, ?_⟩
  · unfold recs5
    apply mem_dedup5
    rw [List.mem_flatMap]
    refine ⟨res M u, List.mem_range.mpr (res_lt hM u), ?_⟩
    rw [List.mem_filterMap]
    exact ⟨res M v, List.mem_range.mpr (res_lt hM v), if_pos hc⟩
  · refine ⟨List.mem_filter.mpr ⟨hd0, ?_⟩, List.mem_filter.mpr ⟨hd8, ?_⟩,
      List.mem_filter.mpr ⟨hd4, ?_⟩, List.mem_filter.mpr ⟨hdL, ?_⟩,
      List.mem_filter.mpr ⟨hdU, ?_⟩⟩
    · show gOkN M (gMask M) d0 _ = true
      rw [gOkN_eq hM]
      exact gOk_of_GSqP hM g0 a0 b0
    · show gOkN M (gMask M) d8 _ = true
      rw [gOkN_eq hM]
      exact gOk_of_GSqP hM g8 a8 b8
    · show gOkN M (gMask M) d4 _ = true
      rw [gOkN_eq hM]
      exact gOk_of_GSqP hM g4 cu cv
    · show gOkN M (gMask M) dL _ = true
      rw [gOkN_eq hM]
      exact gOk_of_GSqP hM gL aL bL
    · show gOkN M (gMask M) dU _ = true
      rw [gOkN_eq hM]
      exact gOk_of_GSqP hM gU aU bU

def inter5 (b r : Box5) : Box5 :=
  (inter b.1 r.1, inter b.2.1 r.2.1, inter b.2.2.1 r.2.2.1, inter b.2.2.2.1 r.2.2.2.1,
    inter b.2.2.2.2 r.2.2.2.2)

def nonempty5 (b : Box5) : Bool :=
  !b.1.isEmpty && !b.2.1.isEmpty && !b.2.2.1.isEmpty && !b.2.2.2.1.isEmpty && !b.2.2.2.2.isEmpty

/-- Intersect every box with every box of `rs`, and keep the results in which no list is empty. -/
def step5 (boxes rs : List Box5) : List Box5 :=
  boxes.flatMap fun b => rs.filterMap fun r =>
    if nonempty5 (inter5 b r) then some (inter5 b r) else none

theorem exists_step5 {t : ℕ × ℕ × ℕ × ℕ × ℕ} {boxes rs : List Box5} (hb : ∃ b ∈ boxes, In5 t b)
    (hr : ∃ r ∈ rs, In5 t r) : ∃ c ∈ step5 boxes rs, In5 t c := by
  obtain ⟨b, hb, h1, h2, h3, h4, h5⟩ := hb
  obtain ⟨r, hr, k1, k2, k3, k4, k5⟩ := hr
  have hin : In5 t (inter5 b r) :=
    ⟨mem_inter h1 k1, mem_inter h2 k2, mem_inter h3 k3, mem_inter h4 k4, mem_inter h5 k5⟩
  have hne : nonempty5 (inter5 b r) = true := by
    obtain ⟨i1, i2, i3, i4, i5⟩ := hin
    unfold nonempty5
    rw [isEmpty_false_of_mem i1, isEmpty_false_of_mem i2, isEmpty_false_of_mem i3,
      isEmpty_false_of_mem i4, isEmpty_false_of_mem i5]
    rfl
  refine ⟨inter5 b r, ?_, hin⟩
  unfold step5
  rw [List.mem_flatMap]
  refine ⟨b, hb, ?_⟩
  rw [List.mem_filterMap]
  exact ⟨r, hr, if_pos hne⟩

/-- One line `(p, k)` of a certificate with five classes: intersect the boxes with the boxes of the
points modulo `p^k`. A line that cannot be read changes nothing. -/
def line5 (masks : List (ℕ × ℕ × ℕ)) (m n : ℤ) (A B : List ℕ) (boxes : List Box5) (c : ℕ × ℕ) :
    List Box5 :=
  match findMask (c.1 ^ c.2) masks with
  | some (S, G) =>
    if isPrime c.1 && decide (0 < c.2) then step5 boxes (recs5 m n (c.1 ^ c.2) c.1 S G A B)
    else boxes
  | none => boxes

theorem exists_line5 {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks) {m n : ℤ}
    {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 m n u v) = w ^ 2) (h8 : ∃ w, nrm (P8 m n u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL m n u v) = w ^ 2) (hU : ∃ w, nrm (PU m n u v) = w ^ 2)
    {d0 d8 d4 dL dU : ℕ} (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v))
    (g4 : GSqP d4 (P4 u v)) (gL : GSqP dL (PL m n u v)) (gU : GSqP dU (PU m n u v))
    {A B : List ℕ} (hd0 : d0 ∈ A) (hd8 : d8 ∈ A) (hd4 : d4 ∈ cand4) (hdL : dL ∈ B)
    (hdU : dU ∈ B)
    (boxes : List Box5) (c : ℕ × ℕ) (hb : ∃ b ∈ boxes, In5 (d0, d8, d4, dL, dU) b) :
    ∃ b ∈ line5 masks m n A B boxes c, In5 (d0, d8, d4, dL, dU) b := by
  unfold line5
  split
  · rename_i S G hfind
    split
    · rename_i hc
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
      obtain ⟨hS, hG⟩ : S = sMask (c.1 ^ c.2) ∧ G = gMask (c.1 ^ c.2) :=
        hmasks _ (mem_of_findMask hfind)
      subst hS hG
      exact exists_step5 hb (exists_rec5 (prime_of_isPrime hc.1) rfl hc.2 hcop h0 h8 h4 hL hU
        g0 g8 g4 gL gU hd0 hd8 hd4 hdL hdU)
    · exact hb
  · exact hb

theorem exists_foldl_line5 {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks) {m n : ℤ}
    {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 m n u v) = w ^ 2) (h8 : ∃ w, nrm (P8 m n u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL m n u v) = w ^ 2) (hU : ∃ w, nrm (PU m n u v) = w ^ 2)
    {d0 d8 d4 dL dU : ℕ} (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v))
    (g4 : GSqP d4 (P4 u v)) (gL : GSqP dL (PL m n u v)) (gU : GSqP dU (PU m n u v))
    {A B : List ℕ} (hd0 : d0 ∈ A) (hd8 : d8 ∈ A) (hd4 : d4 ∈ cand4) (hdL : dL ∈ B)
    (hdU : dU ∈ B) :
    ∀ (cs : List (ℕ × ℕ)) (boxes : List Box5), (∃ b ∈ boxes, In5 (d0, d8, d4, dL, dU) b) →
      ∃ b ∈ cs.foldl (line5 masks m n A B) boxes, In5 (d0, d8, d4, dL, dU) b := by
  intro cs
  induction cs with
  | nil =>
    intro boxes hb
    exact hb
  | cons c cs ih =>
    intro boxes hb
    rw [List.foldl_cons]
    exact ih _ (exists_line5 hmasks hcop h0 h8 h4 hL hU g0 g8 g4 gL gU hd0 hd8 hd4 hdL hdU
      boxes c hb)

/-! ### 3. The final check -/

/-- A rule of the final check: for the tuples whose class of `P4` is `c4`, `C` times the product
of the classes selected by `sel` (order `P0, P8, P4, PL, PU`) is a square. -/
structure Rule5 where
  c4 : ℕ
  sel : Bool × Bool × Bool × Bool × Bool
  C : ℕ

/-- The product of the selected classes. -/
def sel5 (f : Bool × Bool × Bool × Bool × Bool) (t : ℕ × ℕ × ℕ × ℕ × ℕ) : ℕ :=
  (if f.1 then t.1 else 1) * (if f.2.1 then t.2.1 else 1) * (if f.2.2.1 then t.2.2.1 else 1) *
    (if f.2.2.2.1 then t.2.2.2.1 else 1) * (if f.2.2.2.2 then t.2.2.2.2 else 1)

/-- `x` is the square of one of the listed roots. -/
def sqIn (roots : List ℕ) (x : ℕ) : Bool := roots.any fun r => r * r == x

theorem sq_of_sqIn {roots : List ℕ} {x : ℕ} (h : sqIn roots x = true) : ∃ r : ℕ, x = r ^ 2 := by
  unfold sqIn at h
  obtain ⟨r, _, hr⟩ := List.any_eq_true.mp h
  rw [beq_iff_eq] at hr
  exact ⟨r, by rw [← hr, sq]⟩

/-- Every rule whose `c4` is the class of `P4` of the tuple holds. -/
def rulesOk (rules : List Rule5) (roots : List ℕ) (t : ℕ × ℕ × ℕ × ℕ × ℕ) : Bool :=
  rules.all fun ρ => !(ρ.c4 == t.2.2.1) || sqIn roots (ρ.C * sel5 ρ.sel t)

/-- The rules hold at every tuple of every box. -/
def boxesCls5 (rules : List Rule5) (roots : List ℕ) (boxes : List Box5) : Bool :=
  boxes.all fun b => b.1.all fun d0 => b.2.1.all fun d8 => b.2.2.1.all fun d4 =>
    b.2.2.2.1.all fun dL => b.2.2.2.2.all fun dU => rulesOk rules roots (d0, d8, d4, dL, dU)

theorem rules_of_boxesCls5 {rules : List Rule5} {roots : List ℕ} {boxes : List Box5}
    (h : boxesCls5 rules roots boxes = true) {d0 d8 d4 dL dU : ℕ}
    (ht : ∃ b ∈ boxes, In5 (d0, d8, d4, dL, dU) b) :
    ∀ ρ ∈ rules, ρ.c4 = d4 → ∃ r : ℕ, ρ.C * sel5 ρ.sel (d0, d8, d4, dL, dU) = r ^ 2 := by
  obtain ⟨b, hb, h1, h2, h3, h4, h5⟩ := ht
  unfold boxesCls5 at h
  have k1 : (b.1.all fun d0 => b.2.1.all fun d8 => b.2.2.1.all fun d4 =>
      b.2.2.2.1.all fun dL => b.2.2.2.2.all fun dU => rulesOk rules roots (d0, d8, d4, dL, dU)) =
      true := List.all_eq_true.mp h b hb
  have k2 : (b.2.1.all fun d8 => b.2.2.1.all fun d4 =>
      b.2.2.2.1.all fun dL => b.2.2.2.2.all fun dU => rulesOk rules roots (d0, d8, d4, dL, dU)) =
      true := List.all_eq_true.mp k1 d0 h1
  have k3 : (b.2.2.1.all fun d4 =>
      b.2.2.2.1.all fun dL => b.2.2.2.2.all fun dU => rulesOk rules roots (d0, d8, d4, dL, dU)) =
      true := List.all_eq_true.mp k2 d8 h2
  have k4 : (b.2.2.2.1.all fun dL => b.2.2.2.2.all fun dU =>
      rulesOk rules roots (d0, d8, d4, dL, dU)) = true := List.all_eq_true.mp k3 d4 h3
  have k5 : (b.2.2.2.2.all fun dU => rulesOk rules roots (d0, d8, d4, dL, dU)) = true :=
    List.all_eq_true.mp k4 dL h4
  have k : rulesOk rules roots (d0, d8, d4, dL, dU) = true := List.all_eq_true.mp k5 dU h5
  intro ρ hρ hc
  unfold rulesOk at k
  have k6 : (!(ρ.c4 == d4) || sqIn roots (ρ.C * sel5 ρ.sel (d0, d8, d4, dL, dU))) = true :=
    List.all_eq_true.mp k ρ hρ
  rw [hc, beq_self_eq_true, Bool.not_true, Bool.false_or] at k6
  obtain ⟨r, hr⟩ := sq_of_sqIn k6
  exact ⟨r, hr⟩

/-! ### 4. The entry and the terminal theorem -/

/-- An entry with five classes: `(m, n, ps, lines)` as for `entryCls4`; after the lines, every
tuple of every box satisfies the rules. -/
def entryCls5 (masks : List (ℕ × ℕ × ℕ)) (e : ℕ × ℕ × List ℕ × List (ℕ × ℕ))
    (rules : List Rule5) (roots : List ℕ) : Bool :=
  decide (0 < e.2.1) && decide (e.2.1 < e.1) && decide (Nat.Coprime e.1 e.2.1) &&
    e.2.2.1.all isPrime &&
    decide (2 * e.1 * e.2.1 * (e.1 - e.2.1) * (e.1 + e.2.1) ∣ e.2.2.1.prod ^ 64) &&
    boxesCls5 rules roots (e.2.2.2.foldl
      (line5 masks (e.1 : ℤ) (e.2.1 : ℤ) (candA e.1 e.2.1 e.2.2.1) (candB e.1 e.2.1 e.2.2.1))
      [(candA e.1 e.2.1 e.2.2.1, candA e.1 e.2.1 e.2.2.1, cand4, candB e.1 e.2.1 e.2.2.1,
        candB e.1 e.2.1 e.2.2.1)])

/-- **The five classes, from a certificate** (the interface of the five-class step 3). For coprime
`u, v` at which the five norms are squares, there are classes `d0, d8, d4, dL, dU` of the five pairs
(`GSqP`), positive, with `d4 ∈ {1, 2}`, and every rule `ρ` with `ρ.c4 = d4` holds for them:
`ρ.C · sel5 ρ.sel (d0, d8, d4, dL, dU)` is a square. -/
theorem cls_of_entryCls5 {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks)
    {e : ℕ × ℕ × List ℕ × List (ℕ × ℕ)} {rules : List Rule5} {roots : List ℕ}
    (he : entryCls5 masks e rules roots = true) {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 e.1 e.2.1 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 e.1 e.2.1 u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL e.1 e.2.1 u v) = w ^ 2) (hU : ∃ w, nrm (PU e.1 e.2.1 u v) = w ^ 2) :
    ∃ d0 d8 d4 dL dU : ℕ, 0 < d0 ∧ 0 < d8 ∧ (d4 = 1 ∨ d4 = 2) ∧ 0 < dL ∧ 0 < dU ∧
      GSqP d0 (P0 e.1 e.2.1 u v) ∧ GSqP d8 (P8 e.1 e.2.1 u v) ∧ GSqP d4 (P4 u v) ∧
      GSqP dL (PL e.1 e.2.1 u v) ∧ GSqP dU (PU e.1 e.2.1 u v) ∧
      ∀ ρ ∈ rules, ρ.c4 = d4 → ∃ r : ℕ, ρ.C * sel5 ρ.sel (d0, d8, d4, dL, dU) = r ^ 2 := by
  obtain ⟨m, n, ps, cert⟩ := e
  unfold entryCls5 at he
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
  obtain ⟨w4, hw4⟩ := h4
  obtain ⟨d4, hd4, g4⟩ := class4_cases hcop hw4
  have hd4m : d4 ∈ cand4 := by
    rcases hd4 with rfl | rfl <;> simp [cand4]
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
  have hfin := exists_foldl_line5 hmasks hcop h0 h8 ⟨w4, hw4⟩ hL hU g0 g8 g4 gL gU
    (hA d0 hd0 hs0 t0) (hA d8 hd8 hs8 t8) hd4m (hB dL hdL hsL tL) (hB dU hdU hsU tU) cert
    [(candA m n ps, candA m n ps, cand4, candB m n ps, candB m n ps)]
    ⟨(candA m n ps, candA m n ps, cand4, candB m n ps, candB m n ps), List.mem_singleton.mpr rfl,
      hA d0 hd0 hs0 t0, hA d8 hd8 hs8 t8, hd4m, hB dL hdL hsL tL, hB dU hdU hsU tU⟩
  exact ⟨d0, d8, d4, dL, dU, hd0, hd8, hd4, hdL, hdU, g0, g8, g4, gL, gU,
    rules_of_boxesCls5 hsq hfin⟩

/-- `cls_of_entryCls5` for an entry written out, `(m, n, ps, cert)`. -/
theorem cls_of_entryCls5' {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks) {m n : ℕ}
    {ps : List ℕ} {cert : List (ℕ × ℕ)} {rules : List Rule5} {roots : List ℕ}
    (he : entryCls5 masks (m, n, ps, cert) rules roots = true) {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 m n u v) = w ^ 2) (h8 : ∃ w, nrm (P8 m n u v) = w ^ 2)
    (h4 : ∃ w, nrm (P4 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL m n u v) = w ^ 2) (hU : ∃ w, nrm (PU m n u v) = w ^ 2) :
    ∃ d0 d8 d4 dL dU : ℕ, 0 < d0 ∧ 0 < d8 ∧ (d4 = 1 ∨ d4 = 2) ∧ 0 < dL ∧ 0 < dU ∧
      GSqP d0 (P0 m n u v) ∧ GSqP d8 (P8 m n u v) ∧ GSqP d4 (P4 u v) ∧
      GSqP dL (PL m n u v) ∧ GSqP dU (PU m n u v) ∧
      ∀ ρ ∈ rules, ρ.c4 = d4 → ∃ r : ℕ, ρ.C * sel5 ρ.sel (d0, d8, d4, dL, dU) = r ^ 2 :=
  cls_of_entryCls5 hmasks he hcop h0 h8 h4 hL hU

/-! ### 5. From the classes to the class of a quartic -/

/-- `v⁴·Q(−iu/v)` in integer coordinates, for `Q(s) = q0 + q1 s + q2 s² + q3 s³ + q4 s⁴`. -/
def VQ (q0 q1 q2 q3 q4 u v : ℤ) : ℤ × ℤ :=
  (q0 * v ^ 4 - q2 * u ^ 2 * v ^ 2 + q4 * u ^ 4, -(q1 * u * v ^ 3) + q3 * u ^ 3 * v)

/-- Multiplication by `i` doubles the class: `2i = (1 + i)²`. -/
theorem GSqP.I_mul {d : ℤ} {p : ℤ × ℤ} (h : GSqP d p) :
    GSqP (2 * d) (CoverDescent.gm ((0 : ℤ), (1 : ℤ)) p) := by
  obtain ⟨a, b, ha, hb⟩ := h
  refine ⟨a - b, a + b, ?_, ?_⟩
  · simp only [CoverDescent.gm]; linear_combination -2 * hb
  · simp only [CoverDescent.gm]; linear_combination 2 * ha

/-- `−1 = i²` is a square. -/
theorem GSqP.neg {d : ℤ} {p : ℤ × ℤ} (h : GSqP d p) : GSqP d (-p.1, -p.2) := by
  obtain ⟨a, b, ha, hb⟩ := h
  exact ⟨b, -a, by linear_combination -ha, by linear_combination -hb⟩

/-- Halving: `d·(2z)` a square gives `(2d)·z` a square. -/
theorem GSqP.of_two_mul {d : ℤ} {p : ℤ × ℤ} (h : GSqP d (2 * p.1, 2 * p.2)) : GSqP (2 * d) p := by
  obtain ⟨a, b, ha, hb⟩ := h
  exact ⟨a, b, by linear_combination ha, by linear_combination hb⟩

/-- **A rule gives the class of the quartic.** If `D·V` is a Gaussian square (`D`: the product of
the classes, times the powers of `2` of the identity for `V`) and `c·D = r²` with `r > 0`, then
`c·V` is a Gaussian square. -/
theorem gsq_class_of_rule {D c : ℤ} {r : ℕ} (hr : 0 < r) {V : ℤ × ℤ} (h1 : GSqP D V)
    (hC : c * D = (r : ℤ) ^ 2) : GSqP c V := by
  have h2 := GSq.scale2 c h1
  have e : c ^ 2 * D = c * (r : ℤ) ^ 2 := by linear_combination c * hC
  rw [e] at h2
  exact GSq.reduce r hr c _ _ h2

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.CoverDescent.class4_cases
#print axioms MagicSquareOfSquares.CoverDescent.class4_two_of_even
#print axioms MagicSquareOfSquares.CoverDescent.class4_one_of_even
#print axioms MagicSquareOfSquares.CoverDescent.gsq_of_mul_sq
#print axioms MagicSquareOfSquares.CoverDescent.mem_dedup5
#print axioms MagicSquareOfSquares.CoverDescent.P4_congr
#print axioms MagicSquareOfSquares.CoverDescent.exists_rec5
#print axioms MagicSquareOfSquares.CoverDescent.exists_step5
#print axioms MagicSquareOfSquares.CoverDescent.exists_line5
#print axioms MagicSquareOfSquares.CoverDescent.exists_foldl_line5
#print axioms MagicSquareOfSquares.CoverDescent.sq_of_sqIn
#print axioms MagicSquareOfSquares.CoverDescent.rules_of_boxesCls5
#print axioms MagicSquareOfSquares.CoverDescent.cls_of_entryCls5
#print axioms MagicSquareOfSquares.CoverDescent.cls_of_entryCls5'
#print axioms MagicSquareOfSquares.CoverDescent.GSqP.I_mul
#print axioms MagicSquareOfSquares.CoverDescent.GSqP.neg
#print axioms MagicSquareOfSquares.CoverDescent.GSqP.of_two_mul
#print axioms MagicSquareOfSquares.CoverDescent.gsq_class_of_rule
