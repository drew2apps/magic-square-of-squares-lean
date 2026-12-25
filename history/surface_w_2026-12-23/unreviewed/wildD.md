> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `wildD.md` of the research of 22–23 December 2026 (the other walls: the corner law and the twisted surfaces; the reduction of the class f = 1 of W_k to real points of E′_k (an input of the row "Theorem 108-f^k (surface W)")), copied from the research reports folder (sha256 71e0aeefd82fd516…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

# wildD: the walls off the degenerate class (non-degenerate classes on W, and the corner law W_k)

Written with Claude (an AI model). Research agent WILDD, 23 December 2026 (UTC). **Tier D throughout**: AI-written
arguments and PARI/sympy computations; nothing here has been read by a person or reviewed. Work folder
`<workspace>/next/wildD/`; everything else only read; nothing sent or pushed.

## SUMMARY (06:56 UTC; final numbers in the log below)

1. **Key angle: killed.** No factor family of the class covers has a 2-Selmer group that is trivial for every τ.
   Reasons, all on data from W_k (k = 5233, 2753 and six more): (a) the CM factors have *forced* Selmer: class 1's
   e-side curve always contains the 2-dimensional group K = ⟨(1,k), (k,k)⟩ (Proposition K, proved here,
   elementary), and the f-side curve has a forced rational point; (b) the non-CM twisted families have root
   number +1 fibres with Selmer excess 2–6; (c) in the Hypothesis-H families where descent fails (M4-H), the
   surviving classes' CM curves have Selmer excess 4–6 on every member, because the congruences that let a class
   pass every local test are those that make the Monsky matrix vanish.
2. **"W_k has slack because it has no rational degenerate points" is false for most factors.** Twist lemma (proved
   by linearity, checked): a piece S of a real class of W_k is W's piece at T = πτ² twisted by `k^ε π^{n12(S)} ρ`
   (ρ rational, n12 = number of forms of type 1, 2 in S). For class 1 (e = f = 1, the class of the Lemma-P point
   t = (1:0)) the six multiplicity-4 factors keep the forced point X' = 1, the f-side CM curve `E_core(|ab|k)` has
   the forced point `P1 = (k²N², 2k²s1s2N)` with root number sign(ab) (both proved), and the e-class 2 has the
   forced point `P2 = (k²N², k²abN)` on `E_core(2s1s2k)`. Only the π-twisted pieces (n12 odd) are free; their
   root numbers are 50/50 with no constant family (27 fibres), and their ranks over ℚ(i) need a number-field
   descent (not available here). **So the corner law has its own zero-slack class: class 1 of W_k behaves like
   W's degenerate class, with the four Lemma-P points (over ℚ(√k), ℚ(√2k)) as phantom degenerate points.**
3. **Deep experiment 1 (survives): B1 / "Theorem 108-f" transported to the corner law.** On `E'_k: y² = x³ +
   (abk/2)²x` the Lemma-P point gives the rational point `P1' = (kb²/2, k²b²N/2)`, which satisfies BACKWARDS' real-
   point condition. Box test on rank-1 fibres (ab < 0), |m|, |n| <= 6 (and <= 12 on 6 fibres), five k, r up to 45:
   **110/110 fibres have exactly four real points, the units times P1'; P1' generates E'_k(ℚ) mod torsion on 110/110;
   none lifts to W_k ((U/V)² never a square in ℚ(i)).** Control on W (k = 1): the same four points, which there do
   lift (the true degenerate points). One proof of B1 written with k as a parameter would close W's degenerate
   f-class and every class with f = 1 of every W_k on the rank-1 fibres; the only new local term is at p | k.
4. **Deep experiment 2 (survives): a frozen Cassels–Tate pairing (C4).** On class 1's e-side curve
   `E_core(s1s2k)` with root number +1 and the forced minimal Selmer excess 2, PARI's Cassels–Tate refinement proves
   rank 0 on **every** fibre with Π_{p|k}(2/p)₄ = −1 and on **none** with +1: 124/124 against 0/98 fibres
   (k = 977, 2713, 2753, 4561, 17·89, 617·977 against 617, 3761, 5233, 12377, 977·2753; r up to 40); two +1 cases
   have analytic rank 0, so there K lies in Sha with a degenerate pairing. Conjecture C4: `⟨(1,k), (k,k)⟩_CT` is
   nontrivial iff Π_{p|k}(2/p)₄ = −1, for every τ. The class (1, k) is the Kummer image of the forced point P2 of
   the 2-twisted curve (proved), i.e. visible Sha when the rank is 0. If proved, Theorem 1(d)^k closes
   every class with e = 1 on every minimal-Selmer fibre of every W_k with Π(2/p)₄ = −1, uniformly in τ.
5. **Per-fibre coverage of class 1 (the corner law's zero-slack class):** CM factors alone give a route on 37–64%
   of fibres (eight k; on W, BACKWARDS had 64%); for k = 5233 (r <= 16) the multiplicity-4 factors add a route on
   48 of the 51 uncovered fibres processed (44 with M4a, M4c, M4d, M4e only; ℚ-multiplicity 2 per twist assumed, as
   on W; 18 fibres not reached before the 15-minute cap). R6 (`w(M4a+)w(M4a−)w(M6+)w(M6−) = −1`) holds on all
   330 fibres r <= 16 of W_5233, W_2753 and W_977 (`r6k.py`). Per fibre only; every fibre here is far inside the searched region,
   so nothing new about non-existence.
6. **Other ideas** (table below): 16 ideas, 10 killed, 1 heuristic only, 5 survive: three as structure
   (π-rigidity: every Legendre symbol (G(s1, s2)/p) is independent of τ; parity transfer for k-twists; R6 on W_k)
   and the two deep experiments.
7. **Recommended directions (at most two).**
   - **(R1) Prove B1 ("Theorem 108-f") once, with k as a parameter.** Fastest falsifier: a real point other than the
     four phantom points on a rank-1 fibre of some W_k in a box |m|, |n| <= 12 (`boxk.py k 12 ...`), or a rank-1 fibre
     where P1' does not generate (height ratio ≠ 1).
   - **(R2) Prove C4 by computing Cassels' pairing on K = ⟨(1,k), (k,k)⟩ with explicit conic points polynomial in
     s1, s2, N.** Fastest falsifier: one fibre of an admissible W_k with (2/k)₄ = −1, root number +1, Selmer excess 2
     and `ellrank` upper bound 2 (`c4r.py k R0 R step`; none in 124), or one with Π(2/p)₄ = +1 and upper bound 0.
   Neither empties the corner law: R1 needs rank exactly 1 (ab < 0 only), R2 needs minimal Selmer; the π-twisted
   factors (the only real slack) need a number-field descent tool (Magma or Sage) to be tested at all.

### Log continued (deep experiment 2)
- 06:41-06:49 **Deep experiment 2: closure routes for class 1 of W_k** (class 1 = e = 1, f = 1 = the real class q° of
  the Lemma-P point; push4_twist's "class 1"; `route1.py`, `route2.py`, `c4.py`). Class 1 is the corner law's
  zero-slack class: its f-side CM curve has the forced generator P1, its e-side curve forced Selmer, its six
  multiplicity-4 factors the forced point X' = 1. CM routes (e-side rank 0 proved, or f-side rank exactly 1 =
  Theorem 108-f^k box form): k = 5233 41/110 fibres (r <= 16), 2753 55/86, 12377 33/62, 3761 22/62, 977 34/54,
  2713 26/54, 4561 29/54, 617 24/54. On W, BACKWARDS' E_n or E_e0 covered 91/143. Adding the multiplicity-4
  factors (rank <= 1 on a ℚ-twist, assuming ℚ-multiplicity 2 per twist as on W): 31 of the first 32 uncovered
  k = 5233 fibres get a route (27/32 using M4a, M4c, M4d, M4e only); and **WILDB/RANKSTONES' parity law R6,
  w(M4a+)w(M4a−)w(M6+)w(M6−) = −1, holds on all 32 W_k fibres** (the formal pieces at T = πτ²).
- **A quartic-symbol dichotomy (computed, new as far as one search shows):** the e-side curve `E_core(s1 s2 k)` of
  class 1 with root number +1: when its 2-Selmer excess is the forced minimum 2, PARI's Cassels–Tate refinement
  removes it (rank 0 proved) on **30/30** fibres with (2/k)₄ = −1 (k = 977, 2753) and on **0/17** with (2/k)₄ = +1
  (k = 617, 5233; one of those has rank 2 proved). Overall e-side rank 0 is proved on 66–76% of w = +1 fibres for
  the four k with (2/k)₄ = −1 and on 15–27% for the four with +1. Prior art: Cassels pairings of congruent-number
  curves governed by quartic/Rédei symbols are classical (e.g. Z. Wang, arXiv:1511.03810, 1703.05909); the point
  here is that on W_k the pairing on the forced pair looks frozen by k alone.

- 06:49-06:53 **Why class 1's e-side curve always has 2-Selmer excess ≥ 2 (Proposition K, proved here,
  elementary; `selcls.py`, `forcedsel.py`, `kinsel.py`).** For k = p prime and n = core(s1 s2 k), the classes
  `(1, k)` and `(k, k)` (for `y² = x(x − n)(x + n)`, classes of x and x − n) lie in Sel²(E_n) on every fibre:
  at q | s1 s2, `s1² + s2² = kN²` makes k a square mod q, so both classes are locally trivial; at p,
  π-rigidity gives `(−s1s2/p) = 1`, so `(1, k) ≡ (1, −n)` and `(k, k) ≡ (n, n)` are torsion images; at 2,
  k ≡ 1 mod 8; at ∞, k > 0; elsewhere unramified. They are not torsion images globally (Lemma 3^k). Computed:
  K = ⟨(1,k), (k,k)⟩ ⊂ Sel² on 144/144 fibres (k = 977, 617, 5233, 2753), and on minimal-Selmer fibres the
  non-torsion part of Sel² is exactly K (8/8 printed). This is push4_twist's "dim Sel² ≥ 4 on every fibre".
  For comparison, the congruent number curve E_k itself has the same K; its Cassels–Tate pairing on K is
  nondegenerate iff `(2/k)₄(−1)^{(k−1)/8} = −1` (8/8 primes), while class 1's curves follow `(2/k)₄` alone; so the
  pairing on K is not simply a local term at p (a naive argument for that was wrong). C4 stays a computed
  dichotomy; more k running (`c4b.out`). Two (2/k)₄ = +1 minimal-Selmer cases (n = 193738, 45658) have analytic
  rank 0 (PARI `ellanalyticrank`), so there K lies in Sha with a degenerate pairing (elements of order 4).

- 06:53-06:57 **C4, final counts** (`c4.py`, `c4r.py` -> `c4b.out`, `c4c.out`, `c4r.out`, `c4comp.out`): minimal-
  Selmer, root number +1 fibres of class 1's e-side curve: rank 0 proved by the Cassels–Tate refinement on
  **124/124** fibres with Π_{p|k}(2/p)₄ = −1 (k = 977, 2713, 2753, 4561, 1513 = 17·89, 602809 = 617·977; r up to
  40) and on **0/98** with Π(2/p)₄ = +1 (k = 617, 3761, 5233, 12377, 2689681 = 977·2753; 2 of them rank 2 proved).
  The composite cases test the product rule against the alternatives: both agree with it.
- **Visibility of the first forced class (proved, one line):** `P2 = (k²N², k²abN)` on the 2-twist
  `E_{2s1s2k}` has Kummer image `(x, x − 2s1s2k) = (k²N², k(s1 − s2)²) ≡ (1, k)`; since all curves `y² = x³ − m²x`
  share `E[2] = (ℤ/2)²` with the same coordinates on H¹, the forced Selmer class (1, k) of `E_{s1s2k}` is the image
  of a global point of its 2-twist: when rank `E_{s1s2k}` = 0 it is visible Sha (Cremona–Mazur) in
  `(E_{s1s2k} × E_{2s1s2k})/E[2]`. The source of (k, k) was not found.

## Idea table (each with its kill test; "killed" = the test failed the idea as a uniform route)

| # | Idea | Kill test (≤ 10 min) | Result |
|---|---|---|---|
| 1 | **Key angle:** a factor family of the class covers (non-degenerate classes, W_k) with 2-Selmer group trivial for every τ | 2-Selmer of every factor family on W_k fibres (k = 5233), both CM families, all 11 rational-j conjugate pairs | **Killed.** Every family has fibres with root number +1 and Selmer excess 2–6; CM families have *forced* Selmer (e-side dim ≥ 4 incl. torsion; f-side forced point P1). |
| 2 | Parity transfer: k-twisted factor has the parity of its forced partner | ℚ(i) root numbers, 192 pairs | Holds for k-twists (192/192; provable: χ_k is trivial on the conductor of a base change and k ≡ 1 mod 8); **fails for π-twists** (116/440, 308/508), which are the twists real classes actually see. Structure only. |
| 3 | "No forced points on W_k": factors of W_k's class covers have slack | Twist lemma + explicit points | **Killed as stated.** Real class 1 (= q°) keeps the forced point X' = 1 on all n12-even ε = 0 pieces (the six multiplicity-4 classes) and has the forced points P1 (f-side) and, for e = 2, P2; only π-twisted pieces (n12 odd) are free. |
| 4 | Global reciprocity linking the corner-law symbols at p ≡ 1 mod 8 across the two ratios of one square | Algebra | **Killed.** `R1·R2 = 8e²(z2+z4)²` with `R1, R2` the two ratio quantities, so `R2 ≡ 2R1` mod squares; Hilbert reciprocity for (R1, R2) reduces to (R1, −2), a tautology; and W_k is symmetric in T ↔ S (same k for both ratios, Lean `two_mul_norms_isSquare`). |
| 5 | Transcendental Brauer classes on W_k via K3 quotients | Kodaira dimension of the natural double-cover quotients | **Killed (no K3 there).** `y² = C_i(t)C_j(t)` over P¹_τ × P¹_t has branch bidegree (8, 4): p_g = 3, K² = 0, a properly elliptic surface, not K3; single forms give conic bundles (p_g = 0); the class-cover pieces over the τ-line have the same bidegree. Brauer classes of these elliptic surfaces come from Sha of the generic fibre over ℚ̄(τ): not a computable obstruction here. |
| 6 | A correspondence sending W_k-points to W-points of smaller height | Logic | **Killed.** W_k ≅ W only over ℚ(i, √π); the surface is of general type (finite automorphism group: units, conjugation, T ↔ S), and the Lemma-P points would have to map to degenerate points. |
| 7 | A cover of V_T (or of the fibre) with a rank-0 factor uniformly | = idea 1 on the class covers | **Killed** with idea 1; per fibre, 33/34 fibres have ≥ 2 slack ℚ-twists of proved rank 0 for the non-real class κ_f, but real classes' slack factors are π-twists (rank not computable here). |
| 8 | Heuristic count restricted to squares off W | Local densities from the census | **Heuristic only.** The off-W count carries an extra local factor (≈ 4% of W_5233 fibres are everywhere locally soluble, push4_twist) on top of WILDB's tiny archimedean count; no route. |
| 9 | Frozen Monsky matrices in the Hypothesis-H families (where descent fails, all symbols are fixed by resultants, so Selmer is uniform) | Selmer of the M4-H survivors' CM curves on 20 family members | **Killed.** Selmer excess 4–6 (e-side) and 4 (f-side) on every member: the congruences that let a tuple pass every local test are those that make the Monsky matrix vanish. Survivors of descent are Selmer-heavy by construction. |
| 10 | π-rigidity: T ≡ 0 mod π freezes every Legendre symbol (G(s1, s2)/p) | `rigid.py` | **Proved, structural survivor:** (s1/p) = (s2/p) = 1, (a/p) = (b/p) = (2/p)₄(−1)^{(p−1)/8}; the fibre's reduction at p is the same curve for all τ, so the p-adic image is uniform. Not an obstruction by itself (fibres are not killed at p in the census). |
| 11 | A π-twisted slack factor with root number +1 identically | ℚ(i) root numbers, 52 classes × 27 fibres, k = 5233, 2753 | **Killed.** No class has constant sign (w = +1 on 58% and 51%). |
| 12 | **Phantom degenerate class on W_k (Lemma-P points act as degenerate points) and Theorem 108-f^k** | Box test on rank-1 fibres | **Survives (deep experiment 1).** 110 fibre-tests, 0 exceptions: the only real points are the four phantom points, never liftable. |
| 13 | Uniform local obstruction at the Lemma-P primes | Record | **Killed** by push4_twist (k = 2534641: 111/111 fibres soluble at every l < 120). |
| 14 | Genus ≤ 1 curves on W_k (Bombieri–Lang structure) | Logic | **Killed as a non-existence route:** the Lemma-P curves are defined over ℚ(√k), ℚ(√2k) with conjugate components (no ℚ-points), and BL gives only finiteness. |
| 15 | WILDB/RANKSTONES' parity law R6 carries over to W_k (no class-1 fibre parity-blocked) | Root numbers of M4a±, M6± on W_k fibres | **Survives (computed):** −1 on 330/330 fibres (k = 5233, 2753, 977, r <= 16; `r6k.py`). Not a closure route by itself (rank jumps); RANKSTONES' proof was written for T = τ² and would need redoing for T = πτ². |
| 16 | **Frozen Cassels–Tate pairing on the forced Selmer pair K of class 1 (C4)** | Minimal-Selmer, w = +1 fibres, eleven k | **Survives (deep experiment 2):** pairing nondegenerate on K iff Π_{p\|k}(2/p)₄ = −1, 222/222 fibres (124 with −1, 98 with +1). |

## Log
- 06:05-06:13 read backwards.md, wildA/wildB/rankstones summaries, SURFACE_W.md, LEDGER rows (corner law, W_k,
  Lemma P), push4_twist report and twist_formulas.md.
- 06:13-06:25 **Key angle, first results (k = 5233; files `wk.py`, `t2.py`, `t3.py`, `t4.py` -> `b5233.jsonl`, `t5.py`,
  `p1check.py`, `rigid.py`).**
  1. *Twist lemma (proved by linearity; checked numerically, `t3.py`):* on W_k, with `X = (conj σ/σ)²` and
     `X' = (conj π/π)X`, every Gaussian corner form satisfies `L_j^{W_k}(X) = π·L_j(X')` (L_j = W's formula in the
     s1, s2 of T = πτ²). So each piece `y² = X^ε Π_{j∈S} L_j/c_j` of a W_k class cover is, over ℚ(i), the "formal W
     piece at T" twisted by `k^ε π^{|S|} Π_j (π L_j(1)/c_j)`. For the class κ_f of the Lemma-P points (t = (1:0),
     i.e. X' = 1): twist `k^ε`. **So the ε = 0 pieces (all of M4a, M4c, M4d, M4e, M6, M4b-type 4-sets) are untwisted
     and carry the forced point X' = 1; only ε = 1 pieces (those containing √X) are k-twisted.** "W_k has no forced
     points" is true for the full cover, false for most of its factors. Q-model check: the actual twisted piece has
     twist (formal d)·k mod squares (2/2).
  2. *Multiplicity spectrum of the formal cover at T* (τ = 2+i, 3+2i): (2: 92-93, 4: 6, 3: 0-1); the multiplicity-6
     class of W drops to 4.
  3. *Parity transfer (computed, 192/192 conjugate pairs, 34 fibres):* for every multiplicity-2 conjugate pair
     {ε=0 forced member, ε=1 k-twisted member}, `w(slack/ℚ(i)) = w(forced partner/ℚ(i))`. Per ℚ-twist it fails
     (104/384), because p | N of the formal curves.
  4. **A forced point on the "slack" f-side CM factor (proved, two lines, `p1check.py`):** on every fibre of every
     W_k, `P1 = (k²N², 2k²s1s2N)` lies on `y² = x³ − (abk)²x` (since `(s1²+s2²)² − (s1²−s2²)² = (2s1s2)²` and
     `s1² + s2² = kN²`), and is non-torsion (y ≠ 0). So `rank E_core(|ab|k)(ℚ) ≥ 1` always; this is the k-twist of
     BACKWARDS' E_e0 (the X*3.4b piece), ℚ-multiplicity 2. **Root number `w = sign(ab)` (proved: s1 odd, 4 | s2, so
     ab ≡ 1 mod 8 and |abk| ≡ ±1 mod 8; checked on 270 fibres of five k).** So the f-side CM factor of W_k has
     exactly W's zero-slack structure: for ab > 0 the 2-Selmer rank is ≥ 2 on every fibre (52/52 at r ≤ 14; rank 2
     proved on 25), for ab < 0 rank is exactly 1 on 24/34 (DM with μ = 2 applies there).
  5. **Key-angle kill test (killed):** no factor family has 2-Selmer group trivial on every fibre. Of the 11
     k-twisted non-CM conjugate pairs, every family has fibres with root number +1 and 2-Selmer excess 2 or 4
     (`b5233.jsonl`); both CM families have forced Selmer (e-side: dim Sel² ≥ 4 on every fibre, push4_twist; f-side:
     item 4). Per fibre the slack is real for the non-CM twisted factors: 33/34 fibres have ≥ 2 slack ℚ-twists of
     proved rank 0 (ellrank effort 0); pure 2-descent certifies one on only 26/34.
  6. *π-rigidity (proved, elementary; checked `rigid.py`):* T ≡ 0 mod π and conj T ≡ 0 mod conj π give
     `s1 ≡ πτ²/2`, `s2 ≡ πτ²/(2i)` mod conj π, so **every binary form G(s1, s2) has Legendre symbol (G/p) independent
     of τ** (k = p). Checked: (s1/p) = (s2/p) = 1; (a/p) = (b/p) = +1 for p = 5233, 3761, −1 for 2753, 12377. The
     reduction of the fibre at p is the same curve for every τ (up to a square scaling), so the p-adic local image is
     uniform in τ.
