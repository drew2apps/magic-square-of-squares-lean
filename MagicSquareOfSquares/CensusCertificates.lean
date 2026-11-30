import MagicSquareOfSquares.CoverDescentTable

/-!
# The class of a solution on the quartics, for `861 : 620` and `627 : 364`

Written by an AI model (L4), not read by a person.

For a ratio `m : n` and coprime `u, v`, `CoverDescent.lean` works with the eight products
`Q m n u v f = P0 · P8^± · PL^± · PU^±` of the four linear forms. Four of them are, up to the
factor `±2i` and conjugation, the quartics `v⁴·q(−iu/v)` of `SecondDescentIdentities.lean` and
`LAST_PAIR.md` §1 (in integer coordinates):

* `V14`, `V23`: `v⁴·q₊L1L4(−iu/v)` and `v⁴·q₊L2L3(−iu/v)` (the right sides of
  `SecondDescentIdentities.coords_quartic_p14` and `coords_quartic_p23`);
* `V13`, `V24`: `v⁴·Q₁(−iu/v)` and `v⁴·Q₂(−iu/v)`, `Q₁ = q₊L1L3`, `Q₂ = q₊L2L4`.

* `Q_fff`, `Q_ftt`, `Q_ttt`, `Q_tff`: the four identities `Q = ±2i·V` or `±2i·conj V`
  (by `ring` on the two components).
* `GSqP.of_gm_two`, `GSqP.of_gm_neg_two`: `±2i = (1 ± i)²`, so a Gaussian square times `±2i` is
  again a Gaussian square divided by `(1 ± i)²`: from `d·(±2i)·p = (a + bi)²` one has
  `a ≡ b (mod 2)`, and `((a + b)/2, (b − a)/2)`, resp. `((a − b)/2, (a + b)/2)`, is a square root
  of `d·p`.
* `mem_861_620`, `mem_627_364`: the two entries of `structTable` (`decide +kernel`).
* `class_861_620`: **if the four forms of `861 : 620` are squares at coprime `u, v`, then
  `713842·V23` is a Gaussian square**: the class of the closing quartic `q₊L2L3` is `713842`.
* `class_627_364`: **the same for `627 : 364`: `521266·V13` and `521266·V24` are Gaussian
  squares** (the classes of `Q₁` and `Q₂`).

* `class_861_620_of_fullSquares`, `class_627_364_of_fullSquares`: the same from a rational
  solution `t` of the five-form system `G1.FullSquares`, at the coprime `u, V` of
  `G1.exists_coprime_squares_full` (with `u / V = |t|` in `CensusLink.lean`).

Nothing here says that the quartics have no other points. No `native_decide`.
-/

namespace MagicSquareOfSquares.CoverDescent

/-- `v⁴·q₊L1L4(−iu/v)` in integer coordinates (= right side of
`SecondDescentIdentities.coords_quartic_p14`). -/
def V14 (m n u v : ℤ) : ℤ × ℤ :=
  (m * n * (m ^ 2 + n ^ 2) * v ^ 4 - 2 * (m ^ 4 + m ^ 3 * n + m * n ^ 3 - n ^ 4) * u ^ 2 * v ^ 2 +
      m * n * (m ^ 2 + n ^ 2) * u ^ 4,
    (m ^ 4 + 2 * m ^ 3 * n + 2 * m ^ 2 * n ^ 2 - 2 * m * n ^ 3 + n ^ 4) * (u * v ^ 3 - u ^ 3 * v))

/-- `v⁴·q₊L2L3(−iu/v)` in integer coordinates (= right side of
`SecondDescentIdentities.coords_quartic_p23`). -/
def V23 (m n u v : ℤ) : ℤ × ℤ :=
  (m * n * (m ^ 2 + n ^ 2) * v ^ 4 - 2 * (-m ^ 4 + m ^ 3 * n + m * n ^ 3 + n ^ 4) * u ^ 2 * v ^ 2 +
      m * n * (m ^ 2 + n ^ 2) * u ^ 4,
    (m ^ 4 - 2 * m ^ 3 * n + 2 * m ^ 2 * n ^ 2 + 2 * m * n ^ 3 + n ^ 4) * (u ^ 3 * v - u * v ^ 3))

