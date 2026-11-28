# z26 report — hostile review of B2 (experiments/ea_dm/, run13_b2 d1607ef, c0dd52b)

Written by an AI model (z26), not read by a person.
(Section headers carry no times: an earlier draft had estimated times that were wrong; sections 1–11 were written 07:05–07:24 UTC.)

Started: Sat Nov 28 07:03:40 UTC 2026

## 1. Geometry — own sympy check, `z26/geom.py`, written from the prose before reading ea_dm.py
- Five forms squares ⇒ F0·F8·F4 square ⇒ rational point (t, y) of C: trivially (y = √F0·√F8·√F4). t = ∞ is
  degenerate (classify_t convention; cells repeat).
- φ₁(t,y) = (ct², 2cy), φ₂(t,y) = (c/t², 2cy/t³) land on E_a: Y² = (X+c)(X+2Sm⁴)(X+2Sn⁴); X = cT gives
  c²·2S(T+1)(n²T+m²)(m²T+n²) (z24's model). Identities hold in Q(m,n,t)[y]/(y² − F0F8F4). **holds**
- Independence (own argument): σ(t,y) = (−t,y), ι(t,y) = (1/t, y/t³) are automorphisms of C; φ₂ = φ₁∘ι,
  φ₁∘σ = φ₁, φ₂∘σ = −φ₂. If φ₂ = λφ₁ in Hom(J,E_a)⊗Q, applying σ* gives φ₂ = −φ₂, so φ₂ = 0: impossible. So the
  two maps are independent and DM applies with rank 1 < 2. **holds**. (The argument in NOTES.md never needs
  independence explicitly: the case |a| = |a'| is handled by the explicit equation X(P)·X(P+T'') = c², which I
  checked is a nonzero quadratic for each T'': T''=O gives X = ±c; T'' = (−c,0) gives
  X² + (2c + 2S(m²−n²)²)X + c² = 0, etc. So finitely many X; correct.)
- All five forms are invariant (up to squares) under t ↦ 1/t (L, U each fixed) and t ↦ −t (L ↔ U), so testing
  t = ±√(X/c) for listed X is enough. Also max(|a|,|a'|) ≤ amax puts φ₁(Q) itself in the list. **holds**
- Height comparison: X(φ₂) = c²/X(φ₁), so |h(X₁) − h(X₂)| ≤ h(c²) = 2 log c (subadditivity of the naive height),
  in the normalization ĥ ~ h(x) (the one PARI/Sage use; 37a1 gives 0.0511). Must match B2's B, U (checked in §3).

## 2. Rank and torsion, independent programs — `z26/indep.py`, `z26/isog.py` (Sage 10.8 eclib, PARI 2.17.4)
| ratio | tors (Sage) | dim Sel² (Sage selmer_rank) | mwrank bounds (2-isogeny descent) | PARI ellrank |
|---|---|---|---|---|
| (223,167) | Z/2×Z/2 | 5 | (1,3) | [1,1], s=2 |
| (609,200) | Z/2×Z/2 | 5 | (1,3) | [1,1], s=2 |
| (809,409) | Z/2×Z/2 | 3 | (1,1) | [1,1], s=0 |
| (195,28) | Z/2×Z/2 | 5 | (1,3) | [1,3], s=0 |
- dims of Sel² agree with B2's table (5,5,3,5). At (809,409) rank 1 needs only a plain 2-descent (mwrank proves it
  too: a third independent program for that ratio). At (223,167), (609,200) the upper bound 1 rests on the
  Cassels–Tate pairing (rank_second.py, z7's ct_mine.py, PARI ellrank: three programs agree).
- **New finding [fix, opportunity]: (195,28) has rank E_a = 1 exactly by PARI's ellrank on two curves of its
  2-isogeny class** (minimal models (0,-1,0,-2728942503378098561,1735160653734868245689761665), torsion Z/2×Z/2,
  Sel² 5, ellrank [1,1] s=2; and (0,-1,0,-170492309637016641,27134115344639010235411521), [1,1] s=2). Rank is an
  isogeny invariant. So running rank_second.py's pairing on the first of these (it has full 2-torsion) would likely
  close (195,28) directly, not only through the partner map. B2's "(195,28): 1 ≤ rank ≤ 3 (not usable)" is true
  for E_a's own Sel² but not the end of the story. Finder-level only (PARI); not certified here.
- Conductors: E_a(223,167) and E_a(195,28) share the odd primes 167, 197, 223; (609,200) and (809,409) share 409,
  641, 809 (consistent with partners).

## 3. Index, saturation, heights — independent — `z26/indep2.py` (Sage eclib; floats only as a guide)
| ratio | ĥ(G) (Sage, 300 bits) | in B2's enclosure? | eclib saturation([G]) | Thongjunthug/Cremona–Siksek λ on min. model | √(ĥ(G)/λ) |
|---|---|---|---|---|---|
| (223,167) | 2.69960593 | yes [2.698587, 2.700823] | index 1 | 1.105 | 1.56 |
| (609,200) | 6.69131963 | yes [6.685869, 6.696225] | index 1 | 1.569 | 2.06 |
| (809,409) | 3.34318572 | yes [3.341943, 3.344656] | index 1 | 1.238 | 1.64 |
| (195,28) | 5.49963901 | (not in ea_dm.txt) | index 1 | 1.221 | 2.12 |
- mwrank's own generator equals ±G (+T) at all four. So G generates by a second, independent route (eclib's index
  bound + saturation; Thongjunthug's λ gives index < 3, and 2-saturation then gives 1). B2's exact route: need =
  hi/100² ≈ 2.7e-4 … 6.7e-4 versus λ ≈ 1.1–1.6: the exact lower bound has a margin of > 1000×, so even a sizeable
  error in lam_exact's constant could not change the conclusion. **holds**.
- "index ≤ 100 and saturated at every prime ≤ 97 ⇒ index 1": every k in 2..100 has a prime factor ≤ 97 (the
  primes ≤ 100 are exactly those ≤ 97). Odd ℓ: (N/ℓ)G ≠ O mod q ⇒ G ∉ ℓE(F_q) ⇒ G ∉ ℓE(Q) + E[2] (E[2] = ℓE[2]
  for odd ℓ); correct for any group structure of E(F_q). ℓ = 2: Kummer image of G outside the span of the images
  of T1, T2 (rank_second.kum uses the correct special values at x = e1, e2). **holds**.
- Silverman constants: `exact_last_pair.height_bounds` is Sage's `silverman_height_bound` formula exactly
  (2μ, h(j)/12, doubled), with Silverman's 0.973 where Sage/mwrank use Bremner's 0.961 (B2's is the more
  conservative). Sage on the same integral model: 76.097, 87.931, 92.328 = max side; B2: B = 76.121, 87.955,
  92.352 (B is the larger side, +0.024 from 0.973 vs 0.961) and U = 70.404, 81.709, 85.434. Normalization: PARI's
  (ĥ ~ h(x)), consistent with the 2 log c term. **holds**.
- The B2 enclosure is not a check of B, U's normalization (after 7–8 doublings B/4^k < 0.002), so I checked the
  formula against Sage directly (above). [nit] NOTES.md says "PARI's float ellheight … lies in each enclosure
  (a check)": true, but it checks the doublings, not B and U.

## 4. Bound and listing — independent
- B + U + 2 log c recomputed: (223,167) 76.121 + 70.404 + 2·33.003 = 212.53 ✓; amax = ⌊(212.531/2.698587 + 1)/2⌋
  = ⌊39.88⌋ = 39 ✓; (609,200) ⌊(243.743/6.685869 + 1)/2⌋ = ⌊18.73⌋ = 18 ✓; (809,409) ⌊(257.249/3.341943 + 1)/2⌋
  = ⌊38.99⌋ = 38 ✓ (margin 0.01 in the floor: exact Fractions in the code, and my wider bound below covers it).
- Own bound (Sage, symmetric 2·Silverman + 2 log c, ĥ(G)·0.9999): amax 40, 19, 40, 18. Own exact listing in Sage
  rationals of aG + T, 0 ≤ a ≤ amax, T ∈ E[2], plus the |a| = |a'| roots (X = ±c and the three quadratics):
  (223,167): only X(2G+T) = 0 ⇒ t = 0; (609,200): X(G) = c ⇒ t = ±1; (809,409): t = 0; roots X = ±c give t = ±1
  (not on C at (223,167), (809,409): S = 2·197², 2·641² not squares). Same as B2. **holds**.
- Degeneracy of the points found: t = 0 (c = 2Sm²n² is a square since 2S = (2·197)², (2·641)²) and t = ±1 (S = 641²
  at (609,200)); cells repeat, classify_t → degenerate ✓.
- (195,28) by the same listing (my own run, amax 18, generator index 1 by eclib): only t = ±1 (S = 197²). So **if**
  rank E_a(195,28) = 1 is shown exactly (§2: PARI says 1 on two isogenous curves), (195,28) closes directly too.

## 5. Scripts rerun, times here, two jobs in parallel
- `python3 -I -B experiments/ea_dm/ea_dm.py` → `# matches ea_dm.txt` (16 s)
- `python3 -I -B experiments/ea_dm/ea_dm.py --negative` → 16 of 16, `# matches ea_dm_negative.txt` (71 s)
- `python3 -I -B experiments/ea_dm/ea_rank_z7.py` → `# matches` (11 s)
- `python3 -I -B experiments/ea_dm/ea_rank_table.py` → `# matches` (24 s)
- [nit] my first run used `python3 -I` without `-B`; `-I` does not stop `__pycache__` writes into
  scripts/g1_full/ (git-ignored, `git status` clean). CI lines should not care; reviewers should use `-B`.
- [nit] `ea_rank_table.txt` (627,364): "1 ≤ rank ≤ 2" — PARI's ellrank finds two independent points on the
  minimal model (ellrank [2,2]), so rank E_a = 2 there; the lower bound in the table is from `ellrank(Ep, 2)` on the
  non-minimal model which found only one point. Not affecting any closure.

## 6. (195,28) directly — `z26/iso195.py`, `z26/iso195b.py`
- E_a(195,28) is 2-isogenous (kernel ⟨(−2Sm⁴, 0)⟩, Sage's Vélu isogeny, exact) to F with full rational 2-torsion,
  integral roots (34336499928, 34333818576, −68670318504). **rank_second.py's own full_selmer2 + DFull.pairing on F:
  dim Sel² = 5, pairing rank 2 (symmetric, alternating; same matrix with alt=True tangent points; images of
  φ(G), T1, T2 in Sel² and in the kernel), both seeds ⇒ rank F ≤ 1**; z7's ct_mine on F: "rank = 1 exactly",
  both seeds. Rank is an isogeny invariant ⇒ rank E_a(195,28) = 1.
- With G (hint, eclib index 1) and my exact listing (amax 18): only t = ±1 (degenerate). So (195,28) can be closed
  directly by the same method; what is missing for an exact-arithmetic version in ea_dm.py: the explicit 2-isogeny
  (Vélu, y² = x(x² + ax + b) → y² = x(x² − 2ax + a² − 4b) after moving the kernel root to 0) checked as an identity,
  then rank_exact on F with φ(G), then steps (4)–(7) on E_a as now. [fix, opportunity] B2's "(195,28)'s own E_a
  only has 1 ≤ rank ≤ 3 (not usable)" should read "E_a's own Sel² gives 1 ≤ rank ≤ 3; a 2-isogenous curve gives
  rank 1 (z26, not yet in the files)". The partner route stands anyway (§7).
- Rank-1 planted control: my search (`z26/plant_search.py`, m < 90, all coprime n < m, t = u/v with u < v < 90)
  found **no** non-degenerate point of C at any ratio, confirming B2's remark that such controls are rare. The gap
  "no non-degenerate planted point in a proved rank-1 setting" stays; my independent exact listing (§4) is the
  substitute check of the listing code.

## 7. Partner step for (195,28) — read `MagicSquareOfSquares/G1Relations.lean` lines 103–116, 205–218
- `partner_forms (m n t : ℚ) (ht : t − 1 ≠ 0)`: with t' = (t+1)/(t−1), F0(m+n, m−n, t') = 4L(m,n,t)/(t−1)²,
  F8(·,t') = 4U/(t−1)², F4(·,t') = 4F4/(t−1)², L(·,t') = 4F0/(t−1)², U(·,t') = 4F8/(t−1)² (Lean writes 4F4, 4L, 4U as
  2S(t²+1), 2S(t²+1) ∓ 8mnt). So five squares at (195,28), t ≠ 1 ⇒ five squares at (223,167), t' (m+n = 223 odd, so
  no halving; `partner_forms_half` is the (223,167) → (195,28) direction and is not needed). Kernel-checked (tier A),
  not "quoted" as NOTES.md says. [nit] NOTES.md "the partner map (Lean, quoted)" → "the partner map (Lean, tier A)".
- The closure at (223,167) leaves t' ∈ {0, ∞} on C (t' = ±1 are not on C there: S = 2·197²). t' = 0 ⇔ t = −1;
  t' = −1 ⇔ t = 0; t' = 1 impossible; t' = ∞ ⇔ t = 1. The excluded t = 1, and t = −1, at (195,28): S = 197², so
  F0 = F8 = F4 = 197², L = 167², U = 223²: all five are squares, degenerate (cells (mt+n)² = (nt+m)²). So every
  solution at (195,28) has t ∈ {0, ±1, ∞}. **holds.** [fix] NOTES.md / ea_dm.py print "so also at the partner
  (195, 28)" without the t = 1 case; add: "for t ≠ 1 by `partner_forms` (the lemma assumes t − 1 ≠ 0); t = ±1 at
  (195,28) are degenerate (all five forms squares, S = 197², cells repeat)". The same applies to the
  (609,200) ↔ (809,409) message (moot, both direct).

