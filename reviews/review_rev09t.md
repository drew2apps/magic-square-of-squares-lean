> Integrator's note (DOCS, release 0.9.0; written with Claude, an AI model): the report of REV09-T, the separate hostile review of the seven tier promotions of release 0.9.0, of the candidate `0a7734b`, copied from the conductor's reports folder (`reports/rev09t.md`; sha256 ea713a0b684db696…) with only the machine paths of the conductor's workspace replaced by `<workspace>/`. Its findings M1, M2, S1–S4 and N1–N5 were applied in the 0.9.0 fix batch (`CHANGES.md`, 0.9.0); file:line citations in it are of `0a7734b`. Its programs are in [checks/rev09t/](checks/rev09t/README.md). The owner approved its recommendations on 5 December 2026, so the seven items are tier C without condition since then (`LEDGER.md`).

Written by an AI model (REV09-T), not read by a person.

# REV09-T: hostile review of the seven tier promotions in release 0.9.0

Started: Sat 5 Dec 2026 17:40 UTC. Hard stop 04:00 UTC Sun 6 Dec 2026.
Object: <workspace>/int26 at 0a7734b, cloned read-only to <workspace>/rev09t/tree.
Scratch: <workspace>/rev09t (git).

## Already in the repository
Searched: `docs/RESULTS_INDEX.md` (R-085-*, R-090-*, R-G1-4-MULT, R-DES-25, R-DES-07, R-CEN-12), `LEDGER.md` (sections
"Research of 1-4 December 2026", "Tier promotions of 0.9.0", Tier A/C rows on UNIFORM_RANK, M3-S row 249, G1E rows),
`docs/G1_FULL_SYSTEM.md` (the system, Result 4), `MagicSquareOfSquares/G1Full.lean` (`FullSquares`), grep for
"S²Ω", "symmetric differential", "Lemma F", "E_a", "M3-12", "lem:ram" over all `*.md`.
- Lemma F extends R-G1-4-MULT (`docs/G1_FULL_SYSTEM.md:219-233`, tier B, multiplicities of elliptic quotients) and
  contains R-DES-25 (`Jac(y^2=F0 F8 F4) ~ E_a^2`, tier C, review z24; = Lemma F's E'^2). The five forms of Lemma F
  equal the repository's `F0, F8, F4, L, U` (G1_FULL_SYSTEM "The system"; Lean `G1Full.FullSquares`) up to square
  factors (4F4, 4L, 4U). The identification of C_r with the edge-ratio fibre is G1_FULL_SYSTEM's "Proposition (not in
  Lean; proved by hand)".
- Generic-rank lower bounds: E_tau1, E_tau2 (= E+, E-) rank >= 1 is tier A (R-DES-07, `UniformRankAll.theorem1_all`).
- M3-S (LEDGER:249, tier D, "holds with the exact criterion"): for m <= 8 the only regular symmetric differentials on
  Ṽ are omega_4 (m=4) and omega_4^2 (m=8); so H^0(Ṽ,S^2 Omega)=0 was already in the repository at tier D. Theorem 9.6's
  first half extends it with a written proof.
- Root numbers: R-085-PARITY, R-085-PRIME2 (tier D); E_08 Selmer: R-085-E08SEL (tier D), DES-17 Law (b).
- Low degree: R-085-G2 (tier D).

