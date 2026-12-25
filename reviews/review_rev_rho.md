Written with Claude (an AI model) for this project (integrator's note by PACKW, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_rho: integrator's note

**Source.** `rev_rho/rev_rho.md` (sha256 `27bbec447e01928f8e5c60b81532bb4d184e3ede81b298a2fa4340437c1b629b`, 23221 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** A second implementation of the two diagonal classes `rho_1`, `rho_2`: own derivation of the definition and of the local test, own C program, the exclusion of `e = 1` on the 784, 8,150 and 11,583 fibres, and the law at 17.

**Applied, and where.** The definition and the local test (§4 of `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md`), its remark that the condition at `l = 3 mod 8` is empty for `(rho_1, rho_2)` alone, and its caveat (same description handed to both agents; the only true `e = 1` control is the degenerate fibre `tau = 1`): §4. Its mode-0 verdicts on the 784 + 8,150 fibres are the columns `rho_cand`, `rho_last` of the census-1 tables (every row EXCL).

**Not applied, and why.** Nothing. The 41 MB of inputs and outputs in its folder are not copied; the numbers used are in the census-1 tables.

**Programs.** `reviews/checks/rev_rho/`: `rho_e1.c` (the test; `rho_e1 LMAX [mode]`, input lines `r s k1 p.. k2 q..`), `mkinput.py` (the candidate primes; cypari2), `rho_ref.py` (its Python reference implementation). Summary of its outputs: on 784 + 8,150 + 11,583 fibres every verdict is EXCL in mode 0 (all odd primes <= 1000), under four candidate conventions; fibre by fibre the same verdict as REV_PI1 on 20,517; law at 17 on 128 of 128 classes.

---

<!-- report: rev_rho.md -->

Written with Claude (an AI model)

# REV_RHO: hostile re-derivation of the two diagonal class labels (rho_1, rho_2)

Started 2026-12-24 08:13 UTC. Reviewer: REV_RHO (one AI agent). Everything below is tier D. Times in UTC.

## BOTTOM LINE

- **The definition: AGREES.** `ρ_1 = sqf gcd(M, r1, r2) = sqf(M + (r1 − r2)/2)` when `r1 ≡ r2 (mod 4)` (always at `e = 1`),
  otherwise `sqf(M + (r1 + r2)/2)`; same for `ρ_2` with `(r3, r4)`. Re-derived from scratch (Lemma P); same as rev_pi1.
- **The test: AGREES.** Same identities at `l ≡ ±1 (mod 8)`; nothing at `l ≡ 5`; the two prescriptions at `l ≡ 3 (mod 8)`
  coincide on 157,169 of 157,169 cases. Two differences of convention, neither an error: the candidate sets differ in
  both directions (rev_pi1's use of `p² | s1·s2`, `p² | a·b` is right and sharper than mine; mine adds `p ≡ 1 mod 8` from
  `e = 1`), and the handling of a prime that divides a label. New remark: for `(ρ_1, ρ_2)` alone the `l ≡ 3 (mod 8)`
  condition is provably empty.
- **The exclusion of `e = 1` on the lists: REPRODUCED on 8,150 of 8,150 fibres** (and 784 of 784, 11,583 of 11,583), own
  derivation and own code, under four candidate conventions; no surviving fibre. With rev_pi1's candidate sets my code
  gives its candidate count on 20,517 of 20,517 fibres and its last prime on 20,513; the other 4 are explained.
- **The law at 17: HOLDS** on all 128 pairs `(r, s) mod 17` with `17 ∤ N·a·b·s1·s2`: `(ρ_1/17) = −1`, `(ρ_2/17) = +1`.
  Its census count (1,106 of 3,678) reproduced.
- Status words: "computed, agreed by two AI agents with separate code"; not proved, not human-reviewed. The only
  control with true `e = 1` points is the degenerate fibre `τ = 1` (4,096 true classes kept, 9,728 false ones removed).

## 1. Derivation (own; worked out 08:14 to 08:21 UTC, this text saved 08:33:47 UTC, before rev_pi1.md was opened)

Notation as in the task: `τ = r + si`, `T = τ² = s1 + i·s2`, `σ = u + vi`, `S = σ² = t1 + i·t2`, `a = s1 + s2`, `b = s1 − s2`,
`A = t1 + t2`, `B = t1 − t2`, `M = N(τ)N(σ)`, `F_j = N(Z_j)`. Normalisation assumed: `gcd(r, s) = gcd(u, v) = 1`, `r − s` and
`u − v` odd (so `M ≡ 1 mod 4`, `s1, t1, a, b, A, B` odd, `s2, t2` even, `gcd(s1, s2) = gcd(a, b) = gcd(A, B) = 1`).
Identities used (checked by expansion; `Sbar`, `Tbar` are conjugates):

    Z1 = s1·S + s2·Sbar = [(1−i)·B·T + (1+i)·A·Tbar]/2        Z2 = s1·S − s2·Sbar = [(1+i)·A·T + (1−i)·B·Tbar]/2
    Z3 = t1·T + t2·Tbar                                        Z4 = t1·T − t2·Tbar
    F1 + F2 = F3 + F4 = 2M²,   F1 − F2 = 4·s1·s2·A·B,   F3 − F4 = 4·t1·t2·a·b.

### 1(a) The labels, and their possible primes on a fixed fibre

**Definition.** At a point with all four `F_j` squares put `r_j = √F_j > 0` and
`ρ_1 = sqf(gcd(M, r1, r2))`, `ρ_2 = sqf(gcd(M, r3, r4))` (`sqf` = squarefree part; both odd and positive).

**Lemma P (elementary).** Let `x² + y² = 2m²` with `x, y, m` odd positive, `g = gcd(m, x, y)`, `X = (x + y)/2`, `Y = (x − y)/2`.
Then `X² + Y² = m²`, exactly one of `X, Y` is even, and

- if `Y` is even: `m ± Y = g·□` and `m ± X = 2g·□`;
- if `X` is even: `m ± X = g·□` and `m ± Y = 2g·□`.

Proof. `(m + Y)(m − Y) = X²`. If `Y` is even, `m ± Y` are odd, a common divisor divides `2m` and `2Y`, hence `gcd(m, Y)`,
which divides `X` (its square divides `X²`); so `gcd(m + Y, m − Y) = gcd(m, X, Y) = g` (`g` is odd, so it is also
`gcd(m, x, y)`). Both factors are positive (`|Y| < m`), so each is `g` times a square. Then `(m + X)(m + Y) = (m + x)²/2`
gives `m + X ∈ 2g·□`, and `(m + X)(m − X) = Y²` gives the same for `m − X`. The other case is the same with `X, Y`
exchanged. ∎

So `ρ = sqf(g)` is the squarefree part of `M + (r_j − r_k)/2` when `r_j ≡ r_k (mod 4)`, and of `M + (r_j + r_k)/2`
otherwise; the other expression has squarefree part `2ρ`. Changing the sign of one root exchanges the two expressions, so
**as a class in `ℚ*/ℚ*²` the label is defined only up to the factor 2 unless the signs of the roots are fixed**; with
`r_j > 0` it is `ρ` or `2ρ` according to `r_j − r_k mod 4`. In the fine class `(d1, d2, d3, d4)` (`Z_j = d_j·w_j²`, the
unit is ±1 because the imaginary part of `Z_j` is even) `r_j = |d_j|·N(w_j) ≡ |d_j| (mod 4)`. At `e = 1`:
`r1 ≡ r2 ≡ 1 (mod 4)`, hence **`ρ_1 = sqf(M + (r1 − r2)/2)` exactly**. For `ρ_2` the parity is `|d3| − |d4| mod 4`.
It is a class invariant because it is the squarefree part of the value of a form `h` with `h·h' = □` (task statement); my
definition by the gcd makes the well-definedness obvious and Lemma P identifies the two.

**Candidate primes.** Let `p | ρ_1`. Then `p` is odd, `p | M` and `p | F1 − F2 = 4·s1·s2·A·B`.
`p | M = N(τ)N(σ)` with `τ, σ` primitive forces `p ≡ 1 (mod 4)`. Two cases.

- `p | N(τ)`, say `π | τ` (`π` a Gaussian prime over `p`; `πbar ∤ τ`). Then `p ∤ s1·s2`, so `p | A·B`, say `p | A`
  (`p ∤ B`). Modulo `πbar` (`Tbar ≡ 0`): `Z1 ≡ (1−i)·B·τ²/2`, a unit; modulo `π`: `Z2 ≡ (1−i)·B·τbar²/2`, a unit. At
  `e = 1` both are squares, so `(1−ι)B/2` and `(1+ι)B/2` are squares in `F_p` (`ι² = −1`); their product is `B²/2`, so
  2 is a square mod `p`: **`p ≡ 1 (mod 8)`**. Same for `p | B`.
- `p | N(σ)`, `π | σ`. Then `p ∤ A·B` (`t1² ≡ −t2²`), so `p | s1·s2 = 2rs(r − s)(r + s)`. If `p | s1`: `Z1 ≡ s2·σbar²`
  modulo `π` is a unit and a square, so `s2 = 2rs ≡ ±2r²` is a square mod `p`: **`p ≡ 1 (mod 8)`**. If `p | rs`: I found
  no restriction beyond `p ≡ 1 (mod 4)` (and `5·13 | rs` at `e = 1` by the program's laws, so 5 and 13 are always candidates).

Let `p | ρ_2`. Then `p | M` and `p | F3 − F4 = 4·t1·t2·a·b`.

- `p | N(σ)`: `p ∤ t1·t2`, so `p | a·b`; `a = (r + s)² − 2s²`, `b = (r − s)² − 2s²`, `p ∤ s`: 2 is a square mod `p`,
  **`p ≡ 1 (mod 8)`**.
- `p | N(τ)`: `p ∤ a·b` (`ab ≡ 2·s1²`), so `p | t1·t2`. If `p | t1`: `Z1 ≡ i·t2·b`, `Z2 ≡ i·t2·a` (mod `p`), units and
  squares at both primes over `p`, so `ab ≡ 2·s1²` is a square: **`p ≡ 1 (mod 8)`**. Same for `p | t2`.

Also `gcd(ρ_1, ρ_2) = 1` (a common prime divides `M`, `n1`, `n2`, impossible for primitive `τ, σ`). Hence, on the fibre `τ`:

    P1(τ) = {p ≡ 1 mod 4 : p | rs}  ∪  {p ≡ 1 mod 8 : p | (r − s)(r + s)·N(τ)}
    P2(τ) = {p ≡ 1 mod 8 : p | N(τ)·a·b}
    candidates = pairs (ρ_1, ρ_2), ρ_i a product of distinct primes of P_i(τ), coprime.

(The mod 8 restrictions use `e = 1`. A robustness run without them, both labels from all primes `≡ 1 mod 4` of
`N·s1·s2·a·b`, is in section 3. Added after the comparison: these sets are valid but not sharp; rev_pi1's observation
`p² | F_j − F_k` cuts them down, see section 4, item 2.)

### 1(b) The local test at an odd prime `l`

Let a point with `e = 1` and labels `(ρ_1, ρ_2)` exist on the fibre. Its `σ` reduces to a point of `P¹(F_l)`, and:

1. (`Ge1_l`) `F_1..F_4` are squares or 0 mod `l`; if `l ≡ 1 (mod 4)`, `Z1` and `Z2` are squares or 0 modulo both primes
   over `l` (`Z = x + iy ↦ x ± ιy`). For `l ≡ 3 (mod 4)` the second part is implied by the first.
2. By Lemma P, with the true roots: `M ± Y_1 ∈ ρ_1·□` and `M ± X_1 ∈ 2ρ_1·□` (`X_1, Y_1 = (r1 ± r2)/2`); for the pair
   `(3, 4)`: `M ± Y_2 ∈ ρ_2·2^ε·□`, `M ± X_2 ∈ ρ_2·2^(1−ε)·□`, `ε = [|d3| ≢ |d4| mod 4]`. So modulo `l ∤ ρ` each of the four
   numbers is 0 or has a prescribed Legendre symbol.

What is known modulo `l` about the roots:

- `M ≡ N(τ)N(σ)`: **its sign is known** (it is a norm, not just a root of `c0`); replacing `M` by `−M` multiplies the
  class by `−1`.
- `l ≡ 1 (mod 4)`: `r_j = N(w_j)` where `w_j` is a root of `Z_j/d_j` at each of the two primes over `l`, chosen
  independently; so **only `±r_j` is known**, and flipping one sign exchanges `X` and `Y`, i.e. multiplies the class by 2.
- `l ≡ 3 (mod 4)`: `r_j ≡ N(w_j)·|d_j| ≡ (|d_j|/l)·Z_j^((l+1)/2)` computed in `F_l[i]` (Frobenius is conjugation, and
  `(−1)^((l+1)/2) = 1`); **pinned if the class `d_j` is known**, known up to sign otherwise.

Result, by `l mod 8` (`χ_i` = the symbol read off from any non-zero one of the four numbers, 0 if all vanish):

| `l mod 8` | 2 | −1 | test |
|---|---|---|---|
| 1 | square | square | `χ_1 = (ρ_1/l)` and `χ_2 = (ρ_2/l)`, with **any** square roots of `F_j` and either sign of `M` |
| 7 | square | non-square | the same identities with any square roots of `F_j`, but `M` **must** be `N(τ)N(σ)` |
| 5 | non-square | square | no condition: the two sign choices of a root give both classes |
| 3 | non-square | non-square | pinned roots needed. For `ρ_1` at `e = 1`: `r_j ≡ Z_j^((l+1)/2)`, `(M ± Y_1 / l) = (ρ_1/l)`, `(M ± X_1 / l) = −(ρ_1/l)`. For `ρ_2`: needs `d3, d4`. **And it is still empty for the pair `(ρ_1, ρ_2)` alone**: `σ ↦ (1+i)σ` is a bijection of `P¹(F_l)` that preserves `Ge1_l` (`Z1 ↦ 2i·Z2`, `Z2 ↦ 2i·Z1`, `2i = (1+i)²`) and multiplies both classes by 2, so both signs of `χ_1` are always reachable. Only a joint test with `(d3, d4)` could use these primes. |

So **only `l ≡ ±1 (mod 8)` carry information** in the test with candidates `(ρ_1, ρ_2)`, and there the factor 2 in the
normalisation of `ρ` is irrelevant. The test `RHO_l(τ; ρ_1, ρ_2)`: there is `σ ∈ P¹(F_l)` with (1) and, for each `i` with
`l ∤ ρ_i` and `χ_i ≠ 0`, `χ_i = (ρ_i/l)`. A fibre is excluded when every candidate fails `RHO_l` at some `l`.
Zero values are always treated as "no condition", so the test is a necessary condition at every `l`, bad primes included.

### 1(c) Values at the trivial points

- `(τ, σ = 1)`: `Z1 = a`, `Z2 = b`, `Z3 = Z4 = T`; fine class `(sqf a, sqf b, 1, 1)`; `r1 = |a|`, `r2 = |b|`,
  `r3 = r4 = M = N(τ)`. `gcd(a, b) = 1`, so **`ρ_1 = 1`**; **`ρ_2 = sqf(N(τ))`**. Check: `M ± s2 = (r ± s)²`.
- `(τ = 1, σ)`: `Z1 = Z2 = S = σ²` (so `e = 1`), `Z3 = A`, `Z4 = B`; fine class `(1, 1, sqf A, sqf B)`;
  **`ρ_1 = sqf(N(σ))`**, **`ρ_2 = 1`** (`gcd(A, B) = 1`). Check: `N(σ) ± t2 = (u ± v)²`.

## 2. Implementation and controls (all mine; rev_pi1's code not read)

- `rho_ref.py` (Python, general): fine class `(d1..d4)` with entries known or unknown, both labels, all residues of `l mod 8`
  as in the table of 1(b). `rho_e1.c` (C, `e = 1` only): the same test, candidates as bit masks, primes 3, 5, 7, … in order.
  `mkinput.py`: candidate primes by PARI factorisation.
- **Lemma P by brute force** (`lemmaP.py`): 3,836 triples `x² + y² = 2m²`, odd, `m ≤ 6000` (2,879 with `g > 1`): 0 violations.
- **C against Python**: reachable sets identical on 3,660 (fibre, prime) pairs (60 census fibres, all odd `l < 300`;
  `xcheck.py`). Both follow one derivation (mine), so this catches coding slips only.
- **Control 1, trivial points, pointwise** (`control_pointwise_300_400.log`): the first 300 normalized fibres, all odd `l < 400`,
  `σ = (1:0)`, fine class `(sqf a, sqf b, 1, 1)`, labels `(1, sqf N(τ))`: 0 violations. Mutations, same points: parity rule
  exchanged: fails on 300 of 300 fibres (6,000 pairs, all at `l ≡ 3 mod 8`); `M → −M`: 300 of 300 (11,635 pairs, at
  `l ≡ 3, 7 mod 8`); root not pinned by `(|d_j|/l)`: 300 of 300 (3,019 pairs, at `l ≡ 3 mod 8`).
- **Control 2, the task's control** (`control_300_400.log`): same 300 fibres, `σ` free in `P¹(F_l)`, the `e = 1` requirement
  replaced by the trivial point's fine class: the true labels pass every odd `l < 400` on 300 of 300. Wrong labels fail:
  `ρ_1 = 2` on 300, `ρ_1 = 5` on 300, `ρ_2 = 1` on 294 (the other 6 have `N(τ)` a square, so `ρ_2 = 1` is true), labels
  swapped on 294, `M → −M` on 300, unpinned root on 300. **The exchanged parity rule fails on 0 of 300 in this existence test**:
  explained by `σ ↦ (1+i)σ` (last row of the table in 1(b)); it is caught only pointwise (Control 1).
- **Control 3, real `e = 1` points** (`ctl_tau1.in/.out`): the degenerate fibre `τ = 1` carries the points `(1, σ)` with
  `e = 1`, `ρ_1 = sqf N(σ)` (any product of primes `≡ 1 mod 4`), `ρ_2 = 1`. Candidates: `ρ_1` from 12 primes
  (5 … 101), `ρ_2` from {17, 41, 73}: 13,824 pairs. Result with `l ≤ 3000`: exactly 4,096 survive, and the run with `ρ_2 = 1`
  only keeps 4,096 of 4,096; so **all 4,096 true classes survive and all 9,728 false ones are removed** (by `l = 31`).
  This is the only control with true `e = 1` points; it has `r1 = r2` (so `Y_1 = 0`).
- **Control 4, my `Ge1` against the census**: with no label at all (mode 5) none of the 20,517 fibres is removed at any
  odd `l ≤ 1000` (as it must be). Windows recomputed from scratch with my `Ge1`: `r = 49958` (all `s`), `r = 127660` (all `s`),
  `49900 ≤ r ≤ 50100` (all `s`): survivors `{49958 + 16965i}`, `{127660 + 45609i}`, `{49958 + 16965i}`, equal to the census
  lines in those windows. Zero "inconsistent" evaluations (two expressions of one class with different symbols) in every run
  where the counter was kept (the 15 mode runs on my candidate sets and the wide run on the 8,150 list).
- **Search for a non-trivial exact control** (`control2_big.log`): no `(τ, σ)` with `F1` and `F2` both squares and `σ ≠ 1`
  for `r ≤ 70`, `u, v ≤ 140`. So there is no exact point with `ρ_1 ≠ 1` and `Y_1 ≠ 0` to test on (expected: for fixed `τ`
  that locus is a curve of genus 5).

## 3. Results on the lists (2026-12-24, 08:25 to 08:42 UTC; `e = 1`, primes 3, 5, 7, … ≤ 1000)

Candidate sets of 1(a) (mine). Columns: excluded; last prime needed max / median; candidates total (min / median / max).

| list | fibres | excluded | last prime max / median | candidates |
|---|---|---|---|---|
| `r ≤ 3·10^6` | 784 | **784** | 311 / 89 | 1,154,848 (8 / 512 / 27,648) |
| `3·10^6 < r ≤ 10^7` | 8,150 | **8,150** | 367 / 89 | 17,138,608 (4 / 512 / 248,832) |
| batch A, `10^7 < r ≤ 1.52·10^7` | 11,583 | **11,583** | 457 / 89 | 27,313,188 (4 / 576 / 294,912) |

**Surviving fibres: none on any list.** Fibres with the largest last prime: `2764060 + 700289i` (311),
`8245043 + 1788540i` (367), `13480117 + 4318470i` (457). Output: one line per fibre in `c784_mode0.out`, `c8150_mode0.out`,
`cA11583_mode0.out`.

Which primes do the work (same candidates):

| primes used | 784 | 8,150 | 11,583 |
|---|---|---|---|
| all odd `l` (mode 0) | 784 (max 311, median 89) | 8,150 (367, 89) | 11,583 (457, 89) |
| `l ≡ ±1 mod 8` only (mode 17) | output **byte-identical** to mode 0 | byte-identical | byte-identical |
| `l ≡ 1 mod 8` only | 784 (593, 193) | 8,150 (929, 193) | 11,583 (881, 193) |
| `l ≡ 7 mod 8` only | 479 excluded, 305 not | 5,234 / 2,916 | 7,609 / 3,974 |
| no label (`Ge1` only) | 0 excluded | 0 | 0 |

So `l ≡ 3, 5 (mod 8)` never remove a candidate (as derived), and the primes `≡ 7 (mod 8)`, which the census and the
fine-class test never use, do remove candidates.

Other candidate conventions (same test, same code):

| candidate sets | 784 | 8,150 | 11,583 |
|---|---|---|---|
| rev_pi1's, as stated in its report | 784; 233 / 41; 9,873 | 8,150; 313 / 41; 116,627 | 11,583; 313 / 41; 172,200 |
| "tight" = both restrictions (see section 4) | 784; 223 / 41; 6,482 | 8,150; 313 / 41; 77,849 | 11,583; 271 / 41; 110,479 |
| union of mine and rev_pi1's | 784; 311 / 89; 1,703,736 | 8,150; 367 / 89; 25,997,808 | 11,583; 457 / 89; 43,266,632 |
| "wide": both labels from all primes `≡ 1 mod 4` of `N·s1·s2·a·b`, `l ≤ 2000`, `l ≡ ±1 mod 8` | 782 excluded (max 367, median 137; 158,692,932 pairs), 2 not run (more than 2^24 pairs each) | 8,077 excluded (max 433, median 137; 2,336,314,077 pairs), 73 not run (same reason) | not run |

## 4. Comparison with rev_pi1.md (first opened 08:33:47 UTC, after section 1 was saved and the runs of section 3 on my own candidate sets were complete; its code was not read, its report and its log files were)

**Definition: AGREES.** rev_pi1: `rho_1 = core(M + (r1 − r2)/2)`, using `(r1 + r2)/2` if `(r1 − r2)/2` is odd; equivalently
`core gcd(r1, r2)`. Mine: `sqf gcd(M, r1, r2)` (same number, since `2M² = r1² + r2²`), with the same parity rule
(Lemma P; its section 2.2 is the same lemma). Values at the trivial points: the same on both sides.

**Test: AGREES**, with two differences of convention and one remark, none of them an error.

1. *Identities.* `l ≡ ±1 (mod 8)`: identical. `l ≡ 5`: nothing, both. `l ≡ 3 (mod 8)`: rev_pi1 states the sign-free
   product `((r1 + Im Z1)(r2 + Im Z2)(M + (r1 − r2)/2) / l) = (d1 d2 ρ_1 / l)·(−1)^[d1 ≢ d2 mod 4]`; I pin
   `r_j ≡ (|d_j|/l)·Z_j^((l+1)/2)`. The two give the same symbol in 157,169 of 157,169 cases (`eq3mod8.py`; reason:
   for the pinned root `r_j + Im Z_j = |d_j|(p + q)²`).
2. *Candidate sets: DIFFER, in both directions; both are proven supersets of the true class.*
   - rev_pi1 uses `p | gcd(r_j, r_k) ⇒ p² | F_j − F_k`, hence `p² | s1·s2` (for `ρ_1`, `p | N(σ)`) and `p² | a·b` (for `ρ_2`).
     **This is right and I had missed it** (I used only `p | n_i`): my sets carry every prime `≡ 1 mod 4` of `rs` (always 5
     and 13) and every prime `≡ 1 mod 8` of `(r² − s²)·a·b`, most of which cannot occur.
   - I use `e = 1` at `p` to get `p ≡ 1 (mod 8)` for the primes of `N(τ)` in `ρ_2` and for `p | r² − s²` in `ρ_1`; rev_pi1
     allows every prime of `N(τ)` in `ρ_2` and every `p ≡ 1 (mod 4)` with `p² | r² − s²`. On 13,488 of the 20,517 fibres
     its sets contain a prime that mine exclude (e.g. `4813 ≡ 5 mod 8` dividing `N(49958 + 16965i)`). By the program's
     Law N such a fibre has no `e = 1` point anyway.
   - For `p | N(τ)` in `ρ_1` rev_pi1's argument (`A = (u + v)² − 2v²`) is simpler than mine and does not need `e = 1`.
   - Consequence: none for the verdict. All excluded under mine, under rev_pi1's, under the intersection and under the
     union (table in section 3).
3. *A prime dividing a label.* rev_pi1 skips the prime for that candidate; I drop only the identity of the label it
   divides and keep `Ge1_l` and the other label's identity. Mine is slightly stronger and still a necessary condition.
4. *Remark.* For the pair `(ρ_1, ρ_2)` alone the `l ≡ 3 (mod 8)` identity can never remove a candidate (`σ ↦ (1+i)σ`;
   both signs reachable on 4,103 of 4,103 sampled classes; mode 0 = mode 17 byte for byte). rev_pi1's test B lists the
   `ρ_1` condition at these primes; it is harmless and empty there. In a joint test with `(d3, d4)` only the product
   of the two conditions at such a prime can carry information.

**Fibre by fibre** (`cmp_pi1.py`: my test and code run on rev_pi1's stated candidate sets, against the lines of its
`ext_logs/joint_*.log`, column B):

| list | same candidate count | same last prime | same verdict |
|---|---|---|---|
| 784 | 784 | 784 | 784 |
| 8,150 | 8,150 | 8,149 | 8,150 |
| 11,583 | 11,583 | 11,580 | 11,583 |

Totals 9,873 / 116,627 / 172,200 and max / median 233 / 41, 313 / 41, 313 / 41: equal to its table. The four differing
fibres (`6813144 + 3221275i`: 71 vs 73; `11932035 + 10451948i`: 73 vs 79; `12385906 + 8779265i`: 89 vs 137;
`14088530 + 10331997i`: 41 vs 47): in each the last candidate has a label divisible by the prime where mine ends;
with rev_pi1's convention of item 3 my code gives 73, 79, 137, 47, its values (`diag4.py`). **Every difference is
explained; neither side is wrong.**

**Law at 17: HOLDS.** Own code (`law17.py`, `law17.out`): for all 128 pairs `(r, s) mod 17` with
`17 ∤ N·a·b·s1·s2` (the 8 generic points of `P¹(F_17)`), every `σ` passing `Ge1_17` has `(χ_1, χ_2) = (−1, +1)`; no other
value and no zero occurs. Non-generic classes (not part of the claim): `17 | N`: `{(−1, −1), (0, +1)}`; `17 | a` or `b`:
`{(+1, +1)}`; `17 | s1` or `s2`: `χ_1` free, `χ_2 = +1`. rev_pi1's count "excludes 1,106 of the 3,678 census fibres generic
at 17": reproduced exactly (3,678 generic; 1,106 excluded by the prime 17 alone, its candidate sets).
At other primes the reachable set depends on `τ` (two families at 41, at 23, at 31), as rev_pi1's E3 says.

## 5. What this does and does not establish (tier D throughout; computed, two AI agents, no human review)

- Computed twice, independently in code and in derivation of the identities: no candidate `(ρ_1, ρ_2)` passes the primes
  `≤ 1000` (in fact `≤ 457`) with `e = 1` on any of the 20,517 listed fibres.
- This is a second certificate for "no `e = 1` point on these fibres" only if the test is a necessary condition. That rests
  on: Lemma P (elementary, proved above); the reduction mod `l` with zeros as "no condition"; the candidate sets
  (proved in 1(a) and in rev_pi1 2.3; they need `τ, σ` primitive, `r − s`, `u − v` odd, and Theorem S for the mod 8 parts);
  `Ge1_l` as in the master file. It does not rest on the geometry of the cover, which I took as given and did not check.
- Weak points a referee should know: (i) no `e = 1` point exists on a non-degenerate fibre, so the `e = 1` code is tested
  on true points only on `τ = 1`, where `r1 = r2`; the identity with `Y ≠ 0` is tested on the trivial points `(τ, 1)`,
  which are not `e = 1`. (ii) rev_pi1 and I were given the same description of the labels; agreement of two programs
  does not test that description. (iii) A fibre being "excluded" when no true class exists is the expected outcome of
  ANY family of independent sign conditions, right or wrong: only the controls distinguish the right ones.
- Nothing here concerns `r(τ) > 1.52·10^7`, other classes `k`, or fibres outside the lists.

## Not done

- No joint test with `(d3, d4)`; rev_pi1's columns A and J not reproduced.
- rev_pi1's formula at primes `q ≡ 1 (mod 8)` of `N(σ)`, its sections 2.6 to 2.8 and E2 to E5: not examined.
- The geometry (eight triple points, Kummer cover, "six of eight used"): taken as given.
- Wide candidate variant: 2 fibres of the 784 list and 73 of the 8,150 list not run (more than 2^24 candidate pairs each); batch A not run. This variant is only a robustness check; the union of the two proven candidate sets was run on every fibre.
- Census windows for my `Ge1`: three small windows only.
- No Lean, no proof of the law at 17 by hand (it is a finite table).

## Files (all in <workspace>/rev_rho/)

`rev_rho.md` (this file); `rho_ref.py`, `rho_e1.c`, `mkinput.py`, `stats.py`, `xcheck.py`, `law17.py`, `eq3mod8.py`,
`cmp_pi1.py`, `diag4.py`, `lemmaP.py`; inputs `c784*.in`, `c8150*.in`, `cA11583*.in`, `ctl_tau1.in`; outputs `*_mode*.out`
(one line per fibre: `r s candidates verdict last-prime survivors`), `control_300_400.log`,
`control_pointwise_300_400.log`, `control2_big.log`, `law17.out`, `eq3mod8.out`, `ctl_tau1.out`.
The binary was built in <workspace>/tmp (the outputs folder does not allow execution): `gcc -O2 -o rho_e1 rho_e1.c`.
Nothing was pushed, published or sent anywhere.

Timeline: 08:13 start; 08:21 skeleton saved; 08:23 to 08:27 controls; 08:25 to 08:33 the three lists on my candidate sets;
08:33:47 derivation saved, then rev_pi1.md opened; 08:35 to 08:42 comparison runs; 08:44 this file final.

