Written with Claude (an AI model). Research session wall_r1, 23 December 2026 (UTC). Tier D throughout: AI-written
arguments and exact-integer computations, not read by a person. Nothing was pushed, published or sent. No novelty is
claimed (prior-art search: section 8). Status words: "computed" = a program's output, quoted from the files named;
"argued" = a written argument here; "proved" is not used.

# wall_r1: the wall did not fall; the finite gap for c = 1 did

## 0. Verdict

**Bottom line.** No proof of non-existence, and no new global obstruction for W's class (1, 1), W's slack classes or
`W_k` of sign +1. What changed is the size of the hole a counterexample could sit in.

| | What | Status |
|---|---|---|
| FELL | **c = 1, searched completely by centre root.** Computed (one run of `wsieve2.c`, sha256 `38577990…0f7d1b`; the run to `2·10¹⁵` done twice here, not repeated in full by the reviewer): no primitive 3×3 magic square of nine squares of class `c = 1` (class taken modulo `1 + i`, section 1) has centre root `≤ 10¹⁷`; equivalently no normalized pair `(τ, σ)` on W with `N(τ)N(σ) ≤ 10¹⁷`. The centre root of the primitive square is exactly `N(τ)N(σ)`. This rests on the reduction (argued; reviewer's positive control), on the program (argued; controls), and on the completeness of the runs (fibre counts 7,117,601 and 50,329,169 equal the reviewer's own counts). So a square of this class has centre entry `> 10³⁴`. | computed (exact), tier D; reviewed: holds with gaps, MUSTs applied (section 7) |
| FELL | **`c = k` for every squarefree `k ≤ 10⁶` with all primes ≡ 1 (mod 8)** (both signs of `∏(2/p)₄`; no use of the sign −1 theorem or of the conditions at 7, 31, 47): no square with centre root `≤ 2·10¹⁵`. 24,913 classes, 1.2·10⁹ fibre calls, no point. | computed (exact), tier D |
| TOOL | **A lattice sieve for a fibre** (`code/wsieve2.c`): exhaustive in `σ` up to norm `Y` in about `4^j` steps, `j ≈ log Y / log 45` on W (0.05 s for `τ = 2 + i`, `Y = 4·10¹⁴`), because at many primes `l ≡ ±3 (mod 8)` the only `F_l`-points of a fibre are the four degenerate ones (section 2). | argued + controls (section 3) |
| SURVIVED (small) | **Law N** (local, uniform): at a point of W, `(e/l) = (2/l)` for `l | N(τ)` and `(f/l′) = (2/l′)` for `l′ | N(σ)` (outside `l | Re σ⁴`, `l′ | Re τ⁴`). So in class (1, 1) every prime of the centre root is ≡ 1 (mod 8); on an ordinary fibre every prime of `N(σ)` is. | argued; local check 61,184 points, 0 failures |
| SURVIVED (small) | **Height floor**: on `F_τ` a non-degenerate `σ` has `N(σ) ≥ 2·√D_τ`, `D_τ` = product of the odd primes at which only the degenerate residues survive. Per fibre, not uniform. | argued |
| NOT MOVED | W class (1, 1); W slack classes (uniform rank `≤ 1`); (U); `W_k` of sign +1 for `k > 10⁶` or centre root `> 2·10¹⁵`. | — |
| DIED here | Heights against Lang-type bounds; parity of the forced CM curves; a diagonal ("corner pair") class; a local obstruction on `X^(1,1)`; a reciprocity law from Law N (all argued, section 6). | argued |
| NOT DONE | Item 1 of the brief (spin symbols / closed form for the pairing on pseudosquare fibres); transcendental Brauer classes; non-abelian descent; the full conditional proof of item 3; `c > 10⁶`. | — |

