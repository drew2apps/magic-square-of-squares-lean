Written with Claude (an AI model), 24 December 2026 (UTC), research session bm_r3. Tier D throughout: AI-written code
and arguments, AI-run computations, separate AI reviews where stated; not read by a person. Nothing was pushed,
published or sent. No novelty is claimed.

# bm_r3: a systematic numerical Brauer–Manin search on W_k and the class covers of W

## 0. Verdict

**1. No reciprocity law was found on any sign +1 surface, nor on any point-free class cover of W, within the span of the
function lists written out in 1.2 (order 2, elementary quaternion algebras over Q and Q(i)) and 3.6 (order 4, cyclic
algebras of degree 4 over Q(i)).** Every candidate with non-zero sum that the program found on these covers was either
killed in stage 2 or by an independent review (artifacts of ramification along the corner divisors, visible only at
primes `= 1 mod 8`, first at 353 or 449), or turned out to be the KNOWN law (Theorem R's `beta_d` on covers X^(d) with
`(d/k)_4 = −1`, which exist on sign +1 surfaces too). Surfaces and covers covered (all places `p < 300` and infinity in
stage 1; stage 2 to `p <= 500–600` and corner sweeps at `p = 1 mod 8` to 1500–3000):
- W_617, W_2857, W_5233 themselves (order 2; order 4 with 22 and with 42 functions; W_617 also with an extended G),
  and at order 2 every other everywhere-locally-soluble sign +1 class below 6000 on wall_r3's list (3089, 3257, 3761, 4001,
  4201, 4657, 4937, 5737) and the composite W_4097 (both `pi`): only constant algebras, every sum 0.
