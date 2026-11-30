Written by an AI model (z43), not read by a person.

# Lean targets for the local step, for the Lean builder L4

29 November 2026 (UTC), review z43 of `experiments/research-pairing/nine_ratios_specs/LOCAL_STEP_SPEC.md`
(int16, branch `run16`, commit 8b5e82d). Nothing here was built: every statement is a target (toolchain of the
main library: `leanprover/lean4:v4.33.1`). The data come from z43's own Python twin of the Lean four-class checker,
written from the Lean source (`CoverDescent.lean` lines 627–672, 2456–2650), not from a repository script:
`/home/claude/conductor/z43/fold4_twin.py`, `fold4_min.py`, `cert_data.py`, `degen_check.py`, `vb_check.py`
(outputs `*.txt` beside them; each runs in under a second). The kernel decides; if the twin is wrong, `decide
+kernel` fails, it cannot pass falsely.

## 0. The new fact this rests on (answers the spec's open question in §4 and §6, Format A, "Obstacle")

The spec says it is not known whether lines at moduli that already have masks reduce Lean's four-class boxes
(`candA × candA × candB × candB`, 1,024 resp. 4,096 tuples) to boxes in which `2S·d0·d8` is a square. **They do,
with two to four lines per ratio, all at moduli in `CoverDescentTable.masks`** (computed, z43, in Lean's evaluation
order, `step4` without deduplication as in Lean):

| ratio | target class `c` of `Q_b = L1·L3·L5·L6` | lines `(p, k)` | boxes after the fold | pairs `(d0, d8)` in them | `C = 2S·c` | roots `ws` (`C·d0·d8 = r²`) |
|---|---|---|---|---|---|---|
| (195,28) | 1 | `[(2, 3), (5, 2)]` | 8 | (1, 2), (7, 14) | 77618 | `[(1, 2, 394), (7, 14, 2758)]` |
| (440,279) | 1 | `[(2, 3), (13, 1)]` | 4 | (2, 1), (62, 31) | 542882 | `[(2, 1, 1042), (62, 31, 32302)]` |
| (223,167) | 37241 | `[(2, 3), (17, 1), (5, 2)]` | 16 | 8 pairs, `d0·d8 ∈ {37241, 4·37241}` | 5781143876 | 8 triples, `cert_data.txt` |
| (719,161) | 115759 | `[(2, 3), (5, 1), (13, 1), (17, 1)]` | 16 | 16 pairs, `d0·d8 ∈ {115759, 4·115759}` | 125686954876 | 16 triples, `cert_data.txt` |

`recs4` work: 64 + 625 = 689 residue pairs at (195,28); 64 + 169 = 233 at (440,279); 978; 547. This is the size of
one entry of the existing `table4` (lines `(2,3), (5,1), (13,1), (29,1)`), which is already kernel-checked in
`table4_ok`. With all 16 masked moduli the fold leaves exactly the two degenerate four-class tuples at each of the
four ratios; the short lists above are greedy minima for the class target only (`fold4_min.txt`). Controls: each
list with one line removed fails the final check (`(2,3)` alone, `(5,2)` alone, `(2,3),(5,1)` at (195,28); `(2,3)` or
`(13,1)` alone at (440,279); the (223,167) list without `(17,1)`; the (223,167) list with `c = 1`); the classes of
the degenerate points `(1, ±1)`, resp. `(0, 1), (1, 0)`, computed exactly, lie in the final boxes and satisfy the
check (`degen_check.txt`).

**Consequence for the plan of the spec (§7).** For what steps 4–10 of `SECOND_DESCENT_CHAIN.md` use at these ratios
(reading R2: the class of `v⁴·Q_b(s0)`), Route A needs **no new checker, no new mask, no normal form (Lemma B), no
Hensel lemma and no five-class theory**: only T1–T7 below, about one page plus four `decide +kernel` checks of the
size of a `table4` entry. Route B and the five-class statement R1 are not needed for R2; they would only matter for
stating the full local step (two tuples), which nothing downstream uses.