/-- `v⁴·Q₁(−iu/v)`, `Q₁ = q₊L1L3` (`LAST_PAIR.md` §1), in integer coordinates. -/
def V13 (m n u v : ℤ) : ℤ × ℤ :=
  (m * n * (m ^ 2 + n ^ 2) * v ^ 4 + 2 * (m - n) ^ 2 * (m + n) ^ 2 * u ^ 2 * v ^ 2 -
      m * n * (m ^ 2 + n ^ 2) * u ^ 4,
    (m - n) * (m + n) ^ 3 * u ^ 3 * v - (m - n) ^ 3 * (m + n) * u * v ^ 3)

/-- `v⁴·Q₂(−iu/v)`, `Q₂ = q₊L2L4` (`LAST_PAIR.md` §1), in integer coordinates. -/
def V24 (m n u v : ℤ) : ℤ × ℤ :=
  (m * n * (m ^ 2 + n ^ 2) * v ^ 4 - 2 * (m - n) ^ 2 * (m + n) ^ 2 * u ^ 2 * v ^ 2 -
      m * n * (m ^ 2 + n ^ 2) * u ^ 4,
    (m - n) * (m + n) ^ 3 * u * v ^ 3 - (m - n) ^ 3 * (m + n) * u ^ 3 * v)

/-! ### Four of the eight products are the quartics -/

theorem Q_fff (m n u v : ℤ) : Q m n u v (false, false, false) = gm (0, -2) (cj (V23 m n u v)) := by
  simp only [Q, gm, cj, cjIf, P0, P8, PL, PU, V23, if_false, Bool.false_eq_true, Prod.mk.injEq]
  constructor <;> ring

theorem Q_ftt (m n u v : ℤ) : Q m n u v (false, true, true) = gm (0, 2) (V14 m n u v) := by
  simp only [Q, gm, cj, cjIf, P0, P8, PL, PU, V14, if_true, if_false, Bool.false_eq_true,
    Prod.mk.injEq]
  constructor <;> ring

theorem Q_ttt (m n u v : ℤ) : Q m n u v (true, true, true) = gm (0, 2) (V13 m n u v) := by
  simp only [Q, gm, cj, cjIf, P0, P8, PL, PU, V13, if_true, Prod.mk.injEq]
  constructor <;> ring

theorem Q_tff (m n u v : ℤ) : Q m n u v (true, false, false) = gm (0, -2) (cj (V24 m n u v)) := by
  simp only [Q, gm, cj, cjIf, P0, P8, PL, PU, V24, if_true, if_false, Bool.false_eq_true,
    Prod.mk.injEq]
  constructor <;> ring

/-! ### Dividing by `(1 ± i)²` -/

/-- If `a² − b²` is even, `a + b` is even. -/
theorem exists_half_of_sq_sub_sq {a b c : ℤ} (h : a ^ 2 - b ^ 2 = 2 * c) : ∃ s, a + b = 2 * s := by
  rcases Int.even_or_odd (a + b) with ⟨s, hs⟩ | ⟨s, hs⟩
  · exact ⟨s, by omega⟩
  · exfalso
    have ha : a = 2 * s + 1 - b := by linarith
    subst ha
    have e : 2 * (2 * s ^ 2 + 2 * s - 2 * s * b - b - c) = -1 := by linear_combination h
    omega

theorem cj_cj (p : ℤ × ℤ) : cj (cj p) = p := by
  obtain ⟨a, b⟩ := p
  simp only [cj, neg_neg]

/-- `2i = (1 + i)²`: a Gaussian square `d·2i·p` gives the Gaussian square `d·p`. -/
theorem GSqP.of_gm_two {d : ℤ} {p : ℤ × ℤ} (h : GSqP d (CoverDescent.gm (0, 2) p)) : GSqP d p := by
  obtain ⟨a, b, h1, h2⟩ := h
  simp only [CoverDescent.gm] at h1 h2
  obtain ⟨s, hs⟩ := exists_half_of_sq_sub_sq (a := a) (b := b) (c := -(d * p.2))
    (by linear_combination -h1)
  refine ⟨s, s - a, ?_, ?_⟩
  · have k : 2 * (d * p.1) = 2 * (s ^ 2 - (s - a) ^ 2) := by linear_combination h2 + 2 * a * hs
    exact mul_left_cancel₀ two_ne_zero k
  · have k : 2 * (d * p.2) = 2 * (2 * s * (s - a)) := by
      linear_combination (-1 : ℤ) * h1 + (b - a + 2 * s) * hs
    exact mul_left_cancel₀ two_ne_zero k

