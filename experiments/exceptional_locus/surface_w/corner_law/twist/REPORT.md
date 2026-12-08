> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push4_twist.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 2a168f761bc30b4a…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. rev010_B MUST 4 replaces this report's reading of the census as support for a uniform law and its "100%, versus 10.3% on W with rank inputs"; SHOULD 5 narrows "W_k is everywhere locally soluble"; SHOULD 6 adds the sentence on 17. All three are applied in `LEDGER.md` (row "The twisted surfaces `W_k`, Lemma P (surface W)"). `sel_review.py` is review_closure's `sel.py`, copied byte for byte apart from its path header; so review_closure is not an independent check of this census (CONTRIBUTING rule 7).

# push4_twist: the corner law as "the twisted surfaces W_k have no points" -- global filters on G1

Written with Claude (an AI model). Tier D: nothing here has been read by a person. No novelty claimed. Nothing sent,
pushed or committed. Work folder `<workspace>/next/push4/twist/` (every file labelled). Times UTC,
8 December 2026.

## VERDICT (final, 14:47 UTC)
**The brief's hope is confirmed in a stronger form than asked, but only fibre by fibre: on the twisted surfaces the
fibre descent ALONE closes every fibre computed ([rev010_B MUST 4, applied by INT010:] 100% of the 62,513 fibres computed (on W no fibre can close by descent alone, because of the degenerate points)), because W_k has no
degenerate points. It is not a proof of the corner law: the closure is not uniform in the fibre, and [rev010_B SHOULD 5, applied by INT010:] W_k is locally soluble at every place for the k of push_corner's family; for k = 1513 and 2753 at 2, infinity and every prime <= 10^4 (rev010_B, explicit fibres), beyond that by the Weil bound (sketch).** [rev010_B MUST 4, applied by INT010:] This census is not evidence for a uniform law. "Open: whether every fibre of every admissible W_k has empty fake Selmer set. The M4-H mechanism (family-shaped tau congruent to a fibre whose partial Selmer set is non-empty, with prime values by Hypothesis H) is expected to produce non-empty Selmer sets under H; not computed." [rev010_B SHOULD 6, applied by INT010:] At 17 there is no condition on k: Lean's mod-17 clause applies only when 17 does not divide m^2 + n^2, and 17-adic squares with a non-residue corner class have 17^2 | m^2 + n^2 (push_corner). For (k/17) = -1 (e.g. k = 5233) every point of W_k has 17 | m^2 + n^2.
1. **Step 1 (kill test 1 not triggered), and simpler than the brief: W_{pi,pi'} depends only on k = N(pi).** Every
   square is alpha' = T S, beta' = u T conj(S) (T = gcd, S = rho), corners N(Z_j(T,S)) with W's formulas in
   s1 + i s2 = T. The norm is injective on Q(i)*/(Q* Q(i)*^2), so [T] = [S], i.e. T = pi tau^2, S = pi sigma^2 for one
   pi of norm k; all (pi, pi') of norm k give the same surface (symmetric in pi <-> conj pi, pi'). A fibre of W_k is
   W's five-form fibre with the circle form t1^2 + t2^2 replaced by k(t1^2 + t2^2) = |conj(pi) S|^2: the twist is
   exactly sigma^2 -> pi sigma^2 (and tau^2 -> pi tau^2). Checks: symbolic; 2,023 random violating edge pairs; 60
   built arrays; 0 failures.
2. **The equivalence:** the corner law <=> W_k(Q) is empty for every squarefree k > 1 with all primes = 1 (mod 4); only
   k with all primes = 1 (mod 8) and (k/7) = (k/31) = (k/47) = 1 need checking (the rest have no local points:
   L1, Lean `edge_norm`, `isSquare_ratio_norm`). **W_k has no degenerate points** (proved), so every rational point
   would be a genuine counterexample.
3. **Step 2 (kill test 2 not triggered):** Theorem 1(d)^k (E_core(d m k)) and Theorem T^k (F_T^(+-dk)) hold with no
   exceptional class (Lemma 3^k by Fermat; 5,152 point counts, 0 failures). There is no always-congruent class: no
   class survives the local conditions, and class 1's curve has rank 0 on some fibres.
4. **Step 3: the fake 2-Selmer set is empty on every fibre computed** -- k = 5233: all 36,563 fibres with r <= 300;
   k = 2753: all 16,313 with r <= 200; k = 3761, 12377: all 4,081 with r <= 100 each; k = 1513 = 17 * 89: all 1,475
   with r <= 60 (62,513 fibres). About 96% have no
   l-adic point at one prime, always l = +-1 (mod 8) with (k/l) = -1 (**Lemma P**, proved: the l-adic shadows of W's
   degenerate points exist exactly where k or 2k is a square); the rest are emptied by the global pruning. With bad
   primes only (as Corollary F used on W) 77% of fibres r <= 8 close, the rank filters adding 3 of 124.
   **Consequence (computed): W_k has no rational point with tau or sigma of height <= 100 (r <= 300 for k = 5233,
   r <= 200 for k = 2753, r <= 60 for k = 1513).**
5. **Step 4: no uniform reason found.** Root numbers of E_core(e m k) are 50/50 for every natural class; (2/k)_4 plays
   no visible role; class 1 has 2-Selmer rank >= 2 on every fibre (rank filters are weak on W_k). The closing
   mechanism is the 2-descent's global step, not small primes: for k = 2534641 (a square modulo every l = +-1 mod 8
   below 120) all 111 fibres r <= 16 are locally soluble at every prime < 120 and still have empty Selmer sets; for
   k = 5233 the descent with only the 37 primes < 200 at which every fibre is locally soluble empties all 373 fibres
   r <= 30. The pruning is gradual in the number of primes (8 primes: 20/63 empty; 14: 52/63; 37: 63/63), i.e. it
   looks like a generic descent on pointless curves, not one law. A uniform argument would be a descent /
   Brauer-Manin obstruction on the surface W_k (Auel-Singer's suggested route), not attempted.
6. **Controls:** k = 1 and pi = 3 + 4i (W through the same code) give exactly the degenerate tuples (33 fibres);
   24 planted points on twisted subsystems lie in the computed Selmer sets; inadmissible k are killed at exactly the
   primes the Lean theorems name (315/315); independent local enumeration 46/46; independent sampler finds no class
   outside the computed local images (219/219).
**Proved (Tier D):** Finding 1, no degenerate points, Theorems 1(d)^k / T^k (T^k with the Q(i)-torsion hypothesis
of push3_cong's Theorem T), Lemma 3^k, Lemma P. **Computed:** the census and filters. **Open:** whether every fibre of
every admissible W_k has empty Selmer set (the twisted analogue of (3'), now with nothing to leave), and any uniform obstruction. No novelty claimed.

## Log
- 13:27 start; read the brief, review_closure.md, NOTE.md, push_corner.md, push3_cong.md, heads of push2_vt2.md and
  push3_qiq.md, review/a_identities.py and review/sel.py.
- 13:30-13:36 step 1 (`step1_twist.py`, `step1_twist_out.txt`): all checks pass (see VERDICT 1).
- 13:36-13:40 twisted fibre = reviewer's five-form descent with the fifth form k(t1^2+t2^2) = |conj(pi)S|^2
  (`twist_sel.py`); control k = 1 reproduces the reviewer's W result on 11 fibres (`control_k1_out.txt`);
  independent local check (`validate_local.py`) agrees on 46/46 local claims.
- 13:40 `thm_twist_verify.py`: twisted Jacobians confirmed (E_core(dmk); F_T^(fk)); formulas in `twist_formulas.md`.
- 13:40-13:47 census r <= 40 (four k) and r <= 100 (k = 5233): every fake Selmer set empty (`census_k*.jsonl`,
  `kill_primes.py`); descent made incremental (add primes until the set is empty; fewer primes only enlarge the set).
- 13:48 positive control on twisted forms (`plant_twist.py`, `plant_twist_out.txt`): 24 rational points of genus-one
  subsystems {C_j, W^k} of 5 twisted fibres, all 24 inside the subsystem Selmer sets computed by the same code.
- 13:49 Lemma P (`lemmaP.py`): the points (1:0), (0:1), (1:1), (1:-1) are l-adic points of every twisted fibre when
  k or 2k is an l-adic square; all 9,214 local kills so far are at primes allowed by it (0 exceptions).
- 13:50 `diag_sol.py`: fibres locally soluble at every prime < 200 are emptied by the global pruning with the primes
  < 200 alone (on the 8 inspected; the bad and resultant primes are not needed).
- 13:51 queued (`run_after.sh`): bad-primes-only descent + rank filters (`badprime_filter.py`, r <= 8, four k), then
  census k = 5233 for 101 <= r <= 300 and k = 2753 for 101 <= r <= 200.

- 13:55 step 4 (`rootnum_scan.py`, `rootnum_scan_out.txt`, `class1_rank.py`): for the natural classes e = 1,
  core|ab|, k, k core|ab| the root numbers of E_core(e m k) are 50/50 over the 4,081 fibres r <= 100 (k = 5233, 2753):
  no forced sign. But Monsky's 2-Selmer rank of E_core(m k) (class 1) is >= 2 on EVERY fibre r <= 40 (663/663, both
  k): 2-descent alone can never certify class 1 rank 0 on W_k; ellrank (Cassels-Tate) does on 9 of 40 fibres
  (e.g. tau = 5+2i, n = 2794469097, rank 0), and on the w = -1 fibres rank 1 is proved (16/40). So class 1 is not
  always congruent (no triangle analogue), but the e-side rank filter is structurally weak on W_k.

- 14:00 census r <= 100 complete for all four k: 16,324 fibres, every fake Selmer set empty (`twist_table.md`).
- 14:05-14:18 bad primes only + rank filters, r <= 8, four k (`badprime_k*_r8.jsonl`): Finding 4.
- 14:06 found k = 2534641 (`find_quiet_k.py`): square modulo every l = +-1 (mod 8) below 120.
- 14:19 stress test (`quiet_k2534641_G120.jsonl`): 111/111 fibres locally soluble at every prime < 120 and emptied
  by the global pruning. No planted control possible there (no genus-one subsystem points found, `plant_twist_quiet_out.txt`).
- 14:19 census k = 5233, 101 <= r <= 300 started (`census_k5233_r101_300.jsonl`).

- 14:22 `equiv_models.py`: the 92 globally-emptied fibres with r <= 40 re-run on the isomorphic models over conj(T)
  (with conj(pi)) and over iT: 184/184 empty again (consistency, `equiv_models_out.txt`).
- 14:24 **positive control of the twisted code path** (`control_k25.py`): pi = 3 + 4i = (2+i)^2 (N = 25, class 1, so
  the surface is W but the code runs with T = pi tau^2 and the fifth form 25(t1^2 + t2^2)): Selmer set = exactly the
  two degenerate tuples on 22/22 fibres. The code does not empty Selmer sets spuriously.

- 14:26 `inadmissible_check.py`: for inadmissible k = 17, 41, 13, 85, 113 the local code finds NO l-adic point on
  every one of the 63 fibres r <= 12 at exactly the primes the proved theorems name (7, 31, 47 by Lean
  `isSquare_ratio_norm`; the prime = 5 mod 8 by L1 / `edge_norm`): 315/315 fibres, every predicted prime kills. An
  independent check of the local code against theorems.

- 14:31 census k = 5233, 101 <= r <= 300 complete: 32,482 fibres, all Selmer sets empty (31,400 no l-adic point,
  1,082 global pruning; killing primes 17, 41, 191, 113, 137, 199, 193). Started k = 1513 = 17 * 89 (admissible
  composite: both primes 1 mod 8, (k/7) = (k/31) = (k/47) = 1; (2/17)_4 = -1, (2/89)_4 = +1), r <= 60.

- 14:33 `l17_law.py`: at the killing primes the l-adic solubility of a fibre is NOT decided by l | s1 s2 a b (l never
  divides it in the samples); fractions of fibres soluble at l: 11.3% at 17 (k = 5233), 63-65% at 41 (5233, 2753),
  37-43% at 79 (3761, 12377). No simple local law found.

- 14:36 census k = 1513 = 17 * 89 (admissible composite), all 1,475 fibres r <= 60: every Selmer set empty
  (1,422 no l-adic point, at 79, 73, 103, 151, 167, 137, 127, 191, 199; 53 global pruning).

- 14:38 `polyclass_check.py`: of the classes surviving the bad-prime-only descent (Finding 4), 32 of 58 e-classes lie
  in the "polynomial" group <2, a, b, primes of k> and 24 of 71 f-classes in <2, s1, s2, primes of k>: the bad primes
  do NOT force polynomial classes on W_k (on W, law A forced e = core|ab| on most fibres). The good primes are needed.

- 14:45 census k = 2753, 101 <= r <= 200 complete: 12,232 fibres, all empty (11,777 local, 455 global). Lemma P re-run
  on all censuses: 60,347 local kills, 0 at a prime it forbids.

- 14:46 `harmless_primes.py`, k = 5233: the descent with ONLY the 37 primes < 200 at which (Lemma P) every fibre is
  locally soluble: all 373 fibres r <= 30 locally soluble at all 37 (as Lemma P says) and **all 373 Selmer sets empty**
  by the global pruning alone (`harmless_k5233_r30.jsonl`). With fewer such primes the pruning is gradual: r <= 12,
  63 fibres: 8 primes (< 30) empty 20, 14 primes (< 60) empty 52, 37 primes empty 63. So the global step looks like
  the cumulative effect of many local conditions on a finite candidate set (what one expects of a descent on curves
  with no points), not one reciprocity law.

- 14:47 `brute_local_twist.py` (independent sampler, own class code, PARI p-adic square roots): on 8 fibres emptied by
  the global pruning (k = 5233, 2753), at 11 primes each, every sampled local class tuple (219 distinct) lies in the
  image computed by the descent code; 0 missing. So the computed local images are not too small where it matters.

## Findings

### Finding 1 (step 1): violating squares are the rational points of ONE twisted surface W_k per k
Every 3x3 magic square of squares, corner law or not, is a pair (T, S) of Gaussian numbers: alpha' = T S,
beta' = u T conj(S) (T = h = gcd(alpha', beta'), S = rho), e^2 = N(T) N(S), and its corners are N(Z_1), ..., N(Z_4)
with W's formulas in s1 + i s2 = T, t1 + i t2 = S (polynomial identity, `step1_twist.py` (a)); in angle form the
corners are e^2 +- Im(T^2) Re(S^2) and e^2 +- Re(T^2) Im(S^2). Lemma 0 of push3_cong says the norm is injective on
Q(i)*/(Q* Q(i)*^2) (units and the choice pi / conj(pi) are trivial there: i = (1+i)^2/2, conj(pi) = N(pi) pi (1/pi)^2).
Since e is rational, N(T) N(S) is a square, so T and S have the SAME class, determined by k = core N(T) (odd part):
    **T = pi tau^2, S = pi sigma^2 (up to Q* and units), N(pi) = k.**
So the brief's W_{pi,pi'} (T = pi' eps^2, S = pi delta^2) is one surface W_k for all (pi, pi') of norm k: the problem is
symmetric in pi <-> conj(pi), pi' (step 4's question, answered by proof). k = 1 is W; k = 2 is W again ((1+i)
is absorbed). Checks: 2,023 random violating edge pairs (nine e, all units) decompose exactly so (22 values of k);
60 arrays built from random (pi, pi', tau, sigma, units, scale) are magic with square centre and edges, corners
{N(Z_j)}, and violate the corner law; 0 failures (`step1_twist_out.txt`).
The fibre of W_k over T (fixed tau) is the reviewer's five-form fibre with (s1, s2) taken from T (so s1^2 + s2^2 =
k N(tau)^2 is not a square) and the circle form t1^2 + t2^2 replaced by **k(t1^2 + t2^2) = |conj(pi) S|^2**; over Q(i)
this is the sigma-model with sigma^2 -> pi sigma^2, conj(sigma)^2 -> conj(pi) conj(sigma)^2 (and tau^2 -> pi tau^2).
W_k is symmetric under T <-> S (the corner set is), so its two fibrations are the same. **Kill test 1 not triggered.**
Details and every identity with its script: `next/push4/twist/twist_formulas.md`.

### Finding 2 (step 2): no degenerate points, no forced class; Theorems 1(d)^k and T^k
- **No degenerate points (proved, Tier D).** A repeated entry forces u v = 0 or 4+ squares in arithmetic progression
  (review_closure (f)); u v = 0 means T^2 or S^2 in R u iR, i.e. T or S in Q*{1, i, 1+-i}, i.e. k = 1. A zero corner is
  the same. So every rational point of W_k (k > 1) would be a magic square of nine distinct non-zero squares.
- **Theorem 1(d)^k (proof in `twist_formulas.md` section 5):** the e-class d at a point of the fibre over T forces
  rank E_{core(d m k)}(Q) >= 1 (m = s1 s2), with NO exceptions: Z1 Z2 = s1^2 pi^2 U^4 - s2^2 conj(pi)^2 V^4 is D_d with
  (s1, s2) -> (s1 pi, s2 conj pi), Lemma 1's map lands on E_{dmk}, and the image is non-torsion by **Lemma 3^k**
  (|mk| is neither a square nor twice a square: otherwise (kw)^4 - 4 eps^2 y^4 is a square, Fermat).
- **Theorem T^k:** the f-class f forces rank F_T^{(fk)}(Q) + rank F_T^{(-fk)}(Q) >= 1, F_T: y^2 = x(x - b^2)(x + a^2)
  (Jacobian of f y^2 = Z3 Z4 is the W one twisted by k), provided E'(Q(i))_tors is E'[2], or has order 8 when f = k:
  the image of a W_k point is X = (f a b k/2) conj(S)/S, on the circle |X| = |fabk|/2, and the only torsion points on
  that circle (2-torsion if |a| = |b|; X = +-fabk/2 when f = k) correspond to S real or imaginary, impossible on W_k.
- Point counts: 2,576 + 2,576 cases, 0 failures; the untwisted curves separated on 60/60 (`thm_twist_verify_out.txt`).
- **Kill test 2 not triggered:** there is no degenerate point to produce an always-congruent class, and in the census
  (Finding 3) no class at all survives the local conditions. (The triangle of W is still there -- (s1^2 - s2^2,
  2 s1 s2, s1^2 + s2^2) has area m ab for any s1, s2 -- but it makes core(m ab) congruent, not core(m ab k), and no
  W_k point sits over it.)

### Finding 3 (step 3): the fibre descent alone closes every computed fibre of W_k
`twist_sel.py` (the reviewer's descent, unchanged, on the twisted five forms; primes < 200, then the bad primes and the
pairwise-resultant primes <= 5000 while the set is non-empty) -> `census_k*.jsonl`; table in `twist_table.md`.
| k | (2/k)_4 | fibres | no l-adic point at one l | emptied by the global pruning | non-empty Selmer set | closed |
|---|---|---|---|---|---|---|
| 5233 | +1 | 4,081 (all r <= 100) | 3,960 | 121 | **0** | **100%** |
| 2753 | -1 | 4,081 (all r <= 100) | 3,906 | 175 | **0** | **100%** |
| 3761 | +1 | 4,081 (all r <= 100) | 3,971 | 110 | **0** | **100%** |
| 12377 | +1 | 4,081 (all r <= 100) | 3,911 | 170 | **0** | **100%** |
| 5233 | +1 | 32,482 (101 <= r <= 300) | 31,400 | 1,082 | **0** | **100%** |
| 1513 = 17 * 89 | -1, +1 | 1,475 (all r <= 60) | 1,422 | 53 | **0** | **100%** |
| 2753 | -1 | 12,232 (101 <= r <= 200) | 11,777 | 455 | **0** | **100%** |
(fibre = primitive tau = r + is, r - s odd, |s| < r: every fibre up to tau -> i tau, (1+i) tau, scaling; 62,513 in
all, 0 primes dropped as undetermined; all 60,347 local kills obey Lemma P. **For k = 5233 every one of the 36,563 fibres with r <= 300 is closed**;
W's census at r <= 300 has 18,281 fibres with r > s > 0, of which Corollary F closes 1,889 = 10.3%.) Killing primes (r <= 100), k = 5233: 17 (3,625), 41, 113, 191, 137, 193, 199; k = 2753:
41, 89, 73, 103, 151, 127, 137, 199, 193; k = 3761: 41, 79, 89, 103, 191, 127, 137, 193, 199; k = 12377: 79, 73, 89,
151, ... (`twist_table.md`). Since W_k is symmetric under T <-> S, this says: **W_k has no rational point with
either coordinate tau or sigma of height r <= 100** (for these four k; r <= 300 for k = 5233, r <= 200 for k = 2753) -- an exclusion of whole fibres, not a box.
Two mechanisms: (i) no l-adic point at one prime l (about 96%); (ii) locally soluble at every prime used, emptied by
the global pruning (the 2-descent's reciprocity; about 4%). Nine k = 5233 fibres with r <= 40 were checked at EVERY
prime < 200, every bad prime and every resultant prime <= 5000 and are locally soluble at all of them (e.g. tau = 4+i,
4-i, 7+6i, 11+10i), yet their Selmer sets are empty: genuine "Hasse principle fails, explained by descent" fibres.
**Lemma P (proved, `lemmaP.py`):** (t1:t2) = (1:0), (0:1) give the values (a^2, b^2, s1^2+s2^2, s1^2+s2^2, k) and
(1:1), (1:-1) give (2(s1^2+s2^2), 2(s1^2+s2^2), 4 s1^2 or 4 s2^2, ..., 2k), with s1^2 + s2^2 in k Q*^2; so the fibre has
an l-adic point whenever k or 2k is a square in Q_l (at 2 and infinity always, as k = 1 mod 8 > 0). **A fibre can be
locally insoluble only at l | k or at l = +-1 (mod 8) with (k/l) = -1**; every one of the 9,214 local kills obeys this.
These l-adic "degenerate" points are the local shadows of W's degenerate points; at the primes where k and 2k are
non-squares they disappear, and with them the reason W's descent could never close a fibre.
Validation: k = 1 through the same code reproduces the reviewer's W result (Selmer = the two degenerate tuples) on 11
fibres; an independent disc enumeration without class bookkeeping (`validate_local.py`) agrees on 46/46 local claims;
24 rational points planted on genus-one subsystems {C_j, W^k} of five twisted fibres all lie in the subsystem Selmer
sets computed by the same code (`plant_twist_out.txt`); with pi = 3 + 4i (norm 25, a square: W through the twisted
code path) the Selmer set is exactly the two degenerate tuples on 22/22 fibres (`control_k25_out.txt`); isomorphic
models (over conj T and iT) of the 92 globally-emptied fibres r <= 40 are empty again, 184/184; and for inadmissible
k (17, 41, 13, 85, 113) the local code kills all 315 fibres r <= 12 at exactly the primes 7, 31, 47 / 5 mod 8 that
the Lean theorems and L1 predict (`inadmissible_check_out.txt`).

### Finding 4 (step 3, like for like with Corollary F): bad primes only, then the rank filters
`badprime_filter.py` -> `badprime_k*_r8.jsonl` (all fibres r <= 8): the same descent with ONLY the bad primes
(2 and the primes of s1, s2, a, b, k; this is what Proposition L / K_B used on W), then Theorem 1(d)^k on each
e = d1 d2 (rank 0 by Monsky s = 0 or PARI ellrank upper bound 0) and Theorem T^k on each f = d3 d4 (ellrank bounds 0
for F_T^(+-fk), torsion 4, core(fk) != 1).
| k | fibres (r <= 8) | Selmer set empty with bad primes only | closed after the rank filters | e-classes killed by rank 0 | f-classes killed |
|---|---|---|---|---|---|
| 5233 | 31 | 23 | 23 (74%) | 4 of 25 | 0 of 17 |
| 2753 | 31 | 25 | 27 (87%) | 1 of 8 | 5 of 15 |
| 3761 | 31 | 20 | 21 (68%) | 1 of 14 | 2 of 21 |
| 12377 | 31 | 24 | 24 (77%) | 1 of 11 | 0 of 18 |
| all | 124 | 92 (74%) | **95 (77%)** | 7 of 58 | 7 of 71 |
Root numbers of the surviving e-classes' E_core(e m k): 32 with w = +1, 26 with w = -1 (no forced sign); the
w = +1 ones mostly have 2-Selmer rank >= 2 with ellrank upper bound 2 (Sha[2] or rank 2), so they are not killed.
On W the bad primes leave the degenerate tuples on every fibre (K_B = {1} on 92%), so closing needs a rank-0 twist
pair on every fibre (10.3%). On W_k most fibres are closed by the bad primes and reciprocity alone; the rank filters
add little (surviving e-classes typically have root number -1 or Sha[2]-inflated Selmer groups; the f-twists
F_T^(+-fk) mostly have positive rank or undecided bounds).

### Finding 5 (step 4): uniformity
- **Symmetry (proved):** W_{pi,pi'} = W_{conj pi, pi'} = ... = W_k (Finding 1).
- **Which primes can act (Lemma P, proved):** a fibre is l-adically soluble at every l with k or 2k in Q_l*^2 (the four
  points (1:0), (0:1), (1:1), (1:-1)); so local closure can only come from l | k or l = +-1 (mod 8) with (k/l) = -1.
  The census confirms it (all 60,347 local kills, 0 exceptions). The fraction of fibres killed at the smallest such l is
  large (17 for 5233: 89%; 41 for 2753 and 3761: 38%; 79 for 12377: 37%) and decays with l, as it must: by Weil, a
  fibre of genus 49 with good reduction at l has l-adic points once l is large.
- **No uniform local reason exists:** W_k is everywhere locally soluble (push_corner Findings 4-6; for these k), and
  the census has fibres that are locally soluble at every prime checked (9 for k = 5233, r <= 40, checked at all primes
  < 200, all bad primes and all resultant primes <= 5000); they are emptied by the global pruning only. A uniform
  closure would have to be a global obstruction on the surface (descent by a torsor over an open of W_k, or
  Brauer-Manin), whose fibrewise shadow is the Selmer pruning seen here. Not attempted.
- **Root numbers (`rootnum_scan_out.txt`):** for e in {1, core|ab|, k, k core|ab|}, w(E_core(e m k)) is +1 on
  49-50% of the 4,081 fibres (k = 5233, 2753): **no forced sign**, so no class is rank 0 (or positive rank) for all tau
  by parity, and none for a congruence class of tau was seen. The quartic symbol (2/k)_4 plays no visible role: k = 2753
  ((2/k)_4 = -1) behaves like the three k with (2/k)_4 = +1 in every statistic computed.
- **Class 1 has inflated 2-Selmer groups:** Monsky's s(core(m k)) = dim Sel_2 - 2 is >= 2 on every fibre r <= 40
  (663/663 for each of k = 5233, 2753), while for core|ab| s = 0 occurs (6% and 14%). So the e-side filter cannot use
  2-descent for class 1; Cassels-Tate (ellrank) proves rank 0 on 9 of 40 fibres tried (`class1_rank.py`). Not explained.

### The equivalence (deliverable paragraph)
**The corner law -- for one, equivalently every, edge ratio m:n of every 3x3 magic square of squares, m^2 + n^2 is
a square or twice a square -- is equivalent to: for every squarefree k > 1 all of whose prime factors are = 1 (mod 4),
the surface W_k = {(T, S) = (pi tau^2, pi sigma^2) : the four corners N(Z_j(T, S)) are squares} (pi any Gaussian
integer of norm k; the choice of pi, conj(pi) and of the brief's pi' does not matter) has no rational point.**
(Proof: Finding 1; the class of a square is k = core N(rho), and k in {1, 2} is the corner law.) W_k has no degenerate
points (Finding 2), so "no rational point" and "no non-degenerate rational point" coincide. Of these k, only the
**admissible** ones need to be considered, because the others have no local points: k with a prime = 5 (mod 8) fails
at that prime (push_corner L1, the p = 5 mod 8 part of Lean `IsMSS.edge_norm`), and k with (k/7), (k/31) or (k/47) = -1
fails at 7, 31 or 47 (Lean `IsMSS.isSquare_ratio_norm`). So the admissible set is contained in
    **{ k > 1 squarefree : every p | k is = 1 (mod 8), (k/7) = (k/31) = (k/47) = 1 }**,
and contains the k for which push_corner proved everywhere local solubility (p in its family: 3761, 5233, 12377, ...;
and 2753 with helper primes). Whether every k in the displayed set is locally soluble everywhere is not established
here (push_corner's parity law, Finding 5, may cut it further for products of primes with (2/p)_4 = -1).

### Prior art (step 5; web search, 5 queries, no full-text reading beyond abstracts and one fetched paper)
- The (T, S) form of the middle row and column -- (X^2+Y^2)(A^2+B^2) multiplied "in the two ways", i.e. T S and
  T conj(S) -- is classical (Brahmagupta-Fibonacci); MathPages kmath417 (K. S. Brown) builds squares this way, and
  O. M. Cain, arXiv:1908.03236, phrases the problem as quartics with factorisation constraints over an abelian
  extension, with a section on the Gaussian case. The repository's review already cites both. Not found: the class
  decomposition V(Q) = union of W_k(Q) by k = core N(rho), the identification of the corner law with "W_k(Q) empty for
  k > 1", or fibrewise descents on W_k.
- A. Auel, B. Singer, "The algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351 (2026): the surface
  V (complete intersection, 256 A_1 singularities over Q(zeta_8), resolution of general type); they propose the
  etale Brauer-Manin obstruction as a route and say they take only first steps; no descent or local solubility
  computed (WebFetch summary of the paper). Our W_k are the twists of an etale-type descent of exactly that kind, so
  this is the natural framework for a uniform version of Finding 3.
- Congruent numbers with primes = 1 (mod 8) and quartic symbols: Bruin-Hemenway arXiv:1110.5959 (primes p = 1 mod 8
  with ((1+i)/p) = -1 are not congruent), Evink-Top-Top arXiv:2105.01450, Lemmermeyer arXiv:math/0202311
  (k = pl = 1 mod 8, Sha[2] of 2-isogenies), Ouyang-Zhang arXiv:1208.2149 (prime factors = 1 mod 4). Relevant to
  E_core(d m k) only if classes had survived; they did not. The inflated Selmer groups of class 1 (Finding 5) are of the
  kind these papers study (Sha[2] for n with prime factors = 1 mod 8). Not checked further.
- No novelty is claimed. The descent code is the reviewer's; the twist is a change of one form.

### What the next round could do
1. **Make Finding 3 uniform on the surface.** The fibrewise Selmer sets are empty because (a) at small l = +-1 (mod 8)
   with (k/l) = -1 most fibres have no l-adic point and (b) on the rest the classes violate reciprocity. Lift this to
   W_k itself: the classes d_j = class(w_j + X_j) are functions on a (Z/2)^5-cover of an open of W_k; restricting the
   candidate classes to the group generated by the irreducible polynomial factors (in tau) of det_j(T(tau)) and the
   primes of 2k gives a FINITE set of twists of one cover, and the corner law for k would follow if each twist is
   locally insoluble somewhere (descent obstruction). First test done (`polyclass_check.py`): with bad primes only,
   only 32/58 surviving e-classes and 24/71 f-classes are polynomial classes, so the restriction to polynomial classes
   is itself a non-trivial claim that would need the good primes (as law A did on a few W fibres).
2. **Push the census** (cheap: about 1 ms per fibre that dies locally): more k (products of two primes = 1 mod 8; k
   that are squares modulo every small l = +-1 mod 8, where Lemma P allows no small killing prime -- see the stress
   test below), and larger r.
3. **Stress test done (14:19):** k = 2534641 (prime, = 1 mod 8, a square modulo EVERY l = +-1 (mod 8) below 120, so by
   Lemma P no prime < 120 can kill a fibre locally): descent with the primes < 120 only, all 111 fibres r <= 16: every
   fibre locally soluble at all 30 primes, and **every Selmer set empty by the global pruning alone**
   (`quiet_k2534641_G120.jsonl`). So the closure does not depend on small killing primes. Heuristic reading (not
   proved): the l-adic points near (1:0), (0:1) carry classes of s1 + sqrt(k) N(tau) in Q(sqrt k) (at l where k is a
   square), which no global rational class can match. But the gradual dependence on the number of primes (log 14:46)
   argues against a single reciprocity law; a uniform argument must be found on the surface, not read off the census.
4. **Do not** spend effort on rank filters for W_k: the descent does the work, and the e-side curves have inflated
   2-Selmer groups.

### Checked / not checked
- **Proved (hand arguments by an AI model, Tier D, unread):** the (T, S) form and the class argument (Finding 1); no
  degenerate points on W_k; Theorem 1(d)^k with Lemma 3^k; Theorem T^k (with the torsion hypothesis); Lemma P.
- **Computed:** every identity above (sympy and random cases, 0 failures); twisted Jacobians by 5,152 point counts;
  fake 2-Selmer sets of 16,324 fibres (r <= 100, four k) plus the r <= 300 / composite-k runs listed in the log, all
  empty; bad-prime-only sets and rank filters on 124 fibres; root numbers on 8,162 fibre-classes; the stress test.
- **Controls:** k = 1 and pi = 3 + 4i (W through the same code) give exactly the degenerate tuples (11 + 22 fibres);
  24 planted points on twisted genus-one subsystems are inside the computed Selmer sets; inadmissible k are killed at
  exactly the primes the Lean theorems name (315/315 fibres); independent disc enumeration agrees on 46/46 local
  claims; isomorphic models agree 184/184; an independent p-adic sampler finds no local class outside the computed
  images (219 tuples, 0 missing).
- **Not checked:** a second, independent implementation of the global pruning step itself (it rests on the reviewer's
  code; its local images were checked from below by an independent sampler: 219 sampled class tuples on 8
  globally-emptied fibres, 0 missing, `brute_local_twist_out.txt`); rank-0 claims of
  Finding 4 rest on PARI ellrank and Monsky (no independent check); Theorem T^k for f = k is resolved by hand when the
  Q(i)-torsion has order 8, but the code conservatively never kills f = k; nothing about k outside the six tested; no Brauer group computed.
- Nothing here proves the corner law for any k: every statement about W_k(Q) is fibre by fibre in a finite range.

## Files (all in `<workspace>/next/push4/twist/`, each labelled "Written with Claude (an AI model)")
- `twist_formulas.md` (the twisted parametrisation, sigma-model, filters, Lemma P, equivalence; each identity with its
  script), `twist_table.md` (per k: fibres, killing primes, closures; first fibres; the bad-prime table), `make_table.py`.
- `step1_twist.py` -> `step1_twist_out.txt` (step 1); `thm_twist_verify.py` -> `thm_twist_verify_out.txt` (twisted
  Jacobians); `lemmaP.py`.
- `sel_review.py` (unchanged copy of the reviewer's `next/push/review/sel.py`), `twist_sel.py` (twisted five-form descent,
  census driver), `run_census.sh`, `run_census2.sh`, `run_after*.sh`; outputs `census_k{5233,2753,3761,12377}_r40.jsonl`,
  `census_k*_r41_100.jsonl`, `census_k5233_r101_300.jsonl`, `census_k1513_r60.jsonl`, `census_k2753_r101_200.jsonl`
  (one JSON line per fibre: k, pi, tau, (s1, s2), Selmer set, killing prime, primes used), `kill_primes.py`.
- Controls: `control_k1.py`, `control_k25.py`, `plant_twist.py`, `plant_twist_k.py`, `validate_local.py`,
  `equiv_models.py`, `inadmissible_check.py`, `diag_sol.py` (+ `*_out.txt`).
- `badprime_filter.py` -> `badprime_k*_r8.jsonl` (Finding 4); `rootnum_scan.py` -> `rootnum_scan_out.txt`,
  `class1_rank.py` (Finding 5); `find_quiet_k.py`, `quiet_k2534641_G120.jsonl` (stress test).
