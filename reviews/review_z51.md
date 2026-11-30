> Integrator's note (I16c, run 16): scripts and outputs in `experiments/referee_z51/`, copied flat (the scripts find the repository from their own path when their folder sits in `experiments/`; their fallback paths under `/home/claude/conductor/` and those of `final_runs.sh`, `l8/run.sh` are the reviewer's working copies, a record); the compiled binaries `l8/hgfix_k1` and `hc1/hgm_sweep` are not committed. The `xf7/`, `r223/`, `fixes/`, `goal4/` scripts named below are `rootno.py`, `check223.py`, `check_applied_nf.py`, `reconcile.py` there. In `check223.py`, `check_applied_nf.py`, `reconcile.py` the integrator changed `_H.parents[1] / 'research-pairing'` to `_H.parent / 'research-pairing'` (the flat copy sits in `experiments/`; outputs then equal to the committed ones). Written by an AI model, not read by a person.

Written by an AI model (z51), not read by a person.

# z51 report

Started: Sun Nov 29 18:49:17 UTC 2026. Hard stop 23:30 UTC.

## Progress
- 18:49 read briefs; starting with tree layout.
- 18:52 task 6: cmp of the untrusted rerun outputs (`r18cp2/runs/l8/rerun1e9/`) with the committed sweeps: both identical. Read `hgfix_k1.c`, `hc2_indep.py`, `hc2_rerun.py`: a port of the same algorithm (same steps, shapes, counters), new code. Started my own full rerun to 1e9 from the source (my build, my temp dir).
- 18:55 tasks 3/4: read NINE_RATIOS.md, NR_LEMMA.md, X9 report and LEANABLE_ROUTES.md. Goal-4 numbers reconcile (X9 counts a square-type ratio only through a partner inside the list; the research goes to members beyond m = 3000). Details below.
- 18:57 task 6: my own rerun from the committed source (`hgfix_k1.c` built here with gcc 13.3.0, `hc2_indep.py`, `hc2_rerun.py`; `/home/claude/conductor/z51/l8/run.sh`): 0–1e8 in 26 s, 1e8–1e9 in 219 s; `cmp` with `sweep_0_1e8.txt` and `sweep_1e8_1e9.txt`: both identical; 0 primes deferred. 
- 18:57 task 1 started: `p_vs_xf.py 700 200` (all prime triples r < 700, both summands, PARI ellrank on all, exact pairing of rank_second.py on 200 per side at k = 5 mod 8, 50 per side at k = 1 mod 8).
- 19:00 task 5: `fixes/check_applied_nf.py`: the normal_form applied in pub16 (R14, z41) = the round-14 patch = elim7.normal_form on 428 of 428 patterns (no 2a support has n = 0, the only place where the two codes could differ). `patch --dry-run` of `normal_form.patch` on pub16's file: hunk FAILS (superseded). Errata 3 (z41 R9, R10), 4 (z47 R7), 5 (z47 R1: 194), 7 (z48: 1.22) are already in pub16.
- 19:03 task 3: L4's `CensusLocalStep.lean` and K2's `NoMSS195Final.lean` are in `int16_lean`/`int16_k2` (I16b merges), not in pub16 at 9686c1a. L4 gives the class of `Vb = v⁴Q_b(−iu/v)`, `Q_b = L1L3L5L6`, from four-form boxes plus the norm `u² + v²` at 195, 440, 223, 719 only.
- 19:08 task 4: `goal4/reconcile.py` (parses NR_beyond.txt and X9's §7 list): X9's 31 closed = round 14's 30 "plain, member inside the list" + (2793,424) (X9's sextic quotient on the ratio itself); 0 differences the other way. Round 14's 36 plain = X9's 31 + 5 ratios whose member has m > 3000: (2077,1764)→(3841,313), (2257,1176)→(3433,1081), (2624,657)→(3281,1967), (2775,2128)→(4903,647), (2805,212)→(3017,2593). 41 = 36 + 5 by rank_second.py's exact pairing: (1161,560), (1672,1575), (1721,601), (2337,784), (2583,1144). Need a pairing: (2303,96), (2399,2207), (2400,1679), (2993,1824).
- 19:07 task 1 done (`p_vs_xf.py 700 200`, 554 s; output `p_vs_xf_700.txt`, rows `p_vs_xf_rows_700.jsonl`; rerun by `final_runs.sh` at 19:37 with the final script, same counts, `# matches`): every prime triple with r < 700, both summands. Hypotheses: P's and XF-4's select exactly the same curves (0 mismatches). Pairing case (dim Sel² = 4): k ≡ 5 (mod 8): 605 curves (306 E, 299 T), k ≡ 1: 584; on all 1,189 the five predictions agree (P congruence, P symbol form with true quartic symbols, XF-3 product, XF-4 (p,q,k) form, PARI ellrank); exact pairing of rank_second.py: 398 of 400 at k ≡ 5 agree (2 refused by its real-place sampler), 99 of 100 at k ≡ 1 (1 refused). Minimal case: 1,176 curves, PARI (R, s) = (0, 0) on all. XF's remark holds: at k ≡ 5 every class of (p, q, k) mod 16 (4 classes) and mod 32 (16) contains both values. No disagreement with P.
- 19:10 task 2: `xf8_union.py 30000` (45 s): own Rédei corank, own S3, own pairing laws; Theorem E's `cand` and Theorem G's `crit_side` imported. Reproduced: 5,356; R1 2,030; rank 0 2,153; (A) 3,051; (A′) 4,412; S3 3,436; U 1,162; U′ 1,695; XF-8 1,331. (A) ⇒ S3 on all 5,356. Union U′ ∪ XF-8 = 1,774; (A′ or S3) and rank 0 = 1,838.
- 19:11 task 2: `l_laws.py 6000 300` (11 s): own p-adic sampler; L1 (435,537 local points, split and inert), L2k 150,203, L2a 296,987, L3 71,875: 0 violations; controls show the single classes and `χ(d0d8)` (p ≡ 5 mod 8), `χ(d8d4)` (ε = −1) vary.
- 19:12 XF-7: `xf7/rootno.py 60`: root number = (−1)^{|A|+|B₁|+|K|} on 1,442 curves (PARI ellrootno), 0 failures.
- 19:13 task 3: `r223/check223.py`: the new (223,167) route: Q(223/167) = 0, d·Q(0) = −(223·167)², Jac(Y² = −223·Q) has the minimal model of the stated curve in both cases; PARI ellrank [0,0,0], torsion (ℤ/2)²; not isogenous to the chain's (223,167) curve (a_p differ).
- 19:14 CI lines of NOTES_L8 run: 0.9 s build, 0.9 s, 13.6 s, 3.3 s, all pass. HC1 block 52–53·10⁶ rerun from source running (for cmp with the untrusted output).
- 19:21 task 6: HC1 block (5.2·10⁷, 5.3·10⁷] rerun from the committed `hgm_sweep.c` (sha256 cc0557fa…, my build, 606 s): byte-identical to the untrusted `r18cp2/runs/l8/hc1/sweep_52000000_53000000.txt`.
- 19:23 task 2: `xf4_composite.py 300 480`: XF-4 on 1,044 fresh curves with composite b (all primes 7 mod 8), 300 ≤ max(r, |s|) < 480: PARI agrees on all (517 minimal, 527 pairing case: 253 product −1, 274 product +1).
- 19:25 CI-size runs timed (all exit 0, `# matches`): p_vs_xf.py 60 3 4.8 s; xf8_union.py 3000 1.1 s; l_laws.py 2000 100 1.5 s; xf7/rootno.py 40 0.5 s; xf4_composite.py 300 330 4.8 s; r223/check223.py 0.1 s; fixes/check_applied_nf.py 0.4 s; goal4/reconcile.py 0.03 s.