## 1. Targets (in `namespace MagicSquareOfSquares.CoverDescent`, a new file importing `CoverDescentTable`
## (for `masks`, `masks_ok`), `ClassLocal` (for `GSq.scale2`; or reprove it, two lines) and `SecondDescentIdentities` (only for T5b))

```lean
/-! ### T1. The final check on the boxes -/

/-- Every pair `x ∈ b.1`, `y ∈ b.2.1` of every box has a listed root: `C·x·y = r²`. (Roots are supplied, so the
kernel never computes a square root.) -/
def boxesSqW (C : ℕ) (ws : List (ℕ × ℕ × ℕ)) (boxes : List Box) : Bool :=
  boxes.all fun b => b.1.all fun x => b.2.1.all fun y =>
    ws.any fun w => w.1 == x && w.2.1 == y && C * x * y == w.2.2 * w.2.2

theorem sq_of_boxesSqW {C : ℕ} {ws : List (ℕ × ℕ × ℕ)} {boxes : List Box}
    (h : boxesSqW C ws boxes = true) {t : ℕ × ℕ × ℕ × ℕ} (ht : ∃ b ∈ boxes, In4 t b) :
    ∃ r : ℕ, C * t.1 * t.2.1 = r ^ 2
-- List.all_eq_true three times, List.any_eq_true once, Nat.beq / Bool.and; r := w.2.2, `sq` from `r * r`.

/-! ### T2. The entry: `entryOk4` with the emptiness test replaced by `boxesSqW` -/

def entryCls4 (masks : List (ℕ × ℕ × ℕ)) (e : ℕ × ℕ × List ℕ × List (ℕ × ℕ)) (C : ℕ)
    (ws : List (ℕ × ℕ × ℕ)) : Bool :=
  decide (0 < e.2.1) && decide (e.2.1 < e.1) && decide (Nat.Coprime e.1 e.2.1) &&
    e.2.2.1.all isPrime &&
    decide (2 * e.1 * e.2.1 * (e.1 - e.2.1) * (e.1 + e.2.1) ∣ e.2.2.1.prod ^ 64) &&
    boxesSqW C ws (e.2.2.2.foldl
      (line4 masks (e.1 : ℤ) (e.2.1 : ℤ) (candA e.1 e.2.1 e.2.2.1) (candB e.1 e.2.1 e.2.2.1))
      [(candA e.1 e.2.1 e.2.2.1, candA e.1 e.2.1 e.2.2.1, candB e.1 e.2.1 e.2.2.1,
        candB e.1 e.2.1 e.2.2.1)])

/-! ### T3. Non-vanishing from coprimality alone (so no `hv`, `huv` as in `no_point_of_entry4`:
the degenerate point `(-1, 1)` of a square-type ratio has `u + v = 0`) -/

theorem forms_ne_zero {m n u v : ℤ} (hm : m ≠ 0) (hn : n ≠ 0) (hmn : m - n ≠ 0) (hpn : m + n ≠ 0)
    (hcop : IsCoprime u v) :
    ((P0 m n u v).1 ≠ 0 ∨ (P0 m n u v).2 ≠ 0) ∧ ((P8 m n u v).1 ≠ 0 ∨ (P8 m n u v).2 ≠ 0) ∧
    ((PL m n u v).1 ≠ 0 ∨ (PL m n u v).2 ≠ 0) ∧ ((PU m n u v).1 ≠ 0 ∨ (PU m n u v).2 ≠ 0)
-- u = v = 0 contradicts IsCoprime; PL = ((m+n)(u−v), (m−n)(u+v)) vanishes only if u = v and u = −v.

/-! ### T4. The terminal theorem (spec §7 item 4, `class4_mem_fold`, in its final form) -/

/-- **The class of `d0·d8`, from a certificate.** For coprime `u, v` at which the four norms are squares, the
classes `d0, d8` of `exists_classes4` have `C·d0·d8` a square. -/
theorem cls_of_entryCls4 {masks : List (ℕ × ℕ × ℕ)} (hmasks : MasksOk masks)
    {e : ℕ × ℕ × List ℕ × List (ℕ × ℕ)} {C : ℕ} {ws : List (ℕ × ℕ × ℕ)}
    (he : entryCls4 masks e C ws = true) {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 e.1 e.2.1 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 e.1 e.2.1 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL e.1 e.2.1 u v) = w ^ 2) (hU : ∃ w, nrm (PU e.1 e.2.1 u v) = w ^ 2) :
    ∃ d0 d8 r : ℕ, 0 < d0 ∧ 0 < d8 ∧ GSqP d0 (P0 e.1 e.2.1 u v) ∧ GSqP d8 (P8 e.1 e.2.1 u v) ∧
      C * d0 * d8 = r ^ 2
-- Proof: the proof of `no_point_of_entry4` verbatim up to `hfin` (unpack `he`; `hbad`; `exists_classes4`
-- with non-vanishing from T3; `hA`, `hB` via `mem_prods`; `exists_foldl_line4` from the one-box start), then
-- `sq_of_boxesSqW` on `hfin` instead of the emptiness. Suggested: factor `hbad`, `hA`, `hB` out of
-- `no_point_of_entry4` into one lemma `classes4_mem_cand` used by both (or copy them; do not change the old proof).

/-! ### T5. The bridge (spec §7 item 5, `quartic_b_class4`) -/

/-- `v⁴·Q_b(−iu/v)` in integer coordinates, `Q_b = L1·L3·L5·L6`: the right side of
`SecondDescentIdentities.coords_quartic_b`, factored. -/
def Vb (m n u v : ℤ) : ℤ × ℤ :=
  (m * n * (u ^ 2 + v ^ 2) ^ 2, -((m ^ 2 - n ^ 2) * u * v * (u ^ 2 + v ^ 2)))

theorem Vb_eq_gm (m n u v : ℤ) :
    Vb m n u v = gm (gm (P0 m n u v) (cj (P8 m n u v))) (u ^ 2 + v ^ 2, 0)       -- T5a: Prod.ext; ring
theorem Vb_eq_coords (m n u v : ℤ) :                                            -- T5b: link to the chain
    (⟨(Vb m n u v).1, (Vb m n u v).2⟩ : GaussianInt)
      = ⟨m * v, n * u⟩ * ⟨n * v, -(m * u)⟩ * ⟨u ^ 2 + v ^ 2, 0⟩
-- rw [SecondDescentIdentities.coords_quartic_b]; Zsqrtd.ext <;> ring

theorem GSq.of_mul_eq_sq {s x w : ℤ} (h : s * x = w ^ 2) : GSq s x 0          -- ⟨w, 0, by linear_combination h, by ring⟩

theorem gsq_Vb {m n u v s w : ℤ} {d0 d8 : ℕ} (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v))
    (h4 : s * (u ^ 2 + v ^ 2) = w ^ 2) : GSqP ((d0 : ℤ) * d8 * s) (Vb m n u v)
-- rw [Vb_eq_gm]; exact GSqP.gm (GSqP.gm g0 (GSqP.cj g8)) (GSq.of_mul_eq_sq h4)

theorem gsq_Vb_class {m n u v w c : ℤ} {d0 d8 r : ℕ} (hr : 0 < r)
    (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v))
    (h4 : 2 * (m ^ 2 + n ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2)
    (hC : 2 * (m ^ 2 + n ^ 2) * c * d0 * d8 = (r : ℤ) ^ 2) : GSqP c (Vb m n u v)
-- gsq_Vb gives GSqP (d0·d8·2S) Vb; GSq.scale2 c gives GSq (c²·(d0·d8·2S)); rewrite c²·(d0·d8·2S) = c·r²
-- (from hC, `ring`/`linear_combination`); GSq.reduce r hr.

/-! ### T6. Per ratio (data from `cert_data.txt`; each `_ok` by `decide +kernel`) -/

def e195 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) := (195, 28, [2, 3, 5, 7, 13, 167, 223], [(2, 3), (5, 2)])
theorem e195_ok : entryCls4 masks e195 77618 [(1, 2, 394), (7, 14, 2758)] = true := by decide +kernel
def e440 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) := (440, 279, [2, 3, 5, 7, 11, 23, 31, 719], [(2, 3), (13, 1)])
theorem e440_ok : entryCls4 masks e440 542882 [(2, 1, 1042), (62, 31, 32302)] = true := by decide +kernel
def e223 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) := (223, 167, [2, 3, 5, 7, 13, 167, 223], [(2, 3), (17, 1), (5, 2)])
theorem e223_ok : entryCls4 masks e223 5781143876 ws223 = true := by decide +kernel   -- ws223: cert_data.txt
def e719 : ℕ × ℕ × List ℕ × List (ℕ × ℕ) := (719, 161, [2, 3, 5, 7, 11, 23, 31, 719], [(2, 3), (5, 1), (13, 1), (17, 1)])
theorem e719_ok : entryCls4 masks e719 125686954876 ws719 = true := by decide +kernel  -- ws719: cert_data.txt

/-- **R2 at 195 : 28.** -/
theorem class_195_28 {u v w : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 195 28 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 195 28 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 195 28 u v) = w ^ 2) (hU : ∃ w, nrm (PU 195 28 u v) = w ^ 2)
    (h4 : 2 * (195 ^ 2 + 28 ^ 2) * (u ^ 2 + v ^ 2) = w ^ 2) : GSqP 1 (Vb 195 28 u v)
-- cls_of_entryCls4 masks_ok e195_ok; r > 0 since C·d0·d8 > 0; gsq_Vb_class with c = 1 (hC by push_cast/norm_num).
theorem class_440_279 … : GSqP 1 (Vb 440 279 u v)            -- same hypotheses at 440 279
theorem class_223_167 … : GSqP 37241 (Vb 223 167 u v)
theorem class_719_161 … : GSqP 115759 (Vb 719 161 u v)

/-! ### T7. From `G1.FullSquares` (as `no_fullSquares_of_entry4` does) -/

theorem class_195_28_of_fullSquares {t : ℚ} (h : G1.FullSquares 195 28 t) :
    ∃ u V : ℕ, 0 < V ∧ Nat.Coprime u V ∧ GSqP 1 (Vb 195 28 u V)
-- G1.exists_coprime_squares_full h; the four norms exactly as in `no_fullSquares_of_entry4`
-- (dsimp only [nrm, P0, …]; linear_combination); h4 from its second conjunct
-- `IsSquare (2 * (m*m + n*n) * (u*u + V*V))` (r*r ↦ r^2).
-- Same for 440 279 (c = 1), 223 167 (c = 37241), 719 161 (c = 115759).
-- Optional (z39): add `(u : ℚ) / V = |t|` to `exists_coprime_squares_full`, removing the hand link of step 1.
```