**On "Long's bound".** The abstract page of hexagon:2612.01455 that I could read states a conditional algorithm and
no number; I could not confirm the figure `2·10¹⁵` for the centre root. If that figure is right (and under that
preprint's hypotheses, which include an effective Vojta statement), what this session leaves of the finite search is
exactly: classes `c > 10⁶` with centre root `≤ 2·10¹⁵` (section 5 gives the cost).

## 1. Setting, in the notation used here

`τ = r + si`, `σ = p + qi` primitive Gaussian integers of odd norm; `T = τ² = s1 + i s2`, `S = σ² = t1 + i t2`;
`a = s1 + s2`, `b = s1 − s2`; `M = N(τ)N(σ)`; `n1 = Im(τ⁴)·Re(σ⁴) = 2s1s2·(t1² − t2²)`, `n2 = Re(τ⁴)·Im(σ⁴) = (s1² − s2²)·2t1t2`.

- **(I1)** `N(Z1) = M² + n1`, `N(Z2) = M² − n1`, `N(Z3) = M² + n2`, `N(Z4) = M² − n2` (the repository's corners).
- **(I2)** `M² ± (n1 + n2)` and `M² ± (n1 − n2)` are squares for every pair (the four edge entries).
- **(I3)** `[c−B, c+A+B, c−A; c−A+B, c, c+A−B; c+A, c−A−B, c+B]` with `c = M²`, `A = n1`, `B = n2` is magic.
- **(I4)** the nine entries have gcd 1. So **the centre root of the primitive square is exactly `N(τ)N(σ)`**.

Computed: 200,000 random pairs, 0 failures of (I1)–(I4) (`code/w0_identities.py`). Argument for (I4): an odd prime
`l | N(τ)` divides neither `Re τ⁴` nor `Im τ⁴` (τ primitive); if it divided `n1` and `n2` it would divide `Re σ⁴` and
`Im σ⁴`, hence `σ⁴`, hence `σ`; `M` is odd.

**Angle form.** With `e^{iα} = T/T̄`, `e^{iβ} = S/S̄` the square is `E·(1 ± sin(α ± β))` (edges),
`E·(1 ± sin α cos β)`, `E·(1 ± cos α sin β)` (corners). For any magic square of squares the two edge progressions give
rational points `e^{iθ1}, e^{iθ2}` of the circle that are squares in the circle group; with `α = (θ1 + θ2)/2`,
`β = (θ1 − θ2)/2`, `e^{iα} = T/T̄`, `e^{iβ} = S/S̄` for Gaussian integers `T, S`. [rev_wsearch MUST-1, applied:] The
angles are determined by `sin θ_j` only, i.e. up to `θ_j → π − θ_j`; changing one of them multiplies the classes of `T`
and of `S` in `K*/(ℚ*K*²)`, `K = ℚ(i)`, by the (non-trivial) class of `1 + i`, changing both leaves them unchanged. For
every choice `T` and `S` lie in the same class. The class `c` of the square is this common class modulo the class of
`1 + i`, an element of `K*/(ℚ*K*²⟨1 + i⟩)`, an `F₂`-vector space with basis the primes `p ≡ 1 (mod 4)` (so `c` is a
squarefree product of such primes; it is the repository's `c`). `c = 1` means: for a suitable choice of `θ1`,
`T = rational·τ²` and `S = rational·σ²`. Replacing `τ` by `uτ`, `τ̄` or `(1 + i)τ` permutes the four corner conditions, so `τ` and
`σ` may be taken **normalized**: `r > s > 0`, `gcd(r, s) = 1`, `r − s` odd (same for `p, q`). The degenerate points
(`σ ∈ {1, 1 + i}`) are not normalized. The swap `τ ↔ σ` exchanges `(Z1, Z2)` and `(Z3, Z4)`.

**Congruent-number form (for orientation).** `(M², ·)` is a point of `2E_n(ℚ)` on `E_n: y² = x³ − n²x` for
`n = n1, n2, n1 + n2, n1 − n2`: four right triangles with the same hypotenuse and areas `A, B, A + B, A − B`.

## 2. The lattice sieve (argued; this is what the search rests on)

Fix a fibre: a primitive `T = S1 + iS2` and `ε` (for W: `T = τ²`, `ε = 1`); unknown primitive `σ = p + qi`,
`S = εσ²`; `F1..F4` the four corner norms, binary quartic forms in `(p, q)`.

1. For an odd prime `l`, `R_l ⊂ P¹(F_l)` is the set of `(p : q)` at which every `F_j` is a square mod `l` (0 allowed).
   A point of the fibre reduces into `R_l` for every `l`. If some `R_l` is empty, the fibre has no point.
2. Take primes `l_1, …, l_j` with `M = ∏ l_i > Y_b`. For a "leaf" `λ ∈ ∏ R_{l_i}`, the `(p, q) ∈ ℤ²` that reduce to `λ`
   or to 0 modulo every `l_i` form a lattice `L_λ` of determinant `M`. Two independent vectors of norm `≤ Y_b` would
   span a sublattice of determinant `≤ Y_b < M`. So `L_λ` holds at most one primitive pair `±(p, q)` with
   `p² + q² ≤ Y_b`, and it is the shortest vector of `L_λ` (any other vector `w` has `|v||w| ≥ M > |v|²`). Lagrange
   reduction finds it exactly.
3. The shortest vector of each leaf, if primitive and in the norm window, is tested at the unused primes of the pool
   (3 … 149) and then exactly (128-bit integers).
4. **Symmetry.** `σ ↦ iσ` fixes the forms, `σ ↦ (1 + i)σ` maps `(F1, F2, F3, F4)` to `4·(F2, F1, F4, F3)`, and for real
   `ε`, `σ ↦ σ̄` swaps `F3, F4`. The orbit of a primitive `σ` of odd norm `n` consists of primitive vectors of norm `n`
   or `2n`. The program keeps one residue per orbit at one prime, takes `Y_b = 2Y`, and a hit of even norm stands for
   `σ/(1 + i)`. It stops with an error if an `R_l` is not stable under the maps it uses (never happened).

So for every solution `σ` with `Y_min ≤ N(σ) ≤ Y` at least one member of its orbit is printed. **Why it is fast on W:**
the non-degenerate residues come in orbits of 8 under the symmetry, so for `l ≡ ±3 (mod 8)` the set `R_l` is exactly the
four degenerate residues `0, ∞, ±1` with probability falling slowly with `l` (heuristic `e^{−l/128}`: one orbit of 8 per `l/128` fibres; computed on 1,500 random `τ`, `r < 6000`,
`out/w6_residues.log`: share 0.67 at 11, 0.71 at 13, 0.81 at 19, 0.74 at 43, 0.70 at 67, 0.54 at 107, 0.32 at 149). For
`l ≡ ±1 (mod 8)` it is never so: the four residues with `Re σ⁴ ≡ 0` always survive (there `F1 = F2 = M²`,
`F3, F4 = 2s1²N(σ)², 2s2²N(σ)²`, and 2 is a square). The program picks the primes with the smallest
`log|R_l| / log l`, so a fibre costs about `4^j` leaves with `∏ l_i ≈ 2Y`.
On `W_k` (`k > 1`) there are no degenerate residues and almost every fibre has an empty `R_l` at a small prime.

## 3. Controls (computed; logs in `out/`)

| Control | Cases | Result |
|---|---|---|
| sieve (first version, `wsieve.c`) vs brute force, 18 fibres of W and `W_k`, all 15 masks | 270 tests; 181 with points; 1,070 points | 0 mismatches (`w1_controls.log`) |
| `wsieve2`, symmetry off, vs brute force, 24 fibres (incl. both sign patterns of `ε`), all 15 masks | 360 tests; 152 with points; 972 points | 0 mismatches (`w2_controls.log`, part A) |
| `wsieve2`, symmetry on, real masks 3, 12, 15 | 72 tests | 0 mismatches, but 0 points: no positive control (the symmetric masks have no small solutions) |
| `wsieve2`, symmetry on, **pseudo-solutions** (residue conditions at a fixed prime set only; thousands of members, same symmetry group) vs brute force to `2Y`, orbit representatives compared | 216 tests, 109 run (107 not runnable: a fixed prime with every residue surviving, or none); 79 with orbits; 63,846 orbits | 0 mismatches (`w3_sym_controls.log`) |
| W-mode driver (enumeration of `τ`, windows) with masks 1, 5, 10 at `X = 2·10⁶` vs brute force per fibre | 225 fibres; 316, 0, 0 points | equal |
| Law N, local | 4,528 `(τ, l)`, 61,184 local points | 0 failures (`w5_lawN.py`) |
| **Real solutions through the production path** (symmetry on, automatic primes, filter, exact test): fibres `T` with a planted solution of mask 12 (`F3, F4` squares), `N(σ) ≥ 5` | 3 planted pairs (all that a small scan found) | 3 found, 0 missed (`w7_planted_sym.log`) |
| Rerun of `X = 2·10¹⁵` as one process with the final binary | 7,117,601 fibres | same totals (leaves 2,535,942,064; candidates 513,696,963; 0; 0) |
| Same stride on another platform (reviewer, x86-64, gcc 13.3) vs here (aarch64, gcc 11.4): `W 2·10¹⁵ 1000 0` | 7,118 fibres | identical: leaves 2,684,192, candidates 597,240 |
| Source and binary | `wsieve2.c` sha256 `38577990ac693628f3e1ad91acbbf7d36178eaf9e492f4e8e8539187ae0f7d1b` | the binary used for every run reported (`wsieve2b`) is byte-identical to a rebuild from this file (`wsieve2_final`) |

Not controlled: a true solution of mask 15 (none is known). Every chunk of every run printed its summary line (an abort would end a chunk without one). Independent review: section 7.

## 4. Results (computed)

**c = 1 (`wsieve2 W X stride offset`).** Every normalized `τ` with `N(τ) ≤ √X`; every `σ` (one member per orbit) with
`N(τ) ≤ N(σ) ≤ X/N(τ)`; by the swap this is every normalized pair with `N(τ)N(σ) ≤ X`.

| X | fibres | leaves | shortest vectors in the window | passed the unused primes | exact hits | time |
|---|---|---|---|---|---|---|
| `2·10¹⁵` | 7,117,601 | 2,535,942,064 | 513,696,963 | 0 | 0 | 4 processes × 2 min 40 s (`out/W_2e15_*.log`) |
| `10¹⁷` | 50,329,169 | 34,981,665,568 | 4,827,434,160 | 0 | 0 | 3 processes × 32 min (`out/W_1e17_*.log`) |

No candidate even passed the modular filter: there is no near-miss to report.

**c = k > 1 (`wsieve2 K`, driver `w4_kdriver.py`).** For every squarefree `k ≤ 10⁶` with all primes ≡ 1 (mod 8):
`T = ε_T τ0²` primitive (`ε_T` over the sign patterns of the Gaussian primes of `k` modulo conjugation; `τ0` modulo
units, `kN(τ0)² ≤ X`), `S = ε_S σ0²` (`ε_S` modulo conjugation), `N(τ0) ≤ N(σ0) ≤ X/(kN(τ0))`, `X = 2·10¹⁵`. The centre
root is `kN(τ0)N(σ0)` (same gcd argument; `p | k` divides neither `Im T²` nor `Re S²`). `(T, S) ↦ (T̄, S̄)`,
`(T, S) ↦ (T, S̄)` and `T ↔ S` are symmetries of the four conditions, which is why the patterns are taken modulo
conjugation and `N(T) ≤ N(S)`.

| k range | classes (1, 2, 3 primes) | fibre calls | empty at a pool prime | leaves | candidates | passed filter | hits | time |
|---|---|---|---|---|---|---|---|---|
| `17 … 999,961` | 24,913 (19,552; 5,181; 180) | 1,205,454,940 | 1,192,922,324 | 337,856,680 | 34,827,247 | 0 | 0 | 3,277 core-s (`out/K_2000000000000000_upto_*.log`) |

**A check of the repository's admissibility condition by other code.** A class `k` has a fibre that survives the pool
primes exactly when `(k/7) = (k/31) = (k/47) = 1`: 3,058 live classes, all admissible; 21,855 dead classes, none
admissible. Of the live classes 1,508 have `∏(2/p)₄ = +1` and 1,550 have −1; the search treats both alike, so for
`k ≤ 10⁶` and centre root `≤ 2·10¹⁵` the result does not depend on the sign −1 theorem.

**By-products on W (class c = 1, all four edges square), same program with a mask.** No normalized pair with
`N(τ)N(σ) ≤ 10¹³` has both corners of one diagonal square (seven squares; masks 3 and 12: 503,296 fibres each, 0
candidates past the filter); none with `N(τ)N(σ) ≤ 5·10¹²` has three corners square (eight squares; masks 7 and 13 at
`X = 10¹³`, 0 past the filter; the pattern `{F2, F3, F4}` is reached only through `(1 + i)σ`, hence the factor 2). With
one corner (six squares plus the edges) there are many: 316 at `X = 2·10⁶`. (`out/W7sq_*.log`, `out/W8sq_*.log`)

## 5. What the search does not cover, and what it would cost

- `c = 1`, centre root above `10¹⁷`: cost grows like `√X` (number of fibres; `10¹⁷` took 1.6 core-hours); `10¹⁸` is about 5 core-hours
  with this program (limit of its 128-bit exact test: `X < 9·10¹⁸`; its modulus `M < 2⁶²` may stop it for the smallest
  `τ` near `10¹⁸`, with an error, not silently).
- `c = k > 10⁶`, centre root `≤ 2·10¹⁵`: the fibres are `T = ε_T τ0²` with `kN(τ0)² ≤ X`, about `0.3·√(X/k)` per
  pattern; summed over all admissible `k ≤ X/25` this is by my estimate of the order of `10¹²`–`10¹³` fibres, dominated by large `k`
  with `τ0 = 1`. Each dead fibre costs about a microsecond, so the direct route is `10⁶`–`10⁷` core-seconds; a
  two-dimensional sieve on `ε_T` modulo `3·5·7·11·13` would cut it by the local survival rate (in a 1/50 sample of the fibres of `W_617`, 64 of 11,444 survive the pool). The alternative for large `k` (fix `(τ0, σ0)`, sieve over `ε`) has four
  degenerate points per fibre and mixed sign patterns need two unknown Gaussian integers; I do not have a design that
  closes `c > 10¹⁰` cheaply. This is the honest remaining finite gap.
- Squares with a repeated entry are outside the question; any hit would have been printed and none was.

## 6. Structure: what survived as remarks, and what died (argued unless marked)

**Law N.** Let `l | N(τ)` be an odd prime (so `l ≡ 1 mod 4`, `s1² ≡ −s2²`). Then `a² ≡ 2s1s2`, `b² ≡ −2s1s2`,
`ab ≡ 2s1²`, and mod `l`: `F1 ≡ 2s1s2·Re σ⁴`, `F2 ≡ −F1`, `F3 ≡ 4s1²·t1t2`, `F4 ≡ −F3`. `s1s2 ≡ ±ι s1²` with
`ι² = −1`, and `(ι/l) = (2/l)`, so `(2s1s2/l) = 1`: at a local point with `l ∤ Re σ⁴`, `(Re σ⁴ / l) = 1`. And
`Z1Z2 = Re τ⁴·Re σ⁴ + i·N(τ)²·Im σ⁴ ≡ 2s1²·Re σ⁴`, a rational residue, the same at both primes of `K` above `l`. So
**`e ≡ 2` in `ℚ_l*/ℚ_l*²`**, and by the swap **`f ≡ 2` at `l′ | N(σ)`**; lawq's lemma gives `f ≡ 1` at `l | N(τ)`.
Consequences: `e = 1` forces every prime of `N(τ)` to be ≡ 1 (mod 8); `f = 1` the same for `N(σ)`; in class (1, 1)
every prime of the centre root is ≡ 1 (mod 8); on a fibre where laws A and B hold on the fake 2-Selmer set (all 202,861
fibres `r ≤ 1000`, repository), a non-degenerate `σ` has `N(σ)` composed of primes ≡ 1 (mod 8), `e0(τ)` a square
modulo each, and every prime of `e0(τ)` dividing `pq(p² − q²)` (law A read at the point). The repository records that
the `e`-class at `l | N` is "one fixed unit class"; the value 2 and these corollaries I did not find by grep (no
novelty claimed). It is a local law: it prunes, it does not obstruct.

**Height floor.** If `R_l(τ)` is exactly the degenerate residues, then `l | pq(p − q)(p + q)` for every point `σ`
of `F_τ`. The four factors are pairwise coprime, so `D_τ | pq(p² − q²)` and `N(σ)² ≥ 4|pq(p² − q²)| ≥ 4D_τ`.
Computed with the pool primes `≤ 149` on 1,500 random `τ` (`r < 6000`): `log₁₀ D_τ` has minimum 4.3, median 14.9,
maximum 27.0 (`out/w6_residues.log`), so on a typical fibre `N(σ) > 10⁷` from this divisibility alone, and more with
more primes. It is per fibre: for every prime some residue classes of `τ` have survivors, so no bound is uniform.
It is the first level of the sieve.

**The Fermat closure, read at a point.** For a point, `f` is carried by the common primes of `s1s2` and `Re σ⁴`,
`e` by those of `Re τ⁴` and `t1t2`. If laws A, B held on both fibres of a non-degenerate point, `Re τ⁴` would be
`±` a square. So one of `τ, σ` is a fibre on which a non-degenerate class is everywhere locally soluble ("exceptional").
None has `r ≤ 1000`. This does not shrink the search by centre root (the exceptional member may be the large one),
which is why the search above uses no class information at all.

**A tower.** `N(Z1)N(Z2)` and `N(Z3)N(Z4)` squares define a surface `V′` (`cos γ, cos δ` rational, where
`sin γ = sin α cos β`, `sin δ = cos α sin β`); W is the `(ℤ/2)²`-cover of `V′` on which two rational gcd-classes
`(g′, h′)` (carried by `gcd(N(τ)N(σ), n1)`, `gcd(N(τ)N(σ), n2)`) are trivial, exactly as `W_k` are the twists by `k`.
Since W is the trivial twist and contains the degenerate points, no class is forced there: the mechanism of the
sign −1 theorem has nothing to pair on W. **Died** (argued; the repository's wildF reached the same end from the
diagonal chart).

**Heights (brief's item 4). Died.** The forced points have canonical height `≈ c·log(N(τ)N(σ))` on curves `E_D` with
`log D ≈ 4 log N(τ)` or `4 log N(σ)`; Lang-type lower bounds for CM twists (`ĥ ≥ (1/16) log(2D²)`) are met whenever
`N(σ)` is not much smaller than `N(τ)`, and the swap gives the mirror inequality. No contradiction, only "σ and τ of
comparable size", which the divisibility `e0(τ) | pq(p² − q²)` already says.

**Parity of the forced curves. Died.** A point of class (1, 1) needs `rank ≥ 1` on `E_{s1s2}`, `E_{t1t2}` and on
`E_{n1}, E_{n2}, E_{n1±n2}`. The root number of `E_{core(s1s2)}` is not fixed by the necessary conditions I could
write (`N(τ) ≡ 1 mod 8` forces `4 | rs`, and then the sign is `+1` iff an odd factor is ≡ 1 mod 4: both occur). So
"rank ≤ 1 for every twist" is not contradicted by parity alone; I did not compute it on true fake-Selmer survivors.

**A local obstruction on `X^(1,1)`. Died.** Near a degenerate point with `e0(τ) ≡ 1` in `ℚ_l*/±ℚ_l*²` the class is
(1, 1) locally, for every `l`; the cover is everywhere locally soluble.

**Not attempted** (said plainly): the closed formula for `⟨(q,1,q), (qa,qa,1)⟩` (Rédei / spin symbols); transcendental
Brauer classes on wildE's K3s; Harari–Skorobogatov descent; Bianchi forms; a Lean certificate for the search.

## 7. Review

An independent hostile review by a subagent that did not write the claims, with its own code (a brute-force list of
configurations that uses no parametrization, its own lattice search in Python, its own brute force in C, its own
chord-tangent arithmetic for planted points): `review/rev_wsearch/rev_wsearch.md` and scripts. Not peer review.

| Claim | Reviewer's verdict | What was done about it |
|---|---|---|
| A, the reduction (section 1) | HOLDS WITH GAPS: the class was not well defined as written | MUST-1 applied word for word in section 1 |
| B, the algorithm (section 2) | HOLDS: no defect found reading `wsieve2.c` line by line; uniqueness argument correct, also for vectors divisible by a sieve prime; sizes safe | — |
| C, the run to `2·10¹⁵` | HOLDS WITH GAPS: not repeated in full by the reviewer (4 of 1000 strides rerun, 0 filter passes; fibre total confirmed by its own count) | MUST-3 applied (verdict table); rerun in full here with the final binary, same totals |
| D, `W_k` (mode K) | HOLDS WITH GAPS: the driver's binary `wsieve2b` was not in the review set; R0 not reviewed | MUST-2 settled: the reviewed source has the sha256 above and a rebuild is byte-identical to `wsieve2b` |

No FATAL. The reviewer's controls, as its runs printed them: 324,533,138 edge pairs with centre root `≤ 2·10⁷` give 1,332
configurations with four square edges, at least one square corner and no repeated entry (none with two square
corners); 307 are of class 1 and each has exactly one normalized pair, of centre root `N(τ)N(σ)`, found by `wsieve2`
(0 missing; 0 pairs for the 1,025 of other classes; negative controls at `X = e − 1`: 0 listed); W mode over all 711
fibres at `X = 2·10⁷` with the four one-form masks: 307 squares, the same 307 as brute force; three-way comparisons
(own brute force, own search, `wsieve2`) on 2,960 cases: 0 wrong or missing points (3 loud aborts on the fibres
`T = 1 + i, −1 + i, −1`, which modes W and K never visit); pseudo-solution sets at `Y` up to `5·10¹³` in full and up to
`5.4·10¹⁷` sampled (`M` near `2⁶²`): 0 mismatches; 50 planted points of norm `10⁷` to `1.4·10⁹`: 50 found; mode K: all
1,025 configurations of class `≠ 1` have a representation in the enumerated domain and are found.

SHOULDs: (1) a real solution through the symmetric production path: done in small here (3 planted solutions of mask
12, section 3). (2) Aborts end a chunk without its summary: checked, every chunk has one, and the fibre counts
(7,117,601; 50,329,169; 24,913 classes with 0 error lines) add up. (3)–(8) (mask override in mode K, header wording on
even-norm hits of one-form runs, counting trivial points apart, two lines of dead code, logging compiler and hash):
not applied, to keep the reviewed file unchanged; they do not affect a result.

**Not reviewed:** the run to `10¹⁷` itself (only its fibre count and its heaviest fibre), the outputs of the `k`-runs,
the by-products, Law N, the height floor, and R0 (that only classes with primes ≡ 1 mod 8 occur, tier A in the repository).

## 8. Prior art looked at (two web searches and three pages; not a full search)

- Wikipedia "Magic square of squares" (read 23 Dec 2026): lists necessary conditions, gives no search bound I could
  read; cites Boyer's multimagie pages (not fetched). A comment on plus.maths.org reports a search "until
  S = 12,000,000,000,000" (magic sum; unverified). Buell's hourglass search is cited in the repository's
  REFERENCES.md as not fetched; I did not verify any published bound, so I make no comparison.
- O. Cain, arXiv:1908.03236 (Gaussian-integer search method): not read beyond the abstract.
- C. D. Long, hexagon:2612.01455: abstract page only (see section 0).
- arXiv:2510.08286 (a claimed proof; the repository has a note on it): not re-examined.

## 9. Next moves, with kill tests

1. **Finish the finite side.** `c = 1` to `10¹⁸` (about 5 core-hours); `k` to `10⁷` with the driver (about 3 core-hours by scaling); then decide whether the large-`k`
   tail is worth a two-dimensional sieve on `ε_T`. Kill test for the design: measure the survival rate of
   `T = ε` (`τ0 = 1`) at the pool primes on `10⁶` random admissible `ε`.
2. **Seven and eight squares further.** Done to `10¹³` / `5·10¹²` here (section 4); two adjacent corners (masks 5, 10)
   cost about 3 core-hours each at `10¹²` and were not run. By the usual count no hit is expected at these heights.
3. **Use the sieve as a microscope for (U).** For every `τ` with `r ≤ 1000` list `D_τ` and the surviving
   non-degenerate residues; a fibre with unusually many is a candidate exceptional fibre; compare with the fake
   2-Selmer data. Kill test: correlation between "many survivors" and "law A/B fails at bad primes".
4. **Item 1 of the brief** remains the one untested route to a uniform statement on the slack classes.

## 10. Files (`<workspace>/wall_r1/`)

`code/wsieve2.c` (the program; `gcc -O3 -march=native -o wsieve2b wsieve2.c -lm`), `code/wsieve.c` (first version, kept
for the first control), `code/w0_identities.py`, `w1_controls.py`, `w2_controls.py`, `w3_sym_controls.py`,
`w4_kdriver.py`, `w5_lawN.py`, `w6_residues.py`, `w7_planted_sym.py`; `code/wsieve2b` = `code/wsieve2_final` (the
binary, aarch64, gcc 11.4.0); `out/*.log` (every number above); `review/rev_wsearch/` (the review and its scripts);
`tree/` (the unpacked d094c, read only).
Rerun: `./wsieve2b W 2000000000000000 4 0` … `4 3` (about 3 min each); `python3 -I w4_kdriver.py 2000000000000000 100000`.