## Findings

Notation. X8: `r > s > 0` coprime of opposite parity, `a = r² + 2rs − s²`, `b0 = r² − 2rs − s²`, `b = |b0|`,
`k = r² + s²`; `E: y² = x(x + a²)(x − b²)`, `E⁽⁻¹⁾: y² = x(x + b²)(x − a²)`. XF: `(r′, s′)`, `r′` odd `> 0`, `s′` even
of either sign, `a′ = r′² − 2r′s′ − s′²`, `b′ = r′² + 2r′s′ − s′²` (signed, `≡ 1 mod 8`), `E(α, β): y² = x(x + β²)(x − α²)`.
Dictionary (checked on every prime triple `r < 700`): X8's `E` is XF's `E(α, β)` with `|α| = b`, `|β| = a`, and
`(r′, s′) = (s, −r)` (`s` odd), `a′ = −b0`, `b′ = −a`; X8's `E⁽⁻¹⁾` is `|α| = a`, `|β| = b`, with `(r′, s′) = (r, −s)`,
`a′ = a`, `b′ = b0` (`s` even) or `(r′, s′) = (s, r)`, `a′ = −a`, `b′ = −b0` (`s` odd). XF's `p = |α|`, `q = |β|`.

### 1. Theorem P against XF-4 — P holds; XF-4 holds; the "possible disagreement" does not exist

Restated with every hypothesis. **P (E side):** `a, b, k` prime, `s` odd (⇔ `a ≡ 7 mod 8`), `(b/k) = +1`; then the
pairing on `Sel²(E)/E[2]` is `(b/k)₄·(k/a)^{[(b/a) = −1]}`, `= −1` iff `r + s ≡ 7, 9, 11, 13 (mod 16)`. **P (twist):**
`a, b, k` prime, `b ≡ 7 (mod 8)`, `(a/k) = +1`; `= −1` iff `X ≡ 7, 9, 11, 13 (mod 16)`, `X = r − s` (`s` odd), `r + s`
(`s` even). **XF-4 (prime triple):** `p = |α|`, `k`, `q = |β|` prime, `q ≡ 7 (mod 8)`, `(k/p) = +1` (⇔ `a′ ≡ 1 mod 16`);
pairing `t₂·t_p·t_q` (XF-3), i.e. `k ≡ 1 (8)`: `−1` iff `p ≡ 15, 17 (mod 32)`; `k ≡ 5 (8)`: `t_p·(p/q)`.
- P's hypotheses do **not** exclude `k ≡ 5 (mod 8)`: on the E side it is `r ≡ 2 (mod 4)`, P's second exceptional
  class (`r + s ≡ 3, 5 mod 16`); `(b/k) = +1` forces `r + s ≡ ±3 (mod 8)`, so P reads `−1` iff `r + s ≡ 11, 13 (mod 16)`.