## Log
- 17:41 UTC: read BRIEF_COMMON25.md and brief_rev09.md (top + REV09-T). Cloned int26 at 0a7734b.
- 17:45 UTC: Rule 0 search done (section above). Read LEDGER section "Tier promotions of 0.9.0", reviews/tier_promotions_0.9.0/README.md, CONFIRM.md. Read Lemma F PROOF.md in full (310 lines).
- 17:51 UTC: Lemma F. Proof read in full. Own check `rev09t/lemma_f/lf_pieces_pari.py` (independent method: PARI
  `hyperellcharpoly` on the 26 pieces `y^2 = P_T(t)` built from the five forms only; no atom model, no recipe code;
  class content of each piece taken from PROOF §2-3). At 12201/7360, primes 3..397 (66 good): all transport
  equalities hold, 084/LU4/08LU4 charpolys are squares, all 120 elliptic class pairs differ at some prime (largest
  needed 67), the four genus-2 classes have irreducible quartics at 11, 19, 29, 11 (= the writer's (d) primes), all 6
  genus-2 pairs differ; negative controls (planted duplicate, non-square) pass. 18-ratio run in progress.
- 17:51 UTC: Delta = 1/2. Proof read in full (274 lines; not required but short). Own check `rev09t/delta/delta_indep.py`
  (SymPy/PARI, own code): D1 PASS; D2 |R_D| = 16 at 0, 1, -1, oo with square constants, |R_D| = 2 ({0,8,L,U}) at roots
  of Q1, Q2 with square constant; D3 values (-2, 2, +-8) each 2 x square, none a square in Q(i); triple-point linear
  parts pi = F0/2 + F8/2, FL/4 + FU/4 (as in the proof); arithmetic consequence: for p = 1 mod 4, the fibre over x0 with
  p || x0^2+1 has a Q_p-point at t = +-sqrt(-1) exactly when p = 1 mod 8 (36 primes < 400), as delta = 1/2 predicts.
  Hand check of D3(c),(d), D4, D5 arithmetic (Z^2 = -12, F.E_c = F.E_d = 0): agree. Verdict so far: holds.
- 17:54 UTC: Generic-rank lower bounds. Statement, Lemma 1 (specialisation, Katz-Mazur 2.1.2 + Mazur) and §2 table
  read; the hardest step is the certification of infinite order of the specialised section. Own check
  `rev09t/grl/grl_indep.py`: atom models rebuilt from PROOF 2.3's recipes with own SymPy code (not `lf_model.py`); all
  24 section points lie on them over Q(r) (K1); at r0 = 7/3, 11/5 and a new r0 = 13/4 each atom is sent to a
  Weierstrass curve by a non-constant map with P0 -> O (cubic: (Ax, Ay); root: x = e + 1/z; point: Washington 2.17;
  image checked on E) and PARI `ellorder` = 0, height > 0 for all 36; negative control E_08 (x = 0, 1) gives order 4.
  Verdict: holds (tier capped by Lemma F, as stated).
- 17:58 UTC: Lemma F 18-ratio run of my piece-level check: 18/18 PASS (all 120 elliptic pairs distinct by p <= 83,
  four genus-2 quartics irreducible at some p <= 59, all transport/square consistencies hold). Lemma F verdict:
  holds (see Findings for wording gaps).
- 17:58 UTC: E_08 Selmer rule. Proof read in full (Lemmas 1-8, Theorem 1; I re-did every case of Lemmas 3-7 by hand,
  incl. all sub-cases of Lemma 7 at 2; agree). Own check `rev09t/selmer/sel_indep.py`: rule implemented from the text of
  Theorem 1, vs PARI 2.17.4 `ellrank` (2 + R + s) on `ellminimalmodel(ellfromeqn(F0 F8))`: 1,914 ratios (all 1,314
  with m <= 80, 600 random m < 10^6, seed 20261205): 0 mismatches, dims 2..9; minimal model equal to L's 1914/1914;
  negative control (4th equation dropped) disagrees on 83/980. Verdict: holds.
- 17:59 UTC: Root-number closed forms. Proof read in full (Lemmas T, O, F; all odd-prime cases and the three w2's
  re-done by hand, incl. the Frey substitution x = 4X, y = 8Y + 4X and the XOR rule of Lemma T(b); agree). Own check
  `rev09t/rootnum/rn_indep.py`: own transcription of the local factors vs PARI 2.17.4 `ellrootno` (global, and local
  at 2 and at every prime of the minimal discriminant) on `ellminimalmodel(ellfromeqn(...))` of the repository's models:
  3,930 ratios (all 2,930 with m <= 120; 1,000 random m < 10^8, seed 6122026): E_08 3,930, E_LU 3,930, E' (4|mn)
  1,970 global; 91,139 local factors; 0 mismatches; negative controls caught 3930/3930 and 991/1970. Third reading of
  Rohrlich 1993 (numdam PDF through a text-extraction fetch, like the two before): Prop. 3(ii)'s general sentence
  "If these equivalent conditions hold, then W_p(E) = chi_{d,p}(-1)" is legible; only the "in particular, if p is
  odd" display is cut, and the proof uses the general sentence; Prop. 2(iv) and the Prop. 5(i) sentence as quoted.
  Verdict: holds.
- 18:02 UTC: Low degree (genus 2-4). Proof read in full (404 lines): Lemma 2.1 (Kummer + Riemann-Hurwitz), Lemma 2.3's
  table re-derived, Lemma 3.2 (a)-(c), Props. 4.1-4.5 each re-done by hand (incl. the (3,3,2,1) and (3,2,2,2) cases
  of 4.5 and the counting in 4.3 (ii)); identity A by hand. Own check `rev09t/lowdeg/lowdeg_indep.py` (own SymPy code):
  20 special points (8 triple); 18 distinct conics tangent to >= 5 cell lines with (n_t, b, r, g) in
  {(6,6,3,5) x2, (5,8,4,17) x12, (5,7,4,13) x4}, none (5,3) (= Prop. 4.2 (iv)); Prop. 4.3 (v): the six D_c computed
  from (sQ : tQ : -K) after the coordinate change of each case, and a linear combination found by linear algebra:
  A 6k^2, B -3k^2 (= -1/2 x the proof's), C 12k^2 (= the proof's). Verdict: holds.
- 18:05 UTC: Theorem 9.6. Proof read in full (400 lines): Lemma 1.1; Lemma 2.1-2.3 (I re-derived (Rc), (R-inf) and the
  triangularity claim for a non-normalised uniformiser w^2 = t x unit used in Prop. 2.4'); Prop. 2.4 incl. the h_j
  expansion and the degree bound; Lemma 3.1 (div F even; the node computation X = 2 xi1^2, Y = 2 xi2^2, z_m = sqrt2 xi1 xi2;
  every f_Q even; sqrt F odd); Lemma 3.2 (commutators), 3.3 (extraspecial characters), Prop. 3.4, Thm 3.5 (the
  quadric-intersection argument needs only < 16 non-zero characters at m = 4; 11 are). No gap found. Own third
  implementation `rev09t/thm96/hT_third_chart.py` (written without reading orbi_affine.py or r3_indep_hT.py) in the
  chart lambda = E + 3 alpha - 7 beta, exact FLINT rank: m = 0: h = 1 for T = {} only (control); m = 2: h = 0 for
  all 256. m = 3, 4 and a second chart for m = 2 running.
- 18:08 UTC: Thm 9.6 third chart: m = 3: h = 1 only for T = {(+-1,0),(0,+-1)} (omega_3; = w3, r3), 255 zeros. m = 4 running.
- 18:08 UTC: Writers' cheap programs rerun from a temp copy at 0a7734b (lf_symbolic, lf_frob, dh_param, dh_check, grl,
  both identities.py, selftest_descent, conics_d2, cubic_d3, enum_configs, commutator): all exit 0, outputs equal to the
  committed ones apart from timings (`rev09t/writer_reruns/`). All 10 SHA256SUMS (7 item folders, r1-r3) pass.
- 18:09 UTC: Consistency sweep of the seven items' wording outside their folders (LEDGER, RESULTS_INDEX, NOVELTY,
  topic READMEs): findings S1-S5 below.