## 8. G1_FULL_SYSTEM.md line 224
- Checked (PARI a_p at 40 good primes, `z26/mult.py`, at (223,167), (609,200), (37,11)): among the twelve quotients
  of Result 3 (global.py `curves`), exactly `f0·g4·f8` and `w·f0·g4·f8` are isogenous to E_a; they are isomorphic
  ((T,y) ↦ (1/T, y/T²), T³h(1/T) = h(T), z24 §4). So E_a appears twice and row 1 counts both copies inside "the
  other curves of Result 3 … 1". B2's new row is right; but row 1 must drop **both** `f0·g4·f8` and `w·f0·g4·f8`,
  not only `f0·g4·f8` [fix]. Replacement text for line 224 (two rows):
  `| `w·f0·f8` (`E_B`), `w·K`, and the other curves of Result 3 except `f0·g4·f8` and `w·f0·g4·f8` | `F0·F8`, `L·U`, … | 1 | rank 0 |`
  `| `f0·g4·f8` (`E_a`) and `w·f0·g4·f8`, isomorphic to it (`(T, y) ↦ (1/T, y/T²)`) | `F0·F8·F4` (two maps, `T = t²` and `T = 1/t²`; counted once in the row above until run 13, review z24) | 2 | `experiments/ea_dm/` (tier D, not counted): rank 1 at (223,167), (609,200), (809,409), every point of `y² = F0·F8·F4` has `t ∈ {0, ±1, ∞}` |`