## 2. Hypotheses, and what each existing theorem supplies

| hypothesis / step | supplied by |
|---|---|
| `IsCoprime u v`, four norms squares | `G1.exists_coprime_squares_full` (`G1Full.lean`), converted as in `no_fullSquares_of_entry4` (`CoverDescentTable.lean` 790–806) |
| `2S·(u² + v²)` a square (`h4`) | second conjunct of `G1.exists_coprime_squares_full` |
| classes `d0, d8, dL, dU`, positive, squarefree, primes 2 or `≡ ±1 mod 8` | `exists_classes4` (`CoverDescent.lean` 2373) with T3 |
| `d ∈ candA`, `candB` | `mem_prods`, `mem_of_prime_dvd_prod`, `keep8` (as in `no_point_of_entry4` 2682–2766) |
| the tuple lies in a box of the fold | `exists_foldl_line4` (2651), via `exists_line4`, `exists_rec4` (2509), `gOk_of_GSqP` (741), `P_congr`, `nrm_congr`, `sqOk_of` |
| masks are the masks of their moduli | `masks_ok` (`CoverDescentTable.lean` 105); moduli used: 8, 25, 13, 17, 5 (all in `masks`; 64 is **not** in `masks`, `sq64`/`gs64` exist separately, and `line4` silently skips a modulus without masks) |
| products and conjugates of Gaussian squares | `GSqP.gm`, `GSqP.cj` (251–254), `GSq.scale2` (`ClassLocal.lean` 41), `GSq.reduce` (`CoverDescent.lean` 134) |
| `Vb` is `v⁴·Q_b(−iu/v)` | `SecondDescentIdentities.coords_quartic_b` (T5b); `vb_check.py` (sympy) checks T5a, T5b and `v⁴Q_b(−iu/v) = Vb.1 + i·Vb.2` |

