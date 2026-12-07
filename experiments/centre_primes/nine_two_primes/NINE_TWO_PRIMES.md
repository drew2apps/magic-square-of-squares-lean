# Nine squares, two primes: the centre root is not `p^k q^l` with `k, l ≤ 124`

Written with Claude (an AI model) for this project (agent N9). Run 14, 28 November 2026. Reviewed by a separate AI agent (z33,
run 14): the proof holds; the table and the BB step were re-implemented independently (no FS2 filter, 23,522,304
evaluations, none zero).
"Proved" below means: written out here step by step, every computational step an exact-arithmetic script that I ran
(listed in §6 with its output file). Nothing here is checked in Lean; one second AI agent has read it (review z33,
`reviews/review_z33.md`; its checks are in `reviews/checks/z33/`).

## 0. Results

Notation of `sunit_r2/SUNIT_R2.md` §0, recalled in §1. `p ≠ q` are primes `≡ 1 (mod 4)`, `k, l ≥ 1`.

**Theorem 124 (proved here: written proof, tier C).** For `1 ≤ k, l ≤ 124` there is no 3×3 magic square of nine
distinct squares whose entries have no common factor and whose centre is `e²` with `e = p^k q^l`.
(With the smaller factor table `n ≤ 180` the same proof gives `k, l ≤ 90`: "Theorem 90", `direct90.txt`.)

**Corollary.** No 3×3 magic square of nine distinct squares has a centre `e²` such that `e` has at most two distinct
prime factors `≡ 1 (mod 4)`, each to an exponent at most 124 (factors 2 and primes `≡ 3 (mod 4)` arbitrary).
(Scale to coprime entries: the new centre root divides the old one, its primes are all `≡ 1 (mod 4)` (§1.1); one or no
such prime is excluded by Lemma R1 of `reviews/review_z22.md` §5, kernel-checked in `FewSplitPrimes.lean`; Theorem S1
of research round 8, `sunit_r1/SUNIT_R1.md`, is a second proof.)

What the proof uses: unique factorisation in `ℤ[i]`; the complete factorisations of `2^n ± 1` for `n ≤ 248`
(PARI 2.17.4; every prime factor proved prime by `isprime` with flag 0: BPSW, deterministic below 2^64, and
APRCL/ECPP above — a proof that rests on PARI, no certificate stored; `fs2_primes.py 248`, 99 s; recomputed
independently by review z33, the 171 factors above 2^64 also proved by APRCL alone); 187,392 exact evaluations in
`ℚ(i)` (`direct90.py 124`, 173 s). No floating point, no quoted theorem.

**Uniform statements (proved, all `k, l`).** With the support of §1.4 (`S1 = (k, β)`, `S2 = (α, ±l)`,
`g = k − α ≥ 1`, `h = l − |β| ≥ 1`):
- *Proposition A.* `{S1, S2}` is never the pair of roles `{a, b}`.
- *Proposition FS2.* If `S2` has role `c` or `d`, then `p^{2g}` divides `2^n − 1` or `2^n + 1` for an explicit
  `1 ≤ n ≤ 2l` (formula in §3). Symmetrically, if `S1` has role `c` or `d`, `q^{2h} | 2^{n'} ± 1`, `n' ≤ 2k`.
  So in that pattern `p² | 2^n ± 1`: by the table of §3, `p = 5` needs `l ≥ 5`, `p = 17` needs `l ≥ 34`, `p = 13`
  needs `l ≥ 39`, `p = 1093` needs `l ≥ 91`, every other `p` needs `l ≥ 125`.
- *Corollary.* If `S1` has role `c`/`d` and `S2` role `a`/`b`, there is no solution with `k ≤ 124` (any `l`); in the
  mirror case none with `l ≤ 124` (any `k`).