/-- `−2i = (1 − i)²`: a Gaussian square `d·(−2i)·p` gives the Gaussian square `d·p`. -/
theorem GSqP.of_gm_neg_two {d : ℤ} {p : ℤ × ℤ} (h : GSqP d (CoverDescent.gm (0, -2) p)) :
    GSqP d p := by
  obtain ⟨a, b, h1, h2⟩ := h
  simp only [CoverDescent.gm] at h1 h2
  obtain ⟨s, hs⟩ := exists_half_of_sq_sub_sq (a := a) (b := b) (c := d * p.2)
    (by linear_combination -h1)
  refine ⟨a - s, s, ?_, ?_⟩
  · have k : 2 * (d * p.1) = 2 * ((a - s) ^ 2 - s ^ 2) := by
      linear_combination (-1 : ℤ) * h2 + (-2 * a) * hs
    exact mul_left_cancel₀ two_ne_zero k
  · have k : 2 * (d * p.2) = 2 * (2 * (a - s) * s) := by
      linear_combination h1 + (a - 2 * s - b) * hs
    exact mul_left_cancel₀ two_ne_zero k

/-! ### The two entries of the table -/

theorem mem_861_620 :
    (861, 620, [2, 3, 5, 7, 31, 41, 241, 1481], 713842, [13, 37, 61, 1061]) ∈ structTable := by
  decide +kernel

theorem mem_627_364 :
    (627, 364, [2, 3, 7, 11, 13, 19, 263, 991], 521266, [5, 29, 37]) ∈ structTable := by
  decide +kernel

/-- `class_of_mem_structTable` for an entry written out. -/
theorem class_of_mem_entry {m n d : ℕ} {ps qs : List ℕ} (he : (m, n, ps, d, qs) ∈ structTable) {u v : ℤ}
    (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 m n u v) = w ^ 2) (h8 : ∃ w, nrm (P8 m n u v) = w ^ 2)
    (hL : ∃ w, nrm (PL m n u v) = w ^ 2) (hU : ∃ w, nrm (PU m n u v) = w ^ 2)
    (f : Bool × Bool × Bool) : GSqP (d : ℤ) (Q m n u v f) :=
  class_of_mem_structTable he hcop h0 h8 hL hU f

/-- **The class of the closing quartic `q₊L2L3` at `861 : 620` is `713842`**: if the four forms
are squares at coprime `u, v`, then `713842·v⁴·q₊L2L3(−iu/v)` is a Gaussian square. -/
theorem class_861_620 {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 861 620 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 861 620 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 861 620 u v) = w ^ 2) (hU : ∃ w, nrm (PU 861 620 u v) = w ^ 2) :
    GSqP 713842 (V23 861 620 u v) := by
  have h := class_of_mem_entry mem_861_620 hcop (by exact_mod_cast h0) (by exact_mod_cast h8)
    (by exact_mod_cast hL) (by exact_mod_cast hU) (false, false, false)
  rw [Q_fff] at h
  have h' := GSqP.cj (GSqP.of_gm_neg_two h)
  rw [cj_cj] at h'
  exact_mod_cast h'

/-- **The classes of `Q₁ = q₊L1L3` and `Q₂ = q₊L2L4` at `627 : 364` are `521266`**: if the four
forms are squares at coprime `u, v`, then `521266·v⁴·Q₁(−iu/v)` and `521266·v⁴·Q₂(−iu/v)` are
Gaussian squares. -/
theorem class_627_364 {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 627 364 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 627 364 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 627 364 u v) = w ^ 2) (hU : ∃ w, nrm (PU 627 364 u v) = w ^ 2) :
    GSqP 521266 (V13 627 364 u v) ∧ GSqP 521266 (V24 627 364 u v) := by
  have h1 := class_of_mem_entry mem_627_364 hcop (by exact_mod_cast h0) (by exact_mod_cast h8)
    (by exact_mod_cast hL) (by exact_mod_cast hU) (true, true, true)
  have h2 := class_of_mem_entry mem_627_364 hcop (by exact_mod_cast h0) (by exact_mod_cast h8)
    (by exact_mod_cast hL) (by exact_mod_cast hU) (true, false, false)
  rw [Q_ttt] at h1
  rw [Q_tff] at h2
  have h2' := GSqP.cj (GSqP.of_gm_neg_two h2)
  rw [cj_cj] at h2'
  have h1' := GSqP.of_gm_two h1
  exact ⟨by exact_mod_cast h1', by exact_mod_cast h2'⟩