No Hensel lemma, no `ℤ_p`, no normal form: T4 is Lemma A of the spec (reduction modulo `p^k`) as already proved in
`exists_rec4`. Each line enumerates all `M²` pairs, so no unit scaling is involved (the spec's warning about `|R|`
concerns Route B only).

## 3. Controls for the CI file of forged certificates (each must evaluate to `false`)

```lean
example : entryCls4 masks (195, 28, [2, 3, 5, 7, 13, 167, 223], [(2, 3)]) 77618 [(1, 2, 394), (7, 14, 2758)] = false := by decide +kernel
example : entryCls4 masks (195, 28, [2, 3, 5, 7, 13, 167, 223], [(2, 3), (5, 1)]) 77618 [(1, 2, 394), (7, 14, 2758)] = false := by decide +kernel
example : entryCls4 masks (440, 279, [2, 3, 5, 7, 11, 23, 31, 719], [(13, 1)]) 542882 [(2, 1, 1042), (62, 31, 32302)] = false := by decide +kernel
example : entryCls4 masks e195 77618 [(1, 2, 394)] = false := by decide +kernel           -- a root missing
example : entryCls4 masks e195 77618 [(1, 2, 393), (7, 14, 2758)] = false := by decide +kernel  -- a wrong root
example : entryCls4 masks (195, 28, [2, 3, 5, 7, 167, 223], [(2, 3), (5, 2)]) 77618 [(1, 2, 394), (7, 14, 2758)] = false := by decide +kernel  -- 13 missing from ps
```
(The first three were computed false by the twin; the last three are false by construction.)
`#print axioms` on `class_195_28` and the others: expected `propext`, `Classical.choice`, `Quot.sound` only.

