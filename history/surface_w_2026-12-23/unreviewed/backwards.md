> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `backwards.md` of the research of 22–23 December 2026 (backwards from the goal: which chains end in a statement nobody can prove today; the class cover and its multiplicities (used, as computed values, by the rows on parity and the M4a box)), copied from the research reports folder (sha256 647f555b702aec5d…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

# backwards: the magic square of squares worked backwards from "no square exists"

Written with Claude (an AI model). Research agent BACKWARDS, 23 December 2026 (UTC). **Tier D throughout**: AI-written
arguments and PARI/sympy computations; nothing here has been read by a person or reviewed. Work folder
`<workspace>/next/backwards/`; the repository `r092_int` was only read; nothing sent or pushed.
Status words: "computed" (a program's output), "proved" only for short elementary arguments written out here,
"believed" for heuristics.

## SUMMARY (final, 04:40 UTC)

1. **Every surviving backward chain still needs one statement that nobody can prove today.** Either a non-density
   statement for V (Bombieri–Lang strength, and even then only finiteness, not non-existence), or a *uniform rank
   statement* over the one-parameter family of fibres `F_τ` of W: "for every τ, some elliptic factor of the class
   cover has Mordell–Weil rank exactly its forced value". The second is not Bombieri–Lang, but it is of the same
   out-of-reach kind as uniform rank bounds in families. No chain closes with present methods.
2. **The wall is localized.** Working backwards, everything reduces (by tier A/D results already in the repository) to
   the two degenerate full classes on W (`c = 1`), the classes that contain the eight degenerate points. Every other
   class, and every twisted surface `W_k` (the corner law), has no known rational point, so its closure methods have
   slack; the degenerate classes have none (item 4).
3. **A bridge, the "other corner pair" (the brief's suggestion; not found in the repository by grep).** With
   `U = σ`, `V = σ̄`, `X = (V/U)²`, all eight Gaussian corner forms `Z1..Z4, Z̄1..Z̄4` are linear in X. Besides
   Theorem 1(d)'s pair `Z1·Z2 = s1²U⁴ − s2²V⁴` (curve `E_n`), the *mixed* pair `Z3·Z̄4 = (b²U⁴ + a²V⁴)/2`
   (`a = s1 + s2`, `b = s1 − s2`; note `b + ia = (1+i)τ²`) gives a second congruent-number curve `E_core(f·ab)`
   for the f-class; for the degenerate class it is `E_e0`, `e0 = core(ab)`. Proved here (elementary): the degenerate
   point gives `P0 = (b²/2, b²N/2)` on `y² = x³ + (ab/2)²x` (2-isogenous to `E_e0`), never torsion (torsion of
   `y² = x³ + Dx` over ℚ, `D = (ab/2)² ≠ 4`), so `rank E_e0(ℚ) ≥ 1` on every fibre; and `w(E_e0) = sign(ab) =
   sign(Re τ⁴)`. It occurs twice over ℚ in the class cover, so Demjanenko–Manin closes the f = 1 points whenever
   `rank E_e0 = 1`. **On the rank-2 fibres of `E_n` (r ≤ 26): 37 of 87 have `rank E_e0 = 1`.** A real-point search
   (σ with `|Re σ|, |Im σ| ≤ 700`) on twelve of them finds only the degenerate points on this curve.
4. **An observation not in the repository (grep): zero slack on the degenerate class.** The full class cover `F~` (genus 769, the curve
   whose points are the W-points of one class, Weil-restricting `Z_j` and `Z̄_j` together) has, over ℚ(i), elliptic
   factors of multiplicity 2 (93 classes), 4 (5 classes) and 6 (1 class) on every fibre tested; over ℚ they give
   factors of multiplicity 2 and 4 (`E_n`, `E_e0`, and non-CM curves M4a, M4c, M4d, M4e on both twists; M6 (4, 2);
   M4b (4, 0), which is the repository's four-point argument), and 36 twists of multiplicity 1 from 18 conjugate-pair
   classes with rational j (other classes not modelled). **On 143 fibres (r ≤ 26) and 1,859 factor-twists, every
   factor of ℚ-multiplicity μ has rank ≥ μ − 1, never less** (the degenerate points supply μ − 1 independent points).
   So Demjanenko–Manin on factor E works if and only if rank E is exactly μ − 1; all μ are even, so it needs root
   number −1. A fibre on which all 13 factor-twists have root number +1 would be *parity-blocked*: by the p-parity
   theorem (Dokchitser–Dokchitser) no descent can then certify any Demjanenko–Manin route on this cover. A sketch
   of why the law should hold (not proved): the degenerate points form one orbit of the automorphism group, which
   permutes the μ copies of E, and the sum of the copies factors through a quotient curve with no E-factor, so the
   degenerate images satisfy one relation and generically span rank exactly μ − 1. The multiplicity-1 twists fit the
   same law (forced rank 0, so a rank-0 twist closes the class).
5. **The experiment (kill test for "every fibre has a closure route on the class cover").** Not killed; the opposite:
   on all 143 primitive fibres with r ≤ 26 (degenerate class) **every fibre has a route**: 141 have a factor of
   ℚ-multiplicity μ ≥ 2 with proved rank < μ (Demjanenko–Manin applies, with an effective bound; closure not carried
   out), and 141 have one of 36 ℚ-multiplicity-1 twists (the 18 rational-j conjugate-pair classes) with proved
   rank 0 (then the class lies over a finite torsion group). 87 fibres have `rank E_n ≥ 2`; all 87 have another route.
   Four larger fibres (51+14i, 53+20i, 57+8i, 59+44i): all have a route (three with both CM curves of rank 2).
   Root-number census to r ≤ 60 (13 factor-twists of multiplicity ≥ 2 only): 737 fibres (all primitive τ with r ≤ 60): no parity-blocked fibre; the fewest odd factor-twists on a fibre is 1 (7 fibres), and all 7 have a rank-0 multiplicity-1 twist (1 to 7 of 36), so all 7 have a route; both CM curves have even parity on 154/737 (20.9%). The three fibres closest to
   blocking (one odd factor each: 27+10i, 30+7i, 37+2i) have that factor at exactly rank μ − 1 (proved). The second
   degenerate class (σ = 1 ± i, X = −1) has the same ℚ-twists as the first on the five fibres compared.
6. **Recommendation: one bridge worth a focused attack — B1, "Theorem 108-f"**: the f-side copy of Theorem 108 / c0sym
   for `E_e0`. Statement: on every fibre with `rank E_e0(ℚ) = 1` and `E_e0(ℚ(i)) = ℤ[i]G_f + E[2]`, the points of F_τ
   with f = 1 are the eight degenerate points. Why tractable: the curve is the e-side curve with `τ² = s1 + is2`
   replaced by `(1+i)τ²/√2` (`b + ia = (1+i)τ²`, angle 2θ + π/4), so R3c's identity, c0sym's ρ-uniform archimedean
   bound and NA-1..3 should transfer, and only the exact small-box algebra must be redone; the per-fibre box already
   behaves (|a|, |b| ≤ 6 on six fibres: only the degenerate points, which are the units times the generator `G_f = ±P0`).
   Gain: uniform closure of the degenerate points wherever `rank E_n = 1` **or** `rank E_e0 = 1` (≈ 79% of fibres by
   parity; 91/143 with proved ranks at r ≤ 26) instead of ≈ 50%. Quick falsifiers: (i) a non-degenerate real point of
   class f = 1 on a rank-1 `E_e0` fibre (none for |Re σ|, |Im σ| ≤ 700 on twelve fibres); (ii) a non-degenerate real
   candidate in the exact box over ℚ(t) for the rotated curve (do this first, before any archimedean work).
   The larger-coverage alternative is **B6**: Corollary-F-type lemmas ("if this twist has rank 0, the degenerate class
   is only the degenerate points", uniform in τ) for the 36 multiplicity-1 twists; per-fibre coverage 141 of 143, but
   it is 36 separate torsion-preimage analyses. Neither B1 nor B6 empties the bad set: a τ on which both CM curves and
   all 36 twists have the wrong parity is expected to exist with tiny positive density if the signs are independent.
7. **What this does not change.** No census count, no tier, no Lean. Every fibre treated here has r ≤ 60, far inside
   the region already excluded by search (L2′, Census A), so none of the per-fibre closures excludes a new square;
   they are evidence about the bridges, not progress on non-existence. No novelty is claimed (one web search and a
   repository grep only).

## 1. The goal, and what a solution would have to satisfy (used only to prune)

**Goal G.** There is no 3×3 magic square whose nine entries are distinct integer squares. Scaling reduces to a
primitive square. Pruning facts about a hypothetical primitive solution (all from the repository or the brief): both
edge ratios lie outside the census `m ≤ 1000` (tier A/B); the centre root has at least three primes ≡ 1 (mod 4)
(Lean); the centre exceeds Long's search bound; if `c = 1`, `(τ, σ)` lies outside L2′'s box (ratio height 10⁷) and
Census A (`max(r, p) ≤ 1600`). Consequence used below: every per-fibre closure at small τ is redundant for
non-existence; it only tests whether a uniform bridge is plausible.

## 2. The backward tree (compact outline; status of each node)

```
G  (no primitive square)
|
+- (A) G <=> for every admissible c: W_c has no non-degenerate Q-point
|      KNOWN: tier A (IsMSS.primitive_factorization, two_mul_norms_isSquare, centre_two_ratios) + tier D (W, W_k, Lemma P).
|  |
|  +- (A1) c > 1, the corner law: W_k(Q) empty for every admissible k        BELIEVED (62,513/62,513 fibres: fake
|  |   |                                                                    Selmer set empty); NOT UNIFORM (M4-H under H)
|  |   +- fibrewise, no forced points (slack): T0 descent / T1 rank 0 / T2 Demjanenko-Manin      per fibre: works
|  |   +- uniform obstruction on W_k: level-2 descent none (dead); Brauer-Manin on W_k not computed (open; V has none)
|  |   +- BRIDGE B4: a uniform-in-(k, tau) closure. Needs uniform rank/Selmer control.            OUT OF REACH
|  |
|  +- (A2) c = 1: W has only degenerate points
|      +- (A2a) Fermat closure via laws A, B                                  DEAD (false under H; M4-H)
|      +- (A2c) obstruction separating degenerate points (BM on W or on the complement)   DEAD (W has points;
|      |                                                                      Harari's formal lemma)
|      +- (A2b) fibrewise: for all tau, all classes kappa: F_tau^kappa(Q) only degenerate points
|          +- non-degenerate classes (no known points: slack)                 per fibre: Thm 1(d), Thm T, E1234, DM
|          |    BRIDGE B4' (uniform): same nature as B4                                               OUT OF REACH
|          +- the two degenerate full classes kappa0 (sigma = 1, i) and kappa0' (sigma = 1 +- i)   <-- THE CRUX
|               +- via E_n, two maps (R3c, Thm 108, 108-rho, c0sym): uniform GIVEN rank E_n = 1 + generator   tier D
|               |    covers w(E_n) = -1 fibres (~50%; 48/143 proved at r <= 26)
|               +- via E_e0, the mixed corner pair Z3*conj(Z4) (not in repo by grep): BRIDGE B1 "Theorem 108-f"   TRACTABLE
|               |    covers fibres with rank E_e0 = 1 (w = -1 iff Re tau^4 < 0); with E_n: ~79% by parity, 91/143 proved
|               +- via the non-CM factors of the class cover (not in the repository by grep): per fibre DM (141/143 at r <= 26)
|               |    BRIDGE B3: uniform DM box for non-CM factors                                     HARD
|               +- via a rank-0 twist of multiplicity 1 (36 twists; E_34 = Corollary F is one): per fibre 141/143
|               |    BRIDGE B6: Corollary-F-type lemma for each twist, uniform in tau                     TRACTABLE, LONG
|               +- rank-2 thin set (push4_rank2): no finiteness                                      DEAD as finiteness
|               +- swap tau <-> sigma: height transfer, root-number parity                           DEAD
|               +- BRIDGE B2: for every tau some factor has rank EXACTLY its forced value mu - 1      OUT OF REACH
|                    (zero slack: forced rank >= mu - 1 observed; a parity-blocked tau would kill B2 on this cover)
|
+- (B) G <= Bombieri-Lang for V-tilde + G1E + M3-12 + Faltings               gives FINITENESS up to scaling only;
|      non-existence would still need the rational points of finitely many unknown curves of genus >= 2  INSUFFICIENT
+- (C) G <= effective Bombieri-Lang/Vojta + search                          far beyond any method        OUT OF REACH
+- (D) G <= a uniform obstruction on V: V has rational points; algebraic BM empty; pi_1 trivial, q = 0     DEAD
+- (E) G <= "every square lies on a curve of genus <= 1" + G1E: a Bombieri-Lang-type statement         OUT OF REACH
```

Reading the tree bottom-up: what we have (tier A census and reductions, G1E, the W reduction, Theorem 1(d),
Theorem 108 and c0sym) reaches node (A2b) for every class with a rank-0 or rank-1 CM curve. Every path from there to
G passes through B2 and B4 (or through (B)/(C)). B1 and B3 shrink the set of fibres on which B2 must be invoked; they do
not remove it.

## 3. The bridges, ranked by (plausibility that it is true) × (tractability of proving it)

| # | Bridge (exact statement) | Believed true? (evidence) | Known? | What it would take | Rank |
|---|---|---|---|---|---|
| B1 | **Theorem 108-f**: for every primitive τ with `rank E_e0(ℚ) = 1` and `E_e0(ℚ(i)) = ℤ[i]G_f + E[2]`, the points of `F_τ` with f = 1 are the 8 degenerate points | Yes: DM finiteness is standard; real-point search |p|, |q| ≤ 300 on 4 fibres finds only degenerate points; the curve is the e-side curve rotated (`b + ia = (1+i)τ²`) | No (not in the repository by grep) | R3c identity and c0sym's ρ-uniform archimedean bound for the rotated curve, NA-1..3 with `(a, b)` for `(s1, s2)`, the exact box algebra over ℚ(t) redone | **1** (high × high) |
| B1′ | **Theorem 1(d)-f**: if `core(f·ab)` is not a congruent number, the class f occurs at no non-degenerate point of `F_τ` | Yes (the f-side analogue of Theorem 1(d), same descent and Najman's torsion over ℚ(i)) | No | Copy Theorem 1(d)'s proof for `Z3·Z̄4` | 2 (high × high, small gain: handles f ≠ 1) |
| B6 | For each of the 36 multiplicity-1 twists E: if `rank E(ℚ) = 0` then the degenerate class consists of the degenerate points (uniform in τ; Corollary F is the case E_34) | Yes (forced rank 0; per fibre 141/143 fibres have such a twist) | Only for E_34 (Corollary F) | Torsion of each twist over ℚ (generic and special τ) and the preimages of torsion, by polynomial identities over ℚ(r, s) | 3 (high × moderate; 36 cases) |
| B3 | Uniform Demjanenko–Manin box for the non-CM factors (M4a, M4c, M4d, M4e, M6, M4b) on the degenerate class | Plausible per fibre (141/143) | Per fibre only (M4b = FOUR_POINTS) | An explicit archimedean height comparison for non-CM factors uniform in τ; c0sym's power-series method uses j = 1728 | 4 (moderate × low) |
| B4, B4′ | Uniform closure of all classes without forced points (W_k for k > 1, non-degenerate classes on W) | Yes on every fibre computed (slack: forced rank 0) | No | Uniform control of Selmer/Mordell–Weil ranks in a 2-parameter family; descent alone fails under Hypothesis H (M4-H) | 5 (high × none) |
| B2 | For every τ, some factor of the degenerate class cover has rank exactly μ − 1 | Density one heuristically (minimalist conjecture); for every τ unknown, and false on this cover if a parity-blocked τ exists | No | No method: a uniform rank statement in a family (comparable to uniform boundedness of ranks) | 6 (unknown × none) |
| B5 | Bombieri–Lang for Ṽ | Conjectured (announced, unverified proofs) | No | — and insufficient: gives finiteness, not non-existence | 7 |

**Is every surviving chain of Bombieri–Lang strength?** Not literally: chain (A) needs B2 and B4, which are uniform
rank statements, not non-density statements. But they are equally out of reach with present methods; no chain avoids
a statement of that difficulty. The honest summary: the problem has been pushed down to "ranks of explicit elliptic
curves over one- and two-parameter families", and the most tractable next step (B1) shrinks the bad set rather than
emptying it.

## 4. The experiment and its result

**Question tested.** Can the rank-2 wall of the degenerate class be bypassed fibre by fibre by another elliptic factor
of the class cover (the brief's "other corner pair" suggestion, generalized)? Kill test: a fibre where every factor has
rank ≥ its ℚ-multiplicity.

**Method.** `F~` = the curve over ℚ(i) whose points are the W-points of the degenerate class (square roots of all eight
corner forms, `X = (V/U)²`); genus 769 = 510 hyperelliptic pieces. Multiplicities by Frobenius char polys at 16–20 split
places, per-piece minimum (`mult.py`); ℚ-models by j-invariant and trace matching (`qmodels.py`, `ranks.py`); ℚ-
multiplicities from the action of the real structure (`m6split.py`, `m4bsplit.py`, `splits.py`); ranks by PARI
`ellrank` (effort 1, effort 5 on undecided cases); root numbers by `ellrootno`.

**Results** (all computed, tier D):
- Multiplicity spectrum over ℚ(i): 93 classes ×2, 5 classes ×4, 1 class ×6, on 2+i, 3+2i, 5+2i. `E_n` has multiplicity
  exactly 2 (so there is **no third map to E_n** on this cover: the "third map" idea is dead here).
- All high-multiplicity factors and both CM factors have rational j; their ℚ-multiplicities: `E_n` 2, `E_e0` 2,
  M4a/M4c/M4d/M4e 2 on each of two twists, M6 4 and 2, M4b 4 and 0.
- r ≤ 26 (143 fibres, all primitive τ): 141 with a factor of proved rank below its multiplicity; 2 undecided; 0 blocked.
  87 fibres have `rank E_n ≥ 2`; 85 of these have another factor available, 37 through `E_e0`.
- Forced rank: never below μ − 1 in 1,859 factor-twists (lower bound reached in most).
- Multiplicity-1 twists (36 per fibre): proved rank 0 on at least one twist on 141 of 143 fibres (r ≤ 26); the
  number per fibre ranges from 0 to over 10. Larger fibres 51+14i, 53+20i, 57+8i, 59+44i: 1, 7, 1, 4 such twists; all
  four have a route.
- Root-number census r ≤ 60: 737 fibres (all primitive τ with r ≤ 60): no parity-blocked fibre; the fewest odd factor-twists on a fibre is 1 (7 fibres), and all 7 have a rank-0 multiplicity-1 twist (1 to 7 of 36), so all 7 have a route; both CM curves have even parity on 154/737 (20.9%)
- Near-blocked fibres (one odd factor-twist): 27+10i (M6, dominant twist, rank 3 = μ − 1, proved), 30+7i (M6, rank 3),
  37+2i (M4a, rank 1): all available.

## 5. Recommendation

Attack **B1 (Theorem 108-f)** next: it is the only bridge that is both believed and within reach of methods already
in the repository, and it turns the uniform degenerate-class theorem from "rank E_n = 1" into "rank E_n = 1 or
rank E_e0 = 1". Falsify it fast by (i) a longer real-point search on the f = 1 curve on rank-1 `E_e0` fibres (any
non-degenerate real point kills the box form); (ii) redoing the exact 16-candidate box over ℚ(t) for the rotated curve
first, before any archimedean work (a non-degenerate real candidate kills it). In parallel, the cheap kill test for B2
on this cover is a larger root-number census: one parity-blocked τ would show that the class cover cannot close the
degenerate class there and that the next cover (2-coverings of `F~`) must be tested for the same zero-slack law.

## 6. Files (all in `<workspace>/next/backwards/`; `python3 -I`; PARI via cypari2, sympy)

| File | What |
|---|---|
| `forms.py` | sympy: the eight corner forms as linear functions of X; the pairs with no X-term (j = 1728 pieces) |
| `mult.py` | multiplicity spectrum of Jac(F~) over ℚ(i) (Frobenius char polys, per-piece minimum); outputs `spec_2_1.*`, `spec_3_2.*`, `spec_5_2.*`, `spec_23_4.*` |
| `qmodels.py`, `ranks.py` | pieces over ℚ(i), Jacobians, rational j, ℚ-twist by trace matching, `ellrank` / `ellrootno` of both twists |
| `batch.py` → `batch_r26.jsonl`; `summ.py`, `summ2.py` | ranks of the high-multiplicity factors on all 143 fibres r ≤ 26; availability with the ℚ-multiplicities |
| `m6split.py`, `m4bsplit.py`, `splits.py` → `splits_r26.jsonl` | ℚ-multiplicity splits of M6 (4, 2) and M4b (4, 0) |
| `allfac.py`, `allfac_batch.py` → `allfac_r26.jsonl`; `summ3.py` | the 36 multiplicity-1 twists; combined availability |
| `redo.py`, `bigcheck.py` | higher-effort ranks on undecided fibres; four larger fibres |
| `parity.py`; `rootbatch.py` → `roots_r60.jsonl`; `parsumm.py` | root numbers of `E_n`, `E_e0` (closed forms) and of the 13 factor-twists to r ≤ 60 |
| `rootbatch2.py` | the same for the second degenerate class (not run as a batch: same twists on five fibres) |
| `realf.py`, `boxf.py`, `ef_rank1_en_rank2.txt` | falsifier (i) for B1: real points of class f = 1 in a box; the small α-box over ℚ(i) |

Caveats on the computations: `ellrank` upper bounds are 2-descent bounds (rigorous modulo PARI); lower bounds are
points found; multiplicities over ℚ(i) are upper bounds per piece from 16–20 places plus equal traces of the genus-1
members (lower bounds), and the ℚ-twist identifications rest on traces at about 70 primes (Faltings' isogeny theorem
makes this a certainty only with an explicit bound on the number of primes, not computed); the Demjanenko–Manin
closures are "applicable", their height bounds were not computed and no search was run.
## Log
- 03:32 start. Hard stop 07:00.
- 03:35-03:45 Structure (sympy, `next/backwards/forms.py`): with U = sigma, V = conj(sigma), X = (V/U)^2, all eight
  Gaussian corner forms Z1..Z4, conj(Z1)..conj(Z4) are LINEAR in X. Pairs whose product has no X-term (j = 1728 pieces):
  Z1Z2 (Theorem 1(d)'s D: s1^2U^4 - s2^2V^4) and its conjugate, and the MIXED pairs Z3*conj(Z4) = (b^2U^4 + a^2V^4)/2 and
  Z4*conj(Z3) (a = s1+s2, b = s1-s2). The mixed pair gives a second congruent-number curve E_core(f*ab) attached to the
  class f (for the degenerate class f = 1: E_e0, e0 = core(ab)); not found in the repository by grep (qiq's E_34 is
  Z3*Z4, a different, non-CM curve).
- 03:47 `mult.py`: multiplicity spectrum over Q(i) of Jac(F~), F~ = the curve over Q(i) whose points are the W-points
  of one class (the (Z/2)^9 cover of P^1_X by sqrt X and the eight sqrt(L_k/d_k); genus 769 = 510 hyperelliptic pieces),
  by Frobenius char polys at 16 split places, per-piece minimum (an upper bound per piece). tau = 2+i, degenerate class:
  E_n (pieces X*Z1Z2, X*conj Z1Z2) has multiplicity EXACTLY 2 -> no third map to E_n on F~ (kill test for the
  "third map" bridge on this cover; multiplicity can only drop under generisation). But F~ has elliptic factors of
  multiplicity 4 (five classes, e.g. qiq's E'_1234 = Z1Z2Z3Z4 appears 4 times) and 6 (one class, Z1Z2Z3conj(Z3)).
  Demjanenko-Manin with m independent maps needs rank < m: a factor of multiplicity 6 (End = Z) closes the class
  whenever its rank over Q(i) is <= 5. Next: ranks of these factors on rank-2 fibres.
- 03:48-03:53 Q-models (`qmodels.py`, `ranks.py`): all six high-multiplicity classes and both j = 1728 classes have
  rational j; their Q-forms found by trace matching at 70 split primes; over Q each conjugate pair of pieces gives one
  copy of E0^(d) and one of E0^(-d) (Res of a base change), so M4a, M4c, M4d, M4e have Q-multiplicity 2 on each twist,
  E_n and E_e0 Q-multiplicity 2 (E_N^(-1) = E_N), M6 2+a and 2+b (a+b = 2, split not determined). Demjanenko-Manin over Q
  closes the class as soon as one of these Q-curves has rank <= 1 (rank < multiplicity), given independence of the maps
  (distinct isotypic pieces) -- per fibre, effective, not yet uniform.
  tau = 3+2i (an E_n rank-2 fibre of push4): E_n rank 2 (n = 1785), but E_e0 = E_119 rank 1, M4a both twists rank 1,
  M4c one twist rank 1, M4b (a quotient of F_tau itself) one twist rank 0.
- 03:54 Root numbers (`parity.py`, r <= 80, 1314 fibres): e0 = core(ab) is 1 or 7 mod 8, so w(E_e0) = sign(ab) =
  sign(Re tau^4); w(E_n) and w(E_e0) look independent: both +1 on 272/1314 = 20.7%.
- 03:57 Batch (`batch.py`, r <= 26, running): first 52 fibres: E_e0 has rank >= 1 on all 52 (the degenerate point is a
  point of infinite order there, as on E_n); 49/52 have a factor with proved rank <= 1, 3 undecided, 0 blocked;
  of the 29 fibres with rank E_n >= 2, 26 have another factor of rank <= 1 (14 through E_e0).
- 04:00 Batch r <= 26 done (143 fibres, all primitive tau, degenerate class). Q-multiplicities fixed per fibre:
  M4b's four pieces are the Q-quotients y^2 = Cj*Ck (j = 1,2; k = 3,4) of F_tau itself, all isogenous over Q to ONE twist
  (d = 2), so M4b is multiplicity (4, 0) -- the repository's four-point argument (FOUR_POINTS.md) in this notation;
  M6 is (4, 2): its two c-fixed pieces are the Q-quotients y^2 = Wt*C1*C3*C4, Wt*C2*C3*C4 (genus 3) and both carry the
  same twist (`m6split.py`, `m4bsplit.py`, `splits.py`). With these multiplicities (`summ2.py`): **141 of 143 fibres
  have a factor with PROVED rank (PARI ellrank upper bound) below its Q-multiplicity**, 2 undecided (17+2i, 23+4i:
  Selmer bounds exceed lower bounds), 0 blocked. Of the 87 fibres with rank E_n >= 2, 85 have such a factor; 37 through
  E_e0 alone. E_n or E_e0 suffices on 91/143; the rest need the non-CM factors (M4a, M4c, M4d, M4e, M6, M4b).
- 04:05 **Observed law (computed, 1,859 factor-twists, never violated): every factor of Q-multiplicity mu has rank >=
  mu - 1** (the degenerate points supply mu - 1 independent points; never hi < mu - 1). So on the degenerate class every
  Demjanenko-Manin route over this cover has ZERO slack: factor E works iff rank E = mu_E - 1 exactly. All mu here are
  even, so a factor can work only if its root number is -1; by the p-parity theorem (Dokchitser-Dokchitser), on a fibre
  where all thirteen factor-twists have root number +1 no descent can ever prove a DM route on this cover
  ("parity-blocked"). Root-number census running (`rootbatch.py`, r <= 60).
- 04:08 Second degenerate class kappa0' (sigma = 1 +- i, X = -1; L_k(-1)/L_k(1) are not squares, so it is a different
  full class with the same e and f): its factors have the same Q-twists as kappa0 on 3+2i, 7+2i, 12+1i, 5+4i, 9+4i.
- 04:09 Near-blocked fibres (one odd factor-twist each): 27+10i M6 dominant twist rank 3 (= mu - 1, proved), 30+7i
  M6 rank 3, 37+2i M4a twist rank 1: all available.
- 04:10 Proved (elementary): P0 = (b^2/2, b^2 N/2) lies on y^2 = x^3 + (ab/2)^2 x (2-isogenous to E_e0) and is never
  torsion (torsion of y^2 = x^3 + Dx over Q is {O, (0,0)} unless D = 4 or -D a square), so rank E_e0(Q) >= 1 on every
  fibre; PARI: non-torsion on 5 fibres, w(E_e0) = sign(ab) on 383/383 fibres (proof: ab = s1^2 - s2^2 = 1 mod 8).
- 04:12 Falsifier (i) for B1: real points of class f = 1 (sigma in Z[i] with Z3*conj(Z4) a square in Z[i]),
  |Re sigma|, |Im sigma| <= 700, on 12 fibres with rank E_e0 = 1 and rank E_n >= 2: only the degenerate points.
  Box test over Q(i) (`boxf.py`) on 6 of them: R = aG + b[i]G + T, |a|, |b| <= 6, T in E'[2]: the real ones are exactly
  a + bi in {+-1, +-i}, T = O (the degenerate points; G = +-P0 generates E'(Q) there).
- 04:15 Rank-0 factors of Q-multiplicity 1 (`allfac.py`): the 18 multiplicity-2 classes over Q(i) with rational j
  whose two pieces are a conjugate pair give 36 Q-twists of multiplicity 1; a twist of rank 0 closes the class per fibre
  (C(Q) lies over the finite group E(Q)). Proved rank 0 on 6, 5, 8, 9 of the 36 twists on 3+2i, 23+4i, 2+i, 5+2i
  (23+4i was undecided above). Consistent with the zero-slack law (mu - 1 = 0). Batch over r <= 26 running.
- 04:18 Multiplicity spectrum on 23+4i identical: (2: 93, 4: 5, 6: 1).
- 04:24 Larger fibres (`bigcheck.py`): 51+14i, 53+20i, 57+8i, 59+44i all have a route (three with both CM curves of
  rank 2; there via M4a/M4e rank 1 or rank-0 multiplicity-1 twists: 1, 7, 1, 4 of 36).
- 04:30 Rank-0 batch done (`allfac_batch.py`, r <= 26): a rank-0 multiplicity-1 twist on 141/143 fibres (none on
  23+20i, 25+24i, which have high-multiplicity routes); the two fibres undecided above (17+2i, 23+4i) have 8 and 5.
  **Union: 143/143 fibres with r <= 26 have a per-fibre closure route for the degenerate class on the class cover.**
- 04:36 Root-number census done (737 fibres = all primitive tau with r <= 60): no parity-blocked fibre (13 factor-twists
  of multiplicity >= 2); fewest odd factor-twists 1, on 7 fibres (27+10i, 30+7i, 37+2i, 49+16i, 50+1i, 51+8i,
  53+20i); all 7 have rank-0 multiplicity-1 twists (5, 5, 5, 1, 4, 4, 7 of 36), so all have a route. Both CM curves
  even on 154/737 = 20.9%.
- 04:40 Report assembled. Machine idle; nothing left running.