## 9. More forged inputs and searches — `z26/forge.py`, `z26/csearch.py`, `z26/binf.py`
- Through `ea_dm.run` (imported read-only): G + T1 and −G (also generators) ⇒ closed, same amax and points;
  5G + T2 ⇒ refused (saturation at 5 at (223,167); height search at (609,200)); 101G ⇒ refused (height search);
  a classifier calling t = ±1 a SOLUTION ⇒ ALERT at both (at (223,167) too, although t = ±1 is not on C there:
  verdicts are taken over every t with X/c square, the safe direction); (861,620), (627,364), (440,279), (1481,241)
  ⇒ refused at the rank step. All as they should be.
- Direct search of C at the four ratios, t = u/v, 0 ≤ u ≤ v ≤ 3000 (t ↦ −t, 1/t are symmetries): only t = 0
  ((223,167), (809,409)) and t = 1 ((609,200), (195,28)). Agrees with the listing (weak: covers a ≲ 4 only).
- lam_exact's constant on E⁰ points (log⁺|j|/4 + log⁺|b2/12| + log 2* + 1.946, as LAST_PAIR.md line 427 quotes it):
  on 12k·G, 24k·G (k ≤ 5) on the minimal models h − ĥ ∈ [−0.04, 0.16] ≤ Binf (3.87, 5.17, 4.11); over all kG + T
  (k ≤ 30) h − ĥ ≤ 26.2 ≤ Sage's CPS bound. Consistent (float, a check only).
