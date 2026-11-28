Written by an AI model, not read by a person.

# Exploration 5: the pairing as Hilbert symbols in Q(sqrt d) (an intermediate identity; the Redei form is not derived), and follow-ups (2026-11-27), corrected after reviews z14 and z16

Tier D. Corrected copy of `../explore5/EXPLORATION_5_2026-11-27.md`. Section 1 was reviewed by the AI reviewer z14
(`reviews/review_z14.md`), sections 2 and 3 by z16 (`reviews/review_z16.md`); section 4 was not reviewed by z14 to
z16. Not read by a person. "Proved" below means: derived step by step, given Cassels' theorem; for Theorem B the
derivation was checked line by line by z14. No counts change. Nothing was published. Every change is listed in
`CHANGES.md` and marked "[z14]" or "[z16]" here.

## 1. Theorem B: classes with first component 1 on any curve with full 2-torsion

Setting. `E: y² = (x − e1)(x − e2)(x − e3)` over `ℚ`. `a = (1, d, d)` and `b = (1, β, β)` in Sel², `d` not a square,
`K = ℚ(√d)`. The 2-covering of `a` is `u1² = x − e1`, `d·u2² = x − e2`, `d·u3² = x − e3`. Put

    z2 = u1 + √d·u3   (norm c2 = e3 − e1),      z3 = u1 + √d·u2   (norm c3 = e2 − e1),      γ = z2·z3.

**Theorem B (given Cassels' theorem).** Suppose `β = N_{K/ℚ}(π)` for some `π` in `K` (that is, `x² − d·y² = β·z²` has a
rational point). Then

    ⟨a, b⟩ = ∏_w (γ_w, π)_{K_w}        (product over all places w of K, Hilbert symbols of K),

where for `w | v` the element `γ_w` is the value of `γ` at any point of the covering over `ℚ_v`.

**Proof.** Cassels: `⟨a, b⟩ = ∏_v (L2(P_v)·L3(P_v), β)_v`, where `L2`, `L3` are tangent forms, at rational points, of the
conics `u1² − d·u3² = c2` and `u1² − d·u2² = c3` (the conic that omits `u_j` goes with `b_j`; `b_1 = 1` drops out).
Write a rational point of the conic `k` as `q_k` in `K`, `N(q_k) = c_k`.

Step 1 (tangent form = norm of a difference). `L_k(P) = −N(z_k − q_k)/2` (identity on the conic; `tangent_norm.py`).
With `ε_k = z_k/q_k` (norm 1) and `ε_k = η̄_k/η_k` (Hilbert 90 in `K ⊗ ℚ_v`; `η_k` is unique up to `ℚ_v^×`),
`N(ε − 1) = −4d·y²/N(η)` for `η = x + y√d`. So `L_k(P_v) = 2·c_k·d·N(η_k)` up to squares of `ℚ_v`.

Step 2 (down to up). For `η` in `(K ⊗ ℚ_v)^×` and `β = π·π̄`:
`(N η, β)_v = ∏_{w|v} (η, β)_w = ∏_{w|v} (η, π)_w (η, π̄)_w = ∏_{w|v} (η, π)_w (η̄, π)_w = ∏_{w|v} (η·η̄, π)_w = ∏_{w|v} (ε, π)_w`,
using: `(N η, β)_v = ∏_{w|v} (η, β)_w` for `β` in `ℚ_v`; conjugation permutes the places above `v`; `η·η̄ = ε·η²`.

Step 3. `⟨a, b⟩ = ∏_v (4·c2·c3·d², β)_v · ∏_w (ε_2 ε_3, π)_w = ∏_w (γ_w, π)_w / ∏_w (q_2 q_3, π)_w = ∏_w (γ_w, π)_w`,
by the product formula over `ℚ` (first factor) and over `K` (the global element `q_2 q_3`). ∎

No reciprocity law is used, and the global conic points `q_k` have disappeared: the right side needs only local
points of the covering and one solution of `x² − d·y² = β·z²`. Without the hypothesis on `β` the same proof gives
`⟨a, b⟩ = ∏_v (N(η_{2,v})·N(η_{3,v}), β)_v`, which still needs the `q_k`.