- Covers of W_617: X^(1), X^(47), X^(1,47), X^(e=1), X^(e=47) (order 2), X^(1), X^(47) (order 4): no surviving
  non-zero sum; on the fine-class cover (1,1,1,47) one candidate `(617, y1)`, killed at `p = 449` (3.8, REV_KY1).
  X^(1) of every one of these eleven classes (orders 2 and 4) and of W_4097 (order 2) and X^(47) of
  W_2857: sum 0. X^(7) of W_2857 and X^(47) of W_5233, W_3761, W_4001, W_4657: `beta_d` with sum 1, exactly where `(d/k)_4 = −1`
  (Theorem R's exclusion of those covers; X^(47) of W_3089, W_3257, W_4201 with `(47/k)_4 = +1`: sum 0); seven of these
  outcomes were predicted blind before the runs, all correctly.
- W itself, X_e1, X_f1, class (1,1) cover: no law can exist (section 4); the program agrees (sum 0, orders 2 and 4).
- e = 1 cover without degenerate points X_(1,1,7,31) of W (1689 symbols at order 2, 2461 with the extended G, 1225 at
  order 4): sum 0.
- Mixed covers of W: the small ones are locally insoluble; the everywhere locally soluble ones found (41,103), (71,127)
  (orders 2 and 4) carry no class with non-zero sum; the one non-constant class (Delta) has total 0 on all seven mixed
  covers tested.
- Two wild sessions (WILD_C: law side; WILD_D: barrier side) found no route to A5, A8, A9 (3.9).

**2. The positive control passes, in a strong form, and gave a by-product.** W_17, W_41 are locally empty (useless as
controls). On W_977 the program finds `beta_7` on X^(7) (Theorem R), and on X^(1) and X^(31), where `beta_d` is blind, an
explicit elementary class `Gamma1` / `Gamma_d`. REV_G1 (independent) confirms `Gamma1`: constant everywhere tested,
residues trivial by hand, total `[(2/k)_4 = −1]` on every prime `k = 1 mod 8` below `10^4` tested. **PROOF_G (3.10;
tier D; hostile review REV_PG: no fatal or serious error) proves by hand and one exhaustive 2-adic computation that `Gamma'_d` is unramified
with total `[(2d/k)_4 = −1]` on every ELS X^(d)**; with `beta_d` this is a Cassels-free second proof of the sign −1
theorem (MASTER's K.2, trust base B2), if the review holds — **but Long's notes already state the law and derive it by elementary
reciprocity (lit2 rows 7, 8, 12; two notes read: they contain no explicit Brauer class), so this is a re-derivation of a
law on record in Brauer–Manin form; no novelty claimed.**

**3. What this does and does not say.** A negative result for an explicit, finite span of algebras with sampled local
points; quaternion algebras over Q(sqrt k) in base-form functions were added for W_617 and its two main covers (3.11,
unreviewed: nothing new). Nothing is said about classes outside these spans (transcendental classes, algebras over
Q(sqrt 2), Q(zeta_8) or Q(i, sqrt k), classes on further covers, order 8). The sampling can only over-estimate the candidate space, so "no law in the span" is the
robust direction. Status words: tier D throughout; computations are one program each unless a review is named.

## 1. What was computed, and how

### 1.1 Surfaces
Notation as in wall_r2/REPORT.md section 2: `tau0 = r + is`, `sigma0 = u + iv`, `T = pi tau0^2 = s1 + i s2`,
`S = pi' sigma0^2 = t1 + i t2` (here `pi' = pi`, the convention of lawq/wildE), corners `Z1..Z4`, `F_j = N(Z_j) = y_j^2`,
`M = k N(tau0) N(sigma0)`. A class cover is given by conditions `(J, c)`: `Z_J = prod_{j in J} Z_j` lies in `c K*^2`;
on the cover there is a coordinate `w_J` with `w_J^2 = 2c(y_J + Re Z_J)` (then `zeta_J = (y_J + Z_J)/w_J` satisfies
`zeta_J^2 = Z_J/c`; the map back is `y_J = c N(zeta_J)`). `X^(f)` = condition `((3,4), f)` (wildE's `X^(d)`),
`e`-class covers `((1,2), e)`, fine-class covers `((j,), d_j)`, `X_e1` = `((1,), 1), ((2,), 1)` on W.

### 1.2 The function list G (written out)
For a surface `Y` the program builds (code/annih.py, `make_G`):

- **Q-functions.** Constants `-1, 2`, the primes of `k` and of the cover constants; the tau-forms `s1, s2, a, b, N(tau0)`
  and the sigma-forms `t1, t2, A, B, N(sigma0)` (each split into its linear factors over Q when it splits, e.g. on W:
  `(r - s)s, (r + s)s` instead of `s1`); for every `j` with `F_j` a square: `y_j`, `y_j + M`, `y_j + X_j`, `y_j + Y_j`
  (`X_j + iY_j = Z_j`); on a cover: `w_J` for each condition.
- **K-functions** (K = Q(i)): `i, 1 + i`, the Gaussian primes above the primes of `k` and of the constants (both
  conjugates), `tau0/s ~ (r + is)s` and its conjugate, the same for `sigma0`, `Z_1..Z_4`, `y_j + Z_j`; on a cover
  `zeta_J`, and on covers with `Z1, Z2` (or `Z3, Z4`) in the same class the 2-descent functions of Lemma E:
  `zeta_1 ± zeta_2`, `zeta_1 ± i zeta_2` (their products are `2 s2 conj(S)`, `2 s1 S`; unit-tested).
- **Symbols S.** All `(g, h)_Q` for `g, h` Q-functions (`g = h` allowed), and all `cor_{K/Q}(g, h)_K` for `g` a
  K-function and `h` a K- or Q-function. On W_977 this is 31 + 17 functions and 1159 symbols.

The genus 2 functions of the prompt (`w = S/conj S`, `w ± rho`, `w + i kappa`, `w - i/kappa`) are in the span: `w` is
`k` times a square, and `Z1 = s1 conj(S)(w + rho)`, `Z2 = s1 conj(S)(w - rho)`, `Z3, Z4` likewise (identities in
wall_r3/STATE.md line C); so `G` contains them up to products, and the symbols are bilinear.

### 1.3 Local points and symbols
At a prime `p`: a point is a pair of exact integer vectors `(r, s), (u, v)` (a rational point of P^1 x P^1, p-adically
where we want it) with every required `F_j` a non-zero square in Q_p, `y_j` = a p-adic square root (random sign) known
mod `p^prec` (`p^prec ~ 2^160`), and the cover coordinates `w_J` (random sign). Modes: random; near every tau-form and
sigma-form divisor (`= 0 mod p^m`, `m = 1..4`); at split `p` near every corner divisor `Z_j^± = 0` (even valuation, so
`F_j` stays a square); after REV_LOC also corner modes (`tau0` and `sigma0` near divisors at once, depth up to `p^7`) and,
after REV_Q4, points within `p^-8` of infinity in either coordinate. At infinity: random reals and points near the real
roots of the base forms.
Square classes and Hilbert symbols: Q_p (standard formulas), K_w for split `p` (two embeddings `i -> ±iota`,
`iota^2 = -1` in Z_p), inert `p` (tame symbol, no sign term), and Q_2(i) (Gram table of the alternating pairing in the
basis `1+i, i, 5, 3+2i`, derived from corestriction and one Steinberg relation; tested: bilinearity, symmetry,
`(z, 1 - z) = 0` on 20,000 random `z`, `(a, b) = 0` and `(a, beta) = (a, N beta)_{Q_2}` for rational `a, b`: 0
failures). No PARI on this machine; review REV_LOC checks this with independent code.

### 1.4 The annihilator, and stage 2
Stage 1: `D` = span of all differences `v_p(x) - v_p(x0_p)`; candidates = `D^perp`; their constants
`c_p = l(v_p(x0_p))`; the image of `D^perp` in `F_2^{places}` is reported in echelon form (each row: the places with
`c_p = 1`, its sum, a short representative). Constant algebras (`(-1,-1)`, `cor(1+i, pi)` ...) give rows of even sum.
Stage 2: every stage-1 candidate is re-tested on about 4 times as many points, weighted towards the divisors, at all
primes up to twice the stage-1 bound, plus (after REV_L617) a sweep of the corner divisors `Z_j = 0` at every prime
`p = 1 mod 8` up to 1500 or 3000; the surviving subspace and its sums are reported. Only stage-2 survivors count, and
non-zero sums were then sent to an independent reviewer.

## 2. Controls

**2.1 W_17 and W_41 cannot be positive controls: they are locally empty.** Exhaustive residue-disc search
(`code/els_exh.py`; a disc is excluded when some `F_j` is a non-zero non-square on all of it): `W_17(Q_7) = W_17(Q_31) = ∅`,
`W_41(Q_7) = W_41(Q_47) = ∅` (decided at level 1: 64, 1024, 64, 2304 discs). This is the repository's condition
`(k/7) = (k/31) = (k/47) = +1` (wildE warning 5; GEN). So the sign −1 law is needed only for admissible `k` such as
977, 2713, 2753, 1513; W_977 has points at 7, 13, 31, 47 (same program), and was used instead.

**2.2 Positive control: X^(7) of W_977** (`Z3 Z4 in 7 K*^2`; sign `(2/977)_4 = -1`, `(7/977)_4 = -1`, so wildE predicts
the obstruction `beta_7 = (7, N(tau0))` with total `(7/977)_4`). G: 31 Q-functions, 17 K-functions, 1159 symbols;
all places `p < 300` and infinity, about 100–190 points per place. Result (two independent seeds, before and after
the sampler fix; logs `pc_977_d7.log`, `c3_977_d7.log`): the image of the candidate space in `F_2^{places}` has
dimension 4; three directions are constant algebras (`(-1,-1)`, `(-1,7)`, `cor(1+i, pi_977)`, all of even sum) and
the fourth is exactly **`(7, N(tau0))`, constant at every place, `c_7 = 1`, all other `c_p = 0`, sum 1**: the known law
(Theorem R / wildE's `beta_d`). No other non-constant candidate.

**2.3 Mutation.** Same run, but at the place 7 the points are drawn from W_977 instead of X^(7) (`code/run_mut.py`):
`(7, N(tau0))` is no longer constant at 7 and leaves the candidate space (`mut_977_d7_at7.log`; repeated with the corrected
sampler and another seed, `c3mut_977_d7_at7.log`: the same). A sum-1 row `Lambda = (-1, y3 y4) + (N(tau0), (y3+X3)(y4+X4))`
remains in the mutated run; on X^(7) its constants coincide with those of `beta_7 + (-1, 7)`, so it is the same
obstruction written through the f-class function `(y3 + X3)(y4 + X4)` (`= ±7` mod squares on X^(7)), not a new class.

**2.4 Negative controls (surfaces with rational points; every sum must be 0).** X_e1 of W (G with the Lemma E descent
functions `zeta1 ± zeta2`, `zeta1 ± i zeta2`; 1358 symbols): only `(-1,-1)`, sum 0 (`c3neg_Xe1.log`). W itself (976 symbols),
`{F1 square}` (424), X^(1) of W (1066), the class (1,1) cover (1804): in each case one row, `(-1,-1)`, sum 0
(`c3neg_*.log`). Order 4: W (G4 with 20 and with 40 functions) and X_e1 (44 functions): no non-zero constant at all
(`q4neg_W.log`, `q4fullneg_*.log`). Every negative control passes.

**2.5 Hostile review of the machinery (REV_LOC, review/rev_loc/rev_loc.md; own code throughout).** Hilbert symbols over
Q_p, R, Q_p(i) (inert) and Q_2(i) (its own table from norm groups mod `(1+i)^14`; equal to `GRAM_K2`): HOLD; all 198
dumped points lie on the surface and cover, and all 229,482 symbol bits recompute (0 mismatches; the checker detects
planted errors); F_2 linear algebra HOLDS (brute force). **Sampler: FAILS as a guarantee**: too few points per place
(call caps), and the deep corners `tau-divisor x sigma-divisor` at inert primes dividing the cover constant were never
visited (explicit witness at `p = 7`). Both effects only enlarge the candidate space (false positives, never a hidden
obstruction). Fixed: corner modes (`tau` and `sigma` near divisors at once, depth up to `p^7`), budgets scaled with the
quota, a saturation diagnostic. The four X^(7) candidates were confirmed on the reviewer's own points.

## 3. Results

**3.1 Two false candidates, and what they teach.**
(a) Before the fix of `iota` (the sampler used `sqrt(p - 1)` for `sqrt(-1)` in `Z_p`, equal only mod `p`), every
Gaussian valuation near a divisor at a split prime was wrong; runs before 02:54 UTC are void.
(b) **X^(1) of W_617** (`Z3 Z4 in K*^2`; sign +1): a 10-term algebra
`L = (-1, y3) + (2, N(sigma0)) + (2, y1) + (617, y4 + M) + (y1, y3 + M) + (y1, y4 + M) + (y1 + X1, y3 + M) + (y1 + X1, y4 + M) + (y3 + M, y3 + X3) + (y3 + X3, y4 + M)`
was constant at every place `p < 300` with `c_617 = 1`, sum 1, in two runs. **Killed** by REV_L617
(review/rev_l617/rev_l617.md; independent sampler): `L` is ramified along the corner divisor `y1 = 0` (residue
`2(y3 + M)(y4 + M)`, not a square there) and takes both values at 13 of the 24 primes `p = 1 mod 8` in `(300, 1000)`,
first at 353 (witness re-checked by hand); my own stage 2 found the same two values at 353 and 433. Points of `X` near
`y1 = 0` exist only for `p = 1 mod 8` (there `F2 = 2M^2`), and below 353 the residue happened to be a square at all of
them, so *no* sampling of primes `< 300` could have seen it. The analogous formula breaks on W_2857 (241, 353, ...),
W_5233 (97, 241, ...) and W (`k = 1`, from 281). **Consequence for the method:** ramification along the corner
divisors is visible only at primes `= 1 mod 8`; stage 2 now sweeps the corner divisors at every `p = 1 mod 8` up to 3000.


**3.2 Sign +1 surfaces, order 2** (G as in 1.2; stage 1 at all `p < 300` and infinity; logs `c3_*.log`).

| surface | functions (Q + K) | symbols | non-constant candidates | sums | log |
|---|---|---|---|---|---|
| W_617 itself | 26 + 16 | 1019 | none (only `(-1,-1)`, `cor(1+i, pi_617)`) | all 0 | `c3_617_W.log` |
| W_977 itself (sign −1, for comparison) | 26 + 16 | 1019 | none | all 0 | `c3_977_W.log` |
| X^(47) of W_617 | 31 + 17 | 1159 | none | all 0 | `c3_617_d47.log`, `sp_617_d47.log` |
| X^(1) of W_617 | 30 + 17 | 1111 | one, **killed** at 353 and 433 (3.1 b) | — | `c3_617_d1.log` |
| X^(1,47) of W_617 (`Z1Z2 in K*^2`, `Z3Z4 in 47 K*^2`) | 32 + 18 | 1257 | stage 1: four rows with sum 1 (`(617, y2 y3 (y3+M))` and `cor(zeta12, .)` terms); **stage 2 (600 points, p <= 600, corner sweep to 3000): two values at 97, 433, 449, 521, 569, 577, 593 and at many p = 1 mod 8 up to 2833; survivors sum 0** | all 0 after stage 2 | `c3_617_e1f47.log` |
| W_2857 itself | 26 + 16 | 1019 | none | all 0 | `c3_2857_W.log` |
| W_5233 itself | 26 + 16 | 1019 | none | all 0 | `c3_5233_W.log` |
| X^(1) of W_2857 | 30 + 17 | 1111 | none | all 0 | `c3_2857_d1.log` |
| X^(47) of W_2857 | 31 + 17 | 1159 | none | all 0 | `c3_2857_d47.log` |
| X^(e=1) of W_617 (`Z1Z2 in K*^2`) | 30 + 17 | 1111 | one in stage 1 (13 terms, `(617, y1 + M)`-type), **killed in stage 2** (two values at 1481, 1489) | survivors all 0 | `c3_617_e1.log` |
| X^(e=47) of W_617 | 31 + 17 | 1159 | none | all 0 | `c3_617_e47.log` |
| X^(1) of W_4097 (composite, sign +1, both factors sign −1), both `pi` (−1+64i, 31+56i) | 31 + 19 | 1256 | none (constant algebras incl. `(17, 241)`) | all 0 | `comp_4097_pi*_d1.log` |
| W_4097 itself, both `pi` | 30 + 18 | 1158 | none | all 0 | `comp_4097_pi*_W.log` |
| W_3089, W_3257 themselves (further ELS sign +1 classes) | 26 + 16 | 1019 | none | all 0 | `c3_3089_W.log`, `c3_3257_W.log` |
| X^(1) of W_3089, of W_3257 | 30 + 17 | 1111 | none | all 0 | `c3_3089_d1.log`, `c3_3257_d1.log` |
| W_3761, W_4001, W_4201, W_4657, W_4937, W_5737 themselves | 26 + 16 | 1019 | none | all 0 | `c3_<k>_W.log` |
| X^(1) of W_3761, W_4001, W_4201, W_4657, W_4937, W_5233, W_5737 | 30 + 17 | 1111 | none | all 0 | `c3_<k>_d1.log` |
| W_617, **extended G** (adds `y1 + y2`, `y3 + y4`, `y1 + i y2`, `y3 + i y4`) | 31 + 18 | 1207 | none | all 0 | `ext_617_W.log` |
| X^(7) of W_2857 (`(7/2857)_4 = −1`; **blind prediction, written 08:45 UTC before the run**) | 31 + 17 | 1159 | `beta_7 = (7, N(tau0))`, `c_7 = 1` | **1, as predicted** (known law, Theorem R) | `c3_2857_d7.log` |
| X^(47) of W_3089, W_3257, W_3761, W_4001, W_4201, W_4657 (**blind predictions posted 12:50 UTC before the runs**: sum 1 exactly where `(47/k)_4 = −1`, i.e. 3761, 4001, 4657) | 31 + 17 | 1159 | 3761, 4001, 4657: `beta_47` (`c_47 = 1`) and a Gamma_47-type class (`c_k = 1`); 3089, 3257, 4201: none | **1 on 3761, 4001, 4657; 0 on 3089, 3257, 4201: 6 of 6 as predicted** (the known law) | `c3_<k>_d47.log` |
| X^(47) of W_5233 (`(47/5233)_4 = −1`) | 31 + 17 | 1159 | **`beta_47 = (47, N(tau0))`, `c_47 = 1`; and a Gamma_47-type class, `c_5233 = 1`** | **1** — the known law: Theorem R excludes every X^(d) with `(d/k)_4 = −1`, also at sign +1; consistent with `(47/5233)_4 = −1` (symbol computed after stage 1, so not a blind prediction); not a sign +1 law. | `c3_5233_d47.log` |

So W_977 itself (sign −1) carries no class of this G with non-zero sum either: the sign −1 law needs the class
covers (consistent with its proof through `X^(d)`).

**3.3 Gamma1: the program's form of the known law on X^(1)** (`Z3 Z4 in K*^2`, i.e. `d = 1`, where `beta_1` is trivial
and wildE's obstruction is `A_1` with total `(2/k)_4`). On X^(1) of W_977 and of W_2753 (sign −1) the only
non-constant candidate is
`Gamma1 = (2, y3) + (k, y3) + (s1, y3) + (s1, y3 + X3) + (s2, y3) + (s2, y3 + Y3)`,
constant at every place tested with `c_2 = 1` only: sum 1. Since `2(y + X)(y + Y) = (X + Y + y)^2` when
`y^2 = X^2 + Y^2`, `Gamma1 = (2k, y3) + (s1 s2, y3 (y3 + Y3)) + (2, s1)`. Cross-k test (`code/stress_named.py`, all
primes `p <= 40` and infinity, corner sweep at `p = 1 mod 8` up to 600; `logs/gamma1_k.jsonl`)
(computed here: 617 (+1): `c_p = 1` at {2, 617}, total 0; 977 (−1): {2}, 1; 2713 (−1): {2713}, 1; 2753 (−1): {2}, 1;
2857 (+1): {2, 2857}, 0; 3089 (+1): none, 0; 3257 (+1): {2, 3257}, 0; 3593 (−1): {3593}, 1; composite 4097 = 17·241 (+1),
both `pi`: none, 0, predicted blind at 09:28 UTC; all constant at every place tested).
**Hostile review REV_G1 (review/rev_g1/rev_g1.md; own sampler and symbols; about 2 million points): SURVIVES.** No
non-constancy (all `p < 400`, `p < 1000` for 977, corner sweep to 1500, full residue grids at 2 and `k`); constants equal
to mine; totals `[(2/k)_4 = −1]` on 977, 617, 3089, 3257, 3593, 4561 and, in a light sweep, on all 271 primes
`k = 1 mod 8` in `[600, 10^4]` (0 mismatches); `k = 1` control: 0 at 56 rational points; residues trivial by hand along
`y3 = 0` (the residue is `2k s1 s2`, and the cover forces `kAB` to be a square there), `y3 + Y3 = 0`, `y3 + X3 = 0`,
`s1 = 0`, `s2 = 0`, and at the singular points on the support (residue fields contain `sqrt k` or `sqrt 2k`).
**Status:** an explicit elementary quaternion algebra on X^(1) of W_k, unramified by a hand argument (reviewed once),
whose total equals the sign law `[(2/k)_4 = −1]` on every `k` tested: the brief's positive control passes in the strongest
form available here (the program found the known law on its own, and it was then tested on every prime `k = 1 mod 8` below
`10^4` by the reviewer). Constancy at 2, `k` and the small bad primes is sampled, not proved. No prior-art search made;
not claimed new. Side finding of REV_G1: X^(1) has no `Q_7`-point exactly when `(k/7) = −1` (not proved).

**3.3b A second kind of positive control: X^(31) of W_977** (`(31/977)_4 = +1`, so `beta_31` has total 0 and the known
obstruction is wildE's `A_31`, total `(2·31/977)_4 = −1`; X^(31) locally soluble at `p < 120`). G: 31 + 17 functions,
1159 symbols. Stage 1: the image of the candidate space is 4-dimensional, three directions constant algebras (even sum)
and one non-constant class with `c_31 = 1` only, sum 1:
`Gamma_31 = (2, y3) + (31, y3) + (31, y4 + X4) + (977, y3) + (977, w34) + (s1, y3) + (s1, y3 + X3) + (s2, y3) + (s2, y3 + Y3)`
`= Gamma1 + (977, w34) + (31, y3 (y4 + X4))`. **Stage 2 (400 points per place, all `p <= 500`, corner sweep at
`p = 1 mod 8` up to 1500): all four rows survive, sum 1** (`pcA_977_d31.log`). So where `beta_d` is blind the program
finds a sum-1 class of the same family as Gamma1. Not identified with `A_31` beyond the equality of totals.

**3.4 The e = 1 cover X_(1,1,7,31) of W** (fine class `(1, 1, 7, 31)`: `Z1, Z2 in K*^2`, `Z3 in 7K*^2`, `Z4 in 31K*^2`;
everywhere locally soluble at `p < 300` by sampling; no degenerate point `sigma0` of height `<= 1500` (`code/degclasses.py`),
so section 4 does not forbid a law here). G: 36 Q-functions (incl. `w1..w4`) and 22 K-functions (incl. `zeta_1..zeta_4`,
`zeta1 ± zeta2`, `zeta1 ± i zeta2`), 1689 symbols. Result: only constant algebras `(-1,-1)`, `(-1,7)`, `(-1,31)`;
every sum 0 (`e1fine_W_1_1_7_31.log`). **Within this G no law on X_(1,1,7,31).** Other small classes `(1,1,d3,d4)` with no
degenerate point (`(1,17)`, `(17,1)`, `(7,7)`, `(17,17)`) are not locally soluble (sampling scan: no points at 17 or 7).

**3.5 Mixed covers of W** (wall_r3's lead, board 04:47). Fine classes `(q,1,q',1)`, `(q,1,1,q')`, `(1,q,q',1)`, `(1,q,1,q')`,
`q, q' in {7, 17, 23, 31, 41, 47}`: 49 of 49 tested locally insoluble (at 5, 13 or 17). (e, f) covers
`Z1Z2 in eK*^2, Z3Z4 in fK*^2`, `e, f` in the same set: every one tested locally insoluble (at 5, 13 or 17). At the
surface level the small mixed classes therefore die by local conditions; there is nothing for a Brauer–Manin law to do
there (`els_W_mixed_60.log`, `els_W_ef.log`; sampling scans, stop at the first prime without a point).
**Larger mixed classes that are everywhere locally soluble.** From the local tables at `l <= 47` (`code/ef_allowed.py`:
at every `l <= 47` the realised pairs `(e_l, f_l)` have `e_l` or `f_l` trivial; 1486 compatible pairs among products of
one or two primes `= +-1 mod 8`) I scanned 24 candidates to `p < 200`: **X^(41,103), X^(103,41), X^(71,127), X^(127,71) of
W are locally soluble at every prime below 200** (sampling); the others fail at 73 or 113. These covers contain no
degenerate point (those have `e = 1` or `f = 1`), so they are genuine targets for a law against mixed classes (A8).
Results in 3.7.

**3.6 Order 4 (wall_r3's lead, board 04:26).** `code/q4.py`: quartic norm residue symbols over K at every finite
place; at odd places the tame formula, at `1+i` the classes of `K_2*/K_2*^4 = (Z/4)^4` (unit modulo `(1+i)^7`; checked
that `U^4 = 1 + (1+i)^7 O`) and a 4x4 Gram matrix in Z/4 computed once from the product formula on small global
representatives. Self-tests (0 failures each): the table equals the product formula on 3,000 random global pairs;
twice the quartic symbol equals the (reviewed) quadratic symbol at every place on 21,000 comparisons; Steinberg on 2,000
pairs. `code/q4annih.py`: G4 = global K-functions only (constants `i, 1+i`, the Gaussian primes of `k` and of the cover
constants, `s1, s2, a, b, N(tau0), t1, t2, A, B, N(sigma0)`, `tau0`, `sigma0` and conjugates, `Z1..Z4`, each normalised to
degree `0 mod 4`), symbols `(g, h)_4` for `g < h`, corestricted; kernel over Z/4 by lifting two F_2 problems (equal to brute
force on 300 random cases). **Review REV_Q4 (review/rev_q4/rev_q4.md; own code): items 1–4 HOLD** — `U^4 = 1 + (1+i)^7 O` proved;
the table equals the reviewer's product formula on 20,000 pairs (8,066 sharing odd primes, 6,450 with `(1+i)`-valuation >= 16) and is predicted by biquadratic
reciprocity with the supplementary laws on 3,366 checks; Z/4 algebra = Smith-form counts (incl. a full 284 x 253 system); every symbol recomputed at 1,349 points.
Its one observation: points with `tau0` or `sigma0` exactly at infinity are dropped and nothing nearer than about `2^-8` to infinity was sampled
(one-sided: only weakens the constancy test; near-infinity modes to depth `p^8` added afterwards).

| surface | G4 | symbols | sums occurring | log |
|---|---|---|---|---|
| X^(7) of W_977 (control) | 23 | 253 | 0, 2 (the doubled quaternion, `c_7 = 2`: the order-4 shadow of `beta_7`); no odd sum | `q4_977_d7.log` |
| W_977 itself | 22 | 231 | 0 only | `q4_977_W.log` |
| W_617 itself | 22 | 231 | 0 only | `q4_617_W.log` |
| W (negative control) | 20 | 190 | no non-zero constants | `q4neg_W.log` |
| X^(47) of W_617 | 23 | 253 | 0 only | `q4_617_d47.log` |
| X^(1) of W_617 | 22 | 231 | 0 only | `q4_617_d1.log` |
| W_2857 itself | 22 | 231 | 0 only | `q4_2857_W.log` |
| W_5233 itself | 22 | 231 | no non-zero constants | `q4_5233_W.log` |
| **full G4** (adds `y_j, y_j + M, y_j + X_j, y_j + Y_j, y_j + Z_j`, `w_J`, `zeta_J`, degree-normalised): X^(7) of W_977 | 45 | 990 | 0, 2 (no odd sum) | `q4full_977_d7.log` |
| full G4: W_617 itself | 42 | 861 | 0 only | `q4full_617_W.log` |
| full G4: X^(47) of W_617 | 45 | 990 | 0 only | `q4full_617_d47.log` |
| full G4: X^(1) of W_617 | 44 | 946 | stage 1: 0, 2 (sum-2 rows = doubled quaternions); **stage 2 (p <= 500, corner sweep to 1500): four values at 353, 521, 1481, 1489; surviving module: sums 0 only** | `q4full_617_d1.log`, `q4full2_617_d1.log` |
| full G4: X_(1,1,7,31) of W | 50 | 1225 | 0 only | `q4full_W_1_1_7_31.log` |
| full G4: mixed X^(41,103) of W | 47 | 1081 | 0 only | `q4full_mixed_41_103.log` |
| full G4: W_2857 itself | 42 | 861 | 0 only | `q4full_2857_W.log` |
| full G4: W_5233 itself | 42 | 861 | 0 only | `q4full_5233_W.log` |
| full G4: W_3089, W_3257 themselves | 42 | 861 | 0 only | `q4full_3089_W.log`, `q4full_3257_W.log` |
| full G4: X^(1) of W_3089 | 44 | 946 | 0 only | `q4full_3089_d1.log` |
| full G4: X^(1) of W_5233; X^(47) of W_2857 | 44; 45 | 946; 990 | 0 only | `q4full_5233_d1.log`, `q4full_2857_d47.log` |
| full G4: X^(1) of W_3761, W_4001, W_4201, W_4657, W_4937, W_5737 | 44 | 946 | 0 only | `q4full_<k>_d1.log` |
| full G4: X^(1) of W_2857 | 44 | 946 | stage 1: 0, 2; **stage 2: several values at 17, 353, ..., 809; surviving module: sums 0 only** | `q4full_2857_d1.log` |
| full G4: X^(1) of W_3257 | 44 | 946 | stage 1: 0, 2; **stage 2: two values at 97, 313, 337, 353, ...; surviving module: sums 0 only** | `q4full_3257_d1.log` |
| full G4: W (negative control) | 40 | 780 | nothing non-zero | `q4fullneg_W.log` |
| full G4: X_e1 of W (negative control) | 44 | 946 | nothing non-zero | `q4fullneg_Xe1.log` |

**3.7 Mixed covers of W, results.** X^(41,103) (`Z1Z2 in 41K*^2`, `Z3Z4 in 103K*^2`): order 2, G = 34 Q + 18 K functions
(1360 symbols), all `p < 300`: candidates mod trivial 3; two constant (`(-1,-1)`, `(-1,103)`) and one non-constant,
`Delta = (-1, f) + (2, N(tau0)) + (e, s2 N(tau0)) + (s2, y1 y2) + cor(1+i, zeta12) + cor(zeta12, A)` with `(e, f) = (41, 103)`,
constant at every place with `c_41 = c_103 = 1`: **sum 0** (`mixed_W_41_103.log`; its stage 2 was stopped after p = 251 with no variation, Delta being re-tested separately). Full order 4
(G4 with y-, w- and zeta-functions): every sum 0 (`q4full_mixed_41_103.log`). Further everywhere-locally-soluble mixed
covers (sampling to `p < 200`): (127, 151), (41, 497), (127, 161), (127, 199), (127, 239) (`els_W_ef_cands2.log`). X^(71,127): order 2 (1259 symbols): only constant algebras `(-1,-1)`, `(-1,71)`, `(-1,127)`, every sum 0 — no Delta-type class survives there (`mixed_W_71_127.log`). Delta on X^(41,103) re-tested with the corner sweep to 400: constant, `c_p = 1` at {41, 103}, sum 0. Delta on the other ELS mixed covers (stress test, all `p <= 60` and infinity, corner sweep to 400): constant with total 0 on
**all seven tested**: (127, 161 = 7·23): {7, 23}; (127, 239): {2, 239}; (41, 103): `c = 1` at {41, 103}; (127, 151): {2, 151}; (127, 199): {2, 199}; (71, 127): {71, 127} (equal in
constants to `(-1,71) + (-1,127)`, which is why the X^(71,127) annihilator listed no non-constant row); (41, 497 = 7·71):
{2, 7, 41, 71} (`delta_ef.jsonl`). So Delta is a non-obstructing class; with WILD_C's argument (on W every Gamma-type total
is an empty product) **no law against mixed classes was found in this G**. (A pattern "total of Delta = a character of (e, f) that is sometimes −1" would have been the kind of law the brief asks
for in step 3; none appeared.)
A tempting stronger statement is false: at a local point of W the pair (class of `Z1Z2`, class of `Z3Z4`) in
`(Q_l*/Q_l*^2)^2` can have BOTH entries non-trivial, also at good-reduction points (every base form an `l`-unit): found at
`l = 61, 97, 101, 109, 137, 149, 157, 181, 193, 229, 233, 241, 269` (`code/ef_exc.py`; none seen at 5, 13, 29, 37, 53).
So the local tables give finitely many conditions on `(e, f)`, not a Chebotarev argument against mixed classes.


**3.8 The explicit classes found (all on covers of W_k or W; additive notation; tier D).**

| class | cover | constants | total | status |
|---|---|---|---|---|
| `beta_7 = (7, N(tau0))` | X^(7) of W_977 | `c_7 = 1` | 1 | = Theorem R / wildE's `beta_d`; confirmed on REV_LOC's points |
| `Gamma1 = (2k, y3) + (s1 s2, y3(y3 + Y3)) + (2, s1)` | X^(1) of W_k, k prime = 1 mod 8 | at 2 and/or k | `[(2/k)_4 = −1]` | REV_G1: survives; residues trivial (hand); all 271 primes `k = 1 mod 8` in [600, 10^4] and 8 more |
| `Gamma_d = Gamma1 + (k, w34) + (d, y3(y4 + X4))`, `= Gamma'_d + (d, −1)` | X^(d) of W_k, every admissible k, every ELS d | at 2, `p | k`, `q | d` (rule in 3.10) | `[(2d/k)_4 = −1]` | found on X^(31) of W_977 (stage 2 passed); per-place rule on 8 of 8 (k, d) (WILD_C); **proved by PROOF_G, hostile review REV_PG: no fatal or serious error** (tier D); prior art: Long's notes (3.10) |
| `Delta = (−1, f) + (2, N(tau0)) + (e, s2 N(tau0)) + (s2, y1 y2) + cor(1+i, zeta12) + cor(zeta12, A)` | mixed X^(e,f) of W | at primes of `e`, `f` and/or 2 | 0 on all 7 ELS mixed covers tested | non-obstructing |
| 10-term `L` | X^(1) of W_617 | (`c_617 = 1`) | (1) | **killed** (REV_L617; ramified along `y1 = 0`, first seen at 353) |
| sum-2 order-4 classes | X^(1) of W_617 | | (2) | **killed** in stage 2 (353, 521, 1481, 1489) |
| `(617, y1) = cor(617, zeta1)` | fine cover (1,1,1,47) of W_617 | `c_617 = 1` | (1) | **killed**: constant at all `p < 300` and in stage 2 to 251, but at `p = 449` (first prime `= 1 mod 8` with `(617/p) = −1` where the fine cover meets `Z1 = 0`) it takes both values (17 of 30 near-`Z1` points); witness `(r,s,u,v) = (6810639659310091, 7462314600808141, 1970478254091338571, 1)`; **REV_KY1 (own code): confirmed, more witnesses at 449 and 593 at smooth points of the divisor D over `Z1 = 0`; hand proof that `k` is not a square in the function field of D (only `{1, 2} K*^2` among constants become squares), so the class is ramified along D on every fine cover (1,1,d3,d4) of every W_k; each component of D has genus 641, which is why the first prime with points is 449** |

**3.9 Two wild sessions (the owner's request, 06:50 UTC; reports in agents/wild_c, agents/wild_d; tier D, unreviewed).**
- **WILD_C (law side): no route to A8 or A9 through Gamma-type classes.** Every Gamma-type total is a product of quartic
  symbols at the primes of `k`: `Gamma_d` (9-term) has total `[(2d/k)_4 = −1]`, `beta_d` has `[(d/k)_4 = −1]`, on 8 of 8
  `(k, d)` (W_977: `d = 7, 31, 47, 119`; W_2713: 31; W_617: 7, 47; W_2857: 17); at sign +1 the two coincide and `d = 1`
  always survives; on W (A8) the products are empty. Kept: a mechanism for Gamma1 (its only residue `2k s1 s2` along
  `y3 = 0` dies there because `F4 = 2M^2` and `k s1 s2 = conj(Z3)/Z4` modulo squares; `c_p = (−1)^((p−1)/8)` at `p | k`,
  which explains the rule "`c_k = 1` iff `k = 9 mod 16`"; `c_2` depends on `pi` modulo squares) and a blind test of its
  per-place rule on 5 of 5 new `k` (incl. the composite 1513). Proposal: `beta_d + Gamma_d` as a second, Cassels-free
  proof of the sign −1 theorem (K.2); missing hand proofs of the per-place rule and of `c_p = 0` at good `p`. Warning:
  `Gamma1 + (d, y3)` passes every base-divisor residue check and is still non-constant (good `p = 5 mod 8` with
  `(d/p) = (k/p) = −1`), so hand "unramified" claims must include codimension-2 and exceptional divisors.
- **WILD_D (barrier side): nothing closes A5 or A+ uniformly; 15 ideas, 11 dead.** `J(D_tau) ~ A1^2 x A2 x E1^2`
  (traces, 2983/2983); the degenerate points give a point of infinite order on `E1` in both copies on every normalised
  fibre, so rank `>= 2` and every Chabauty variant, uniform ones included, works only where a rank-0 quotient already
  closes the fibre (close to NINE's statement on record); count bounds never reach "only degenerate points"
  (non-degenerate points come in free 32-orbits); degree-2 multisections over the X_1(2,8) surface of WILD_A are excluded
  only if branched at two singular fibres; Mordell–Lang on Robertson's form gives finiteness per square class, ineffective.
  A uniform closure needs an effective Bombieri–Lang-type input. Live, per fibre: Chabauty on simple rank-1 pieces
  (needs PARI/Magma).

**3.10 PROOF_G: towards a Cassels-free proof of the sign −1 theorem (agents/proof_g/proof_g.md; tier D;
hostile review REV_PG: see below).** With the identity `d (y3 + X3)(y4 + X4) = eta^2` on X^(d),
`Gamma_d = Gamma'_d + (d, −1)` with `Gamma'_d = (2k, y3) + (d s1, y3 (y3 + X3)) + (s2, y3 (y3 + Y3)) + (k, w34)`. Claimed:
(S1) Hilbert reciprocity on the open set where all entries are units suffices (no compactification, no Cassels–Tate);
(i) `Gamma'_d` is unramified in codimension 1 (all divisors with an odd-valuation entry, incl. `y3 = 0` and `w34 = 0`);
(ii) `c_inf = 0`; `c_p = [p = 9 mod 16] + [(d/p)_4 = −1]` at `p | k` (also for composite `k`); `c_2` = Gamma1's value at
the matching point of X^(1) (given lawq's lemma (a)); `c_p = 0` at good `p` away from 25 corner points; (iii) total
`[(2d/k)_4 = −1]`. With `beta_d` (total `[(d/k)_4 = −1]`) this gives `W_k(Q) = ∅` when the sign is −1, using Hilbert
reciprocity only. **Open:** L_2 (constancy of Gamma1 on X^(1)(Q_2), a finite 2-adic statement), L_good (good `p` at points
reducing to the 25 corner points: exceptional divisors), L_d (`c_q = 0` for `q | d`); `beta_d`'s constancy is cited from
lawq/wildE. Blind predictions matched on 4 new `(k, d)`: (3593, 7), (4561, 41), (1513, 47), (5233, 23).
**Part 2 (agents/proof_g/proof_g2.md, unreviewed; REV_PG's scope extended to it):** L_2 closed by an exhaustive 2-adic
computation (everything at 2 depends on `pi` modulo `4(1+i)`, four classes; residue cells to `2^6` with explicit precision
rules; a control fails as it should), L_d and L_good by hand case analysis (targeted tests: 9,780 and 24,880 points, all 0);
L_sing argued. So, modulo review and modulo `beta_d`'s per-place rule (Theorem R's local lemmas, reviewed in rev_lawq and
rev2_wk, not re-proved), the sign −1 theorem follows from Hilbert reciprocity alone.
**Hostile review REV_PG (review/rev_pg/rev_pg.md; own derivations and code), Parts 1 and 2: no FATAL or SERIOUS
error.** HOLDS: the reduction S1 (rational points lie in U for every k > 1), the identities (12,000 exact points), every
codimension-1 residue (no divisor missing), `c_inf`, `p | k` (105 jobs incl. composite k), `p = 2` (l2_exhaust reproduced
by the reviewer's own program for 15 `pi`, 0 undecided cells, one value = flag(pi); dropping `(2, y3)` gives both values),
good `p`, the 25 corner points (the delicate case C.4 derived by the reviewer before reading it: agrees), `q | d` (132
jobs), the assembly. `beta_d`'s constancy (S14): HOLDS WITH GAPS (wildE's sketch omits that `q | s1 s2` and `q ∤ N(tau0)` at
the `q`-adic points; the reviewer proves both). Minor: the blind run skipped the large primes of `k`; state the empty
Brauer–Manin set on U. **Status: proved at tier D (AI proof, one AI hostile review with independent code; not read by a
person, not in Lean).**
**Prior art (not a novelty claim):** wall_r3/agents/lit2/lit2.md (rows 7, 8, 12) records that C. D. Long's public notes
(github long-mathematics/magic-square-of-squares, `notes/eight-progressions.md`, `notes/quartic-reciprocity.md`;
AI-assisted, unrefereed) state the fourth-power law in two forms and obtain it by "reciprocity across the eight
progressions"; Long also uses cyclic algebras over Q(i), corestricted. That route also avoids the Cassels–Tate
pairing. **Read at 10:40 UTC** (raw.githubusercontent.com, main branch, both notes; summary by a fetch agent, quotes
short): the law there is `prod_{p | CD} Q_p(2)^{v_p(CD)} = 1` over the primes of the product `CD` of two corner gcds, proved
elementarily (quartic and Legendre symbols of the Gaussian corner values at the primes of the progression gcds, then
Jacobi reciprocity; the eight-progression note adds the outer gcds); **neither note writes down a quaternion or cyclic
algebra or any Brauer class, and nothing resembling Gamma1 or Gamma_d appears.** So the Brauer–Manin form here
(explicit `beta_d + Gamma_d` on the class covers X^(d)) is a different presentation of a law already on record; other
notes of Long's (e.g. gaussian-descent.md) and other sources were not read, so no novelty is claimed.

**3.11 Algebras over L = Q(sqrt k) (agent LSQ, agents/lsq/lsq.md; one program, unreviewed).** Own square classes and
Hilbert symbols of L at every place (split p incl. 2, inert p, p = k ramified, two real places; self-tests in its report);
G_L = the linear factors over L of `s1, s2, t1, t2`, `sqrt k`, the fundamental unit, S-unit representatives above 2, the
primes of the constants; symbols `cor_{L/Q}(g, h)_L` with `h` in G_L or in the session's G_Q, added to the Q- and Q(i)-symbols.
On W_617, X^(1) and X^(47) of W_617 the image of the candidate space grows by exactly one direction, a constant algebra
(`(19, −617)` or `cor(sqrt 617, conj alpha1)`), sum 0; the only non-zero-sum candidate is the X^(1) artifact of 3.1(b),
killed again in stage 2 (13 primes `= 1 mod 8` from 353). Controls: on X^(7) of W_977 `beta_7` reappears (sum 1, survives
stage 2); on X^(1) of W_977 `Gamma1` reappears verbatim (sum 1); there too L adds only `(31, −977)`. By the projection
formula the `(G_L, G_Q)` symbols are Q-algebras `(N g, h)`; only the `(G_L, G_L)` part is new, and it adds no
non-constant direction. Extra run, X^(e=1) of W_617: the same (the known artifact killed at 241 and 30 primes from 353
to 1489; survivors sum 0). Self-tests (0 failures): Steinberg per place and summed, bilinearity, the projection formula and
the product formula over all places of L (1000 random pairs each for k = 617, 977); two planted errors detected. Runs
lighter than the session's (stage 1 p <= 200–300, corner sweep to 1000–1500). Not covered: L-functions involving `y_j`,
symbols over Q(i, sqrt k) or Q(sqrt 2k), order 4 over L.

## 4. A structural remark: where no Brauer–Manin law can exist

**Lemma (degenerate rational points; argued here, elementary).** On W (`k = 1`): the point `tau0 = sigma0 = 1` has
`T = S = 1`, `Z1 = Z2 = Z3 = Z4 = 1`; the curve `tau0 = 1` has `T = 1`, `s2 = 0`, `Z1 = Z2 = S = sigma0^2`,
`Z3 = A`, `Z4 = B`, `F = (N sigma0)^2, (N sigma0)^2, A^2, B^2`; the curve `sigma0 = 1` likewise with the roles exchanged.
At these points every `Z_j` is non-zero, so the covers `y_j^2 = F_j`, `Z_j = d_j zeta_j^2` are étale over the smooth base
there: they are smooth rational points of W, of `X_e1` (all of the curve `tau0 = 1`), of `X_f1` (the curve
`sigma0 = 1`), and of the class (1, 1) cover (fine class (1,1,1,1), the point (1, 1)).
**Consequence.** For each of these varieties `X`, `X(Q) != empty`, so for every `b` in `Br` of a smooth compactification,
`sum_v inv_v b(P) = 0` at such a point `P`; a class constant on every `X(Q_v)` therefore has sum 0. No Brauer–Manin
obstruction (algebraic or transcendental, with any `G`) can empty W, `X_e1`, `X_f1` or the class (1, 1) cover; and by
Harari's formal lemma, classes ramified along the degenerate locus do not help for the open part either. A uniform law
against `e = 1` must therefore live on a finer cover that contains no degenerate rational point (fine classes
`(1, 1, d3, d4)` with no `sigma0` of `tau0 = 1` in class `(d3, d4)`), or be of another kind (fibre by fibre, as the
2-descent of NINE/T4X). On W_k with `k > 1` there are no degenerate points (`s1 s2 t1 t2 != 0` on rational points), so
this remark does not apply there.
**Prior art:** the same mechanism is on record in Long's notes as summarised in wall_r3/agents/lit2/lit2.md row 2 (every
finite subgroup of Br(U) has an orthogonal adelic point; base point the all-ones board, Harari's formal lemma) and in
wall_r3's REV_CORE; the version here (by class cover, with the curves `tau0 = 1`, `sigma0 = 1`) is a re-derivation.

## 5. What is not done

- **Classes outside the span.** Searched: elementary quaternion algebras over Q and Q(i) in the functions of 1.2 (plus
  the extended functions on W_617 and X_(1,1,7,31)); cyclic algebras of degree 4 over Q(i) in the functions of 3.6;
  quaternion algebras over Q(sqrt k) in base-form functions on W_617, X^(1), X^(47) (agent LSQ, 3.11, unreviewed). Not searched: algebras over Q(sqrt 2),
  Q(zeta_8) (residue fields of the corner divisors), classes from the K3 quotients of W (Auel–Singer's octic K3s; the K3
  pieces of the seven-square surface; wall_r3's lead 07:41), classes on further covers (e.g. the trace curves of
  lawq/wildE, where `A_d` lives), transcendental classes, order 8.
- **Sampling, not proof.** Every "constant" is constancy on sampled points; every "sum" assumes `c_p = 0` at the
  primes not sampled. "No non-zero sum in the span" is the robust direction (more points only shrink the candidate
  space); non-zero sums were believed only after stage 2 and an independent review (Gamma1: REV_G1; the Gamma_d law:
  proved by PROOF_G and reviewed by REV_PG; the W_617 artifacts: killed by REV_L617 and REV_KY1).
- **Surfaces.** W_k and X^(1) at order 2 for all eleven everywhere-locally-soluble sign +1 classes below 6000 and for
  4097; the deeper programme (more covers, order 4, extended G, Q(sqrt k)) only for 617 (and partly 2857, 5233, 3089,
  3257). Not run: X^(f) for f != 1 and e-covers beyond W_617, W_2857, W_5233; most fine-class covers of W_k (only
  (1,1,1,47) of W_617); composite k beyond 4097; sign +1 classes above 6000.
- **The brief's step 1 ("test the law on every prime k = 1 mod 8 below 10^4"):** no sign +1 law was found to test; the
  known law in the form Gamma1 was tested on all 271 primes `k = 1 mod 8` in [600, 10^4] (REV_G1) and 9 more.
- **Proofs.** The Gamma_d theorem (3.10) is an AI proof with one AI review; `beta_d`'s constancy rests on wildE's sketch
  plus REV_PG's two lemmas; nothing is in Lean; nothing was read by a person.

## 6. Files

See `README.md` for the layout. Code in `code/` (engine: `loc.py`, `surf.py`, `annih.py`, `run1.py`; order 4: `q4.py`,
`q4annih.py`; tools: `stress_named*.py`, `els_*.py`, `ef_*.py`, `degclasses.py`, `run_mut.py`, `dump_pts.py`, tests `t_*.py`);
one log per run in `logs/`, JSON results in `out/`; reviews in `review/` (rev_loc, rev_l617, rev_q4, rev_g1, rev_pg, rev_ky1,
with their own code); agent reports in `agents/` (wild_c, wild_d, proof_g, lsq). Board entries: scratch/BOARD.md, `[bm_r3]`.