- 06:25-06:31 **Correction to item 1 (important).** κ_f (classes `c_j = πL_j(1)`) is *not* a class that a rational
  point can have: real points have rational classes (`Z_j ∈ ℚ*·ℚ(i)*²`, Lemma 0), and `L_j(1)` carries a factor π
  for the forms of type 3, 4 (`b + ia = (1+i)T`). For a **real** class the twist of piece S is
  `k^ε π^{n12(S)} ρ_S`, ρ_S rational, `n12 = #(S ∩ {1, 2, 1b, 2b})`. So: (i) pieces with n12 even (all six
  multiplicity-4 classes M4a..M4b-type, n12 = 2; the CM pieces X*1.2 and X*3.4b) are rational twists of the formal
  pieces, and for the real class q° (`q_j = L_j(1)` or `L_j(1)/π`) the ε = 0 ones keep the forced point X' = 1:
  zero slack, as on W; (ii) pieces with n12 odd (every multiplicity-2 conjugate pair of `t4.py`) are **Gaussian
  twists by π**: no forced point, and over ℚ their Weil restrictions are simple abelian surfaces (Ind of χ_π), so
  the per-ℚ-twist data of `b5233.jsonl` (items 3, 5) describe the non-real class κ_f, not real classes. Items 4
  (P1) and 6 stand. Real-class π-twists: root numbers over ℚ(i) (`t7.py` -> `pt5233.jsonl`, `pt2753.jsonl`)
  running; first fibre: w(π-twist) = w(formal partner) on 38/38 classes.