**Towards a Redei symbol (not a derivation).** `N(γ) = c2·c3`. At a place `w` not above 2 or ∞ where `π` is a unit,
`(γ_w, π)_w = (π/w)^{w(γ_w)}`: the residue symbol of `π` at the primes of `K` that divide `γ`. On the mixed curve
`c2·c3 = 4W`, `W = R+·R− = m⁸ + 14m⁴n⁴ + n⁸`: one part of the product is `∏ (π/𝔭)` over primes `𝔭` of `K` above the primes
of odd exponent in `W`, which is the symbol tested in exploration 3 (there on 14,160 and 16,638 pairs, which are
not independent samples; outside the pilot z14 found it equal to the pairing on 863 of 863 soluble pairs).
[z14] **Theorem B is an intermediate identity. The Redei form is not derived until the other factors are
computed**, and they are not:
- `π = (x0 + y0√d)/z0` is not a unit above the primes `l` of `z0` (valuations `±v_l(z0)` at the two primes above
  `l`); there the factor is `(4W/l)^{v_l(z0)}`, and these cancel against the `z0` in `π` at the primes of `W` only
  through Jacobi reciprocity over `ℚ`;
- how `v_p(γ)` splits between the two primes above a prime `p | W` depends on the local point (harmless only
  because `β` is a square modulo `p`);
- so the factors not accounted for are those above 2, ∞, `d`, `β`, the primes of `z0` and the bad primes of `AB`
  (the first version listed only 2, `d`, `β`, ∞).
The first version's sentence "So the Redei form is now derived, not only observed" contradicted its own "Not done"
list and is withdrawn. Status: Theorem B proved given Cassels' formula (a reformulation of that formula, using
only Hilbert reciprocity over `ℚ` and `K`, valid on any curve with full 2-torsion); the Redei form tested.

**Test** (`redei_k.py`; [z14] it compares with the session's general engine, not with `rank_second`, and names
the session's own folders, so it does not run as committed; z14's own test of Theorem B against the repository's
`DFull`: 454 of 454 pairs on 148 curves of 37 ratios, 53 with value −1, 1,852 drawn pairs skipped because `β` is
not a norm; the local factor never changed between two local points): right side computed with PARI's `nfhilbert` at all places above the primes of
`2·d·β·N(π)·∏(e_i − e_j)` and ∞, against the general engine: 784 of 784 pairs agree (507 on `E_mix`, 239 on `E_08`,
31 on `E_LU` at ten ratios, 7 on random curves); 4,200 further pairs were skipped because `β` is not a norm from
`ℚ(√d)` (most) or no local point was found by sampling. A first run showed 2 disagreements; the cause was a sign bug in
my test harness (products of negative classes), not the identity; `redei_dbg2.py` shows the two sides agree place
by place there.

**Not done.**
- [z14] Theorem B covers none of the pilot's kills: every mixed kill line has `a` with first component 2 (6,776 of
  6,776 lines; 1,009 distinct cases), and no point of order 2 moves such a class to first component 1.
- Tuples on the mixed curves have classes `(2, κ·d_j·d_k)`, first component 2, not 1. Pairing such a class against
  `b = (1, β, β)` on the covering of `b` gives, by the same steps, a Theorem-B term (with `K = ℚ(√β)`) times
  `∏_v ((u2 − u3)·N(η_{3,v}), 2)_v`. I have not put this extra factor in closed form.
- The factors of Theorem B at the places above 2, `d`, `β`, ∞, [z14] the primes of `z0` and the bad primes of `AB`
  are not written as explicit symbols for the family.
- Pairs where `β` is not a norm from `ℚ(√d)`.

## 2. The centre form added to the four-class test at the bad primes

Found by a sub-agent (another AI model instance); the self-test and the open-ratio run below are the session's.

[z16] **Leaving `F4` out of stage 2 is by design and documented; it is not a gap that this section discovered.**
The four-class descent (`tuple_descent.magic`) and everything built on it (the 937, the pilot, the pairing notes,
exploration 4) treat the four-form system, and the repository says so: `LAST_PAIR.md` §11 ("`G4` is not used"),
the header of `CoverDescent.lean`, and the LEDGER row "Without the fifth form". **The census does impose `F4`**:
at stage 1 (the 484 residue classes of the five-form test modulo `p`, Lean `G1Full`; `local_all.py`), in
`G1Primes.lean` (every prime `≡ 5 (mod 8)` divides `m² + n²` to an even power, tier A), and in the five-form
Gaussian descent of `GAUSS_DESCENT.md` (`gauss_descent.py`, run with good primes to `m ≤ 5000`, never on the 937).
What this section adds is the centre as a fifth class in the bad-primes-only test.

The repo's tuple test (`tuple_descent.magic`) uses four Gaussian forms: F0, F8, GL, GU. The centre
`F4 = 2(m² + n²)(u² + v²)` is the norm of `γ4 = (1 + i)(m + in)(u + iv)`. A solution needs F4 to be a square as well
(`L + U = 2·F4` does not make it one). Adding `γ4` as a fifth form, with a fifth class `d4` supported on the primes of
`2(m² + n²)` ([z16] the true support is 2 and the primes of odd exponent in `m² + n²`; the larger set is harmless,
and no 5-tuple left uses an even-exponent prime), and running the same code at the same bad primes (`f4_form.py`,
`f4_all.py`):