/-- The four norms at coprime `u, V` from `G1.exists_coprime_squares_full`. -/
theorem norms_of_full {m n u V : ℕ}
    (h0 : IsSquare ((m : ℤ) * m * V * V + n * n * (u * u)))
    (h8 : IsSquare ((n : ℤ) * n * V * V + m * m * (u * u)))
    (hL : IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V) - 8 * m * n * u * V))
    (hU : IsSquare (2 * ((m : ℤ) * m + n * n) * (u * u + V * V) + 8 * m * n * u * V)) :
    (∃ w, nrm (P0 m n u V) = w ^ 2) ∧ (∃ w, nrm (P8 m n u V) = w ^ 2) ∧
      (∃ w, nrm (PL m n u V) = w ^ 2) ∧ (∃ w, nrm (PU m n u V) = w ^ 2) := by
  obtain ⟨r0, hr0⟩ := h0
  obtain ⟨r8, hr8⟩ := h8
  obtain ⟨rL, hrL⟩ := hL
  obtain ⟨rU, hrU⟩ := hU
  refine ⟨⟨r0, ?_⟩, ⟨r8, ?_⟩, ⟨rL, ?_⟩, ⟨rU, ?_⟩⟩
  · dsimp only [nrm, P0]; linear_combination hr0
  · dsimp only [nrm, P8]; linear_combination hr8
  · dsimp only [nrm, PL]; linear_combination hrL
  · dsimp only [nrm, PU]; linear_combination hrU

/-- **`861 : 620` from a rational solution**: a solution `t` of the five-form system gives coprime
`u, V` with `713842·v⁴·q₊L2L3(−iu/v)` a Gaussian square at `(u, V)`. -/
theorem class_861_620_of_fullSquares {t : ℚ} (h : G1.FullSquares 861 620 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ GSqP 713842 (V23 861 620 u V) := by
  obtain ⟨u, V, hV, hcop, h0, _, h8, hL, hU⟩ := G1.exists_coprime_squares_full h
  obtain ⟨n0, n8, nL, nU⟩ := norms_of_full h0 h8 hL hU
  refine ⟨u, V, hV, hcop, ?_⟩
  exact class_861_620 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)

/-- **`627 : 364` from a rational solution**: coprime `u, V` with `521266·Q₁`, `521266·Q₂`
Gaussian squares at `(u, V)`. -/
theorem class_627_364_of_fullSquares {t : ℚ} (h : G1.FullSquares 627 364 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧
      GSqP 521266 (V13 627 364 u V) ∧ GSqP 521266 (V24 627 364 u V) := by
  obtain ⟨u, V, hV, hcop, h0, _, h8, hL, hU⟩ := G1.exists_coprime_squares_full h
  obtain ⟨n0, n8, nL, nU⟩ := norms_of_full h0 h8 hL hU
  refine ⟨u, V, hV, hcop, ?_⟩
  exact class_627_364 (Nat.isCoprime_iff_coprime.mpr hcop) (by exact_mod_cast n0)
    (by exact_mod_cast n8) (by exact_mod_cast nL) (by exact_mod_cast nU)

end MagicSquareOfSquares.CoverDescent

#print axioms MagicSquareOfSquares.CoverDescent.Q_fff
#print axioms MagicSquareOfSquares.CoverDescent.Q_ftt
#print axioms MagicSquareOfSquares.CoverDescent.Q_ttt
#print axioms MagicSquareOfSquares.CoverDescent.Q_tff
#print axioms MagicSquareOfSquares.CoverDescent.exists_half_of_sq_sub_sq
#print axioms MagicSquareOfSquares.CoverDescent.cj_cj
#print axioms MagicSquareOfSquares.CoverDescent.GSqP.of_gm_two
#print axioms MagicSquareOfSquares.CoverDescent.GSqP.of_gm_neg_two
#print axioms MagicSquareOfSquares.CoverDescent.mem_861_620
#print axioms MagicSquareOfSquares.CoverDescent.mem_627_364
#print axioms MagicSquareOfSquares.CoverDescent.class_of_mem_entry
#print axioms MagicSquareOfSquares.CoverDescent.class_861_620
#print axioms MagicSquareOfSquares.CoverDescent.class_627_364
#print axioms MagicSquareOfSquares.CoverDescent.norms_of_full
#print axioms MagicSquareOfSquares.CoverDescent.class_861_620_of_fullSquares
#print axioms MagicSquareOfSquares.CoverDescent.class_627_364_of_fullSquares
