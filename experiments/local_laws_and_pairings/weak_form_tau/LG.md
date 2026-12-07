# LG: the complete local picture for τ⁺ = (2,1,1,7), τ⁻ = (2,1,14,2), and why Conjecture LG-G is not provable by reciprocity

> Integrator's note (run 16): reviewed by separate hostile AI agents: z48 (`reviews/review_z48.md`: LG-1–LG-6 hold, LG-H conditionally; the sieve to `3·10⁸` holds conditional on LL-2, LL-5, LL-7; LP's ranks hold); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. Sub-agent `llg`, 28 November 2026. Tier D (experiment) with written proofs
(tier C; read by no person and by no reviewer). No census count changes; no existing file was edited; nothing was sent
or published. No novelty is claimed (§8). Status words: **proved** = written out here step by step (dependencies named);
**tested on N cases** = experiment; **quoted** = taken from a named source; **conditional** = depends on a named conjecture.

Notation: `local_law_2_5/LOCAL_LAW.md` §1 (forms `γ0 = mv + i·nu`, `γ8 = nv − i·mu`, `γL = (m+n)(u−v) + i(m−n)(u+v)`,
`γU = (m−n)(u−v) + i(m+n)(u+v)`; the exact local test; labels). `m, n` coprime integers, `mn(m² − n²) ≠ 0`.
`Q1 = m⁴ − 2m³n + 2m²n² + 2mn³ + n⁴`, `Q2 = m⁴ + 2m³n + 2m²n² − 2mn³ + n⁴`, `Q1·Q2 = m⁸ + 14m⁴n⁴ + n⁸` (the octic).
The bad odd primes of a ratio are the odd primes of `mn(m² − n²)(m² + n²)Q1Q2`; these six factors are pairwise coprime
away from 2. For `q ≡ 1 (mod 4)`: `ι ∈ ℤ_q`, `ι² = −1`, `γ_j^±` the two components (`i ↦ ±ι`), `χ` the Legendre symbol.

## 0. Result in short

1. **Closed forms (Theorem LG-C).** At an odd prime `q` both tuples pass or fail together (LL-S), and:

   | `q` divides | `q ≡ 3 (mod 4)` | `q ≡ 1 (mod 4)` | status |
   |---|---|---|---|
   | `mn` | pass (`q ≠ 7`); fail at `q = 7` | pass iff `(7/q) = 1` | proved (`q = 7`: LL-7) |
   | `m² − n²` | pass (also `q = 7`) | pass iff `q ≡ 1 (mod 8)` | proved (`q = 7`: LL-7; `q = 17`: explicit point) |
   | `m² + n²` | (does not occur) | pass iff `(14/q) = 1`; for `q = 5, 13`: iff `q² | m² + n²` | proved (13: `13 ‖ m² + n²` fails, exact decision on the 24 classes mod 169, review z48; `13^v`, 2 ≤ v ≤ 5, passes, exact; v ≥ 6 tested only) |
   | `Q1` | (does not occur; `q ≡ 1 mod 12`) | pass iff `(2/q) = (7/q) = 1` | proved for `q ≥ 37` and every valuation, necessity included (a failing symbol fails two pairs; review z48); at 13 and every table prime ≤ 1153, every residue decided exactly (review z48) |
   | `Q2` | (does not occur) | pass iff `(14/q) = 1` | proved for `q ≥ 37` and every valuation, necessity included (a failing symbol fails two pairs; review z48); at 13 and every table prime ≤ 1153, every residue decided exactly (review z48) |

   Tested against the exact local test on 3,812 distinct (prime, ratio) cases, primes below 200 (octic: below 800), no
   exception (`lg_closed.txt`); 158 more ratios at 13 (`lg_13.txt`).
   With LL-2 (`4 | m`), LL-3, LL-5, LL-7 and the good primes (a finite table for `p < 67,583`, quoted) this is the
   complete local picture (§4).
2. **No reciprocity obstruction (proved, §5).** Under `4 | m`, `7 | m² − n²` each Jacobi product that the closed forms
   force is `+1` by quadratic reciprocity: `(2/N) = (7/N) = 1` for `N = m² + n², Q1, Q2`. The conditions are consistent,
   and a prime value satisfies its own condition automatically.