| | four forms | five forms |
|---|---|---|
| ratios (of the 937) that keep a tuple | 937 | 211 |
| tuples | 6,904 | 1,370 extend to a 5-tuple |
| ratios with a tuple that also survives the six pairings | 5 | 1: (14903,9696) |
| sampled ratios beyond m = 15000 with a tuple (269) | 269 | 46 |
| pairing survivors in that sample | 6 tuples at 3 ratios | 0 |

[z16] **Reframing: for a magic square most of the 937 are already excluded at tier A** (`experiments/referee_z16/z16_summary.py`,
`z16_ghost.py`):

| | ratios | four-form tuples | keep a 5-tuple |
|---|---|---|---|
| all | 937 | 6,904 | 211 ratios; 1,370 tuples extend |
| excluded at tier A | 866 (844 in the 484 residue classes; 318 with a prime `≡ 5 mod 8` to an odd power in `m² + n²`) | | every ratio with a ghost tuple is here |
| with a prime `≡ 5 mod 8` to an odd power | 318 | 1,710 (= 6,904 − 5,194) | 0 (no `ℚ_p` point of the five forms: a tier-A condition found again) |
| without such a prime | 619 | 5,194 | 211 ratios; 1,370 tuples |
| not excluded at tier A | 71 | 688 | 29 ratios; 186 tuples; **no pairing survivor at any of the 71** |

So the effect of the centre that is not already a tier-A statement is 619 → 211 ratios; on the ratios that are
still candidates for a magic square it is 71 → 29, and the pairing already removes every tuple there. All 9 ratios
with a surviving ghost tuple (5 among the 937, the partner (24599,5207), 3 beyond `m = 15000`) are in the 484
classes; 268 of the 269 biased sample ratios are too.

Checks:
- Six degenerate ratios keep exactly their known solutions with five forms (`f4_form.txt`).
- Soundness (`f4_selftest.py`, mine): the repo's own `selftest`, applied to the five forms at seven ratios, finds 0
  failures on 37,974 points with the repo's `Local` and 0 on 27,873 points with `exact_local`. [z16] Rerun:
  identical. It uses only bad primes below 200; z16's own test adds 200 planted degenerate rational points
  (4,688 checks, 0 refused) and 46,255 local points at all bad primes below 10⁷ of nine ratios (0 outside the
  allowed set), and a derivation by hand that the five-form test is sound when the four-form one is.
- At the nine open ratios of the census (`f4_open.py`, mine) the five-form test leaves exactly 2 tuples at each
  (the number of known degenerate solutions there); with four forms it left 4 at (609,200), (809,409), (627,364), (991,263).
  [z16] Confirmed, and the 2 are the degenerate tuples; with good primes the four-form test already leaves exactly
  these (`LAST_PAIR.md` §12), so nothing new is excluded at the open ratios.

Not checked: that the 5-tuple code is complete in the sense the repo requires for a count (only soundness was
tested). [z16] The first version left open "whether the census already imposes F4 elsewhere" and called this "a
free strengthening of stage 2" if not. It does (see the top of this section). As a strengthening of the
bad-primes-only test it is real but small for magic squares (71 → 29). Tier D; no counts change.

[z16] **Withdrawn:** the first version proposed as next step "pair curves `y² = F_j·F4` for (14903,9696) and its
partner (24599,5207), the only ghost ratios left". Both ratios lie in the 484 residue classes (modulo 89, 103 and
151), so no magic square of squares has them (tier A, Lean): for the five-form problem the step has no object. And
`F4` is not part of the four-form problem, so it cannot be added there either. The ghost question is a question
about the four-form system only.

## 3. Ghost tuples: more data, two partial laws (sub-agent; not re-run by me)

- Prediction confirmed: the partner (24599,5207) of (14903,9696) has 8 residual tuples and 2 survivors, both of
  ghost shape. ([z16] The 8 are confirmed; the pairing of these tuples was not recomputed by the reviewer.)