- Second forced point (from `phantom.py`, proof in the same identity): `P2 = (k²N², k²abN)` lies on
  `y² = x³ − (2s1s2k)²x` (since `(a²+b²)² − (a²−b²)² = (2ab)²`, `a² − b² = 4s1s2`, `a² + b² = 2kN²`), so the e-class
  e = 2 has a forced point on its CM curve `E_core(2 s1 s2 k)` on every fibre of every W_k (and on W with k = 1).
- 06:31-06:35 **Wild idea "frozen Monsky matrices in the Hypothesis-H families" (`m4h.py`, `m4h2.py`).** Under H the
  descent fails only on prime-valued polynomial families (M4-H: τ = (s+1) + is), and there the Legendre symbols among
  the prime values are fixed by resultants and reciprocity, so the 2-Selmer group of a CM factor should be the same
  on every member: a uniform rank-0 certificate would then close the M4-H survivors (e = 1, f = 14) by Theorem A′-1
  (e-side `E_{3 s f2 f3}`) or the f-side analogue (`E_{2 f4 f5}`). **Killed:** on 20 members (s = 1 + 1680j with s,
  (s+1)/2, (2s+1)/3, 2s²−1, (2s²+4s+1)/7 prime), 2-Selmer excess is 4 or 6 (e-side) and 4 (f-side) on every member;
  root numbers +1. Reason: the congruences that make the M4-H tuples pass every local test (all prime values ≡ 1 mod
  56, all mutual symbols +1) are the ones that make the Monsky matrix vanish, so the survivors' CM factors are
  Selmer-heavy by construction. PARI's Cassels–Tate refinement gives rank bound 0 on 3/12 e-side members and on no
  f-side member, varying with residues the sample does not fix: the 4-descent level is not visibly frozen.
