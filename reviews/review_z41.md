> Integrator's note (I16a, run 16): scripts and outputs in `experiments/referee_z41/` (`rp/`, the reruns of the authors' scripts, is not committed). Review z47 (run 16) corrects §1's row "Residual 131 → 86": the supports (6,6),(6,−5),(3,−6) and (6,6),(6,−3),(5,−6) have (j, h) = (3,1), (1,3) (open in round 12; in round 13's terms strips of types III and II, closed in round 13b). Text R15 (removing two lines of `residual_k6_l6_round12.txt`) was not applied: rounds 13/13b read that 86-line file; R14 was applied to the code, and the conductor reran `update_residual.py` after the fix: `residual_k6_l6_round12.txt` is byte-identical (86) and `closed_round12.txt` has the true sign patterns (see `update_residual.py`). Paths under `/home/claude/conductor/` are the reviewer's working copies. Written by an AI model, not read by a person.

# z41 report: hostile review of round 12 `seven_cyclotomic/`

Written by an AI model (z41), not read by a person.

Started: Sun Nov 29 01:35:51 UTC 2026

## Progress
- 01:36 read briefs; starting on SEVEN_CYCLO.md.
- 01:50 read SEVEN_CYCLO.md, NOTES.md, ROUND12 notes, cyc7.py, pinch.py, update_residual.py; FC (HC) and round-10 notes.
  Reruns in /home/claude/conductor/z41/rp (copies): lemma_check 0.4 s identical; q2_identity 0.4 s identical;
  pinch_control 38 s, 30/30 (no committed output file).
- 01:50 **FINDING F1 (serious, computational):** `update_residual.normal_form` maps every 2a sign pattern to
  `(1, ea*eb, 1)` (comment: "only e1*e2, |m|, |n| matter for 2a"). That is true for the inequalities, but
  `pinch.analyse` builds the relation polynomial from these eps, so for 2a interior supports the patterns whose
  normalised third sign is -1 were never eliminated: the log shows only eps (1, e, 1) for every 2a case. Symmetry
  check (pi<->pibar, sigma<->sigmabar, line negation, global sign): the orbit of (m, n, e3) at fixed e2 is
  {(m,n,e3), (-m,-n,-e3), (m,-n,e2*e3), (-m,n,-e2*e3)}, so at fixed (m, |n|), m != 0, e3 is NOT free. 8 of the 11
  "pinch" supports are 2a interior and are affected. To be rerun with my own elimination.
- 02:05 own library `z41/z41lib.py` (PARI nffactor over Q(i), real forms F(a,b), relation from the file's lines and
  signs without normal form, pinch elimination eliminating tau first). `z41/check_7CA.py` (0.9 s): 48 binomials
  X^N -+ Y^N (N <= 48), 211 primes p < 3000 (both orientations), 37 primes q < 400: 112 252 factor values, none zero,
  bound |F| <= L p^(d/2)/cont never fails; 38 890 cases with q | B, q not dividing N: exactly one factor divisible,
  with the full valuation, every time; 1 900 cases with q | N and q | B: two or more factors divisible every time
  (so the exclusion q | N in 7C-A (b) is necessary, and the (HC2) fallback is needed). Factor lists for N = 12, 24
  agree with the examples of SEVEN_CYCLO §2 (k = 3: max degree 2; k = 6: max degree 4).
- 02:25 own engine `z41/z41engine.py` (step data from the file's lines and signs; PARI factors; 2-D LP by vertex
  enumeration at 45 digits with margin 1e-30, 0 near-ties; exact integer test of every prime pair in bounded strips):
  without the pinch step, 5 s: removed by round 11: 22; closed 34 = 18 inequalities only + 16 with (HC2) — **the same
  34 supports, with the same kinds, as `closed_round12.txt`**; pattern level 64 + 44, as `update_residual.txt`;
  still open 97 = their 86 + their 11 pinch supports exactly (20 side: 10 + 10).