- Not checked: the internals of rank_second.DFull.pairing (reviewed before: review_t2, z7); I relied on three
  programs agreeing (rank_second, z7's ct_mine, PARI ellrank) and, at (809,409), on the pairing not being needed.

## 10. Proposed text (exact)
**LEDGER.md, tier D, new row** (after the row of `experiments/roadmap-h/h7`, line 116):
`| **Demjanenko–Manin on `E_a` (`f0·g4·f8`, twice in the Jacobian of `y² = F0·F8·F4`, maps `T = t²` and `T = 1/t²`) closes (223,167), (609,200), (809,409), and (195,28) through its partner (223,167)**: rank `E_a(ℚ) = 1` exactly at the three (complete 2-descent of `rank_second.py`, with its Cassels–Tate pairing for (223,167) and (609,200); at (809,409) the 2-descent alone), the point `G` generates (an exact lower bound for `ĥ` gives index ≤ 100, and `G` is saturated at every prime ≤ 97), and every rational point of `y² = F0·F8·F4` has `t ∈ {0, ±1, ∞}`; at (195,28) for `t ≠ 1` by `partner_forms` (tier A), and `t = ±1` there are degenerate. A second route to these four ratios that uses no step of `SECOND_DESCENT_CHAIN.md` (computed, exact; resting on Mazur, reduction on torsion, the Cassels–Tate pairing in its Brauer–Manin form as computed by `rank_second.py` (Cassels 1998; Skorobogatov 6.2; `reviews/review_t2.md`), Silverman 1990 and Cremona–Prickett–Siksek 2006, Theorems 2 and 15, Kodaira–Néron (quoted, tier E); PARI only finds `G`, the minimal model and conic points, each checked; review z7's separate descent and pairing agree; run 13, not released; a build agent; reviewed by a separate AI agent, z26: holds — eclib's saturation and generator, a Cremona–Siksek lower bound and an own exact listing in Sage agree; z26 also found rank 1 at (195,28) on a 2-isogenous curve, not in the files) | `experiments/ea_dm/` | `descents` (`ea_dm.py`, its negative tests, `ea_rank_z7.py`, `ea_rank_table.py`) |`

**LEDGER.md line 59 (tier B, "9 open"), append to the last cell:**
` Four of them, (195,28), (223,167), (609,200), (809,409), also have a second route that uses no step of that chain: Demjanenko–Manin on `E_a` (tier D, `experiments/ea_dm/`, run 13, not released; reviewed by a separate AI agent, z26: holds).`

**SECOND_DESCENT_CHAIN.md, new section before "## What a reader has to check":**
`## A second route for four of the seven (run 13; tier D, not counted, not released)`
``(195,28), (223,167), (609,200), (809,409) are also closed without any step of this chain (no class step, no curve of the second descent): by Demjanenko–Manin on `E_a: Y² = (X + 2Sm²n²)(X + 2Sm⁴)(X + 2Sn⁴)`, which is `f0·g4·f8` of `G1_FULL_SYSTEM.md` Result 3 and occurs twice in the Jacobian of `y² = F0·F8·F4` (maps `X = 2Sm²n²t²` and `X = 2Sm²n²/t²`) **[sympy identities; Lean has none of this]** (`experiments/ea_dm/`). Rank `E_a(ℚ) = 1` at (223,167), (609,200) by the complete 2-descent with the Cassels–Tate pairing of `rank_second.py` **[exact script; the pairing quoted: Cassels 1998; Skorobogatov 6.2]**, the same code as `rank0_ct.py` in step 7 for (609,200)/(809,409), on another curve; z7's separate code and PARI agree; at (809,409) by the 2-descent alone **[exact script, plus eclib]**. The generator, the height bound and the listing of multiples are exact **[exact script; Silverman 1990, Cremona–Prickett–Siksek 2006 quoted]**; every point of `y² = F0·F8·F4` at the three ratios has `t ∈ {0, ±1, ∞}`. (195,28) through its partner (223,167) **[Lean]** (`partner_forms`, `t ≠ 1`; `t = ±1` are degenerate there since `S = 197²`). For these four the class step (step 3) is not needed. Reviewed by a separate AI agent (z26): holds.``
**Recommendation, sub-note (a)** append: `; (195,28), (223,167) also by Demjanenko–Manin on `E_a` (above)`; sub-note (b) append: `; also by Demjanenko–Manin on `E_a` (above), which needs no class step`.

**CI (descents job, after the run-7 block that defines `hm`)**, times here (two jobs in parallel):
```
          # run 13 (tier D, not counted): Demjanenko-Manin on E_a = f0*g4*f8 (experiments/ea_dm; about 2 minutes)
          hm experiments/ea_dm ea_dm.py                 # 16 s
          hm experiments/ea_dm ea_dm.py --negative      # 71 s
          hm experiments/ea_dm ea_rank_z7.py            # 11 s
          hm experiments/ea_dm ea_rank_table.py         # 24 s (PARI finds the lower-bound points)
```
(`hm` requires the last line `# matches…`; both scripts print `# matches ea_dm.txt` / `# matches`; nothing is written
without `--write`, so the job's final `git diff --exit-code` is unaffected.)

## 11. Verdicts per claim
1. Geometry (five forms ⇒ point of C; φ₁, φ₂ as coded; independence; DM inequality |(a² − a'²)ĥ(G)| ≤ B + U + 2 log c
   with B, U Silverman 1990 on E_a's integral model, doubled, and 2 log c from X(φ₁)X(φ₂) = c²; no comparison of h(t)
   with heights on E_a is needed): **holds**.
2. Rank 1 at (223,167), (609,200) (pairing) and (809,409) (2-descent alone); torsion E[2]: **holds** (three programs
   agree; four at (809,409)).
3. Index ≤ 100 + saturation ≤ 97 ⇒ index 1: **holds** (logic checked; eclib and Cremona–Siksek agree independently).
4. Bound and listing (amax 39, 18, 38; |a| = |a'| case): **holds** (recomputed; own exact listing to 40, 19, 40).
5. (195,28) by partner: **holds**; text gap: the t = 1 case is not spelled out [fix, §7].
6. Scripts and controls: **hold** (all reproduce; 16 of 16; my forgeries refused). Gap acknowledged by B2: no
   non-degenerate planted point in a proved rank-1 setting (my search m < 90 found none either).
7. Line-224 fix: **holds with a gap**: drop `w·f0·g4·f8` from row 1 too [fix, §8].
New: (195,28) has rank E_a = 1 via a 2-isogenous curve (rank_second.py's own pairing, and z7's code), so it can be
closed directly; not in B2's files [fix, opportunity, §6].

## Final (07:24 UTC; superseded by the addendum below if present)
Bottom line: B2's Demjanenko–Manin on E_a holds at (223,167), (609,200), (809,409), and at (195,28) through the
partner map. Status: computed (exact), resting on Mazur, reduction on torsion, the Cassels–Tate pairing as
rank_second.py computes it (only for (223,167), (609,200)), Silverman 1990, Cremona–Prickett–Siksek 2006 Thms 2, 15,
Kodaira–Néron (quoted, tier E); reviewed by a separate AI agent (z26): holds. Not counted. Fixes: t = 1 wording at
(195,28); row 1 of line 224 must drop w·f0·g4·f8 too; nits on (627,364)'s rank line and "Lean, quoted". Not checked:
the internals of DFull.pairing (relied on three programs agreeing). Scratch: /home/claude/conductor/z26/.

## Addendum A: (195,28) closed directly, exact — `z26/iso195_exact.py` (10 s)
- B2's own routines (ea_dm.py imported read-only: torsion, enclose, lam_exact on the hint's minimal model,
  saturation_odd, rank_exact's Kummer test for 2-saturation, dm_tail), with the rank step replaced by
  rank_second.py on the explicit Vélu 2-isogenous curve F: Y² = X(X + 11562287752)(X + 444176846280832) (kernel
  (−2Sm⁴, 0); Vélu's formula (x, y) ↦ (y²/x², y(b − x²)/x²) onto Y² = X(X² − 2aX + a² − 4b), quoted, Silverman
  III.4.5; φ(kG) checked on F for k ≤ 30). Output: F dim Sel² = 5, pairing rank 2 (symmetric, alternating, same
  with alt tangent points), images of φ(G), F[2] span 3, both seeds ⇒ rank 1; 5.495184 ≤ ĥ(G) ≤ 5.503775;
  B ≤ 72.919, U ≤ 67.834; minimal model [0,−1,0,−2730008080301772481,1733737779992217570725273281], m = 12, search
  to 424 ⇒ index ≤ 100; saturated at every prime ≤ 97; B + U + 2 log c ≤ 197.693, amax = 18, 75 candidates; points of
  C: t = ±1 only (degenerate); **status closed**.
- So (195,28) holds by two routes (partner and direct). Additional quoted inputs for the direct one: Vélu's formula
  and isogeny invariance of the rank (as in LEDGER's h7 row). [fix, opportunity] B2 could add this as
  `ea_dm.py --iso 195,28` (my script is a template; it uses only exact Fractions and the repository's code).
- Cosmetic [nit]: for a ratio not in PARTNER_OF, dm_tail prints "so also at the partner (m+n, m-n) halved", which
  for (195,28) is wrong in form (its partner (223,167) is not halved). ea_dm.py:354.

## Addendum B: census-side text (no count changes)
- **G1_FULL_SYSTEM.md line 351**, append after "… closes the other seven.":
  ` Four of these seven, (195,28), (223,167), (609,200), (809,409), are also closed by Demjanenko–Manin on `E_a` = `f0·g4·f8`, which has multiplicity 2 (Result 4 table) and rank exactly 1 at (223,167), (609,200), (809,409) and, through a 2-isogenous curve, at (195,28) (tier D, not counted, `experiments/ea_dm/`; run 13, not released; reviewed by a separate AI agent, z26: holds).`
  (Drop "and, through a 2-isogenous curve, at (195,28)" if B2 does not add the direct run; then say "(195,28) through its partner (223,167)".)
- **CHANGES.md (run 13 entry)**: `- *Demjanenko–Manin on `E_a`* (tier D; `experiments/ea_dm/`): `E_a` = `f0·g4·f8` occurs twice in the Jacobian of `y² = F0·F8·F4` (review z24); with rank 1 exactly (complete 2-descent, Cassels–Tate pairing of `rank_second.py` where needed), an exact generator and an exact listing, every solution at (223,167), (609,200), (809,409) is degenerate, and at (195,28) through its partner; a second route to four of the nine open ratios, independent of the second descent. Not counted. Reviewed by a separate AI agent (z26): holds.`
- PARI root number of E_a(223,167) (minimal model, conductor 437424235466400): −1, consistent with odd rank (a check).

## Addendum C (07:32 UTC): more checks
- E_a(223,167): PARI `ellanalyticrank` on the minimal model (conductor 437424235466400, root number −1) gives
  analytic rank 1 with L'(E,1) ≈ 8.5776 (333 s here, `z26/anrank.py`; numerical, not certified). With modularity,
  Gross–Zagier–Kolyvagin this would be a fourth route to rank 1, independent of every descent (a check only).
- E04 (y² = x(x+2Sm²)(x+2Sn²)) is not isogenous to E_a at (223,167), (609,200) (a_p differ) and has rank 2 there
  (PARI [2,2]); so B2's statement that E_a is a curve the census never used for DM holds, and explains why DM on
  E04 did not close these ratios.

## Final (updated, 07:32 UTC) — supersedes the Final above
Bottom line: B2's claim holds. (223,167), (609,200), (809,409): **hold** — rank E_a = 1 (Sel² 5, 5, 3; pairing rank
2, 2, 0; mwrank, PARI, z7's code agree; (809,409) needs no pairing), G generates (exact; eclib and Cremona–Siksek
agree), listing exact and reproduced independently (only t = 0 or ±1). (195,28): **holds** through the partner map
(Lean, t ≠ 1; t = ±1 degenerate), and also directly: rank 1 on a 2-isogenous curve with rank_second.py's own pairing,
then B2's steps (4)–(7), exact (`z26/iso195_exact.py`). Status: computed (exact), resting on Mazur, reduction on
torsion, the Cassels–Tate pairing as rank_second.py computes it ((223,167), (609,200), and (195,28) directly), Vélu and
isogeny invariance ((195,28) directly), Silverman 1990, Cremona–Prickett–Siksek 2006 Thms 2 and 15, Kodaira–Néron
(quoted, tier E); run 13, not released; a build agent; reviewed by a separate AI agent (z26): holds. Not counted.
Fixes: [fix] t = 1 case at (195,28) not spelled out (§7); [fix] line-224 row 1 must drop w·f0·g4·f8 too (§8);
[fix, opportunity] direct (195,28) (§6, Addendum A); [nit] (627,364) rank line (rank 2), "Lean, quoted", the
partner message at ea_dm.py:354, B2's enclosure check does not test B, U. Proposed LEDGER / SECOND_DESCENT_CHAIN /
G1_FULL_SYSTEM / CHANGES text and CI lines: §10, Addendum B. Not checked: DFull.pairing internals (three programs
agree instead). No non-degenerate planted point in a rank-1 setting exists in my search either.