- 18:10 UTC: correction: the times of the entries above were first written as estimates and were wrong; they are now the
  commit times of `rev09t/` (git log, converted to UTC) or `date -u`. From here on every time is read from `date -u`.
- 18:12 UTC: Lemma F, second own check `rev09t/lemma_f/lf_atoms_indep.py`: all 39 atoms rebuilt from the
  recipes (own SymPy code); 29 of genus 1, 10 of genus 2, sum 49; PARI's binary discriminant of every atom over Q[r]
  factors into a constant times powers of r, r+-1, r^2+1, Q1, Q2 only (= S4b, so F1's smoothness at every good r);
  j constant on each of the 16 elliptic classes (transport, at the level of j); 15 distinct j-functions (E_08 = E_LU),
  all non-constant (= R-085-JINV); part 5: j(E_08) = j(E_LU), twist parameter -1/16 (class of -1); the abscissa
  -12(r^2+1)^2 is a 2-torsion point of E_04's Jacobian, its Velu 2-isogenous curve has j(E_L4) and twist class -2;
  j(E') as stated; negative control passes. Lemma F verdict unchanged: holds.
- 18:12 UTC: Thm 9.6 third chart finished: m = 4: h = 0 for 245 characters, h = 6 for T = {}, h = 1 for the ten
  listed sets; equal to review r3's `r3_m4_exact.txt` character by character (0 of 256 differ), in a chart neither w3
  nor r3 used, with code written without reading theirs; m = 2 again in a fourth chart (lambda = E - 5 alpha + 4 beta):
  256 zeros. Theorem 9.6 verdict: holds.
- 18:12 UTC: Thm 9.6 Lemma 3.2, own numerical check `rev09t/thm96/commutator_indep.py` (complex points of V,
  random branches; not commutator.py): sigma_c^* F = s_c^2 F at 20 points x 9 cells; the commutator sign R(a,b) is
  constant, and -1 exactly for the collinear pairs; B has F2-rank 8 with the all-ones vector in its radical. Agrees.
- 18:14 UTC: Numbers of the LEDGER rows traced to r2's outputs: 7,442 = 4,582 + 1,500 + 800 + 500 + 60; 42,881 =
  18,281 + 20,000 + 3,000 + 1,600; 1,271,390 local factors and 107,362 global root numbers add up; controls 168/331,
  300/300, 151/300 as stated. **The "38 gaps" of CONFIRM.md and of LEDGER.md:340 is wrong: CONFIRM.md's own list has 31
  (r1: LF-G1..5, Delta-G1..5, GRL-G1..4 = 14; r2: G1.1..1.3, G2.1..2.6 = 9; r3: G1..G8 = 8).**
- 18:14 UTC: Scope test `rev09t/selmer/scope_test.py`: on the 364 coprime ratios m < 61 with m, n both odd
  (outside the proofs' hypothesis m - n odd) the Selmer rule disagrees with PARI on 364/364 and the E_LU closed form on
  183/364 (E_08's on 0). So the hypothesis is essential, and the claims of record that omit it are false as worded:
  LEDGER's Selmer row (no hypothesis), RESULTS_INDEX R-090-E08SEL, NOVELTY TP-4; RESULTS_INDEX R-090-ROOTNUM and
  NOVELTY TP-5 ("E_08, E_LU at every ratio"). The census has both-odd ratios (e.g. 991:263).
- 18:15 UTC: Delta, D2b (the Q1/Q2 correction in the tier C row), own PARI check `rev09t/delta/d2b_indep.py`: at
  a root of Q1 and of Q2, no degenerate form, no common root within {0,8}, {L,U}, {j,4}; each pair of {0,8} x {L,U} has
  exactly one common root, transversal, the other three forms non-zero there; the four roots distinct. Agrees.

## Verdicts (tier C justified by LEDGER's definition?)

LEDGER's tier C: a written proof in the tree, a separate review that found it holds, no essential step resting on an
unchecked quoted theorem or an outside computation. All seven have a written proof in the tree, a separate AI review
(r1/r2/r3, verdict "holds") and CONFIRM.md; the quoted inputs are textbook results named in each row (BLR, AEC,
Katz-Mazur, Mazur, Kummer theory, Hartogs, Matsumura/EGA) or papers whose used statements were checked against the
source (Loughran-Smeets (1.4), Lemma 3.11: r1 against the arXiv PDF; Rohrlich 1993 Props. 1, 2(iv), 3(ii)-(iii) and the
Prop. 5(i) sentence: r2 and, a third time, REV09-T, each through a text-extraction reader; the general sentence of
Prop. 3(ii) that the proof uses is legible). Every computation the proofs use is a program in the tree.

| item | verdict | label | independent check by REV09-T (new code, own method) |
|---|---|---|---|
| Lemma F | **holds** | extends R-G1-4-MULT; contains R-DES-25 (already C) | PARI `hyperellcharpoly` on the 26 pieces only (no atom model): 120 elliptic pairs and 6 genus-2 pairs distinct, 4 genus-2 classes simple, at all 18 ratios of `atoms_18`; atoms rebuilt from the recipes: S4b discriminants, part 5 identities, 15 distinct j |
| Δ = 1/2 | **holds** | extends RC-37 | D1, D2 (R_D, constants), D2b, D3 values and linear parts in SymPy/PARI; Q_p-points of fibres over x0 with p ‖ x0²+1 exist exactly for p ≡ 1 (mod 8) (36 primes), as δ = 1/2 predicts |
| generic-rank lower bounds | **holds** (tier capped by Lemma F, as stated) | extends RC-63/64; E_τ1, E_τ2 already A | atoms rebuilt; 24 sections on them over Q(r); 36 specialisations (3 ratios, one new) of infinite order (PARI `ellorder` 0, height > 0); negative control |
| E_08 Selmer rule | **holds with gaps** (the claim of record omits the hypothesis; M1) | extends RC-56, DES-17 | rule transcribed from Theorem 1 vs PARI 2.17.4 `ellrank` on 1,914 new ratios: 0 mismatches; outside the hypothesis 364/364 mismatches |
| root-number closed forms | **holds with gaps** (index and novelty register overstate the scope; M2) | extends RC-65, PRIME2 | 3,930 ratios (1,000 random m < 10⁸), 91,139 local factors vs PARI: 0 mismatches; outside the hypothesis E_LU fails on 183/364 |
| low degree (genus 2-4) | **holds** | extends RC-24 | the 18 tangent conics and their (n_t, b, r, g); the six discriminants of Prop. 4.3 (v) from the parametrisation and the three identities found by linear algebra |
| Theorem 9.6 | **holds with gaps** (Rule 0 citation missing; S3) | for Ṽ: extends M3-S (LEDGER row 249, tier D); for Z: extends RC-25 | a third implementation in a third chart (exact FLINT rank): m = 0, 2, 3, 4 tables equal to w3's and r3's character by character (245 zeros at m = 4); m = 2 again in a fourth chart; Lemma 3.2's commutator signs numerically |

Verdict counts: **4 hold, 3 hold with gaps, 0 fail.** No item goes back to tier D. The gaps are in the wording of the
claims of record outside the proofs; no proof step was found wrong. The writers' cheap programs were also rerun at
0a7734b (12 programs, outputs equal), and all ten SHA256SUMS pass.

## Findings, ranked, with exact replacement text (I edited nothing in the tree)

### Must

**M1. The Selmer rule is stated without its hypothesis.** The proof (`tier_c_w2/PROOF.md` §0) assumes `gcd(m, n) = 1`,
`m − n` odd. The rule is false outside it (REV09-T `rev09t/selmer/scope_test.py`: PARI disagrees on all 364 coprime
ratios `m < 61` with `m`, `n` both odd), and the census has such ratios (991:263). Label: already in repo (the proof),
wording fix.
- `LEDGER.md:357`, old: ``| **`E_08`'s 2-Selmer group is the kernel of an explicit `F₂`-matrix of Legendre symbols** (unknowns``
  new: ``| **For coprime `m, n` with `m − n` odd, `E_08`'s 2-Selmer group is the kernel of an explicit `F₂`-matrix of Legendre symbols** (unknowns``
- `LEDGER.md:357` (end of the row), old: ``the fixes confirmed by a separate pass (`reviews/tier_promotions_0.9.0/CONFIRM.md`) |``
  new: ``the fixes confirmed by a separate pass (`reviews/tier_promotions_0.9.0/CONFIRM.md`); REV09-T: its own transcription of Theorem 1 against PARI 2.17.4 `ellrank` on 1,914 further ratios (all 1,314 with `m ≤ 80`, 600 random `m < 10⁶`), 0 mismatches; with `m`, `n` both odd the rule fails (364 of 364 ratios `m < 61`) |``
  (that string is unique in line 357; it also occurs in other rows, so edit line 357 only)
- `docs/RESULTS_INDEX.md:419`, old: ``| R-090-E08SEL | `E_08`'s 2-Selmer group is the kernel`` new: ``| R-090-E08SEL | For coprime `m, n` with `m − n` odd, `E_08`'s 2-Selmer group is the kernel``
- `NOVELTY.md:459`, old: ``| TP-4 | `E_08`'s 2-Selmer group as the kernel`` new: ``| TP-4 | For coprime `m, n` with `m − n` odd, `E_08`'s 2-Selmer group as the kernel``

**M2. The root-number closed forms are said to hold "at every ratio".** LEDGER:358 is right ("every coprime
opposite-parity ratio"); the index and the novelty register are not: with `m`, `n` both odd the `E_LU` form disagrees
with PARI on 183 of 364 ratios `m < 61`. Label: already in repo (LEDGER's wording), fix the derived documents.
- `docs/RESULTS_INDEX.md:420`, old: ``of `E_08`, `E_LU` at every ratio and`` new: ``of `E_08`, `E_LU` at every coprime ratio with `m − n` odd and``
- `NOVELTY.md:460`, old: ``of `E_08`, `E_LU` (every ratio) and`` new: ``of `E_08`, `E_LU` (every coprime ratio with `m − n` odd) and``

### Should

**S1. "38 gaps" is 31.** CONFIRM.md's own list: r1 14 (LF-G1–G5, Δ-G1–G5, GRL-G1–G4), r2 9 (G1.1–G1.3, G2.1–G2.6),
r3 8 (G1–G8). CONFIRM.md (a record) keeps its first line; the texts that quote it:
- `LEDGER.md:340` old `every item holds; 38 gaps, of wording` new `every item holds; 31 gaps, of wording`
- `CHANGES.md:5` old `every item holds; 38 gaps, of wording` new `every item holds; 31 gaps, of wording`
- `reviews/README.md:126` old `all 38 gaps addressed` new `all 31 gaps addressed (its first line says 38; its list has 31)`
- `reviews/tier_promotions_0.9.0/README.md:29` old `every one of the 38 gaps addressed` new `every one of the 31 gaps addressed (its first line says 38; its own list has 31: r1 14, r2 9, r3 8)`

**S2. The moonshot README still says "Tier D throughout"** and its table gives Lemma F and Δ = 1/2 tier D only.
`experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/README.md`:
- line 8, old `**Tier D throughout, not counted,` new `**Tier D throughout except Lemma F and Δ = 1/2 (tier C since 0.9.0, below), not counted,`
- line 62, old `| D (written; the fibre's field data recomputed by REV25-C) |` new `| D (written; the fibre's field data recomputed by REV25-C); C since 0.9.0 (`tier_c/delta_half/`) |`
- line 68, old `| D (written; computations by one program, PARI, with a Sage/eclib second program for the closures) |` new `| D (written; computations by one program, PARI, with a Sage/eclib second program for the closures); Lemma F itself C since 0.9.0 (`tier_c/lemma_f/`; `LEMMA_F_NOTE.md` §4 stays D) |`

**S3. Rule 0: `H⁰(Ṽ, S²Ω) = 0` was already in the repository** (LEDGER row "M3-S and the last column of
`MOONSHOT_M3.md` §10.3", line 249, tier D: for every character no regular symmetric 2-differential on `Ṽ`, p18's exact
retest). The promoted row and the topic README do not say so, and the README labels Theorem 9.6 "new … uses G1-Z",
which the tier C proof no longer uses.
- `LEDGER.md:360`, old ``| standard facts only (no Remark G; M3-12 and G1-Z not used as inputs);`` new ``| for `Ṽ` already in the repository at tier D: row "M3-S and the last column of `MOONSHOT_M3.md` §10.3" (no regular symmetric 2-differential on `Ṽ` in any character); standard facts only (no Remark G; M3-12 and G1-Z not used as inputs);``
- `LEDGER.md:360`, old ``the repository's `q5/count_m*.txt` agree |`` new ``the repository's `q5/count_m*.txt` agree; REV09-T: a third implementation in a third chart (`λ = E + 3α − 7β`, exact FLINT rank, written without reading the other two) gives the same table for `m = 2, 3, 4`, character by character |``
- `experiments/curves_on_the_surface/genus2/README.md:50`, old ``| Theorem 9.6 (`H⁰(Z, S²Ω_Z) = 0`) | **new** (to the repository; uses G1-Z, NOVELTY G1-20-2) |`` new ``| Theorem 9.6 (`H⁰(Z, S²Ω_Z) = 0`, `H⁰(Ṽ, S²Ω) = 0`) | for `Z` **new** (to the repository); for `Ṽ` **extends** M3-S (LEDGER, tier D) by a written proof; `G2.md`'s proof uses G1-Z (NOVELTY G1-20-2), the tier C proof (`tierC/thm96/`) re-derives it |``
- `NOVELTY.md:462`, old ``| standard facts only | **extends** RC-25:`` new ``| standard facts only | **extends** RC-25 and, for `Ṽ`, M3-S (LEDGER row "M3-S and the last column of `MOONSHOT_M3.md` §10.3", tier D):``

**S4. Outdated count wording.** `experiments/curves_on_the_surface/genus2/README.md:25`, old
`(Theorem 9.6, modulo one implementation of the counts; tier C since 0.9.0, above)` new
`(Theorem 9.6; tier C since 0.9.0, above, with exact counts over ℚ by two constructions)`

### Nit

**N1. "admissible" is undefined** in LEDGER and GLOSSARY (it is `joint.gp`'s filter, which includes `4 | mn` by
definition). `LEDGER.md:358`, old `(which includes every admissible ratio)` new `(which includes every coprime ratio with
m − n odd that obeys the edge-norm law `IsMSS.edge_norm`, since then m² + n² ≡ 1 (mod 8))`.

**N2. "39 pieces".** Lemma F calls the 26 curves `C_T` pieces and the 39 quotients atoms. `README.md:158`, old
`splits into 39 pieces in 20` new `is isogenous to a product of 39 atoms in 20`.

**N3. Lemma F row: cite the part already at tier C.** `LEDGER.md:354`, old `is Lemma F's E′. Written proof` new `is
Lemma F's E′ (the piece 084, Jac(y² = F0·F8·F4) ~ E′² over ℚ(m, n), was already tier C: DES-25,
`XEXC_GEOMETRY.md` §3, review z24). Written proof`.

**N4. Rohrlich, a third reading.** `LEDGER.md:358`, at the end of the row, old `its own derivation) |` new `its own
derivation); REV09-T read Rohrlich's Prop. 3(ii) a third time (same kind of text reader): the general sentence
"W_p(E) = χ_{d,p}(−1)" that the proof uses is legible, only the "in particular, if p is odd" display is cut; PARI 2.17.4
`ellrootno` on 3,930 further ratios, 91,139 local factors, 0 mismatches |`

**N5. The condition.** When the owner accepts this review, the section heading `LEDGER.md:336`
`(5 December 2026; tier C, conditional on 0.9.0's hostile review; not counted)` can become `(5 December 2026; tier C
since the hostile review REV09-T of 0.9.0 passed all seven; not counted)`, and the per-row words "conditional on
0.9.0's hostile review REV09-T" likewise; that is the owner's decision, not this review's.

## Kill tests (what would falsify each claim; tried?)

| claim | falsifier | tried | outcome |
|---|---|---|---|
| Lemma F exactness | two classes with equal Frobenius at every prime; a genus-2 class reducible at every prime | yes, 18 ratios, primes < 400, from the pieces | none; planted duplicate and non-square controls caught |
| Lemma F S4b, part 5 | an atom singular at a good r; a wrong twist or j | yes, over Q[r] | none; wrong twist (+1) rejected |
| Δ = 1/2 | a Q_p-point over x0 with p ‖ x0²+1, p ≡ 5 (8), or none for p ≡ 1 (8); non-square c_T | yes, 36 primes; D1-D3 | none |
| GRL | a section of finite order at some good r | yes, 3 ratios | none; E_08 control has order 4 |
| Selmer rule | any ratio where PARI's 2 + R + s differs | yes, 1,914 | none inside the hypothesis; all 364 outside it |
| root numbers | any global or local factor differing from PARI | yes, 3,930 ratios | none inside the hypothesis; E_LU 183/364 outside it |
| low degree | a conic with (b, r) = (5, 3); a cubic case where the D_c do not force κ = 0 | yes | none |
| Thm 9.6 | some h_T(2) > 0; more than 15 characters with h_T(4) > 0; a chart-dependent count | yes, 4 charts for m = 2, 3 charts for m = 4 | none |

## What is not done
- The long writer programs (`lf_frob18.sh`, `compare_selmer.py`, `compare_rootnum.py`, `orbi_affine.py 4`,
  `r3_run_all.py 4`) were not rerun; my own independent programs replace them.
- Gusić–Tadić upper bounds, `LEMMA_F_NOTE.md` §4, E″ and E′ at v₂(mn) = 1, genus 3 at d = 4, 5, twists by π₁(Z):
  outside the promotions, not reviewed.
- No person has read any of this; my checks are an AI model's.
- 18:19 UTC: findings written; every old string of the replacement texts checked to occur exactly once on
  its stated line at 0a7734b; AI-authorship header added to every file of `rev09t/` (outputs included).

## Final

18:19 UTC, 5 December 2026 (well before the 04:00 hard stop; nothing left running).
**Bottom line: all seven promotions hold; none goes back to tier D.** 4 hold, 3 hold with gaps (wording of the
claims of record, not proof steps): M1 the Selmer rule's LEDGER/index/novelty rows omit "coprime, m − n odd" (the rule
fails on 364/364 both-odd ratios); M2 the index and novelty register say the root-number forms hold "at every ratio"
(E_LU fails on 183/364 both-odd ratios); S1 "38 gaps" is 31; S2 the moonshot README says "Tier D throughout"; S3 Rule 0:
H⁰(Ṽ, S²Ω) = 0 was already in the repository at tier D (M3-S) and the Theorem 9.6 row and genus2 README do not say so;
S4 and N1-N5 wording. Each item has an independent check by REV09-T's own code (scratch `<workspace>/rev09t/`,
git, 13 commits). Not done: long writer programs not rerun (replaced by my own checks); no person has read anything.