- 06:35 π-twist root numbers (real classes, n12 odd), 9-10 fibres each: w(π-twist) = w(formal) fails often (116/440
  for k = 5233, 308/508 for k = 2753), so parity transfer is a κ_f / rational-twist phenomenon only; k = 5233 has
  6 of 52 classes with w = +1 on all fibres so far, k = 2753 none (batch running to r <= 9).
- 06:37 π-twist parity, final (stopped to free the cores): **no π-twisted family has constant root number** (k = 5233:
  0 of 52 classes constant on 15 fibres, w = +1 on 437 of 752; k = 2753: 0 of 52 on 12 fibres, 312 of 612). So the
  genuinely slack factors of real classes (the Gaussian twists) have no forced parity either way. Their ranks and
  2-Selmer groups over ℚ(i) are not computable with PARI here (no number-field `ellrank`); needs Magma or Sage.
- 06:36-06:40 **Deep experiment 1, "Theorem 108-f^k" (B1 on the corner law), `boxk.py` -> `box_k*.jsonl`.** The
  Lemma-P point (S real) maps to the rational point `P1' = (kb²/2, k²b²N/2)` on `E'_k: y² = x³ + (abk/2)²x`, and
  satisfies the "real point" condition `N(x) = (kb²/2)²` of BACKWARDS' box test: on the f = 1 quotient the Lemma-P
  points play exactly the role of W's degenerate points (phantom points). Box test, |m|, |n| <= 6, four torsion
  translates (676 points per fibre), every rank-1 fibre with ab < 0 found: **79/79 fibres (k = 5233: 33, 2753: 40,
  3761: 2, 1513: 4) have exactly 4 real points, the units times P1'; P1' generates E'_k(ℚ) mod torsion (height ratio
  1.000 on 79/79); (U/V)² is never a square in ℚ(i), so none lifts to a point of W_k.** Control k = 1 (W, 8 fibres):
  the same 4 real points, now with (U/V)² a square (the true degenerate points), as BACKWARDS found.