- Under the dictionary the two sets of hypotheses select the same curves (0 mismatches).
- `p_vs_xf.py 700 200`: all 2,365 prime-triple curves with `r < 700` on the side where `β ≡ 7 (mod 8)`; 1,176 with
  `(k/p) = −1` (PARI `(R, s) = (0, 0)` on all); 1,189 in the pairing case, **605 with `k ≡ 5 (mod 8)`** (306 E, 299
  twist) and 584 with `k ≡ 1`. On all 1,189 the five predictions agree: P's congruence, P's symbol form computed with
  true quartic symbols, XF-3's product (own code), XF-4's `(p, q, k)` form, and PARI `ellrank` (`R + s = 2`, `s = 2` iff
  `−1`). The repository's exact pairing (`scripts/g1_full/rank_second.py`, as in X8's `ct_check.py`): **398 of 400
  at `k ≡ 5`** and 99 of 100 at `k ≡ 1` agree; 3 refused by its real-place sampler ((182,75), (193,80), (442,183),
  twist side; the first two are X8's known refusals). Fresh range (`p_random.py`, PARI only): 300 random prime-triple
  curves with `1000 ≤ r < 4000` and 200 with `10⁴ ≤ r < 3·10⁴`, all at `k ≡ 5 (mod 8)` in the pairing case: P = XF-3 =
  PARI on all 500.
- Why there is no conflict: XF-4 is "not a congruence in `(p, q, k)`" (true: at `k ≡ 5` each of the 4 classes of
  `(p, q, k) mod 16` and each of the 16 classes mod 32 contains both values), but P is not stated in `(p, q, k)`; it is a
  congruence in X8's `(r, s)`, where `(p/q) = (−1/r′)·sgn(a′)^{[s′<0]}` (XF-2) is a function of `(r, s) mod 4` and of
  the side. XF §8 already allowed this ("if it is stated in `(r, s)` modulo 16 it may be the same law"); it is.
- No corrected statement; **no recount**: U's 1,162 and U′'s 1,695 use (B) by Theorem B only (`family.py`,
  `family_G.py` call `redei_dim`, not P). With P added to (B): U = 1,165 (own count).
Verdicts: Theorem P **holds** (on 1,189 + X8's 572 + z45's 800 curves; tier unchanged: C, Cassels' formula and the
quartic supplementary law quoted, z45's derivation gaps stand). XF-3/XF-4 **hold** (as tested; tier C with T1–T4
quoted, T4 at 3–11 not proved, the factor at 2 for `s′ ≡ 2 mod 4` by an enumeration in PARI's `t_PADIC` model; z51
adds 1,044 fresh composite-`b` curves, 300 ≤ max(r′, |s′|) < 480, PARI 1,044/1,044). The "possible disagreement"
(ROUND14 notes Goal 2 (b), EXCEPTIONAL_FAMILY §0 item 4 and §8) **fails**.

### 2. XF-8, the union with U/U′, step (C), XF-7

- **L1, L2k, L2a, L3: hold.** Proofs re-read line by line (they use only the images of `γ0, γ8, γ4′` under `i ↦ ±ι`
  modulo `p`, and the global facts that `d0, d8, d4` are rational and `d4 ∈ {1, 2}`). Own sampler (`l_laws.py`, no
  repository code): 1,043 square-type ratios `m ≤ 6000`, every prime of `mn`, of `m² − n²` (`≡ 1 mod 8`) and of `k`,
  random primitive `(u, v)` mod `p¹⁰` with `F0`, `F8`, `2(u² + v²)` squares in `ℚ_p` (a larger set than the true local
  points: `L`, `U` not imposed): L1 435,537 points (split and inert), L2k 150,203, L2a 296,987, L3 71,875: **0
  violations**; both embeddings give the same class at all 595,677 split-prime points. Controls: `χ(d0)` takes both
  values; `χ(d0d8) = −1` occurs at `p | k`, `p ≡ 5 (8)` (19,466); `χ(d8d4) = −1` occurs in L3 (55,422: `ε_ℓ = −1`).
  One precision: `χ_ℓ(d4) = 1` is global (`d4 ∈ {1, 2}`), not local (35,871 local points have `γ4′` a non-square at
  `ℓ`); S3 uses it correctly.
- **Counts reproduced exactly by own code** (`xf8_union.py 30000`, own Rédei corank, own S3, own pairing laws;
  Theorem E's `cand` and Theorem G's `crit_side` imported unchanged): 5,356 ratios; rank 0 by XF-1 2,030, by XF-1 or
  XF-4 2,153; S3 3,436; (A) 3,051; (A′) 4,412; U 1,162; U′ 1,695; **XF-8 1,331** (1,306 with XF-1 alone).
- **Comparison.** X8's files list only the first 40 ratios, so the lists were recomputed (counts equal to X8's).
  (A) ⇒ S3 at all 5,356 ratios, so **U ⊂ XF-8** (all 1,162). XF-8 ∖ U′ = 79: 59 where S3 holds and (A′) fails
  (54 with rank 0 by XF-1, e.g. (408,145), (2193,376), (3196,1053), (3293,3276); 5 by XF-4 with composite `b`, e.g.
  (272,225), (3920,801)), and 20 where (A′) holds but rank 0 needs P or XF-4 (e.g. (132,85), (165,52), (325,228)).
  U′ ∖ XF-8 = 443 ((A′) holds, S3 fails). **Union U′ ∪ XF-8 = 1,774 of 5,356**; with the pairing laws allowed on both class sides,
  `(A′ or S3) and rank 0` = **1,838** (34.3 %); 315 ratios have a rank-0 summand and neither class law. Census: none of
  the 9 open ratios is added ((609,200), (627,364) satisfy S3 and (A) but no summand has rank 0 by XF-1/XF-4/P;
  (195,28) only through U′; (440,279) (A′) without rank 0; (861,620) neither).
- **Step (C).** XF-8's conclusion (`Q_b(s0)` a square in `ℚ(i)`, i.e. a `K`-point of `Y² = Q_b(s)`) is exactly the
  input of X8's R3, on the same two summands `E(a, b)`, `E(b, a)`; R3 is uniform in `(r, s)` and needs only rank 0 of
  one summand, however proved (z45: holds; Najman quoted, Najman-free when `65 ∤ k`). So "given step (C)" is
  discharged by R3; then steps (6)–(7) of Theorem U's proof (degenerate `t`, Lean `partner_forms`) close the partner.
  Tier of the 1,331: C (class step: Theorem E per form, LL-2, L1–L3 by hand; rank: Theorem B, or Cassels' formula
  quoted for the 25 pairing cases; R3), as U.
- **XF-7: holds with gaps.** (i) Corollary 4 (`w = (−1)^{|A|+|B₁|+|K|}`) agrees with PARI `ellrootno` on 1,442 curves
  (`xf7/rootno.py 60`). (ii) "Any proof that `E(a, b)` has rank 0 … proves `w = +1`" needs `Ш(E)[2^∞]` finite (the
  2-parity theorem is about the `2^∞`-Selmer corank); it is right for every proof by descent, by the Cassels–Tate
  pairing or by `L(E, 1) ≠ 0`. (iii) "So any infinite family needs the parity problem solved" is an assessment that
  overlooks statistical methods: for quadratic-twist families with full 2-torsion (Heath-Brown on congruent numbers;
  Swinnerton-Dyer; Kane; named from memory, not opened) a positive proportion of rank-0 twists is proved without any
  sieve control of the parity of individual members. No such theorem is known to me for this non-isotrivial family,
  and none was tried; but the parity argument does not exclude it.

### 3. NINE_RATIOS.md: F1, F2, F3, NR-1, the (223,167) route, and Lean

- **F1 (five-class step 3 for quartics with exactly one of `L5`, `L6`): holds; already in the repository** as
  z46's gap (chain step 4′, X9's `README.md` and `LEANABLE_ROUTES.md` §1, LEDGER row "X9: candidate rank-0 routes",
  NOVELTY CEN-30). Nothing there must change. What must not be written: that L4's Lean local step supports these
  routes (see Lean below).