3. **Theorem LG-H (conditional on Schinzel's Hypothesis H; §6).** There are infinitely many non-degenerate ratios
   `(4 + Nk : 3)` at which `τ⁺` and `τ⁻` pass the exact local test at every prime. So **Conjecture LG-G is false if
   Hypothesis H holds**; a proof of LG-G by any local argument (reciprocity included) would disprove Hypothesis H.
   No explicit everywhere locally soluble ratio was constructed: the ratios of LG-H have about 29,000 digits and need
   six simultaneous prime values (§6.3).
4. **(c)** No Cassels–Tate computation was run: there is no explicit ratio (§7). **(d)** LL-U for `τ^±` follows from the
   closed forms except in three cases that are only tested (§4).

## 1. The mechanism: at a bad prime the eight linear forms collapse into four proportional pairs

Over `ℤ_q` (`q ≡ 1 mod 4`) the test asks for a primitive `(u, v)` with the eight numbers `d_j·γ_j^±(u, v)` squares.
At a bad odd prime the eight forms are, modulo `q`, proportional in four pairs `ℓ_b ≡ λ·ℓ_a`. Each pair gives a
**pair condition** `χ(d_a·d_b·λ) = 1`; if the four pair conditions hold, what remains is four pairwise
non-proportional forms, i.e. a curve of genus 1.

**Lemma LG-X (unit points; proved, given Hasse's bound).** Let `q` be an odd prime, `ℓ_1, …, ℓ_4` linear forms over
`F_q` with four distinct roots in `ℙ¹(F_q)` and `c_k ∈ F_q^*`. If `q ≥ 37` there is `(u, v) ∈ F_q²` with every
`c_k·ℓ_k(u, v)` a non-zero square.
*Proof.* `X: c_k·ℓ_k(u, v) = w_k²` (`k = 1..4`) is the intersection of two quadrics in `ℙ³(w)` (eliminate `u, v`),
smooth of genus 1 (a `(ℤ/2)³`-cover of `ℙ¹` branched over 4 points: `2g − 2 = 8·(−2) + 4·4 = 0`). Hasse:
`#X(F_q) ≥ q + 1 − 2√q`. Points with some `w_k = 0` lie over the four roots, at most 4 over each: at most 16.
`q + 1 − 2√q > 16` for `q ≥ 29`. A point with all `w_k ≠ 0` determines `(u, v) ≠ (0, 0)`. ∎ (Stated for `q ≥ 37`
only because no prime in `[29, 37)` is used below except 29, where the bound also holds.)

A unit point lifts: if the eight `d_j γ_j^±(u, v)` are non-zero squares modulo `q`, they are squares in `ℤ_q` (Hensel).

## 2. Theorem LG-C, the cases `q | mn(m² − n²)(m² + n²)`

Identities: `γL = m·α + n·β`, `γU = m·α − n·β` with `α = (1+i)(u + iv)`, `β = (1−i)(u − iv)`.
Throughout, `2ι = (1+ι)²`, `−2ι = (1−ι)²`, `χ(−1) = 1`, `χ(2) = χ(ι)` (`= 1` iff `q ≡ 1 mod 8`).

**LG-1 (`q | mn`, `q ≡ 1 mod 4`): pass iff `(7/q) = 1`. Proved.**
*Necessity.* `(u, v)` primitive: `u + ιv`, `u − ιv` are not both `≡ 0`. If `q | m`, take the sign `s` with `β^s` a unit:
`γL^s ≡ nβ^s`, `γU^s ≡ −nβ^s` are units with quotient `≡ −1`, a square; so `dL·dU` is a square modulo `q`:
`χ(7) = 1` (`dL·dU = 7` or `28`). If `q | n`, take `s` with `α^s` a unit: `γL^s ≡ γU^s ≡ mα^s`, the same conclusion.
*Sufficiency, `τ⁺`* (`τ⁻` by LL-S). `q | m`, `(u, v) = (c, c)`: `γ0 = c(m + in)`, `γ8 = −ic(m + in)`,
`γL = 2ic(m − n)`, `γU = 2ic(m + n)`; modulo `q` the eight numbers `d_jγ_j^±` are `±2ιnc`, `nc`, `∓2ιnc`, `±14ιnc`:
classes `nc, nc, nc, 7nc`. With `χ(c) = χ(n)` all are squares. `q | n`: for `q ≡ 1 (8)`, `(c, c)` gives
`2mc, ∓ιmc, ±2ιmc, ±14ιmc`: classes `mc·(1,1,1,7)` (as `χ(2) = χ(ι) = 1`). For `q ≡ 5 (8)`, `(−c, c)` gives
`γ0 ≡ mc`, `γ8 ≡ imc`, `γL ≡ γU ≡ −2mc`: the numbers `2mc, ±ιmc, −2mc, −14mc` all have character `−χ(mc)`; take
`χ(c) = −χ(m)`. ∎ (Explicit points checked directly: `lg_closed.txt` part C.)

**LG-2 (`q | mn`, `q ≡ 3 mod 4`): pass for `q ≠ 7`; fail for `q = 7`. Proved** (`q = 7`: LL-7, an enumeration of
`local_law_2_5`). For `q ≠ 7` the label of `τ^±` is `(1,1,1,1)`; by LL-A5 a point with `F0, F8, L, U` non-zero squares
modulo `q` is a witness. `q | m`: `F0 ≡ n²u²`, `F8 ≡ n²v²`, `L ≡ U ≡ 2n²(u² + v²)`. The conic `2(u² + v²) = w²` has
`q + 1` points, none with `w = 0` (`−1` is a non-residue), at most 4 with `uv = 0`: a witness for `q ≥ 7`; for `q = 3`
take `(1, 1)`. `q | n` is the same with `m` for `n`. ∎

**LG-3 (`q | m² − n²`, `q ≡ 3 mod 4`): pass. Proved** (`q = 7`: LL-7). `q | m − n`: `F0 ≡ F8 ≡ n²(u² + v²)`,
`L ≡ 4n²(u − v)²`, `U ≡ 4n²(u + v)²`; the conic `u² + v² = w²` has `q + 1` points, at most 4 with `u = ±v`, none with
`w = 0`; `q = 3`: `(1, 0)`. `q | m + n`: `L` and `U` exchange. ∎

**LG-4 (`q | m² − n²`, `q ≡ 1 mod 4`): pass iff `q ≡ 1 (mod 8)`. Proved** (`q = 17` by an explicit point).
*Necessity.* `m ≡ n`: `γ0^+ ≡ n(v + ιu) ≡ γ8^-` and `γ0^- ≡ n(v − ιu) ≡ γ8^+`. `m ≡ −n`: `γ0^- ≡ −γ8^+`,
`γ0^+ ≡ −γ8^-`. One of `v ± ιu` is a unit, so some pair is a pair of units with quotient `±1`: `d0·d8 = 2` is a square.
*Sufficiency.* `q ≡ 1 (8)`, `q | m − n`: at a point where they are units, the classes of `d_jγ_j^±` are
`n(u ∓ ιv)`, `n(u ± ιv)`, `n(u − v)`, `7n(u + v)`. If `(7/q) = 1`: `(c, 0)`, `χ(c) = χ(n)`. In general: Lemma LG-X
for the forms `u − ιv, u + ιv, u − v, u + v` with constants `n, n, n, 7n` (`q ≥ 41`); `q = 17`: `(u, v) = (1, 5)·c`
(16 points, `lg_closed.txt`). `q | m + n`: the same after `u ↦ −u`. ∎

**LG-5 (`q | m² + n²`): pass iff `(14/q) = 1`, and for `q = 5, 13` iff moreover `q² | m² + n²`. Proved for `q ≠ 13`**
(`q = 5`: Theorem LL-5); `q = 13`: necessity of `(14/q) = 1` is void, the rule "iff `13² | m² + n²`" is tested (101 ratios, `lg_13.txt`).
Choose `ι` with `m ≡ ιn`. Modulo `q` (LOCAL_LAW §4, D): `γ0^± ≡ ιn(v ± u)`, `γ8^± ≡ n(v ± u)`,
`γL^+ ≡ −2n(1+ι)v`, `γL^- ≡ 2n(1+ι)u`, `γU^+ ≡ 2n(ι−1)u`, `γU^- ≡ −2n(ι−1)v`.
*Necessity.* If `v` is a unit, `γL^+` and `γU^-` are units with quotient `(ι−1)/(ι+1) = (ι−1)²/(−2)`; if `u` is a
unit, `γL^-/γU^+ = (1+ι)/(ι−1)`, of the same class. So `2·dL·dU` is a square: `χ(14) = 1`.
*Sufficiency, `q ≥ 29`.* At a point with `u, v, u ± v` units the eight conditions are: `n(v + u)`, `n(v − u)`,
`2n(1+ι)u`, `2n(1+ι)v` squares, and (from `γU^±`) `14(ι−1)nu`, `14(ι−1)nv` squares, which follow from the previous
two and `χ(14) = 1` since `χ(ι−1)χ(ι+1) = χ(−2)`. Lemma LG-X for `v + u, v − u, u, v`. (For `q ≡ 1 (8)`:
the explicit point `(ιc, c)`.) For `q = 5, 13` there is no unit point (`lg_closed.txt`), which is why `q²` is needed. ∎

## 3. Theorem LG-C, the octic primes (LG-6)

**Exact computation in `L = ℚ(ζ12)` (`lg_octic.txt`, PARI `nfroots`).** The eight roots `μ = m/n` of the octic lie in
`L`. At each root the eight forms (with `i` fixed, "−" = conjugated coefficients) are proportional in exactly four
pairs, one for each of `{0, L}, {0, U}, {8, L}, {8, U}`, `ℓ_b = λ·ℓ_a`, and:
at a root of `Q1`: `λ ∈ L^{*2}` for `{0, L}, {8, U}` and `2λ ∈ L^{*2}` for `{0, U}, {8, L}`;
at a root of `Q2`: `λ ∈ L^{*2}` for `{0, U}, {8, L}` and `2λ ∈ L^{*2}` for `{0, L}, {8, U}`.
The four resultants are, up to units, the same quadratic factor of the octic over `ℤ[i]` (`m² + imn − mn + in²` and
its three images); the discriminant of the octic is `2⁴⁰·3⁴`.

A prime `q | Q1Q2`, `q ∤ 6`, has `q ≡ 1 (mod 12)`, splits completely in `L`, and the eight roots stay distinct modulo
`q`. So modulo `q` the pair conditions `χ(d_a·d_b·λ) = 1` are, for `τ⁺` (`d0, d8, dL, dU = 2, 1, 1, 7`):
at `Q1`: `χ(2)`, `χ(14)χ(2)`, `χ(2)`, `χ(7)`, i.e. **`(2/q) = (7/q) = 1`**; at `Q2`: `χ(2)χ(2)`, `χ(14)`, `1`,
`χ(7)χ(2)`, i.e. **`(14/q) = 1`**. For `τ⁻` (`2, 1, 14, 2`) the same two conditions result.

**LG-6. Proved: (sufficiency) if `q ≥ 37` and the condition holds, `τ^±` pass, for every valuation;
(necessity) if `v_q(Q_i(m, n))` is odd and the condition fails, `τ^±` fail.** Tested only: `q = 13` (the only octic
prime below 37; 57 ratios, `lg_13.txt`), and necessity for even valuation (inside the 141 cases with valuation `≥ 2` of
`lg_closed.txt`, no exception; 268 cases with valuation 1).
*Sufficiency.* The pair conditions hold, so a unit point for one form of each pair with constants `d_a` (Lemma LG-X)
is a witness.
*Necessity.* Let `ℓ_a = a_1u + b_1v`, `ℓ_b = a_2u + b_2v` be a pair, say with `a_1, a_2` units (otherwise exchange
`u, v`); `a_1ℓ_b − a_2ℓ_a = Δ·v`, `v_q(Δ) = c = v_q(Q_i(m, n))`, odd. At a witness, if `ℓ_a(u, v)` is a unit then
`ℓ_b ≡ λℓ_a` and the pair condition follows. Otherwise `v` is a unit and `e = v_q(ℓ_a(u, v))` is even (the `d_j` are
units), so `e ≠ c` and `v_q(ℓ_b) = min(e, c)` must be even: `e < c`, and `ℓ_b = λℓ_a·(1 + q(…))`: the pair condition
again. ∎ Depends on: the PARI computation above; Hasse's bound.

## 4. The complete local picture, and LL-U for `τ^±`

For a ratio `(m, n)` the tuples `τ^±` pass at every prime iff: `4 | m` (LL-2); `25 | m² + n²` (LL-5);
`7 | m² − n²` (LL-7); every odd prime of `mn(m² − n²)(m² + n²)Q1Q2` satisfies the table of §0; and every good prime
passes. Good primes: `p ≡ 3 (mod 8)` never kill; `p ≡ 7 (mod 8)` can kill (the whole ratio) only for `p < 1154`;
`p ≡ 1 (mod 4)` only for `17 ≤ p < 67,583`, where the answer is a table in `m/n mod p` (existence of an `F_p`-point
on a genus-129 curve; quoted from `GOOD_PRIME.md` §1, tables to 1153 in `experiments/local_laws_and_pairings/tau_els_sieve`). The good-prime
tables are not Legendre symbols of fixed numbers and were not put in closed form.
**The finite list of primes to test at a given ratio:** 2, 3, 5, 7; the primes of `mn(m² − n²)(m² + n²)Q1Q2` (all of
them, which needs the complete factorisation of `Q1` and `Q2`: an octic prime of any size can kill); the good primes
`p ≡ 1 (4)` below 67,583 and `p ≡ 7 (8)` below 1154.

**(d) LL-U for `τ^±`.** By the table, at an odd prime the answer for `τ^±` depends only on `(m : n)` modulo `p`,
except at `p = 5, 13` with `p | m² + n²` (modulo `p²`). This proves LL-U for the two tuples in all cases where the
table is proved, and at good residues (quoted reduction). Missing: `p = 13 | m² + n²` (tested); octic primes with even
valuation where the symbol condition fails (tested: still fail, so no dependence on `p²` was seen); `p = 13 | Q1Q2`.
LL-U for other tuples was not treated: the same four-pair mechanism applies, but tuples divisible by `p` need the
points near the collisions, which the argument above avoids.

## 5. (b) The product identity: every forced Jacobi product is `+1` (proved)

Assume `4 | m`, `n` odd, `7 | m² − n²`. Then `m² + n² ≡ Q1 ≡ Q2 ≡ 1 (mod 8)` (every other term is divisible by 8) and
modulo 7 (`m ≡ ±n`): `m² + n² ≡ 2n²`, `Q1 ≡ Q2 ≡ 4n⁴`. Hence, for `N ∈ {m² + n², Q1, Q2}`:
`(2/N) = 1` and `(7/N) = (N/7) = 1`. The closed forms ask `(14/q) = 1` for every prime of `m² + n²` and `Q2`, and
`(2/q) = (7/q) = 1` for every prime of `Q1`: the product of the required symbols over the primes of `N` is the Jacobi
symbol, which reciprocity already makes `+1`. For `m² − n² ≡ 7 (mod 8)` the rule (every prime `≡ 3 (mod 4)` or
`≡ 1 (mod 8)`) is compatible (e.g. `m − n = 1`, `m + n = 7`). The primes of `m` and `n` carry `(q/7) = 1` for
`q ≡ 1 (4)` only, with no product constraint. (Checked on 804 ratios, `lg_closed.txt` D.) So the reciprocity argument
asked for in (b) does not exist in this form: the product is `+1` on both sides. More is true: **if `N` is prime its
condition holds automatically**, which is the content of Theorem LG-H.

## 6. Theorem LG-H (conditional on Schinzel's Hypothesis H)

Let `P = 67,583`, `M_P = 2³·5³·7²·∏_{p ≤ P, p ∤ 70} p` (Proposition N; 29,234 digits), `N = 2M_P`, `m = 4 + Nk`, `n = 3`,

    f1 = m/4,  f2 = m − 3,  f3 = (m + 3)/7,  f4 = (m² + 9)/25,  f5 = Q1(m, 3)/457,  f6 = Q2(m, 3)/793   (793 = 13·61).

**6.1 (proved).** `f1, …, f6 ∈ ℤ[k]` are irreducible with positive leading coefficients and `f_i(0) = 1`
(`Q1(4,3) = 457`, `Q2(4,3) = 793`), so their product has no fixed prime divisor: Hypothesis H applies and gives
infinitely many `k > 0` with all six values prime. For every `k`: `f_i ≡ 1` modulo 8 (`f1`: modulo 4), modulo 7, and
modulo every prime `≤ P` other than 13, 61, 457 (`lg_family.txt`); so a prime value exceeds `P`.

**6.2 Theorem LG-H (conditional).** If all `f_i(k)` are prime, then `(m, 3)` is non-degenerate and `τ⁺, τ⁻` pass the
exact local test at every prime.
*Proof.* Primes `≤ P`: Proposition N (a), as `(m, n) ≡ (4, 3) (mod M_P)`. Good primes `> P`: no good prime
`≥ 67,583` kills a tuple of units (quoted, `GOOD_PRIME.md` §1; Hasse–Weil for genus 129). Bad primes `> P`:
`mn(m² − n²)(m² + n²)Q1Q2 = 4f1·3·f2·7f3·25f4·457f5·793f6`, so they are `f1, …, f6`. `f1 ≡ 1 (4)` and
`(7/f1) = (f1/7) = 1`: LG-1. `f2, f3 ≡ 1 (8)`: LG-4. `f4 ≡ 1 (mod 56)`: `(14/f4) = 1`, LG-5. `f5, f6 ≡ 1 (mod 56)`:
`(2/f) = (7/f) = 1`, LG-6 (sufficiency). `m² + 9 = 25f4` is odd and not a square. ∎
Depends on: Proposition N (a) (proved in `GOOD_PRIME.md`, review z29), the quoted Hasse–Weil window, LG-1, LG-4,
LG-5, LG-6 (this note, unreviewed), Hypothesis H (open).

**Corollary.** Conjecture LG-G contradicts Hypothesis H. Unconditionally: LG-G cannot be proved from the closed forms
and reciprocity alone, since these are consistent with six simultaneous prime values (§5). The data (no everywhere
locally soluble ratio with `m ≤ 10⁷` in `experiments/local_laws_and_pairings/tau_els_sieve`, `m ≤ 3·10⁷` in another session) are what a
density count predicts; they do not point to a law.

**6.3 No explicit ratio (not done, and why).** A ratio passing every prime needs (i) the good-prime tables
(a fraction of the order `10⁻⁹` to `10⁻⁷` of ratios, `GOOD_PRIME.md` §4), and (ii) a symbol condition at every prime
of `m, n, m ± n, m² + n², Q1, Q2`, including all primes of the two quartics. Forcing (i) by congruences (Proposition N
with a smaller `P`) makes `m` at least 10¹³ to 10³⁸ and `Q1, Q2` 50 to 150 digits, to be factored completely, for
about 10⁸ or more candidates; a direct sieve must go well beyond `3·10⁷`. Neither fits this session (two shared
cores, 90 minutes). No search was run; no ratio is claimed.

## 7. (c) Brauer–Manin

No explicit everywhere locally soluble ratio exists in this note, so `explore3/cassels.py` and `explore4/pipeline.py`
were not run. For a ratio of LG-H the complete factorisations of `A, B, C` are known by construction, so the Selmer
groups of `E_08, E_LU, E_mix` and the class of `τ^±` in them are computable in principle, and Theorem E
(`δ08 = sqf(mn·d0·d8) = sqf(6f1)`) can be evaluated in closed form; the Cassels–Tate pairing itself needs explicit
2-coverings with 29,000-digit coefficients. Not attempted. Whether a global obstruction kills `τ^±` on the family is open.

## 8. Prior art searched; no novelty claimed

- Repository: `GOOD_PRIME.md` §3.2 and `reviews/review_z29.md` (R10) already have the necessity of `(7/q) = 1` at
  `q ‖ m`, `q ≡ 1 (4)`, at unit points, and the remark that reciprocity links these symbols, "not examined";
  `experiments/local_laws_and_pairings/tau_els_sieve/NOTES_L6.md` (sieve to `10⁷`); `LOCAL_LAW.md`. The table of §0, §5 and LG-H were not found
  there (`grep` for "Schinzel", "Hypothesis H", "(7/q)", "(14/q)"; not an exhaustive reading).
- Web: one search (28 Nov 2026) for local solubility / Schinzel / Legendre conditions for the 3×3 magic square of
  squares; hits: arXiv 1908.03236, 1809.03067, 2510.08286, 2609.09351, MathPages kmath417, Wikipedia. None was opened;
  nothing is asserted about their content. Zenodo, GitHub (uwe-schwarz), multimagie.com: not searched.
- The methods are standard (Hensel, Hasse's bound, quadratic reciprocity, Hypothesis H as in conditional
  Hasse-principle arguments). Presented as bookkeeping for the project.
- Found later (`docs/NOVELTY.md` LOC-22, from review z44's reading for Proposition N): the principle behind LG-H — near
  a rational point at which all forms are non-zero squares, any finite set of local conditions leaves infinite
  progressions of parameters — is in the Kepler71 notes (`bridge/qc40/MIXED_GENUS2_BRIDGE_2026-09-12.md` §1, 12
  September 2026) for another system.

## 9. Not done

- No person read the proofs; review z48 (an AI agent, run 16) did. LG-6 rests on a PARI computation in `ℚ(ζ12)`; LG-H on quoted results (§6.2).
- Only tested: `q = 13 | m² + n²`; `q = 13 | Q1Q2`; octic primes with even valuation (necessity).
- The good-prime tables for `τ^±` were not recomputed or put in closed form; the density of ratios passing every
  prime was not computed for `τ^±`.
- No explicit everywhere locally soluble ratio; no Cassels–Tate run; nothing in Lean; other tuples not treated.

## 10. Follow-up (same day): the direct experiment, and why LG-H and the empty searches do not conflict

Added after the first version; nothing above was changed. Script `lg_search.py`, output `lg_search.txt` (4 minutes).
Question from the research session: the closed forms and LG-H suggest that `τ^±` pass everywhere at a proportion
`10⁻⁵` to `10⁻⁷` of the ratios with `4 | m`, `25 | m² + n²`, `7 | m² − n²`, yet no ratio with `m ≤ 3·10⁷` passes.

**10.1 The search (computed, exact apart from the points listed in 10.4).** All coprime `m > n > 0`, `m ≤ 20,000`,
`4 | m`, `25 | m² + n²`, `7 | m² − n²`, non-degenerate: **337,125 ratios**.

| class (closed forms at every prime `> 7` of the quantity, complete factorisation) | pass separately | first failing class (order as listed) |
|---|---|---|
| `mn` | 137,505 (0.408) | 199,620 |
| `m² − n²` | 153,170 (0.454) | 76,873 |
| `m² + n²` | 156,068 (0.463) | 34,940 |
| `Q1` | 63,367 (0.188) | 22,421 |
| `Q2` | 143,090 (0.424) | 1,852 |
| all five | **1,419** | |

- Cross-check: at every bad prime `7 < p < 1500` of the 1,419 ratios, `ll_lib.exact_allowed` agrees with the closed
  forms: 7,621 of 7,621 (ratio, prime) cases pass.
- Good primes on the 1,419 (own enumeration of `ℙ¹(F_p)`; checked against `ll_lib.exact_allowed` on all residues for
  `11 ≤ p ≤ 61`, 467 of 467): **every one is killed**, first at 17 (779), 23 (212), 29 (271), 31 (90), 37 (42),
  41 (15), 47 (1), 53 (6), 61 (2), 97 (1). **No ratio with `m ≤ 20,000` passes every prime.**
- Part 3, every 2-adic class (`4 | m` not required), `m ≤ 60,000`: 18,234,762 ratios; **none** passes every table
  prime `11..1153`, so none passes every odd prime. In this range there is no ratio with `4 ∤ m` that passes all odd
  primes; I read the other session's "196 fail at 2" as survivors of its sieve (which must leave some residues
  untested), not as ratios passing every odd prime. That reading could not be checked: its sieve is not in this copy.

**10.2 The expected count (computed).** The answer at `p` depends on `(m : n)` modulo `p` (LG-C; good residues by
enumeration), so the local density `f_p` = (passing residues)/(p + 1) is exact, and by the Chinese remainder theorem
the primes are independent for ratios much larger than the modulus. Cumulative product of `f_p` over `11 ≤ p ≤ P`:

| P | 13 | 17 | 29 | 41 | 61 | 101 | 197 | 397 | 601 | 997 | 1153 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| product | 0.286 | 0.095 | 0.021 | 9.3·10⁻⁴ | 1.1·10⁻⁴ | 1.5·10⁻⁶ | 1.7·10⁻⁹ | 2.7·10⁻¹² | 2.3·10⁻¹³ | 2.6·10⁻¹⁴ | 1.55·10⁻¹⁴ |

Observed against expected on the 337,125 ratios: primes `11..17`: 32,779 / 32,107; `11..29`: 7,250 / 7,135;
`11..41`: 290 / 313; `11..61`: 40 / 36.5; `11..1153`: 0 / 5·10⁻⁹. Good residues pass with density 1/3 at
17, 29, 37, 41, 73, 0.25 at 61, 0.5 at 53: the small good primes `p ≡ 1 (mod 4)` are where almost everything dies.

**10.3 Conclusion (the tension is resolved; LG-G is undecided).**
- The proportion `10⁻⁵` to `10⁻⁷` leaves out the good-prime window. With it, the density of ratios passing every prime
  up to 1153 is `1.55·10⁻¹⁴` of the class `4 | m`, `25 | m² + n²`, `7 | m² − n²`, i.e. about `4·10⁻¹⁷` of all coprime
  pairs, and the primes above 1153 (good ones to 67,583, and the large bad primes) lower it further by a factor not
  computed here. Expected number of ratios passing every prime up to 1153 with `m ≤ H`: about `1.3·10⁻¹⁷·H²`
  (`(3/π²)·H²/360·1.55·10⁻¹⁴`): `0.012` for `H = 3·10⁷`, 1 at `H ≈ 2.8·10⁸`; with the factor above 1153 the first
  everywhere locally soluble ratio is expected at `m` of the order `10⁹` or more. The empty searches (`m ≤ 10⁷` in
  `experiments/local_laws_and_pairings/tau_els_sieve`, `m ≤ 3·10⁷` elsewhere, `m ≤ 20,000` here) are what independence predicts.
- **No hidden law is visible**: the observed counts follow the product of the exact local densities at every prime once the class of the
  degenerate ratio (4:3) is set aside (it is depleted at m ≤ 2·10⁴ because its lattice line through the origin carries
  only non-coprime pairs); with it, the cumulative counts are 2–3.5σ low (review z48, `z48_unif.py`). The product of the five class frequencies (2,307) against the observed 1,419 is not
  evidence of a law: the five classes share the small primes (each prime sees one residue), so they are not
  independent events; the per-prime comparison is the valid one.
- LG-H stands (conditional on Hypothesis H): the density is positive and tiny. **LG-G is neither refuted by an
  explicit ratio nor supported by a correlation.** An explicit ratio needs a search to `m ≈ 10⁹` to `10¹⁰` with the
  full tables (the lattice sieve of `l6-els-sieve` at 100 to 1000 times its `10⁷` range), or a structured
  construction; neither was done.

**10.4 Not done / caveats.** Bad residues enter the tables with valuation 1 (at 13 the case `169 | m² + n²` is
handled at the ratio); the closed forms at 13 and at octic primes of even valuation are tested, not proved. The
1,419 were cross-checked with `ll_lib` only at bad primes below 1500; larger bad primes rest on the closed forms.
Good primes `p ≡ 3 (mod 8)` are taken as never killing (quoted; re-checked for `p < 200`: 968 residues, 0 killed).
The factor for primes above 1153 was not computed. No correlation test was possible beyond 61 (too few survivors).
No Cassels–Tate run (no survivor).

## 11. Second follow-up (same day): compiled lattice sieve to `m ≤ 3·10⁸`

Added later; nothing above was changed. Files: `lg_lib.py`, `lg_tables.py` (tables and configurations),
`lg_sieve.c` (SHA-256 `9379410fe389d2fd3148319be9d60a6becd1d6b69245969a0dfd2f73e8e047db`, compiled with
`gcc -O2 -Wall -o lg_sieve lg_sieve.c -lm`, gcc 13.3.0), `lg_run.sh` (blocks), `lg_exact.py` (exact stage),
`lg_report.py`, `lg_tail.py`; outputs `lg_tables.txt`, `lg_sieve_out/` (logs, checkpoints, survivors),
`lg_exact.txt`, `lg_report.txt`, `lg_tail.txt`.

**11.1 Design.** Tables `T_p[m/n mod p]` for the 187 primes `11 ≤ p ≤ 1153` (`lg_lib.table`: closed forms LG-C at
bad residues, enumeration of `ℙ¹(F_p)` at good residues; product of the densities `1.552·10⁻¹⁴`). Wheel: the classes
`4 | m`; `25 | m² + n²`; `7 | m² − n²`; the passing classes at 13, 17, 29, 37, 41, 61. One lattice per combination
(CRT, Lagrange-reduced basis, rows clipped exactly to `X0 < m ≤ X1`, `0 < n < m`, `n` odd; 64-bit integers, 128-bit
products). The other 91 primes with a failing class are tested in the order of increasing density (73, 101, 113,
137, …), the first two incrementally along a row, with early exit. The prime 13: configuration A has the 4 classes
that pass at first order; configuration B has the two classes modulo 169 with `169 | m² + n²` (exact, instead of a
"maybe"). No other "maybe" entries: see the caveat in 11.5.

**11.2 Controls (all pass).**
- `m ≤ 20,000`, tables cut at 17, 29, 41, 61: coprime non-degenerate survivors A + B = 31,575 + 1,204 = 32,779;
  6,996 + 254 = 7,250; 281 + 9 = 290; 40 + 0 = 40: the counts of `lg_search.txt` (independent Python code).
- Blocks: `0 < m ≤ 9000` and `9000 < m ≤ 20,000` give 43 + 238 = 281 = the single run.
- Planted class: with the class of `(1000028, 300021)` forced to 1 in every table, the sieve to `1.1·10⁶` outputs
  exactly that ratio and `(4, 3)`. In the production run the degenerate ratio `(4, 3)` comes out (it passes
  everything, as it must: `τ^±` are the classes of its trivial points) and `lg_exact.py` confirms it three ways
  (closed forms; `ll_lib.exact_allowed`; the repository's `exact_local.allowed_at`; 239 primes each).

**11.3 Result for `0 < m ≤ 3·10⁸` (computed; complete block, both configurations).**
- A: 2,419,200 lattices, 131,234,248,882 points; B: 1,209,600 lattices, 5,043,516,239 points.
  Kept fractions at the first test primes against the table densities: 73: 0.2982 / 0.2973; 101: 0.3364 / 0.3333
  (later stages are dominated by non-coprime points such as the multiples of `(4, 3)` and are not comparable).
- **Coprime survivors of all 187 table primes: 2**, namely the degenerate `(4, 3)` and **one non-degenerate ratio,
  `(224032728, 55281971)`**; expected number of non-degenerate survivors `7.59·10¹³ × 1.552·10⁻¹⁴ = 1.18` (1.22 with configuration B's share at 13 included, review z48).
- Exact stage for `(224032728, 55281971)`: `m = 2³·3·9334697`, `n` prime, `m − n = 7²·3443893`,
  `m + n = 337·643·1289`, `m² + n² = 5²·829·2569204320037`. It **fails** at the bad prime `3443893 | m − n`
  (`≡ 5 mod 8`; LG-4, necessity proved: `d0·d8 = 2` is not a square), and also at the primes 128221 and 1208019733
  of `Q1`, at 1597570333 and a 24-digit prime of `Q2`, and at the good prime 1277.
- **So no non-degenerate coprime ratio with `1 ≤ n < m ≤ 3·10⁸` (4 | m is forced by LL-2) has `τ^±` passing at every prime**
  (computed, exact, conditional on LL-2, LL-5, LL-7; review z48; see 11.5).
  The count matches the prediction of §10 (observed 1 against 1.22 expected, the product including configuration B's share at 13;
  1.18 omitted it): again no sign of a hidden law, and no
  explicit refutation of LG-G.

**11.4 What a survivor costs (sampling estimates, `lg_tail.txt`).** At random admissible ratios with
`10⁸ ≤ m < 3·10⁸`: every bad prime above 1153 satisfies the closed forms at 124 of 20,000 (`β ≈ 0.0062`; per class
0.558, 0.564, 0.449, 0.139, 0.327, product 0.0064: the classes are independent at large primes); every good prime
`p ≡ 1 (4)` in `(1153, 67,583)` passes at 15 of 30 (`γ ≈ 0.5`, a coarse estimate). Expected number of ratios passing
every prime with `m ≤ H`: about `1.3·10⁻¹⁷·H²·β·γ ≈ 4·10⁻²⁰·H²`: 0.004 for `H = 3·10⁸`, **1 near `H ≈ 5·10⁹`**
(`β` decreases slowly with `H`, so somewhat more). Cost: the block to `3·10⁸` took about 30 minutes on a shared core
(about 17 minutes of CPU by the timing slice: 6.8 ns per point); cost grows as `H²`, so `H = 5·10⁹` is about 80 CPU
hours with this program, which must first be changed to 64-bit residues (it refuses `X1 ≥ 2·10⁹`). The run can be
continued block by block with `lg_run.sh` (a block `300000000 < m ≤ 400000000` was started and stopped; its partial
files were deleted).

**11.5 Caveats.** Every exclusion of the sieve is proved: review z48 decided every residue of every table prime
11–1153 from `(m : n)` mod p alone (so at every valuation) and found each excluded class FAIL, and the classes
`13 ‖ m² + n²` FAIL by an exact decision mod 169. The statement of 11.3 is computed (exact), conditional on LL-2,
LL-5, LL-7 (review z42); it does not use the good primes above 1153. `τ⁻` is covered through LL-S. No Cassels–Tate
computation was run (no ratio passes). (Before review z48 this paragraph listed as tested only: a table prime with
`p² | Q1` or `p² | Q2` failing the symbol condition, and `13 | Q1`.)