- *Proposition FS* (in pattern B at `π`, i.e. `S2` has role `c` or `d`; the weaker resultant form, explains the
  conductor's extreme coefficients): `p^{2g}` divides
  `Res_w(P1(0,w), P2(0,w)) = ±(2^n ± 1)^d`, `d = gcd(l − β, 2l)`; whenever it is non-zero it equals, up to sign, the
  lowest and the highest coefficient of `Res_w(P1, P2)` (checked on all 15,552 cases with `k, l ≤ 3`, not proved).

**Independent computations (consistent with Theorem 124, not needed for it).**
- `nine2.py`: the conductor's elimination (step 3 of the brief), exact, PARI: all 120,000 cases with `k, l ≤ 5`; no
  common curve, no admissible root on either side. Uses none of Lemma FS, FS2, Proposition A. Agrees case by case
  with the conductor's `probe9b.py` (sympy) on all 3,072 cases with `k, l ≤ 2` (`crosscheck_probe9b.py`).
- `nine2fast.py`: Lemma FS plus exact gcds over `ℚ(i)`: all 3,981,312 cases with `k, l ≤ 12`, no admissible root.
  It needs Proposition A for 255,776 of them (both first-step resultants zero); with `--full` those are decided by
  full resultants instead (done for `k, l ≤ 9` here: 80,336 such cases, 10,204 distinct pairs, none open). For every
  admissible `p` it found no common root in `ℚ(i)` other than `±1, ±i` at all (not only no admissible one).

**Open.** The two-prime statement for `max(k, l) > 124`. MathPages kmath417's claim (at least three primes) is not
proved here in general. Why 124: `5⁴ | 2^{250} + 1`, so from `l = 125` on `g = 2` is possible for `p = 5`, and the
factor table beyond `n = 248` was not computed (PARI took 99 s up to 248; the Cunningham tables go much further).
The method itself extends as long as complete factorisations of `2^n ± 1` are available; it does not give all `k, l`.
Prior art (§7; corrected in run 15 by the integrator I15a, an AI model, after review z35): an earlier AI-generated,
unrefereed archive (github.com/uwe-schwarz/magic-squares-of-squares, `two-block-exponent-one.md`, 20 August 2026 by
its git log) claims the two-prime case for all exponents with a written proof (not checked here); Theorem 124 is
weaker and by a different method. Weisenberg (RHUMJ 2023) has been read only in search extracts; no "first" claim.

## 1. Set-up (Task A, steps 1–2 of the brief)

### 1.1 Reduction
A 3×3 magic square with centre `E` has entries `E`, `E ± a`, `E ± b`, `E ± (a + b)`, `E ± (a − b)` (Lucas; MathPages
kmath417 (1)); the four lines through the centre carry the deviations `a, b, c := a + b, d := a − b`. The nine
entries are distinct iff `0, ±a, ±b, ±c, ±d` are nine distinct numbers, i.e. iff `|a|, |b|, |c|, |d|` are four
distinct positive integers (if, e.g., `b = 2a` then `E + a − b = E − a`). Divide by the square of the gcd of the nine
roots: the entries become coprime. Then `E = e²` with `e` odd and every prime of `e` `≡ 1 (mod 4)`: on a line,
`s² + t² = 2e²` with `E ∓ x = s², t²`; a prime `r ≡ 3 (mod 4)` dividing `e` divides `s` and `t`, and `2 | e` forces
`s, t` even (`s² + t² ≡ 0 mod 8`), so `r²` resp. 4 would divide all nine entries (NOTES_L4 Lemma 2, z22 step 1).
With exactly two such primes, `e = p^k q^l`, `k, l ≥ 1`.

### 1.2 Parametrisation (NOTES_L4 Lemma 1, SUNIT_R2 §0)
Fix Gaussian primes `π | p`, `σ | q`; `z0 = (π/π̄)²`, `w0 = (σ/σ̄)²`. For a deviation `x`, `t + is` (norm `2e²`, `s, t`
odd) equals `(1 + i)·unit·G`, `G = π^{k+α}π̄^{k−α}σ^{l+β}σ̄^{l−β}`, `|α| ≤ k`, `|β| ≤ l`; `(1 + i)² = 2i` gives
`x = ∓Im(G²)`, and `G² = e²z0^α w0^β`. So `x = s_x·Im(G_x²) = s_x e² sin t_x`, `s_x = ±1`, `v_x = (α_x, β_x)`,
taken modulo `(v, s) ~ (−v, −s)` and normalised to `α ≥ 0` (`β > 0` if `α = 0`); `v_x ≠ 0` as `x ≠ 0`.
Valuations: for `α > 0`, `Im(G²) = p^{2(k−α)}·Im(π^{4α}Σ)` with `Σ` a product of powers of `σ, σ̄`, and
`π^{4α}Σ − π̄^{4α}Σ̄ ≡ −π̄^{4α}Σ̄ ≢ 0 (mod π)`, so `v_p(x) = 2(k − α)`; for `α = 0`, `v_p(x) ≥ 2k`.
**Torsion lemma.** For `(a, b) ≠ (0, 0)`, `z0^a w0^b` is not a root of unity: it lies in `ℚ(i)`, whose roots of unity
are units, and its valuation at `π` is `2a`, at `σ` is `2b` (`π, π̄, σ, σ̄` pairwise non-associate).

### 1.3 Step U for all four triples (checks brief step 1)
Each triple of `{a, b, c, d}` satisfies one relation with all three coefficients non-zero: `c − a − b = 0`,
`d − a + b = 0`, `c + d − 2a = 0`, `c − d − 2b = 0`. Writing `x = s_x(G_x² − Ḡ_x²)/(2i)`, a relation
`Σ λ_x x = 0` becomes `Σ λ_x s_x (G_x² − Ḡ_x²) = 0` with coefficients `±1, ±2`, units at `π` and `σ` (`p, q` odd).
`v_π(G_x²) = 2(k + α_x)`, `v_π(Ḡ_x²) = 2(k − α_x)`. If the largest `α` in the triple, `A > 0`, were attained once, the
corresponding `Ḡ_x²` would be the only term of least valuation `2(k − A)`: impossible. So in every triple the largest
`α` is attained at least twice; at `σ` the same for `|β|`. **Holds**, the coefficient 2 included.

### 1.4 The support (checks brief step 2)
*Primitivity:* if all `α_x < k`, then `p² | x` for all four `x` (§1.2), so `p²` divides all nine entries; hence
`max α_x = k`, and likewise `max |β_x| = l`. (NOTES_L4 Lemma 3 does this for seven squares; the nine-square case is
the same argument.) *Counting:* if at most two `x` had `α_x = k`, a triple containing one of them and two of the
others would attain its maximum once. So at least three have `α = k`, at least three have `|β| = l`.
*Distinct:* `v_x = ±v_y` gives `|x| = |y|`, excluded by distinctness (no appeal to five squares in progression is
needed). There are only two corners `(k, ±l)` modulo sign, so: `X1 = (k, l)`, `X2 = (k, −l)`, `S1 = (k, β)` with
`|β| < l`, `S2 = (α, εl)` with `0 ≤ α < k`, `ε = ±1` (`ε = 1` if `α = 0`). Put `g = k − α ≥ 1`, `h = l − |β| ≥ 1`,
`m = l − β ∈ [1, 2l − 1]`, `m' = k − εα ∈ {g, 2k − g}`. **Holds.**

### 1.5 The equations
A *case* is a support, an assignment of `X1, X2, S1, S2` to the roles `a, b, c, d` (24) and signs `s_b, s_c, s_d`
(8); `s_a = 1` after negating all four deviations if necessary (the square turned by 180°). Multiplying the two
relations by `2i z^k w^l`:
`P1 = s_c T(v_c) − T(v_a) − s_b T(v_b)`, `P2 = s_d T(v_d) − T(v_a) + s_b T(v_b)`,
`T(v) = z^{k+α} w^{l+β} − z^{k−α} w^{l−β}`, and `P1(z0, w0) = P2(z0, w0) = 0`. There are `192(2k − 1)(2l − 1)` cases;
all are enumerated (no symmetry is used). Conversely a common zero `(z0, w0)` of this form gives a magic square of
nine distinct squares (every `e² ± e² sin t_v` is a square; distinct vectors give distinct `|x|`).

## 2. Elimination (brief step 3) — verified, implemented in `nine2.py`

For each case: `G = gcd(P1, P2)` over `ℤ`; each irreducible factor of `G` is a monomial, a **torsion** factor (its
monomials lie on a line, `F = z^i w^j f(z^a w^b)`, `(a, b)` primitive, and `f` is a product of cyclotomic polynomials,
`poliscycloprod`) or a **CURVE**. By the torsion lemma a torsion factor does not vanish at `(z0, w0)` — this covers
one-variable factors such as `z ± 1`, `w² + 1`; a non-cyclotomic one-variable factor would be a CURVE (a line
`z = const`), and is reported. If there is no CURVE, `(z0, w0)` is a common zero of `Q_j = P_j/G`, and
`Rz = Res_w(Q1, Q2) ∈ ℤ[z]` is non-zero (asserted) with `Rz(z0) = 0`. `z0 = ξ/ξ̄`, `ξ = π²`, `N(ξ) = p²`, `ξ` prime to
`ξ̄`; Gauss's lemma in `ℤ[i][z]`: `ξ̄z − ξ` divides `Rz/z^{ord}`, so `π²` divides the lowest and `π̄²` the highest
coefficient; both are rational, so **`p²` divides both**. For each prime `p ≡ 1 (mod 4)` with `p²` dividing their
gcd, `Rz` is evaluated exactly at `(π/π̄)²` and at its inverse. The `w` side is the same with `Rw = Res_z(Q1, Q2)`,
`w0 = (σ/σ̄)²`. **The step is sound.** Corrections to the sketch: the probe's "linear factor" test is not needed
(`z0 ∉ ℚ`); the lowest and highest coefficients of `Rz` agree up to sign (checked, `k, l ≤ 3`), so "`p²` divides both"
is one condition; the counts in the conductor's `probe9/p33.txt` (not in the repository) are cumulative over `(k, l)`.

Built-in control, every case: the four points `(±1, ±1)` are common zeros of every `T(v)`; wherever `G` does not vanish
there, `Rz(±1) = 0` and `Rw(±1) = 0` are asserted (the elimination finds these real, degenerate solutions).
`--negative`: a planted isolated common zero at `((π/π̄)², (σ/σ̄)²)` for `(p, q) = (13, 29), (5, 17), (37, 41)` is found
on both sides; a planted non-torsion common factor is reported as CURVE; a planted `zw + 1` is removed as torsion.

Result for `k, l ≤ 5` (`nine2_1_1_5_5.txt`, 12 min on one core): 120,000 cases, 0 CURVE, 0 exact root on either side.
Candidate primes from the extreme coefficients: only 5 and 17. Note: these extreme coefficients do not reduce all
`(k, l)` to finitely many primes; their prime divisors grow with `l` (13 from `l = 6`, 257 from 8, 73 from 9, 41
from 10; `nine2fast_1_1_12_12.txt`) — see Proposition FS.

## 3. The first step at both places

**Lemma FS.** Let `B_j(w) = P_j(0, w)` and `C_j(z) = P_j(z, 0)`. At a solution, `B_j(w0) ≡ 0 (mod π^{2g})` and
`C_j(z0) ≡ 0 (mod σ^{2h})` for `j = 1, 2`. If the relation `j` does not involve `S2`, even `B_j(w0) ≡ 0 (mod π^{4k})`.
Hence `p^{2g} | Res_w(B1, B2)` and `q^{2h} | Res_z(C1, C2)`.
*Proof.* The `z`-exponents of the `T(v)` are `0, 2k` (for `α = k`) and `g, 2k − g` (for `S2`), so
`P_j − B_j ∈ z^g ℤ[z, w]`. In `ℤ[i]_{(π)}`, `z0 = π²/π̄²` has valuation 2 and `w0 = σ²/σ̄²` is a unit; so
`B_j(w0) = P_j(z0, w0) − (P_j − B_j)(z0, w0) ≡ 0 (mod π^{2g})`. `B_j ≠ 0` (each relation has at least two vectors with
`α = k`, whose monomials `w^{l−β}` are distinct). `Res_w(B1, B2) = U·B1 + V·B2` with `U, V ∈ ℤ[w]`, so the integer
`Res_w(B1, B2)` has `π`-valuation `≥ 2g`, hence `p`-valuation `≥ 2g`. At `σ`: the `w`-exponents are `0, 2l` and
`l ± β ≥ h`. ∎ (Tested on actual points, not solutions: `nine2fast.py --negative`, 53,448 evaluations with `k, l ≤ 3`,
three pairs `(p, q)`; the bound `2g` is attained in 33,148 of them.)

The monomials of `B_j` are `w^0` (from `X1`), `w^m` (`S1`), `w^{2l}` (`X2`), coefficients `±1`; those of `C_j` are
`z^0` (`X1`), `z^{m'}` (`S2`), `z^{2k}` (`X2`). Call the place `π` of **pattern A** if `S2` has role `a` or `b`, of
**pattern B** if `c` or `d`; the place `σ` likewise with `S1`.
- Pattern A at `π`: both relations involve `S2`, so `B1`, `B2` are binomials, `w0^{e(c) − e(x)} ≡ ±1` and
  `w0^{e(d) − e(x)} ≡ ±1 (mod π^{2g})` (`x` the other of `a, b`; `e` the exponent above).
- Pattern B at `π`: one relation involves `S2` and gives a binomial in the vectors of roles `a, b`; the other gives a
  trinomial in `a, b` and the remaining vector `r`. Mod `π^{2g}`: `w0^{e(a)} ≡ ±w0^{e(b)}` and then, from the trinomial,
  `2w0^{e(a)} ≡ ±w0^{e(r)}` (mod `p^{2g}` the deviations satisfy `a ≡ ±b`, and the remaining one is `≡ ±2a`).

**Lemma S (size).** If `w0^d ≡ ±1 (mod π^N)`, `d ≥ 1`, then `p^N < q^d`. *Proof.* `π^N | σ^{2d} ∓ σ̄^{2d}`, which is
`2Re(σ^{2d})` or `2i·Im(σ^{2d})`; the integer is divisible by `π^N`, hence by `p^N`; it is non-zero (else `σ | σ̄^{2d}`)
and of absolute value `< q^d` (both parts non-zero, squares summing to `q^{2d}`). ∎ The same at `σ`.

**Proposition A.** If `S1` and `S2` have the roles `a` and `b`, there is no solution.
*Proof.* Pattern A at `π`: the two exponent differences share the endpoint `e(x)` and the exponents are `0, m, 2l`, so
their gcd is `d = gcd(m, 2l)`; by Bézout `w0^d ≡ ±1 (mod π^{2g})`, and Lemma S gives `p^{2g} < q^d`. As `d` divides `m`
and `2l − m`, `d ≤ min(l − β, l + β) = h`. Pattern A at `σ` likewise: `q^{2h} < p^{d'}`, `d' = gcd(m', 2k) ≤ g`. Then
`p^{4g} < q^{2h} < p^g`, impossible. ∎

**Proposition FS2.** In pattern B at `π`, with `u = |e(a) − e(b)| ∈ {m, 2l − m, 2l}` and `n = u/gcd(m, 2l)`:
`p^{2g}` divides `2^n − 1` or `2^n + 1`. In pattern B at `σ`, `q^{2h} | 2^{n'} ± 1`, `n' = |f(a) − f(b)|/gcd(m', 2k)`.
*Proof.* Put `t = e(r) − e(a)`, `u' = e(b) − e(a)`; `gcd(u', t) = gcd(m, 2l) =: d` (differences of `0, m, 2l`). Mod
`π^{2g}`: `w0^{u'} ≡ ±1` and `w0^{t} ≡ ±2` (`w0` and 2 are units). Then `(w0^t)^{u'/d} = (w0^{u'})^{t/d}` gives
`(±2)^{u'/d} ≡ ±1`, i.e. `2^n ≡ ±1 (mod π^{2g})`; the integer `2^n ∓ 1` is then divisible by `p^{2g}`. ∎
(Brute-force test of the algebra on the actual `B_j`, `l ≤ 12`, `p ∈ {5, 13, 17, 29, 37, 41}`, all unit residues mod
`p²`: a common root mod `p²` exists in 96 pairs and every time `p² | 2^n ± 1`; `fs2_check_12.txt`.)

**Proposition FS (resultant form).** In pattern B at `π`, `|Res_w(B1, B2)| = (2^n ± 1)^d` with `n, d` as above.
*Proof.* Up to sign the resultant is the product of the trinomial over the roots of the binomial (leading
coefficients are `±1`). A root `w = 0` of the binomial contributes `±1` (the trinomial contains `X1`, i.e. `w^0`). At
the non-zero roots `ω^{u'} = ±1` the trinomial equals `ω^{e(a)}(2 ± ω^t)`; the factors `ω^{e(a)}` multiply to `±1`, and
as `ω` runs over the `|u'|` roots, `y = ω^t` runs `d` times over the roots of `y^{|u'|/d} = ±1`, where
`∏(2 ± y) = 2^n ± 1`. ∎ Checked in every case of pattern B among the 248,832 cases with `k, l ≤ 6`, at both places
(`uniform_6_res.txt`). It is weaker than FS2 (`p^{2g} | (2^n ± 1)^d` admits e.g. `p = 5` at `l = 2` from `(2² + 1)²`).
In every case with `k, l ≤ 3` where it is non-zero it equals the lowest coefficient of `Res_w(P1, P2)` up to sign
(`extremes_check_3.txt`): this is the conductor's `extreme2.py` observation (independent of `k`, values `5^l`, 17, 65…).

**The table.** `fs2_primes_248.txt` (exact): the primes `≡ 1 (mod 4)` whose square divides some `2^n ± 1` with
`n ≤ 248` are 5 (at `n = 10, 20, …, 240`, `v_5 ≤ 3`), 17 (`n = 68, 136, 204`, `v = 2`), 13 (`n = 78, 156, 234`,
`v = 2`) and 1093 (`n = 182`, `v = 2`; 1093 is a Wieferich prime). For `n ≤ 180` only 5, 17, 13 (`fs2_primes_180.txt`).

## 4. Proof of Theorem 124

Let `k, l ≤ 124`, so `n ≤ 2l ≤ 248` and `n' ≤ 2k ≤ 248`. Write `𝒫 = {5, 13, 17, 1093}`. Four patterns:
- **A at π, A at σ** (`{S1, S2} = {a, b}`): Proposition A.
- **A at π, B at σ** (`S2 ∈ {a, b}`, `S1 ∈ {c, d}`): FS2 at `σ` and the table: `q ∈ 𝒫`, `2h ≤ v_q ≤ 3`, so `h = 1`.
  Pattern A at `π` and the proof of Lemma S: `p^{2g}` divides `Re(σ^{2d})` or `Im(σ^{2d})` with `d ≤ h = 1`, i.e.
  `Re(σ²) = a² − b²` or `Im(σ²) = 2ab` for `q = a² + b²`: these are `3, 4` (`q = 5`), `5, 12` (13), `15, 8` (17),
  `1085 = 5·7·31, 132` (1093). None is divisible by the square of a prime `≡ 1 (mod 4)`: impossible. (Uses only
  `k ≤ 124`; for `q ≤ 17` the size bound `p² < q` already suffices; the check is the first line of `direct124.txt`.)
- **B at π, A at σ**: the mirror; impossible for `l ≤ 124`.
- **B at π, B at σ** (`{S1, S2} = {c, d}`, so `{X1, X2} = {a, b}`): `p, q ∈ 𝒫`, `p ≠ q`, `g = h = 1`, i.e.
  `S1 = (k, ±(l − 1))`, `S2 = (k − 1, ±l)`. `direct90.py 124` enumerates every such case for `k, l ≤ 124` (all 4 role
  assignments, 8 signs), takes the pairs `(p, q)` that FS2 admits for that case (with the exact `n`, `n'`), and
  evaluates `P1`, `P2` exactly at both `(π/π̄)²` and both `(σ/σ̄)²` (one point per pair suffices, `π` and `σ` being
  fixed once; the second is redundant): 187,392 evaluations, never both zero
  (`direct124.txt`; with the table to 180 and `k, l ≤ 90`: 77,824, `direct90.txt`). Control without the FS2 filter
  (all six ordered pairs from `{5, 13, 17}`, `k, l ≤ 15`): 645,888 evaluations, never both zero. Since review z33
  `direct90.py` also asserts a positive control in every evaluated case (`P1 = P2 = 0` at `(1, 1)`, and `P1`, `P2`
  equal to `z0^k w0^l (2i/e²)` times the linear form in `x_v = Im(G_v²)`, with `e² ± x_v` squares). Review z33's own
  program (`reviews/checks/z33/z33_bb.py`) repeats the step with no FS2 filter, all twelve ordered pairs from
  `𝒫`, all `k, l ≤ 124`: 23,522,304 evaluations, none zero. ∎

`uniform.py` re-runs this case analysis on every one of the 3,981,312 cases with `k, l ≤ 12` from the vectors alone
(pattern, `n`, admissible primes, size bound) and finds every case closed (`uniform_12.txt`; for `k, l ≤ 12` pattern
BB is already closed: FS2 admits only `p = q = 5`, and `p ≠ q`).

A further uniform remark (not needed): in pattern A at `π`, B at `σ`, if the binomial pair at `σ` is `{S2, X1}` with
`S2 = (α, l)` or `{S2, X2}` with `S2 = (α, −l)`, then `n = g` there and `p^{2g} < q^h`, `q^{2h} < p^g` close the case
for all `k, l`; otherwise the size bounds leave `5g < 2k`.

## 5. The conductor's sketch, item by item

- Step 1 (Step U on all triples, coefficient 2): holds (§1.3).
- Step 2 (three `α = k`, three `|β| = l`; the support): holds (§1.4). [nit] Equal vectors are excluded by the
  distinctness of the nine entries directly; "`b = ±2a` gives five squares in progression" is not needed.
- Step 3 (elimination, torsion discard, Gauss's lemma): holds (§2), including one-variable factors. No CURVE occurs
  for `k, l ≤ 5` (full method). The fast method needs no factor classification: for a fixed `z0` it finds every
  common root `w0 ∈ ℚ(i)`, and it asserts that `P1(z0, w)`, `P2(z0, w)` never vanish identically.
- Step 4 / Task C hope ("finitely many primes, probably 5 and a few others"): **fails for the extreme coefficients**
  (their prime divisors grow with `l`), **holds in a sharper form up to 124**: FS2 replaces `(2^n ± 1)^d` by
  `2^n ± 1`, and `p² | 2^n ± 1` is rare (5, then 17 at `n = 68`, 13 at 78, 1093 at 182). It is not uniform: every prime
  `p` has `p² | 2^n ± 1` for some `n` (e.g. `n = p·ord_p(2)`), so for each `p` there are `l` where FS2 admits it.
  For fixed `p` the exponents still vary: e.g. for `l ≤ 124`, `p = 5` is admitted in pattern B at `π` whenever `l` is a
  multiple of 5 (`n = 2l`), with `g = 1`; what then closes the case is the other place (§4).

## 6. Files, commands, run times (this container, one core, `nice -n 10`)

See `NOTES.md` for the complete list and the CI lines. Main outputs: `fs2_primes_248.txt`, `direct124.txt`,
`fs2_primes_180.txt`, `direct90.txt`,
`direct90_unfiltered_15.txt`, `uniform_12.txt`, `uniform_6_res.txt`, `fs2_check_12.txt`, `nine2_1_1_5_5.txt`,
`nine2fast_1_1_12_12.txt`, `nine2fast_1_1_9_9_full.txt`, `crosscheck_probe9b.txt`, `extremes_check_3.txt`.

## 7. Seven squares (Task D), prior art, what is not done

- **Seven squares.** Nothing here transfers. Lemma FS with one relation is S2's first step; FS2 and Proposition A need
  two congruences at the same place, which only the second relation of the magic square supplies. A nine-square square
  contains the seven-square configurations `{a, b, a + b}` and `{b, d, a}` (`a = b + d`), so Theorem S2's open shapes
  are not touched.
- **Prior art.** One search (28 Nov 2026): MathPages kmath417 (Proposition 1: at most four representations; the
  "more than two primes" conclusion stated, not proved for `k + l ≥ 3`, as already noted in `sunit_r2/PRIOR_ART_S.md`);
  D. Weisenberg, "Some Thoughts on The 3 × 3 Magic Square of Squares Problem", RHUMJ 24(1) art. 7 (2023), abstract only
  (it lists ways a prime can divide an entry and suggests a computation by the prime signature of the centre); A. Auel,
  B. Singer, "The algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351 (Sept. 2026), read by
  review z33: the geometry of the surface (automorphism group, Hodge numbers, Picard rank 518 ≤ ρ ≤ 544); its only
  arithmetic statements concern centre 0; nothing on the primes of the centre. Weisenberg's PDF could not be fetched by
  z33 (abstract page and search extracts only: how primes divide entries, Theorem 2.10 on primes dividing the centre,
  and in §3 a proposed computation by the prime signature of the centre; no bound on the number of primes seen); it
  must be read in full before any claim of novelty. Review z33 searched again (`reviews/review_z33.md` §4) and found
  no source that proves the two-prime case; review z35 (run 15) found the AI-generated, unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares
  (`research/prime-support/two-block-exponent-one.md`, 20 August 2026 by its git log), which claims it for all
  exponents with a written proof (nine squares; not checked here), MagicNumbers (labs.ofertiber.com, 9 September
  2026), which restates it, and V. Voronsbekher's Zenodo preprint (13 August 2026, unrefereed) for `p^α` and `pq`,
  seven squares (`REFERENCES.md`, run 15). [Corrected in run 15 by the integrator I15a, an AI model.]
- **Not done.** `max(k, l) > 124`; the general two-prime statement; a reading by a person; Lean.