- **F2 ("its own quartic", not "its own d"): holds, but only against the round-14 prompt's summary.** The repository
  never says "its own `d`" (grep of LEDGER, SECOND_DESCENT_CHAIN, NOVELTY, X9's folder: 0 hits); step 4′ already says
  "Each case needs its own summand of rank 0 and its own step 8; the two may use different quartics", and every X9
  route uses the mirror quartic (`L1L2L3L5`/`L1L3L4L6`, `q₊L3L5`/`q₊L2L5`, `L1L3L4L5`/`L1L2L3L6`). No change. F2's
  PARI numbers for the same-quartic alternative were not rechecked (no text depends on them).
- **F3 (`t ∈ {0, ∞}`, not only `t = 0`): wording only; no change.** "Step 8 only degenerate `t`" (LEDGER, NOVELTY,
  X9 README) is right. X9's log and z46 say "only `t = 0`" for case `t = 0`, where `t = ∞` has the other tuple and is
  z46's special point `x = 0`; NR-1(2)'s formulation (`T = O`: `s0 = −s0`) returns `{0, ∞}` in each case. Both right.
- **NR-1: holds** (proof re-read; part 2's list `{r, −r, s(T)}` of special values can be `{r, s(T)}`; harmless).
- **The new second route for (223,167)** (`L1L3L4L6`, `d = −223`; mirror `L1L2L3L5` per the sheet): **holds as
  checked**: `Q(223/167) = 0`, `d·Q(0) = −(223·167)²`, the Jacobian of `Y² = −223·Q(s)` has the minimal model of the
  stated `y² = (x − 15782522781480)(x − 17684119744200)(x − 62848260361965)` in both cases, PARI `ellrank` `[0, 0, 0]`,
  torsion `(ℤ/2)²`; not isogenous to the chain's (223,167) curve (`a_p` differ), so it is a second rank input. It needs
  the five-class step 3 (contains `L6` only); five-class step 3 and the last step not rerun here.
- **Lean, precisely.** In the run-16 Lean tree (`int16_lean`, merges I16b; not in pub16 at 9686c1a): L4's
  `CensusLocalStep.lean` gives, for coprime `u, v` with the five norms squares, the class of
  `Vb = v⁴·Q_b(−iu/v)`, `Q_b = L1·L3·L5·L6`, from four-form boxes and the norm `u² + v²` (`class_195_28`,
  `class_440_279`, `class_223_167`, `class_719_161`; `c = 1, 1, 37241, 115759`). `Q_b` contains `L5·L6 = u² + v²`, so
  four classes suffice for it. K2's `NoMSS195Final.lean` closes (195,28) and (223,167) end to end from it (standard
  axioms; K2's main `lib audit` was left to I16b). Which routes need the five-class step: the case-split routes at
  (719,161) (`q₊L3L5`/`q₊L2L5`), (809,409), (991,263), and the new (223,167) route; through `partner_forms` also
  (440,279), (609,200), (627,364). **L4's theorems do not supply it** (no class of `γ4` alone, and no theorem at 809,
  991, 861). L4's 440 and 719 classes concern `Q_b`, whose summands have no rank-0 2-descent route (440: `L(E,1)`
  only; 719: both summands of `Y² = ±115759·Q_b(s)` have positive rank, PARI lower bounds 2 and 1 in X9's
  `routes_main.jsonl`). (861,620): `q₊L2L3`, four
  classes, Lean `structTable`. So "all nine still rest on step 3, which is not in Lean" **fails** for (195,28),
  (223,167), and is imprecise for (440,279), (719,161).

### 4. Goal 4 (the 45 ratios with `1000 < m ≤ 3000`): both counts are right; the research's "not reproduced" fails

`goal4/reconcile.py`: X9's 31 closed = round 14's 30 ratios "plain, member inside the list" + (2793,424) (X9: sextic
quotient on the ratio itself); none the other way. Round 14's 36 plain = X9's 31 + 5 ratios whose twice-square
member has `m > 3000`. 41 = 36 + 5 by `rank_second.py`'s exact pairing ((1161,560), (1672,1575), (1721,601),
(2337,784), (2583,1144)); 4 need a pairing ((2303,96), (2399,2207), (2400,1679), (2993,1824)). "31 = number of
distinct members" is a coincidence. Right wording: "31 (members inside the list, X9), 36 (members to `m ≈ 4900`,
round 14), 41 with the exact pairing; 4 need a pairing on a curve with one rational 2-torsion point". Caveat for both:
PARI-only ranks (X9: 7 of its 18 twice-square closures per z46; round 14: 9), step 3 by one program plus a session run
of `indep_class.py` (round 14), uncounted experiment.

### 5. review_fixes_r12_r13: nothing to apply

- The one-line patch (`(1, ea·eb, ea·ec)`) is right, but pub16 already has z41's R14 in another form
  (`e_up·e_dn`, `e_dn·ec` for `n < 0`); `fixes/check_applied_nf.py`: applied = patch = `elim7.normal_form` on 428 of
  428 patterns (no 2a support has `n = 0`, the only case where the two codes could differ). `patch --dry-run` on
  pub16's file: hunk 1 FAILED. **Do not apply.** The conductor reran `update_residual.py` after R14 (bb2ffa8:
  residual byte-identical), which answers the patch's "not re-run end to end".
- Errata 3 (z41 R9, R10), 4 (z47 R7), 5 (194 plants, z47 R1), 7 (1.22, z48) are already in pub16 with the same
  content. Erratum 6's "(HC2), which no reviewer has rerun above 10⁶" is now outdated (§6).

### 6. Checkpoint 2

- `cmp` of the untrusted `rerun_0_1e8.txt`, `rerun_1e8_1e9.txt` with the committed `sweep_0_1e8.txt`,
  `sweep_1e8_1e9.txt`: identical. **My own rerun from the committed source** (`l8/run.sh`: `hgfix_k1.c` built here,
  `hc2_indep.py`, `hc2_rerun.py`): 26 s + 219 s, `cmp` identical, 0 primes deferred.