- 02:27 my pinch (tau eliminated first; relation from the file's own lines/signs) on support (2,4), third line
  (1,-3): both open patterns, including (1,1,-1) that round 12 never eliminated, close: r1 <= 2, r2 <= 4, 6 systems,
  as theirs. All 11 supports running in background (pinch_all.txt).
- 02:00 F1 made concrete: `z41/normal_form_check.py` (< 1 s): over the 53 2a-interior supports x 4 patterns, the
  corrected normal form (below) equals the file's relation up to sign in 636/636 evaluations; round 12's
  `(1, ea*eb, 1)` equals it in 106 patterns and differs in 106 (exactly those with corrected third sign -1).
  Corrected code for `update_residual.normal_form`, 2a branch:
      sg = {a: ea, b: eb}; e_up, e_dn = sg[(k, l)], sg[(k, -l)]; m, n = c
      if n >= 0: return '2a', (m, n), (1, e_up*e_dn, e_up*ec)
      return '2a', (m, -n), (1, e_up*e_dn, e_dn*ec)
- 02:00 pinch_all so far (my code, correct signs): supports 0-4 closed in every open pattern; (3,3) 2b ~65 s/pattern.
- 02:10 my pinch, tau eliminated (independent of round 12's rho elimination), supports 0-5 of the 11:
  (2,4) int, (2,5) int, (3,3) 2b, (3,4) int, (3,5) 2b, (4,2) int: every open sign pattern closed (no admissible
  rational point, no vanishing resultant), including the six 2a patterns with third sign -1 that round 12 did not
  eliminate. Dependencies per my engine: (2,5), (3,3), (3,5) also need (HC2) for a prime 5 dividing an index
  (`C2(exc)`); the others inequalities + pinch only. Tau-elimination is slow for deg F1 = 8 (486 s for one
  (4,3) pattern), so supports 6-10 are rerun with the smaller Sylvester matrix ("adaptive"; still my code).
- 02:29 adaptive run, supports 6-9: (4,3) int, (4,4) int (2,-3), (4,4) int (3,-2), (5,2) int: every open pattern
  closed, including the eight with third sign -1; (5,2) also needs (HC2) for p = 5 (5 | 4k = 20). (5,3) running.
  Also: `z41/factor_table_check.py`: round 12's (degree, L) table = PARI nffactor's for all 48 binomials N <= 48.
  All 44 "NOT COMPUTED (cap)" lines of closed_round12.txt have k + l > 8 (21 supports); none is a cofactor or
  system cap. A cofactor bound above 40 would leave a pattern open with no log line (pinch.analyse falls through).
- 02:37 (5,3) 2b stopped after one pinched pair (427 s per pair with deg 8 x 4, about 1 h for the support): not
  rerun by z41; F1 does not touch 2b (its normal form is right), so round 12's elimination stands for it, unchecked.
- 02:37 `z41/planted.py` (72 s): 10 planted solutions (supports (2,4), (4,2), (3,4), (4,3) interior, (3,3) 2b;
  four of them in 2a patterns with third sign -1), all recovered by my elimination; R(tau,rho) a^{4k} c^{4l} = the
  integer relation in 10/10.
- 02:40 `z41/open_reasons.py`, `open_jh.py`: open patterns of supports full at neither prime: 132 cone only,
  12 cone + pinched, 76 pinched only, 4 "bounded" (a bounded region with prime pairs: (5,6),(5,-4),(4,-6) and its
  mirror; the pairs (29,13), (37,17) have 29^5, 37^5 < 10^9, so (HC2) closes these four patterns; the supports stay
  open through their cone patterns). (j, h) of the open patterns: (1,1) 104, (1,2) 38, (2,1) 38, (2,2) 4, (1,3) 4,
  (3,1) 4: so SEVEN_CYCLO §5 "j, h in {1, 2} for k, l <= 6" is wrong (the (1,3)/(3,1) ones are the 4 "bounded").
- 02:45 **FINDING F2 (improvement):** two supports with k + l = 8, (3,-5),(3,5),(2,-4) and (5,-3),(5,3),(4,-2)
  (2a interior), are open in round 12 only because a cofactor bound (44) exceeds the cap 40 (`cof_bound` returns
  None; `analyse` returns 'open' with no log line). My elimination (65 systems per pair): (3,5) closed in both open
  patterns (with (HC2) for p = 5 | 20). (5,3) running.
- 03:05 F2 confirmed: (5,-3),(5,3),(4,-2) closes in both open patterns too (65 systems per pinched pair; 677 s and
  566 s; (HC2) for q = 5 | 20). With F2 the residual list is **84**, not 86 (k + l = 8: 8, not 10; interior 25).
- 03:12 CI reference outputs generated in `z41/ci/` (final code; PARI's allocatemem message silenced; no timing or
  library order on stdout); engine rerun byte-identical; landscape.py 12 rerun: 68 s, identical to landscape_12.txt.

## Review (z41)

Written by an AI model (z41), not read by a person. Scripts and outputs: `/home/claude/conductor/z41/` (to go to
`experiments/referee_z41/`). Copies of the round-10/11/12 folders were run there; nothing in int16 was edited.

### 1. Claims restated, verdicts

Setting: `p ≠ q` primes `≡ 1 (mod 4)`, `π | p`, `σ | q`; a configuration with centre root `p^k q^l` is three distinct
lines `(m, n)` (`(m, n) ~ (−m, −n)`), `|m| ≤ k`, `|n| ≤ l`, with non-zero deviations
`x(m,n) = p^{2(k−|m|)} q^{2(l−|n|)} Im(π^{(4m)} σ^{(4n)})` and `Σ ε_x x_x = 0`; primitive: `max|m| = k`, `max|n| = l`.

| claim | verdict |
|---|---|
| **7C-T.** Under these hypotheses ≥ 2 lines have `|n| = l` and ≥ 2 have `|m| = k` (HC Lemma 1 at each prime: `v_q(x) = 2(l−|n|)` for `n ≠ 0`, `≥ 2l` for `n = 0`; the least valuation occurs twice); lines full at both are among `(k,l), (k,−l)`; so all three full at both is impossible and the four rows of the §1 table are exhaustive (cases `|A|, |B| ∈ {2,3}`, `|A∩B| ∈ {1,2}`). | **holds.** Attacks: `k = l` nothing special; `p = q` excluded; a prime 2 or `≡ 3 (4)` is divided out first (HC §1); imprimitive → smaller exponents (Hg5, prime powers); 2b with `n₂ = 0` or `m₃ = 0`: valuation `≥ 2l` (resp. `≥ 2k`), the step with `h = l` (`j = k`) is still sound; equal deviations excluded by distinct lines. It is S2's 2a/2b classification plus pigeonhole: "no Step A at both primes" is a reformulation, not a new restriction. Gap: hypotheses not stated in §1 (text R1 below). |
| **7C-A.** `B = Xⁿ − sYⁿ` (`n` even), `B = ∏Ψ_i` over `ℚ(i)`: (a) `Ψ_i(π,π̄) = u(1+i)^e F_i`, `F_i ∈ ℤ∖0`, `|F_i| ≤ L(Ψ_i)p^{deg/2}`; (b) `q ∤ n`, `σ̄^{2h} | B(π,π̄)` ⇒ `q^{2h} | F_i` for exactly one `i`; (c) Lemma HgA for every odd `q`. | **holds.** (a): `conj Ψ = cΨ`, `c = ∏(−ζ̄) ∈ {±1, ±i}` fixed by the factor; re-derived. (b): distinct factors of `Tⁿ − s` are coprime mod `q ∤ 2n`; `Ψ(π,π̄)` is prime to `π`. Degree/L table = PARI `nffactor` for all 48 binomials `N ≤ 48` (`factor_table_check.py`); k = 3: max degree 2 (factors `a, b, a ± b, a² − 3b², 3a² − b², a² ± 4ab + b²`), k = 6: 4. Fresh check (`check_7CA.py`, 211 primes p < 3000, 37 primes q < 400): 38 890 cases `q ∤ N`: exactly one factor, with the full valuation; 1 900 cases `q | N`: ≥ 2 factors every time, so the exclusion is necessary and the (HC2) fallback (`r | n`, `r^l ≤ 10⁹`; for `k, l ≤ 6` `r ∈ {5, 13, 17}`, `17⁶ < 10⁹`) is needed. `lemma_check.py` rerun: identical (0.4 s). |
| **7C-P.** Full at neither prime, factors `F₁ | q^{2h}`, `F₂ | p^{2j}`, `d₁d₂ = 16jh`, cofactor bounds `R₁, R₂` from the inequalities ⇒ `R(τ,ρ) = 0`, `f₁^{4j}f₂^{d₁} = ±r₁^{4j}r₂^{d₁}(1+ρ²)^{8jh}(1+τ²)^{2jd₁}`; no admissible rational point for all `r ≤ R`, signs ⇒ no solution. | **method holds; computation failed as run, now repaired.** Re-derived before reading `pinch.py` (λ, μ cancel exactly; joint bound `r₁^{4j}r₂^{d₁} ≤ L₁^{4j}L₂^{d₁}` needs no other inequality). Cofactor bounds use only `p, q ≥ 5`: no hidden size assumption. But (b) is used, so a prime `≡ 1 (4)` dividing an index is a sub-case closed by (HC2): 5 of the 11 supports ((2,5), (3,3) 2b, (3,5) 2b, (5,2), (5,3) 2b) depend on (HC2) there. **F1:** `update_residual.normal_form` sends every 2a pattern to `(1, e_a e_b, 1)`; right for the inequalities, wrong for the relation: 106 of the 212 (2a-interior support, pattern) pairs get the wrong relation (`normal_form_check.py`), and **10 sign patterns labelled `7C-pinch` or `7C-C2+pinch` in 8 supports were never eliminated** (the log has only third sign +1): (2,4),(1,−3) `(1,1,−1)`; (2,5),(1,−4) `(1,1,−1)`; (3,4),(2,−3) `(1,±1,−1)`; (4,2),(3,−1) `(1,−1,−1)`; (4,3),(3,−2) `(1,±1,−1)`; (4,4),(2,−3) `(1,1,−1)`; (4,4),(3,−2) `(1,−1,−1)`; (5,2),(4,−1) `(1,−1,−1)`. `pinch_control.py` calls `case_data` directly, so it could not see this. My elimination (relation built from the file's own lines and signs; τ eliminated, or the smaller Sylvester matrix for supports 6–9): **all open patterns of 10 of the 11 supports close** (no admissible point, no vanishing resultant; the numbers of systems per pair equal round 12's in every case compared: 6, 7, 24, 6, 16, 24; mine are 65 for F2, from `R ≤ 45` with my margin); (5,3) 2b not rerun (≈ 1 h; 2b normal form is right, so round 12's run stands, unchecked by me). Planted: 10/10 recovered (`planted.py`), 30/30 for theirs. Caps: all 44 "NOT COMPUTED" lines have `k + l > 8` (21 supports); a cofactor bound > 40 returns `open` **silently**. **F2:** that happens for exactly two supports, (3,−5),(3,5),(2,−4) and (5,−3),(5,3),(4,−2) (`R₂` or `R₁` = 44): both close with my elimination (65 systems per pair; (HC2) for 5 \| 20). |
| **Residual 131 → 86 (20 side, 27 interior, 39 2b), closures 18 / 16 / 11.** | **holds; improvable to 84.** `z41engine.py` (own step data from the file's lines, own factors, 45-digit vertex LP with margin, 0 near-ties, exact test of every prime pair in bounded strips), 6 s: round 11 removes 22 (= z38's (5,4)/(6,5) rule); closed 34 = 18 + 16, **the same supports and kinds** as `closed_round12.txt`; 97 open = the 86 + the 11 pinch supports exactly. With the pinch: 86; per `k + l`: 2, 6, 10, 20, 21, 16, 11. Pattern level 64 / 44 / 16 + 12 reproduced (64 = 32 + 32 box). Counts are per σ ↔ σ̄ class (prime exchange pairs them again). With F2: **84** (interior 25; `k + l = 8`: 8). Four patterns of (5,6),(5,−4),(4,−6) and mirror are "bounded" (prime pairs (29,13), (37,17) only; 29⁵, 37⁵ < 10⁹, so (HC2) closes them; supports stay open by other patterns). §5's "j, h ∈ {1, 2}" fails: (6,6),(6,−5),(3,−6) and (6,6),(6,−3),(5,−6) are open cones with (j, h) = (3,1), (1,3). |
| **Corollary** (no `p²q⁴`, `p⁴q²`, `p³q³`; `p⁵q` one open support) | **holds as a computed statement (tier D), conditional; it was not supported as delivered** (F1 hit (2,4),(1,−3) pattern (1,1,−1) and (4,2),(3,−1) pattern (1,−1,−1); my rerun closes both). Uses: S1, S2 (tier C) for reduction and shapes; Hg5 (tier C) for imprimitive cases; round-10 residual table (HgA, HgB, HgSide: tier C; list tier D, reproduced by z38); HgCyc/HgCyc1 (tier C, z38) for (1,5),(1,−3); (2,4),(2,−3); (4,2),(3,−2); (5,1),(3,−1); Theorem HC (tier C, z37) for 7C-B; 7C-A (this review); **(HC2) (tier D; sweeps not rerun by any reviewer)** for the 2b supports (2,4),(2,−3),(1,−4) and (4,2),(4,−1),(3,−2) (every pattern) and for `p = 5` or `q = 5` in (3,3),(3,−2),(2,−3); 7C-P eliminations (PARI) for (2,4),(1,−3), (4,2),(3,−1), (3,3) 2b; inequalities + exact prime box for (3,3),(2,−2). Not a theorem at tier C: "computed, given (HC2) and PARI". `p⁵q`: (5,±1),(4,−1), patterns `(1,−1,±1)` (μ = ±3), and its mirror for `pq⁵`. |
| **7C-Q2** and "a sieve cannot work" | **holds, one gap.** The identity is exact for all `k, m, a, b`: `z^gT(z) + ab(z^{2g} + az^g + 1) = b(z^g + a)·T*(z)` (by hand; the 144 checks are instances; rerun identical). `T*(z) ≡ 0 (mod σ^{4l})`, `D = Φ₃` or `Φ₆` at `(π^{2j}, π̄^{2j})`, the fourth-power condition: re-derived. Gap: `T(i) = 3` for `a = −1, b = 1` needs `k + m` odd (true for the residual `m = k − 1`). "Factor about 4" is heuristic; "cannot prove" is a correct remark (π = 1, π = 1 + i solve the equation without primality), not a theorem. |
| **§8 prior art** | **accurate for what it searched, one omission.** Rechecked at d35c18f (z35's clone): no "cyclotomic", "Phi_", "zero-dimensional" in `research/prime-support/*.md`; "resultant" occurs once (`dominant-identity-scan.md`, for the sums `H`), not reported; §9 of `two-block-exponent-one.md` has the `r ± s` factorisation. For z44 (not a search, a grep of the same clone): `research/coupled-p2qr-scan/coupled-curves.md`, outside the folder searched, uses a resultant elimination for another problem. |

### 2. Exact replacement text

R1. SEVEN_CYCLO.md §1, first sentence → "Let `p ≠ q` be primes `≡ 1 (mod 4)` and let a configuration with centre root
`p^k q^l` be three distinct lines with non-zero deviations, primitive at both primes (`max |m| = k`, `max |n| = l`;
otherwise divide by `p²` or `q²`, HC §1; a prime 2 or `≡ 3 (mod 4)` is divided out first). By Lemma 1 of HC (applied
to `q` with cofactor `p^k`, and to `p` with cofactor `q^l`) it has at least two lines full at `q` and at least two
full at `p`."
R2. Line 3 title and throughout: "Theorem FC" → "Theorem HC", "(C2)" → "(HC2)", "Theorem C of `../hourglass_long_shots/`"
→ "Theorem HgCyc of `../hourglass_long_shots/`" (renames of reviews z37, z38; program labels `C2` unchanged).
R3. Line 5 → "Research session, 28 November 2026 (round 12). Read by no person. Reviewed by a separate hostile AI agent
(z41, run 16): 7C-T, 7C-A, 7C-B and the reduction of 7C-P hold (tier C); counts and eliminations are computed
(tier D) and were reproduced with independent code after two fixes (F1, F2 of `reviews/review_z41.md`)."
R4. §0 item 3, "This closes boundary cases (`8jh = kl` in round-10 terms) for **all** primes, without any search." →
"This closes boundary cases (`8jh = kl` in round-10 terms) for all primes not dividing the indices `n_q`, `n_p`,
without any search; a prime `≡ 1 (mod 4)` dividing an index (5, 13 or 17 when `k, l ≤ 6`) is left to the sweep (HC2)."
R5. §0 item 4, from "153 supports in round 10" to "11 by 7C-P." → "153 supports in round 10 → 131 after round 11 →
**84 now** (20 side, 25 interior, 39 of shape 2b). Of the 47 closed here: 18 by the inequalities alone (no relation
evaluated), 16 by the inequalities plus the sweep (HC2), 13 by 7C-P (of these, (2,5), (3,3), (3,5) 2b, (5,2), (5,3)
2b, and the two supports (3,−5),(3,5),(2,−4) and (5,−3),(5,3),(4,−2) also use (HC2) for a prime 5 dividing an
index). Round 12's run gave 86: it eliminated the 2a supports only with third sign `+1` (`update_residual.normal_form`),
and it left the last two supports open because a cofactor bound (44) exceeded its cap of 40; review z41 eliminated
all of these with independent code (no admissible rational point)."
R6. §0 item 4, bold sentence → "**For `k + l = 6` only the two side supports with twist ±3 remain (`(5,1), (5,−1),
(4,±1)` and its mirror): so, given rounds 10–11, Theorem HC, the sweep (HC2) and the exact eliminations of §4 (PARI),
there is no configuration with centre root `p²q⁴`, `p⁴q²` or `p³q³`, for any distinct primes (computed, tier D; (HC2)
is used for the 2b supports `(2,4),(2,−3),(1,−4)`, `(4,2),(4,−1),(3,−2)` and for `p = 5` or `q = 5` in
`(3,3),(3,−2),(2,−3)`); `p⁵q` and `pq⁵` have one open support each.**"
R7. §0 item 4, "44 pinched alternatives with `k + l > 8` or too many systems were not computed (cap) and stay open." →
"44 sign patterns (21 supports, all with `k + l > 8`) met a pinched alternative that was not computed (cap) and stay open."
R8. §4, after "(If a resultant vanished identically the case is reported undecided; this did not happen.)" insert:
"In round 12's run (`update_residual.py`) the 2a supports reached this step with signs `(1, e_a e_b, 1)`, correct for
the inequalities but not for the relation when the normalised third sign is `−1` (10 sign patterns); a cofactor bound
above 40 left a pattern open without a log line (two supports with `k + l = 8`). Review z41 redid both with its own
elimination (relation from the residual file's own lines and signs): no admissible rational point." And after
"are all returned by the same elimination." add "(the control calls `case_data` directly; it does not exercise
`update_residual.normal_form`)."
R9. §5 row "pinched supports" → "| pinched supports (`d₁d₂ = 16jh`, bounded cofactors) | each case for all primes not
dividing an index (the others by (HC2)) | computed (exact elimination, PARI), §4; reproduced by review z41 with
independent code |". §5 "(third line next to a corner: `j, h ∈ {1, 2}` for `k, l ≤ 6`)" → "(third line next to a
corner: `j, h ∈ {1, 2}` for `k, l ≤ 6`, except the 2b supports `(6,6),(6,−5),(3,−6)` and `(6,6),(6,−3),(5,−6)` with
`(j, h) = (3, 1), (1, 3)`), four patterns of `(5,6),(5,−4),(4,−6)` and its mirror whose bounded region contains only
the prime pairs `(29,13)`, `(37,17)` (closed by (HC2), not used by the engine)".
R10. §6, "and for `a = −1, b = 1` the point `z = i` has `T = 3`" → "and for `a = −1, b = 1` and `k + m` odd (the residual
families have `m = k − 1`) the point `z = i` has `T = 3`"; "each cuts the admissible `(p, q)` by a factor about 4" →
"each, heuristically, cuts the admissible `(p, q)` by a factor about 4"; after "(`q2_identity.py`: 144 identities)"
add "(in fact `z^gT + ab(z^{2g} + az^g + 1) = b(z^g + a)T*` for all `k, m, a, b`; review z41)".
R11. §7, "the pinch step is capped (cofactors at most 40, exponents `k, l ≤ 6`)" → "the pinch step is capped (cofactor
bounds at most 40, `k + l ≤ 8`, at most 64 systems per pair of factors, 100 for `k + l ≤ 6`)".
R12. §8, "no occurrence of the first two" → "no occurrence of "cyclotomic", "Phi_" or "zero-dimensional"; "resultant"
occurs once, in `dominant-identity-scan.md`, for the sums `H`, not for an elimination (rechecked by review z41)".
R13. NOTES.md Results: "**45 supports closed (18 proof, 16 C2, 11 pinch); 86 still open (10 π-side, 10 σ-side, 27
interior, 39 of shape 2b)**" → "**45 supports closed in this run (18 proof, 16 C2, 11 pinch; the 2a pinch cases with
third sign −1 were supplied by review z41); 86 left open by this run, 84 after review z41 (10 π-side, 10 σ-side,
25 interior, 39 of shape 2b)**"; "44 pinched alternatives were not computed (cap)" → "44 sign patterns met an
uncomputed pinched alternative (all `k + l > 8`)". ROUND12_NOTES: the same changes to its "Residual list" paragraph.
R14. `update_residual.py`, 2a branch of `normal_form`:
    sg = {a: ea, b: eb}; e_up, e_dn = sg[(k, l)], sg[(k, -l)]; m, n = c
    if n >= 0: return '2a', (m, n), (1, e_up*e_dn, e_up*ec)
    return '2a', (m, -n), (1, e_up*e_dn, e_dn*ec)
and `pinch.cof_bound(..., cap=40)` → `cap=60`, with a log line when it returns None.
R15. `residual_k6_l6_round12.txt`: remove the lines `3 5 | (3, -5) (3, 5) (2, -4) | 2a interior | …` and
`5 3 | (5, -3) (5, 3) (4, -2) | 2a interior | …` (closed by review z41: `pinch_extra.txt`), or regenerate after R14.

### 3. CI lines (repository root; times on 2 shared cores, nice 10)
    RP=experiments/research-pairing; C=$RP/seven_cyclotomic; S=$RP/seven_two_primes; Z=experiments/referee_z41
    python3 -I -B $C/lemma_check.py | cmp - $C/lemma_check.txt                                   # 0.4 s
    python3 -I -B $C/q2_identity.py | cmp - $C/q2_identity.txt                                   # 0.4 s
    python3 -I -B $C/landscape.py 12 | cmp - $C/landscape_12.txt                                 # 68 s
    python3 -I -B $C/pinch_control.py | grep -v '^PARI stack size' | cmp - $C/pinch_control.txt  # 38 s (commit its 2 lines first)
    python3 -I -B $Z/check_7CA.py | cmp - $Z/ci/check_7CA.txt                                    # 1.0 s
    python3 -I -B $Z/factor_table_check.py $C | cmp - $Z/ci/factor_table_check.txt               # 0.5 s
    python3 -I -B $Z/normal_form_check.py $S/residual_k6_l6.txt | cmp - $Z/ci/normal_form_check.txt   # 0.1 s
    python3 -I -B $Z/z41engine.py $S/residual_k6_l6.txt 2>/dev/null | cmp - $Z/ci/engine_nopinch.txt  # 6 s
    python3 -I -B $Z/open_reasons.py $S/residual_k6_l6.txt | cmp - $Z/ci/open_reasons.txt        # 5 s
    python3 -I -B $Z/run_pinch.py $S/residual_k6_l6.txt 0 5 2>/dev/null | cmp - $Z/ci/run_pinch_0_5.txt   # 59 s
    python3 -I -B $Z/planted.py | cmp - $Z/ci/planted.txt                                        # 44 s
Not in CI (too long): `update_residual.py` (55 min, writes next to itself: use `git diff`), `pinch_33.py` (4 min),
z41's `run_pinch.py` on all supports (≈ 45 min) and `pinch_extra.py` (23 min; outputs `pinch_0_5_tauelim.txt`,
`pinch_6_9_adaptive.txt`, `pinch_extra.txt`). `pinch_control.py` chooses factor pairs in sympy's factor order (a
library choice); its printed counts do not depend on it while every plant is recovered. Library-internal message:
PARI's allocatemem line (filtered above; z41's scripts call it with `silent=True`).

### 4. LEDGER rows (proposals)
| claim | tier | what must be trusted |
|---|---|---|
| 7C-T (no configuration full at both primes; side = Step A/Step B, others B/B) | C | HC Lemma 1, S2 (tier C); z41: holds |
| 7C-A (one cyclotomic factor carries `q^{2h}`, `q ∤ n`) | C | the written proof; z41: holds, 38 890 fresh cases, factor table = PARI for N ≤ 48; necessity of `q ∤ n` shown (1 900 cases) |
| 7C-B | C | it is HC Step A and Step B (iii) (z37) and Lemma HgB (z38) |
| 7C-P, the reduction | C | 7C-A (b); z41 re-derived |
| 7C-P cases; residual `k, l ≤ 6`: 131 → 84 (86 in round 12's run) | D | exact certificates (Fractions; z41: 45-digit LP + exact prime checks), PARI `polresultant`/`nfroots` (two independent implementations; (5,3) 2b by one only), (HC2) (tier D, sweeps not rerun), the round-10 list (tier D, z38) |
| no centre root `p²q⁴`, `p⁴q²`, `p³q³` | D | all of the previous row, S1, S2, Hg5, HgCyc/HgCyc1, HC (tier C); (HC2) for three supports |
| 7C-Q2 (identity; fourth-power condition at `q`) | C | the identity (by hand, all `k, m`); no closure rests on it |

## Final
Written by an AI model (z41), not read by a person. Stopped at 03:14 UTC (Sun Nov 29 2026), before the hard stop.

Bottom line: the mathematics of round 12 holds (7C-T, 7C-A, 7C-B, the 7C-P reduction, 7C-Q2), but the residual
computation as delivered did not support its closures: **F1** `update_residual.normal_form` forced the third sign to
+1 for 2a supports, so 10 sign patterns in 8 of the 11 "pinch" supports, including the `p²q⁴` and `p⁴q²` cases of
the corollary, were never eliminated. My independent elimination closes all of them (10 of 11 supports rerun;
(5,3) 2b only by round 12's run). **F2** two `k + l = 8` supports were left open silently by the cofactor cap 40;
both close: residual **84**, not 86. Inequality/HC2 closures reproduced exactly (same 34 supports). The corollary
holds as a computed tier-D statement conditional on (HC2) and PARI. Text fixes R1–R15; CI lines in §3.

## Addendum (after Final; started 03:16 UTC)
- 03:16 started z41's elimination on the last support, (5,3),(5,−2),(3,−3) 2b (both open patterns, adaptive
  variable, ≈ 1 h expected; output `z41/pinch_10_adaptive.txt`). If it finishes before 05:00 the result is below;
  otherwise the Final above stands ((5,3) 2b rests on round 12's run alone).
- 03:45 **(5,3),(5,−2),(3,−3) 2b closed by z41's elimination too**, both open patterns `(1,±1,−1)` (4 pinched pairs
  each, degrees 8, 4, `r₁ ≤ 10`, `r₂ ≤ 7`, 24 systems per pair — as round 12 —, no admissible point, no vanishing
  resultant; 772 s and 881 s; (HC2) for `q = 5 | 20`). So **all 11 of round 12's pinch supports and the two F2
  supports are reproduced with independent code**; the remarks "(5,3) 2b not rerun" in §1 and "(5,3) 2b by one
  only" in §4 are superseded. Outputs: `pinch_0_5_tauelim.txt`, `pinch_6_9_adaptive.txt`, `pinch_10_adaptive.txt`,
  `pinch_extra.txt` (all in `/home/claude/conductor/z41/`).

## Final (revised 03:46 UTC, supersedes the Final above)
Written by an AI model (z41), not read by a person.

Bottom line: the mathematics of round 12 holds (7C-T, 7C-A, 7C-B, the reduction of 7C-P, 7C-Q2; tier C), but the
residual computation as delivered did not support all its closures. **F1:** `update_residual.normal_form` forced the
third sign to +1 for 2a supports, so 10 sign patterns in 8 of the 11 "pinch" supports were never eliminated,
including the `p²q⁴` and `p⁴q²` cases of the corollary. **F2:** two `k + l = 8` supports were left open silently by
the cofactor cap 40. With my own code (relation from the file's signs, PARI factors, other elimination variable)
all 11 pinch supports and both F2 supports close: residual **84**, not 86; the 34 inequality/(HC2) closures are
reproduced exactly. The corollary (no `p²q⁴`, `p⁴q²`, `p³q³`) holds as a computed tier-D statement, conditional on
(HC2) and PARI. Replacement text R1–R15, CI lines §3, LEDGER rows §4.