- Beyond m = 15000: three samples, 321 ratios with residual tuples, 1,366 tuples; 6 survivors at 3 new ratios,
  (90384,58537), (126127,16889), (115513,18217); none of another shape. In all: 18 surviving tuples at 9 ratios,
  18 of ghost shape. The biased sample was stopped by hand and its number of ratios tried is only known as "at least 5,892".
  [z16] Confirmed from the data files (16 tuples, 8 of each shape; the partner's 2 are not in a data file). All 9
  ratios are in the 484 residue classes and 5 of them also fail the `5 mod 8` condition, so none of the 18 tuples
  is a candidate for a magic square. The sampler applies only a mod-8 pattern, not the 484 classes.
- Law (a), necessary only: a ghost-shape tuple is residual only if every odd prime of odd exponent in `m² − n²`
  (shape S1) or in `mn` (shape S2) is ±1 mod 8: 333 of 333 and 166 of 166 ratios. [z16] Reproduced exactly (the
  condition also holds, without such a tuple, at 1,554 and 1,392 ratios, so it is not sufficient). The 9,736
  ratios on which it was tested, called "stage-1 ratios" in `ghost/GHOST_NOTE.md` and `law_a.py`, are the
  **class-keeping ratios of the four-form system** (`COMPLETE.md` §7), not the census's stage 1 (the 484 classes).
- Law (b): for `m, n` of opposite parity, `(1, 2mn, 2mn)` is in Sel²(`E_08`) exactly when no prime ≡ 5 mod 8 divides
  `m² − n²`: 1,994 of 1,994. For `m, n` both odd it is never in Sel²: 1,006 of 1,006. [z16] These two totals are
  not in the shipped output and could not be checked; a fresh sample gives 3,000 of 3,000 (2,019 of opposite
  parity, 629 of them in Sel²; 981 both odd, never). **Proved by z16 for `4 | mn` and for `m, n` both odd** (given
  Lemmas 1 and 2 of the pairing note, `../note4/PAIRING_FORMULA_4.md` section 3); for `mn ≡ 2 (mod 4)`, where H2
  fails, tested only (316 of 316).
- Law (c): no law found for when the ghost class is killed on `E_08`; four quartic-residue predicates failed.
  (Not checked by z16.)
- Ranks: at six ghost ratios the ghost class is a torsion class on one of `E_08`, `E_LU` and a non-torsion class in
  the kernel of the pairing on the other. At (3320,2303) and (5623,1017) PARI reports rank [1,1] on that curve.
  At the other four the rank is 0 or 2, not decided. No point of height up to 10⁵ on the ghost coverings.
  (Not checked by z16. At (3320,2303) and (5623,1017) review z15 found a point and showed that the ghost class is
  the class of a rational point. These ranks bear on the four-form system only.)
- Not done: the class map to the genus-3 quotients E1, E2, E3; a 4-descent.

## 4. The (627,364) curve over Q(i): still not decided (sub-agent; not re-run by the session; not reviewed by z14 to z16)

- Model: `Y² = X(X − e2)(X − e3)`, `e2 = 273990441250`, `e3 = −102929464375 + 118967496648i`; torsion Z/4 × Z/2.
- dim Sel² = 4 over `ℚ(i)` (taken from an earlier run's `kdescent.py`, not re-derived).
- Searches: `X = e_j + b_j(U/W)²` for all 16 Selmer elements, `U, W` Gaussian integers with coordinates up to 100:
  only the two points of order 4. On the 2-isogenous curve `E/⟨(e3,0)⟩`, six classes, coordinates up to 280: nothing.
- Limits: the sieve was not tested on a planted non-torsion point, and no height bound for generators was derived.
  So this is "no small point found", not evidence for rank 0. Rank 2 is not proved; the route is not retired.
- Next: reduced 2-covering quartics and 4-coverings over `ℚ(i)`; Simon's `ell.gp` did not run under PARI 2.17.

## 5. Reviewer's eight fixes to the E_08/E_LU note

Done in `PAIRING_FORMULA_3_2026-11-27.md` (bundle `pairct3.tgz`, with `h2_check.py`). The good-prime step now needs no
bound on `p`; the reviewer's H2 counter-example is reproduced (32 of 64 pairs wrong at `E_LU` (725,497)).
Added: review z13's follow-up found in revision 3 one false sentence (the tangent forms under the normalisation of
Fisher–Schaefer–Stoll), a wrong "correction" of an arXiv number, an `h2_check.py` that could not run, and three
findings not applied. Revision 4 (`../note4/PAIRING_FORMULA_4.md`) answers these.

## Files in explore5.tgz

`redei_k.py`, `redei_k.txt`, `redei_dbg2.py`, `tangent_norm.py`; `ghost/` (sub-agent: `GHOST_NOTE.md`, scripts, outputs,
plus my `f4_selftest.py`, `f4_open.py`); `kcurve/` (sub-agent: `KCURVE_NOTE.md`, scripts, logs).

## What was not done (added)

- The Redei form is not derived (section 1); classes with first component 2 and pairs with `β` not a norm are open.
- Law (c), the ranks at the ghost ratios and the pairing at the partner (24599,5207) were not checked by a reviewer.
- Section 4 was not reviewed by z14 to z16.
- Nothing here was recomputed for this corrected copy except what `CHANGES.md` lists; the numbers marked [z14],
  [z16] are the reviewers'.