- Code read: `hgfix_k1.c` is a port of `hgfix.solve_fixed(p, 1)` (same steps, shapes, signs and counters; candidate
  primes from `a, b, a ± b` tables and a sieve for `q² | a² ∓ 2ab − b²`, which forces `q ≡ 1 mod 8`: checked;
  exact 128-bit arithmetic with overflow flags; fourth-power test exact by CRT mod `2¹²⁸` and `2⁶¹ − 1`, valid since
  the norms stay below `2¹⁵⁰` here). `hc2_indep.py` re-implements the procedure from hgfix's docstrings with sympy, no
  import from hgfix, no PARI. So the code is independent, the **procedure is the same** (its correctness is Theorem
  HC, tier C, and z37's re-derivation). Only the seven aggregate counters are compared (the sweeps print nothing per
  prime), but they include 115,962,176 exact relation evaluations.
- HC1: the range recount for `M ≤ 10⁸` is right (I rechecked each bound; `T ≤ 729` from `5·13·17·29·37·41`; one
  understatement: `18M⁴` is formed in unsigned 128 bits and holds to `M ≈ 2.1·10⁹`, not "about 5·10⁸"; the binding
  bound is the signed 64-bit `|H| ≤ 3M²`, to about `1.75·10⁹`; `N(f) ≤ 4M²` is unsigned 64-bit, to about `2.1·10⁹`). One block, (5.2·10⁷, 5.3·10⁷], rerun from the committed
  `hgm_sweep.c`: byte-identical to the untrusted output (606 s). HC1 to 10⁸ is still running: no LEDGER change yet.
- **LEDGER's HC2 row can say "rerun to 10⁹ by a second implementation"**, not a bare "independently reproduced": see
  the replacement text below.
- CI lines of NOTES_L8 run as given: build 0.9 s; line 1 0.9 s; line 2 13.6 s; line 3 3.3 s; all pass.

## Verdicts (one line each)

| claim | verdict |
|---|---|
| Theorem P (X8), incl. `k ≡ 5 (mod 8)` | **holds** (1,189 prime-triple curves `r < 700`, 605 at `k ≡ 5`: PARI all, exact pairing 497 of 500, 3 refused; 500 random at `k ≡ 5` with `10³ ≤ r < 3·10⁴`: PARI all); no correction; U, U′ need no recount |
| XF-3/XF-4 (round 14) | **holds** as tested (z51: the 1,189 above and 1,044 fresh composite-`b` curves); tier C with T4 at 3–11 and the 2-adic enumeration as gaps |
| "XF-4 may disagree with P at `k ≡ 5 (mod 8)`" | **fails** (no disagreement; P is a congruence in `(r, s)`, XF-4 is not one in `(p, q, k)`; both true) |
| L1, L2k, L2a, L3 | **hold** (proofs re-read; 0 violations on ~955,000 own local points) |
| XF-8 (S3 ⇒ `d0·d8 = 2`) and the 1,331 | **holds**; 1,331 reproduced; step (C) = X8's R3 applies unchanged, so "given step (C)" is discharged |
| union with U/U′ | U ⊂ XF-8; U′ ∪ XF-8 = 1,774 (1,838 with the pairing laws on both class sides); no census ratio added |
| XF-7 | **holds with gaps** (needs `Ш[2^∞]` finite or a descent/L-value proof; "parity problem" is an assessment that ignores Heath-Brown-type statistics) |
| F1 | **holds**; already in the repository (z46) |
| F2 | **holds** against the prompt's summary only; no repository text says "its own `d`" |
| F3 | wording only; both "only degenerate `t`" and `{0, ∞}` are right |
| NR-1 | **holds** |
| new (223,167) route | **holds as checked** (curve, class, PARI rank bound 0, torsion); not isogenous to the chain's; needs five-class step 3 |
| "all nine still rest on step 3, which is not in Lean" | **fails** for (195,28), (223,167) (K2, L4 in the run-16 Lean tree); the case-split routes need the five-class step, which L4's four-class theorems do not supply |
| goal 4, "31 closed, 14 left" (X9) vs "not reproduced" (round 14) | X9's count **holds** (members inside the list); round 14's 36/41/4 **holds** (members beyond); "not reproduced" **fails** |
| review_fixes_r12_r13 | patch right but superseded (equal on 428/428; does not apply); errata already in pub16 |
| L8 checkpoint 2, HC2 to 10⁹ | **holds**: byte-identical (theirs and my rerun); same procedure, new code |
| L8 HC1 range recount for 10⁸ | **holds** (one understatement); block (5.2, 5.3]·10⁷ byte-identical on rerun |

## Replacement text

**R1.** `experiments/research-pairing/ROUND14_NOTES_2026-11-29.md`, Goal 2 (b), from "**Possible disagreement with
X8's Theorem P:**" to "the two differ there." →
"**Comparison with X8's Theorem P (review z51): no disagreement.** For prime triples with `k ≡ 1 (mod 8)` the law is
a congruence (rank 0 iff `p ≡ 15, 17 (mod 32)`); for `k ≡ 5 (mod 8)` it contains `(p/q)` and is not a congruence in
`(p, q, k)`, but `(p/q)` is a function of `(r, s)` modulo 4 and of signs (XF-2), and Theorem P is a congruence in X8's
`(r, s)`, `r > s > 0`. The two select the same curves and give the same value on all 1,189 prime-triple curves with
`r < 700` in the pairing case (605 with `k ≡ 5 (mod 8)`), as do PARI's `ellrank` and, on 497 of them, the
repository's exact pairing (`rank_second.py`; 3 refused at the real place)."

**R2.** `exceptional_family/EXCEPTIONAL_FAMILY.md` §8, second bullet, from "If Theorem P is stated in `p, q, k`" to
"may be the same law." → "Theorem P is stated in X8's `(r, s)` modulo 16, and it is the same law: review z51
compared the two on all 1,189 prime-triple curves with `r < 700` in the pairing case (605 with `k ≡ 5 (mod 8)`),
with PARI and, on 497, with the exact pairing: no difference." Same file, §0 item 4, after "when `k ≡ 5 (mod 8)`"
insert "(a congruence in X8's `(r, s)`; equal to X8's Theorem P on every prime triple tested, review z51)".