## 4. What this proves and what it does not

It proves (once built) reading R2 at (195,28), (440,279) and the direct class at (223,167) and (719,161): at every
coprime `(u, v)` with the five norms squares, `c·v⁴Q_b(−iu/v)` is a Gaussian square, `c` as in the table. That is
step 3 **as used by** step 4 for `L1·L3·L5·L6`, plus step 4's "[by hand, one line]" composition. It does not prove
reading R1 (five Gaussian classes, exactly two tuples), nor exactness of local images, nor anything over `ℤ_p`, nor
steps 5–10 (the curve of class `c` and its points); the partner steps of `CERTIFICATE_LIST.md` item 3 stay separate
(and are no longer needed for the class at (223,167), (719,161)). The class 115759 at (719,161) "closes nothing
there" (`SHEET_719_161.md`, `LOCAL_STEP_SPEC.md` §2.4); its Lean statement is still correct and cheap.

## 5. Route B (only if R1 itself is wanted later): one correction to the spec's soundness claim

Format B's check (c) compares "the local class tuple" of a global candidate `δ` with the realised set `W_p`. To be
sound **without** Hensel, either (i) test the global `δ` itself (`ℓ_j(u, v) ≡ δ·β²` modulo `p^N`, as `recs4` does),
or (ii) supply for each candidate `δ` and line a witness `δ ≡ ρ·s² (mod p^N)`, `s` a unit, `ρ` the chosen local
representative, checked by the kernel. Identifying `δ` with a local class without such a witness is the step that
needs Lemma C (Hensel). The spec's soundness sentence for Format B ("Lemma A, Lemma B, and the definition of the
residue test … so no Hensel") is right only with (i) or (ii) made explicit.