## Files (all in `<workspace>/next/wildD/`; `python3 -I`; PARI via cypari2, sympy; BACKWARDS' `mult.py`,
## `qmodels.py`, `ranks.py` imported read-only)

| File | What |
|---|---|
| `wk.py` | W_k fibres (π, T = πτ²), the formal Gaussian forms at T, ℚ-models of pieces, `sel2dim` (ell2cover) |
| `t1.py`, `t3.py` | multiplicity spectrum of the formal cover; numeric check of the twist lemma and of the twisted ℚ-model |
| `t2.py`, `t4.py` -> `b5233.jsonl` | the non-real class κ_f: forced vs k-twisted members, root numbers, ranks, Selmer (items 3, 5 of the 06:25 log; superseded for real classes) |
| `t7.py` -> `pt5233.jsonl`, `pt2753.jsonl` | ℚ(i) root numbers of the π-twisted pieces of real classes (ideas 2, 11) |
| `t5.py` -> `ef_k5233_R14.json`, `t6.py`, `p1check.py`, `p2check.py`, `phantom.py` | the f-side CM curve, the forced points P1, P2, root number sign(ab), phantom-class census |
| `rigid.py` | π-rigidity of Legendre symbols mod k |
| `m4h.py`, `m4h2.py` | Selmer and Cassels–Tate data in the M4-H family (idea 9) |
| `boxk.py`, `boxk_range.py`, `boxsumm.py` -> `box_k*.jsonl` | deep experiment 1 (Theorem 108-f^k box test; k = 1 control) |
| `route1.py` -> `route1_k*.json`, `route2.py` -> `route2_k5233.jsonl`, `r6k.py` -> `r6k.out` | deep experiment 2: class-1 routes, R6 on W_k |
| `selcls.py`, `forcedsel.py`, `kinsel.py` | explicit 2-Selmer classes; Proposition K check |
| `c4.py`, `c4r.py` -> `c4b.out`, `c4c.out`, `c4r.out`, `c4comp.out` | conjecture C4 (quartic dichotomy) |

Caveats: `ellrank` upper bounds are 2-descent bounds with PARI's Cassels–Tate refinement (rigorous modulo PARI);
"rank 0 proved" means upper bound 0; `ellanalyticrank` is numerical. ℚ-twist identifications by traces (BACKWARDS'
`match_twist_base`, about 80 primes). The Demjanenko–Manin routes are "applicable" only (no heights, no search);
the ℚ-multiplicity 2 per twist for the multiplicity-4 factors on W_k is assumed from W, not recomputed. No novelty is
claimed beyond the two prior-art searches noted in the log.

- 07:08 report final; R6 for k = 977 done (110/110); nothing left running.