**R3.** `EXCEPTIONAL_FAMILY.md` §11, Theorem XF-8, "**and given step (C)**, the ratio and its partner are closed." →
"**and with step (C) = X8's R3** (`x8_exceptional_rank/X8_REPORT.md`: rank 0 of `E(a, b)` or `E(b, a)` forces
`t ∈ {0, ±1, ∞}` at every `ℚ(i)`-point of `Y² = Q_b(s)`, uniformly in `(r, s)`; review z45: holds), the ratio and its
partner are closed (review z51)." §11 Counts, "**S3 at 1,331**: closed by XF-8 given step (C)." → "**S3 at 1,331**:
closed by XF-8 with X8's R3; they contain all 1,162 ratios of X8's Theorem U ((A) implies S3 at all 5,356 ratios);
79 are not in U′; U′ ∪ XF-8 has 1,774 ratios, 1,838 with the pairing laws on both class sides (review z51)."
§11 "Step (C), what it is …", after "Every "closed" count here is conditional on it." add: "Review z51: X8's R3 is
this uniform version and applies to XF-8 unchanged (same curve, same two summands)."

**R4.** `EXCEPTIONAL_FAMILY.md` §7, XF-7 paragraph → "**XF-7 (summary of the obstacle).** Any proof that
`E(a, b)` has a finite `2^∞`-Selmer group for all `(r, s)` in an infinite set `Σ` (every proof by 2-descent, by the
Cassels–Tate pairing or by `L(E, 1) ≠ 0` gives this; rank 0 alone gives it only if `Ш(E)[2^∞]` is finite) proves
`(−1)^{|A| + |B₁| + |K|} = +1` on `Σ` (XF-1 Corollary 4, given the 2-parity theorem; Corollary 4 agrees with PARI's
root number on 1,442 curves, review z51). So no family cut out by congruences and sieve conditions can be certified
member by member without controlling that parity. Status: the implication is proved given the quoted parity theorem.
That no current technique produces such a `Σ` is an assessment, not a theorem: statistical methods (Heath-Brown;
Swinnerton-Dyer; Kane, for quadratic-twist families with full 2-torsion; named from memory) prove that a positive
proportion of a family has rank 0 without sieve control of the parity; nothing of the kind is known for this
non-isotrivial family, and it was not tried." `ROUND14_NOTES` Goal 2 (a), "Rank 0 forces the number of these primes
to be even (root number). So any infinite rank-0 family must control the parity of the number of prime factors of
the sextic form `abk`: the parity problem of sieve theory." → "A finite 2-primary Selmer group forces the number of
these primes to be even (root number). So a family certified member by member must control the parity of the number
of prime factors of the sextic form `abk`, which sieves cannot do (the parity problem); statistical methods of
Heath-Brown type are not excluded by this and were not tried (review z51)."

**R5.** `ROUND14_NOTES` Goal 2 (c), from "These 1,331 are closed *given step (C)*" to "the files being unavailable." →
"These 1,331 are closed with X8's R3 as step (C) (review z51). They contain U's 1,162 ((A) implies S3 at all 5,356
ratios); 79 are outside U′ (59 by the class step, 20 by the pairing law); U′ ∪ XF-8 = 1,774 of 5,356, and 1,838 with
the pairing laws allowed on both class sides; none of the 9 open census ratios is added."

**R6.** `nine_ratios_routes/NINE_RATIOS.md`, Counts paragraph, "**All nine still rest on step 3 of the chain (the
local step), which is not in Lean and was not re-run here.**" → "**All nine rest on step 3 of the chain.** In the
run-16 Lean tree (L4's `CensusLocalStep.lean`, K2's `NoMSS195Final.lean`; merged in I16b, not yet in this tree) step
3 is kernel-checked in its four-class form for the quartic `Q_b = L1L3L5L6` at (195,28), (440,279), (223,167),
(719,161), and (195,28), (223,167) are closed end to end. The NR-1 routes of (719,161), (809,409), (991,263) and the
second route of (223,167) use a quartic with exactly one of `L5`, `L6` and need the five-class step (F1), which no
Lean theorem supplies; (861,620)'s quartic `q₊L2L3` needs only four classes (Lean `structTable`)." Table row
(195,28), last column → "nothing beyond Lean, Mathlib and EllipticCurves in the run-16 Lean tree (K2); in the chain:
step 3, the `σ`-equation". `ROUND14_NOTES` Goal 3, last bullet "All nine still rest on step 3, which is not in
Lean." → "All nine rest on step 3; in the run-16 Lean tree it is kernel-checked (four classes, `Q_b`) at 195, 440,
223, 719, and (195,28), (223,167) are closed end to end (K2); the NR-1 routes need the five-class step, which no Lean
theorem supplies (review z51)."

**R7.** `NINE_RATIOS.md` §B, from "**Reconciliation with "31 of 45, 14 remain".**" to "without the conductor's
files." → "**Reconciliation with X9's "31 of 45, 14 left" (review z51).** X9 (`x9_plain_descent_routes/
LEANABLE_ROUTES.md` §7) closes a square-type ratio only through a partner inside the list: its 31 are this table's
30 ratios "plain, member with `m ≤ 3000`" and (2793,424), which X9 closes directly by a sextic quotient; its 14 left
are this table's 9 without a plain candidate and the 5 ratios whose member lies beyond `m = 3000` ((2077,1764),
(2257,1176), (2624,657), (2775,2128), (2805,212), members (3841,313), (3433,1081), (3281,1967), (4903,647),
(3017,2593)). That 31 is also the number of distinct members is a coincidence." `ROUND14_NOTES` Goal 4, from
"**The conductor's "31 closed, 14 left" was not reproduced**" to "14 = 45 − 31." → "X9's "31 closed, 14 left" is
reproduced exactly when square-type ratios are closed only through partners inside the list (30 here, plus X9's
sextic route for (2793,424)); members beyond `m = 3000` add 5 (36 plain), the exact pairing 5 more (41) (review z51)."

**R8.** `nine_ratios_sheets/SHEET_719_161.md` §2, "the only argument the repository has for this ratio (its table has
no direct closure; `E_a` has rank ≥ 2 here, `ea_rank_table.txt`)." → "the argument chosen here (`E_a` has rank ≥ 2
here, `ea_rank_table.txt`). Since run 16 there is also a direct route at (719,161): the case split of step 4′ of
`SECOND_DESCENT_CHAIN.md` with `q₊L3L5`/`q₊L2L5`, `d = 322`, rank 0 by a 2-isogeny descent (X9, review z46;
`../nine_ratios_routes/NINE_RATIOS.md`); it needs the five-class step 3." `SHEET_991_263.md` §2, "It is the only
argument in the repository (`LAST_PAIR.md` §1, Corollary; `audit/THEOREM_A_SHEET.md` item 8)." → "It was the only
argument in the repository before run 16 (`LAST_PAIR.md` §1, Corollary; `audit/THEOREM_A_SHEET.md` item 8); since
then (991,263) also has the case-split route of step 4′ (`L1L2L3L5`/`L1L3L4L6`, `d = 263`, full 2-descent,
`dim Sel² = 2`; X9, review z46), which needs the five-class step 3." `SHEET_809_409.md` §2, after the first sentence
add: "(Since run 16 also the case-split route of step 4′: `L1L3L4L5`/`L1L2L3L6`, `d = 809`, a full 2-descent over
`ℚ × ℚ(√2)` on a 2-isogenous curve, `dim Sel² = 1`; five-class step 3; X9, review z46.)"

**R9.** `LEDGER.md`, row "(HC2)": replace "the two sweeps themselves (6 and 63 CPU-minutes) not rerun; CI reruns
only `p^k ≤ 10⁶`, and no one has rerun the sweep above `10⁶`; tier D)" by "the two sweeps rerun to `10⁹` by a second
implementation with no shared code and no PARI (L8, round 18: `hgfix_k1.c` for `k = 1`, `hc2_indep.py` with sympy for
`k ≥ 2`, written from hgfix's docstrings, so the same procedure): every counter byte-identical to the committed
sweeps; rerun from the source by review z51 (4 min, `cmp` identical); tier D)"; its last column add "L8
`hgfix_k1.c`, `hc2_indep.py`, `hc2_rerun.py`, `hc2_indep_control.py`, `control_k1.py`; z51's rerun". Row "Seven
squares, two primes, `k, l ≤ 6`: the residual …": "(sweeps not rerun by any reviewer above `10⁶`)" → "(sweeps rerun to
`10⁹` by L8's second implementation and by review z51, byte-identical)". `review_fixes_r12_r13/NOTES.md` item 6,
"which no reviewer has rerun above 10⁶" → "rerun to 10⁹ by L8 and review z51 (byte-identical)".

**R10.** `x8_exceptional_rank/X8_REPORT.md` R8, end of "Checks": add "Review z51: on all prime triples with
`r < 700` (1,189 curves in the pairing case, 605 with `k ≡ 5 (mod 8)`) P equals XF-4 of research round 14 (another
derivation, other local factors), PARI's `ellrank` on all, the exact pairing on 497 of 500 (3 refused at the real
place)." LEDGER row "X8, Theorem P", last column: add "z51 `p_vs_xf.py` (1,189 curves `r < 700`, against XF-4,
PARI, exact pairing 497)".

**R11.** `experiments/l8-hc-extend/NOTES_L8.md`, HC1, "So the count holds to 10⁸, with margin. The tightest bound is
the 128-bit norm, which holds to about 5·10⁸." → "So the count holds to 10⁸, with margin. The tightest bound is the
signed 64-bit `|H| ≤ 3M²` (`hr`, `hi` in step A), which holds to about `1.75·10⁹`; the norm `18M⁴` (unsigned 128 bit)
and `N(f) ≤ 4M²` (unsigned 64 bit) hold to about `2.1·10⁹` (review z51)."

## LEDGER rows (proposed; tiers of LEDGER.md; nothing changes the census)

| statement | where | verification |
|---|---|---|
| **Round 14, XF-8: on the square type, if the finite criterion S3(m, n) holds (no `(D0, D8) ≠ (1, 1)` of coprime products of the primes `≡ ±1 (mod 8)` of `mn` passes the Legendre conditions L2k, L2a, L3), every five-form solution has `d0·d8 = 2`, so it is a `ℚ(i)`-point of `Y² = Q_b(s)`; with rank 0 of `E(a, b)` or `E(b, a)` (XF-1 = Theorem B, or the pairing laws P / XF-4) and X8's R3 the ratio and its partner are closed: 1,331 of 5,356 ratios `m ≤ 30000`, containing all 1,162 of Theorem U; with U′, 1,774 (1,838 with the pairing laws on both class sides); none of the 9 open** (run 16; not released; research round 14; tier C: L1–L3 by hand, Theorem E per form (z29), LL-2, R3 (z45), Cassels' formula quoted for the 25 pairing cases; review z51: holds, laws re-derived and tested on ~955,000 own local points, counts reproduced by own code) | `experiments/research-pairing/exceptional_family/EXCEPTIONAL_FAMILY.md` §11 | research `XF_class_law.py`; z51 `l_laws.py`, `xf8_union.py` |
| **Round 14, XF-3/XF-4: for `|a|`, `k` prime and every prime of `b` `≡ 7 (mod 8)`, the Cassels–Tate pairing on `Sel²(E(a, b))/E[2]` is `t₂·t_p·∏ t_q` (explicit); for prime triples it is X8's Theorem P** (run 16; not released; tier C given T1–T4 of note4, T4 at 3, 5, 7, 11 not proved, the factor at 2 for `s ≡ 2 (mod 4)` by an enumeration in PARI's `t_PADIC`; research: PARI 1,630/1,630, engine 250/250; review z51: holds, equal to P on 1,189 prime-triple curves `r < 700`, PARI on 1,044 fresh composite-`b` curves) | `EXCEPTIONAL_FAMILY.md` §4 | research `XF_pairing.py`; z51 `p_vs_xf.py`, `xf4_composite.py` |
| **Round 14, (223,167): a second rank input by NR-1 (case split, `L1L3L4L6` / `L1L2L3L5`, `d = −223`): `y² = (x − 15782522781480)(x − 17684119744200)(x − 62848260361965)`, `dim Sel² = 2`; not isogenous to the chain's curve** (run 16; not released; tier C/D as the chain's closures; needs the five-class step 3; review z51: the curve, the class and PARI's bound 0 checked, step 3 and the last step not rerun) | `nine_ratios_routes/NINE_RATIOS.md`, `sheet_223_167.md` | research `NR_routes.py`; z51 `check223.py` |
| **Beyond the census, the 45 ratios with `1000 < m ≤ 3000` left by `LAST_PAIR.md` §10: 31 closed by a plain 2-descent through members inside the list (X9), 36 when members up to `m = 4903` are used (round 14: 27 own descent, 9 PARI only), 41 with `rank_second.py`'s exact pairing; 4 need a pairing on a curve with one rational 2-torsion point ((2303,96), (2399,2207), (2400,1679), (2993,1824))** (run 16; not released; tier D, an uncounted experiment: step 3 by one program and a session run of `indep_class.py`, PARI-only ranks marked; review z51: the two counts reconciled one to one) | `nine_ratios_routes/NINE_RATIOS.md` §B; `x9_plain_descent_routes/LEANABLE_ROUTES.md` §7 | research `NR_beyond.py`; X9 `close_all.py`; z46 `closecheck.py`; z51 `reconcile.py` |
| Row "X8, Theorem P": append "review z51: equal to research round 14's XF-4 on all 1,189 prime-triple curves `r < 700` in the pairing case (605 with `k ≡ 5 (mod 8)`), PARI 1,189/1,189, exact pairing 497/500 (3 refused at the real place); the 'possible disagreement' of round 14 at `k ≡ 5 (mod 8)` does not occur" | | z51 `p_vs_xf.py` |
| Row "(HC2)": R9 above | | |

## CI lines (if `/home/claude/conductor/z51/` is copied flat to `experiments/referee_z51/`; the scripts find the repository from their own path)

```
python3 -I experiments/referee_z51/p_vs_xf.py 60 3            # 4.8 s; P vs XF-4 vs PARI vs rank_second.py; exits 1 on a difference
python3 -I experiments/referee_z51/xf8_union.py 3000          # 1.1 s; X8's counts at m <= 3000 and (A) => S3; exits 1 otherwise
python3 -I experiments/referee_z51/l_laws.py 2000 100         # 1.5 s; L1, L2k, L2a, L3 on own local points; exits 1 on a violation
python3 -I experiments/referee_z51/xf4_composite.py 300 330   # 4.8 s; XF-4 with composite b against PARI
python3 -I experiments/referee_z51/rootno.py 40               # 0.5 s; XF-1 Corollary 4 against ellrootno
python3 -I experiments/referee_z51/check223.py                # 0.1 s; the second (223,167) route
python3 -I experiments/referee_z51/check_applied_nf.py        # 0.4 s; applied normal_form = round-14 patch = elim7
python3 -I experiments/referee_z51/reconcile.py               # 0.03 s; X9's 31/14 against round 14's table
```
Full runs (not for CI; `final_runs.sh`, `final_runs.log`, all exit 0): `p_vs_xf.py 700 200` (624 s),
`xf8_union.py 30000` (46 s), `l_laws.py 6000 300` (12 s), `xf4_composite.py 300 480` (29 s), `rootno.py 60` (1 s);
`p_random.py 1000 4000 300 51` (14 s), `p_random.py 10000 30000 200 52` (11 s); and for checkpoint 2, `l8/run.sh` (4 min: the L8
rerun to 10⁹ and the two `cmp`) and `hgm_sweep 52000000 53000000 | cmp` with the untrusted block (10 min). L8's own
CI lines (NOTES_L8.md) pass as written: build 0.9 s, 0.9 s, 13.6 s, 3.3 s.

## Files (all in `/home/claude/conductor/z51/`; every script and output starts "Written by an AI model (z51)")

`p_vs_xf.py` → `p_vs_xf_700.txt`, `p_vs_xf_rows_700.jsonl`; `p_random.py` → `p_random_1000_4000.txt`,
`p_random_10000_30000.txt`; `xf8_union.py` → `xf8_union_30000.txt`, `xf8_union_rows_30000.jsonl`; `l_laws.py` →
`l_laws_6000.txt`; `xf4_composite.py` → `xf4_composite_300_480.txt`; `xf7/rootno.py` → `xf7/rootno_60.txt`;
`r223/check223.py` → `r223/check223.txt`; `fixes/check_applied_nf.py` → `fixes/check_applied_nf.txt`;
`goal4/reconcile.py` → `goal4/reconcile.txt`; `l8/run.sh` → `l8/run.log`, `l8/out_*` (the HC2 rerun to 10⁹);
`hc1/` (the HC1 block rerun, `time.txt`: 606 s, `CMP_OK`); `final_runs.sh`, `final_runs.log`.
Nothing in pub16, int16 or the untrusted folders was edited; nothing was run from the untrusted folders (only read
and compared).

## For memory

Nothing about the user was learned in this run.

## Final

Written by an AI model (z51), not read by a person. 19:41 UTC.

**Bottom line: nothing in rounds 14 or 18 needs a mathematical correction; three of round 14's own remarks fail.**
Theorem P and XF-4 are one law (P is a congruence in X8's `(r, s)`, XF-4 is not one in `(p, q, k)`; both true):
1,189 prime-triple curves `r < 700` (605 at `k ≡ 5 mod 8`) and 500 random ones to `r = 3·10⁴` agree with PARI, and
497 of 500 with the exact pairing (3 refused). No recount: U and U′ use Theorem B only. XF-8 holds (L1–L3: 0
violations on ~955,000 own local points; counts reproduced); step (C) is X8's R3 unchanged; U ⊂ XF-8, U′ ∪ XF-8 =
1,774 (1,838 with the pairing laws); no census ratio added. XF-7 holds with gaps. F1 holds (already in the
repository); F2, F3 concern the prompt's summary only; NR-1 and the (223,167) route hold as checked. The round-14
remarks that fail: the "possible disagreement" with P; "all nine still rest on step 3, not in Lean" ((195,28),
(223,167) are end to end in the run-16 Lean tree; L4's four-class theorems do not supply the five-class step the
case-split routes need); "31/14 not reproduced" (X9's 31 = round 14's 30 + (2793,424); 36, 41, 4 with members beyond
`m = 3000`). review_fixes: superseded, do not apply. HC2 to 10⁹: byte-identical (L8's and my rerun); LEDGER may say
"rerun to 10⁹ by a second implementation, same procedure, no shared code", not a bare "independently reproduced".
