# Hostile review of "Theorem T2" (nine squares, centre root `p^k q^l`, all exponents)

Written by an AI model, not read by a person. Agent `chk`, 28 November 2026. Reviewed: `NINE_TWO_PRIMES_ALL.md`
(research session, Lemma X, Lemma H, sections 4 to 6, `lemma_h_check.py`) and the part of agent N9's
`NINE_TWO_PRIMES.md` it rests on (sections 1.1 to 1.5). The reviewer is another instance of the same model as both
authors: this is a second derivation, not an independent human check. "Holds" below means: I re-derived the step by
hand, and where a script is named, the script confirms the bookkeeping. Nothing is in Lean.

**Verdict.** I did not find an error that affects any conclusion. Every step of the note holds as a mathematical
statement; eleven places of wording are wrong or loose (section 7.2). No counter-example was found (section 6), but
the search found no solution of even one relation, so it tests nothing beyond "no contradiction in range".

Scripts (all `# matches`): `check_x_h.py`, `check_endgame.py`, `cross_n9.py`, `search_counter.py`; see `NOTES.md`.

## 1. N9 sections 1.3 and 1.4 (Step U, primitivity, the support, the normalisation)

Re-derived by hand; no script (there is no solution to test on).

- **Parametrisation (1.2).** `t + is` of norm `2e²`, `e = p^k q^l` odd, is `(1+i)·unit·π^{k+α}π̄^{k−α}σ^{l+β}σ̄^{l−β}` with
  any integers `|α| ≤ k`, `|β| ≤ l`; `x = (t² − s²)/2 = ∓Im(G²)`. Holds. `(−v, −s)` gives the same `x`
  (`G²_{−v} = conj(G²_v)`), so the normalisation `α ≥ 0` (and `β > 0` if `α = 0`) loses nothing.
- **Valuations.** For `α > 0`: `G² − Ḡ² = p^{2(k−α)}(π^{4α}Σ − π̄^{4α}Σ̄)`, the bracket is `2i` times an integer prime to `π`,
  hence prime to `p`: `v_p(x) = 2(k − α)`. For `α = 0`: `v_p(x) ≥ 2k`. Holds.
- **Step U (1.3).** In `Σ c_x s_x (G_x² − Ḡ_x²) = 0` the coefficients `±1, ±2` are units at `π` and `σ`. If the largest
  `α` of a triple, `A > 0`, were attained once, one `Ḡ_x²` would be the only term of valuation `2(k − A)`. Holds for the
  four relations, the coefficient 2 included; at `σ` the same with `|β|` (the least term is `G²` or `Ḡ²` according to
  the sign of `β`). If `A = 0` the maximum is attained three times, nothing to prove.
- **Primitivity (1.4).** All `α_x < k` gives `p² | x` for the four deviations and `p² | e²`, so `p` divides the nine
  roots. Holds. So `max α = k`, `max |β| = l`.
- **Counting.** With one or two vectors at `α = k`, a triple made of one of them and two others attains its maximum
  once. So at least three have `α = k`, at least three have `|β| = l`; hence at least two are corners `(k, ±l)`;
  equal or opposite vectors give equal `|x|`, so there are exactly two corners, exactly three vectors with `α = k`
  and exactly three with `|β| = l`. The support is exactly `X1 = (k, l)`, `X2 = (k, −l)`, `S1 = (k, β)`, `|β| < l`,
  `S2 = (α, εl)`, `0 ≤ α < k`. Holds.
- **Edge cases.** `α = 0`: `S2 = (0, l)` only (`(0, −l) ~ (0, l)` with the sign changed), `g = k`; the new proof
  covers it (the middle monomial of `U` is `p^{2k}`, of `π`-valuation `2k = 4k − 2g`; both orientations of Lemma H are
  then legitimate and both were run). Lemma H(b) is then the empty statement `1 ≤ 7q^h`, and sections 4 and 5 do
  not need more. `β = 0`: `S1 = (k, 0)`, `h = l`, `m = l`; covered (mirror: the same). `k = 1` or `l = 1`: forces
  `g = 1 = k` resp. `h = 1 = l`; covered. Nothing is lost.
- **Hypotheses actually used:** `p ≠ q` primes, both `≡ 1 (mod 4)` (so that they split and are at least 5);
  `k, l ≥ 1`; the nine entries have no common factor; the four `|deviations|` are distinct and non-zero. Nothing else.

## 2. Lemma X

Re-derived with every sign.

(i) `2i·x = s_x(G_x² − Ḡ_x²)`; for `α_x = k`, `G_x² = π^{4k}·σ^{2(l+β_x)}σ̄^{2(l−β_x)}`. So for ANY data
`2i·Σ c_x x = π^{4k}T − π̄^{4k}T̄` with the note's `T`. At a solution `π^{4k}T = π̄^{4k}T̄`; `π`, `π̄` coprime gives
`π̄^{4k} | T`, `T = λπ̄^{4k}`, and substituting back `λ = λ̄`. Holds.
(ii) Collecting the terms that carry `σ̄^{4l}` (that is `G_x²` for `β_x = −l` and `−Ḡ_x²` for `β_x = +l`):
`2i·Σ c_x x = σ̄^{4l}U − σ^{4l}Ū` with the note's `U` (the sign of the second sum is right). At a solution
`σ^{4l} | U`, `U = μσ^{4l}`, `μ = μ̄`. Holds.
Non-vanishing: `T·σ̄^{...}` is, up to a unit, the value at `w0 = σ²/σ̄²` of a three-term integer polynomial with
exponents `0 < l + β < 2l` (resp. at `z0` with exponents `0 < k ± α < 2k`) and extreme coefficients `±1, ±2`; Gauss's
lemma with the primitive `σ̄²W − σ²` would give `σ² | 1` or `2`. Holds; so `λ, μ ≠ 0`.
Sizes: `p^{2k} ≤ |T| ≤ (Σ|c_x|) q^{2l}`, and `q^{2l} ≤ (Σ|c_x|) p^{2k}`. Holds (constant 3 only with unit coefficients,
which is how section 4 uses it).

Test as identities on non-solutions (`check_x_h.py`, part X): for all 49,152 cases of N9's enumeration with
`k, l ≤ 4` (every support, 24 role assignments, 8 signs), random Gaussian primes above two distinct primes below 150
with random conjugations, the deviations computed by N9's definition `x = s_x Im(G_x²)`:
`2i·r_T = π^{4k}T − π̄^{4k}T̄` and `2i·r_U = σ̄^{4l}U − σ^{4l}Ū` exactly (the monomial factor is 1), `T ≠ 0`, `U ≠ 0`, in
49,152 of 49,152 cases; none of them was a solution (`r_T ≠ 0` or `r_U ≠ 0` in all). That `λ, μ` are rational integers
can only be tested on a true solution of a relation; none was found (section 6), so that part rests on the proof.

## 3. Lemma H

**Derivation (holds).** Stay at the place `π` throughout. Let `V = U` if `S2 = (α, −l)` and `V = Ū` if `S2 = (α, +l)`
(either if `α = 0`); then `V = B·(e1π^{4k} + π̄^{4k} + e2π^{4k−2g}π̄^{2g})`, `B, e1, e2 = ±1`. Put `V' = BV`. Exactly:
`V' ≡ π̄^{4k} (mod π^{4k−2g})` and `V̄' ≡ π̄^{4k−2g}(e1π̄^{2g} + e2π^{2g}) (mod π^{4k})`. `σ^{4l}Ū = σ̄^{4l}U` reads
`V̄'/V' = (σ1/σ̄1)^{4l}` with `σ1 = σ̄` if `V = U`, `σ1 = σ` if `V = Ū`. This is (1), modulo `π^{4k−2g}`, and that
precision is sharp. Always `T̄ = λπ^{4k} ≡ 0 (mod π^{4k})`; `T̄ = c1σ1^{4l} + c2σ̄1^{4l} + c3σ1^{2m}σ̄1^{4l−2m}`,
`m = l − β` if `σ1 = σ`, `l + β` if `σ1 = σ̄`: the trinomial. (2) follows, `κ0 = c1e1 + c2`, `κ1 = c1e2`.
`M`, `M2` as in the note; bounds `|M| ≤ (1 + |κ0| + |κ1|)q^m p^g`, `|M2| ≤ (2 + |κ0| + |κ1|)q^{2l−m}p^g`;
`|π^{4k−2g}| = p^{2k−g}`; `min(m, 2l − m) = h`. So (b) follows once `M, M2 ≠ 0`.

**Explicit cofactors (the divisibility as an identity).** With `R_U := σ1^{4l}V' − σ̄1^{4l}V̄'` (`= ±2i·r_U`, zero at a
solution), `j = 2l − m`, for arbitrary data:

    π̄^{4k−2g} σ̄1^{2j} · M   ≡  π̄^{4k}·T̄ − c1·R_U                              (mod π^{4k−2g})
    π̄^{4k−2g} σ1^{2m} · M2  ≡  π̄^{4k−2g}(e1π̄^{2g} + e2π^{2g})·T̄ + c2·R_U      (mod π^{4k−2g})
    π̄^{4k}·T̄ ≡ −2i·r_T (mod π^{4k}),     R_U = ±2i·B·r_U  (exactly)

so `M` and `M2` are, modulo `π^{4k−2g}` and up to the unit `π̄^{…}σ1^{…}`, integer-Gaussian combinations of the two
relation values `r_T`, `r_U`; at a solution both vanish. Proof: expand, the terms in `σ1^{4l}` (resp. `σ̄1^{4l}`) cancel.
`check_x_h.py` (H2): the three lines and the final combinations hold in 61,440 of 61,440 tests (every applicable case
with `k, l ≤ 4`, at `π` and, after mirroring, at `σ`; both orientations when `α = 0`; random primes; none a solution).
The difference of the two sides has `π`-valuation exactly `4k − 2g` in some tests (minimal slack 0). On the same data
`π^{4k−2g} | M` only in 21 of 61,440 tests (small exponents, chance), so the divisibility is not automatic; a control
with `κ1` of the wrong sign fails in 36,864 of 36,864 tests with `g < k`.

**Every case that occurs** (`check_x_h.py` (H1), all 248,832 cases with `k, l ≤ 6`; the coefficient pattern does not
depend on `k, l` beyond the shape of the support). Lemma H is applicable at `π` exactly in patterns BB and mixed-π
(124,416 cases; 145,152 with orientations), and after mirroring at `σ` exactly in BB and mixed-σ. Found:
- BB: `|c1| = |c2| = |c3| = 1`, `κ0 = ±2`, `|κ1| = 1`, relations `{R1, R2}`. Holds as claimed.
- mixed: `{|c1|, |c2|} = {1, 2}`, relations `R1/R2` on `{X1, X2, S2}` and `R3/R4` on `{X1, X2, S1}`. Holds. Moreover
  **`κ0 = ±1` in every case, formally**; `κ0 = ±3` never occurs.
- `|κ0| + |κ1| = 3` at most, in every case (the note claims `≤ 5`): the constant 7 holds, 5 would do.
- Only 20 triples `(pattern, κ0, κ1, e1e2)` occur (4 in BB, 8 in each mixed pattern); in BB `κ0 + κ1t = ±(2 + e1e2·t)`.
- `min(m, 2l − m) = h`, `h ≤ l`, `2l − h ≥ l`: in every case.

**Non-vanishing, from the real cases (H3).** `M = 0` forces `|κ0 + κ1t| = 1`, `M2 = 0` forces
`|κ0 + κ1t| = |1 + e1e2t|`, with `t = (π/π̄)^{2g} ∈ ℚ(i)`, `|t| = 1`, not a root of unity. For the 20 triples: `M = 0` needs
`Re t = ∓1` (BB and mixed with `|κ1| = 2`) or `∓1/2` (mixed with `|κ1| = 1`); `M2 = 0` needs `Re t = ∓3/2` (BB and
mixed with `|κ1| = 2`) or `Re t = 0` (mixed with `|κ1| = 1`). None is possible. The note's exceptional case
(`κ0 + κ1t = ±(1 + e1e2t)` identically) never occurs. Holds.

## 4. Sections 4, 5, 6

- **Exhaustion.** AA 4, BB 4, mixed-π 8, mixed-σ 8 role assignments: 24 (`check_x_h.py`). Holds.
- **Integer from a congruence.** A rational integer divisible by `π^{2g}` is divisible by `π̄^{2g}` (conjugate), hence
  by `p^{2g}` (`π, π̄` coprime). Holds.
- **Section 4 (BB).** `(−c3κ0)^{2l/d} ≡ e1^{m/d} (mod π^{2g})`, `d = gcd(m, 2l)`: `p^{2g} | 2^n − δ`, `n = 2l/d`,
  `2 ≤ n ≤ 2l`, `δ = ±1`; the integer is non-zero. Mirror: `q^{2h} | 2^{n'} ± 1`, `n' ≤ 2k`. The mirror is legitimate:
  exchanging the coordinates and renormalising by `(v, s) ~ (−v, −s)` maps the support to a support with the same
  deviations (checked on 49,152 cases). Chain: `q^{2l} ≤ 3p^{2k} = 3p^{2k−2g}p^{2g} ≤ 21q^h(2^n + 1) ≤ 21q^h(4^l + 1)`;
  `h ≤ l` gives `q^l ≤ 21(4^l + 1)`; `q ≥ 5` gives `(5/4)^l ≤ 21(1 + 4^{−l})`, true exactly for `l ≤ 13` (left side
  increasing, right side decreasing, `(5/4)^{14} > 21(1 + 4^{−14})`). All inequalities non-strict and in the right
  direction. Likewise `k ≤ 13`. Holds.
- **Squares dividing `2^n ± 1`, `n ≤ 26`.** `p² ≤ 2^{26} + 1` gives `p ≤ 8192`; for every prime `p ≤ 8192` and every
  `n ≤ 26`, `2^n mod p²` was computed (`check_endgame.py` (1)): `p² | 2^n ± 1` only for `p = 3` (`n = 3, 6, …`),
  `p = 5` (`n = 10`: `+`, `n = 20`: `−`), `p = 7` (`n = 21`). Equivalently the order of 2 modulo `p²` is at most 52
  only for 3, 5, 7 (orders 6, 20, 21). The Wieferich primes 1093, 3511 have orders 364, 1755 modulo `p²`.
  Among `p ≡ 1 (mod 4)`: only 5. So `p = q = 5`. Holds.
- **Section 5 (mixed-π).** `κ0 = ±1` (formally, see 3). Modulo `π^{2g}` the unit-coefficient relations `R1`, `R2` are
  binomials in the vectors with `α = k`: exponents differ by `2l` and by `m` or `2l − m`, so `ω^d ≡ ±1`,
  `d = gcd(m, 2l) ≤ h`; `π^{2g}` divides `2Re(σ^{2d})` or `2i·Im(σ^{2d})`, a non-zero integer of absolute value
  strictly below `q^d`: `p^{2g} < q^h`, strict. With (b): `p^{2k} < 7q^{2h}`, strict. At `σ`, modulo `σ^{2h}`: the
  relation `R1/R2` containing `S1` is a binomial in `X_ab`, `S2` (checked: its three vectors are `S1, X_ab, S2` in all
  82,944 cases), `ζ^j ≡ ±1`, `1 ≤ j ≤ 2k − 1`; the relation on `X1, X2, S2` then gives `ζ^{2k} ≡ ±2` or `±1/2` — formally
  in all 82,944 cases, the value 0 never occurs. `n' = j/gcd(j, 2k)`, `1 ≤ n' ≤ 2k − 1`; `q^{2h}` divides the non-zero
  integer `2^{n'} ∓ 1`; `q^{2h} ≤ 2^{2k−1} + 1 ≤ 4^k + 1`. Then `25^k ≤ p^{2k} < 7(4^k + 1)` only for `k = 1`
  (`(25/4)^2 > 7(1 + 1/16)`, monotone), and for `k = 1`: `n' = 1`, `2^{n'} ± 1 ≤ 3 < 25`. Holds.
- **Section 6 (AA).** `R1 = {X_c, S1, S2}`, `R2 = {X_d, S1, S2}` (checked): binomials at both places, `p^{2g} < q^h`,
  `q^{2h} < p^g`, so `p^{4g} < p^g`. Holds (N9's Proposition A).

## 5. Cross-check against N9's code (`cross_n9.py`, `check_endgame.py` (3), (4))

All 248,832 cases with `k, l ≤ 6`, N9's `nine2.py`/`uniform.py` (byte copies in `n9_copy/`):
- the note's pattern equals N9's pair of patterns in every case (AA 41,472; BB 41,472; mixed 82,944 + 82,944);
- BB: the note's `n = 2l/gcd(m, 2l)` computed from the Lemma H data equals N9's `n`, at both places, in 41,472 +
  41,472 cases; `|Res_w(P1(0,w), P2(0,w))|` recomputed with PARI equals `(2^n − δ)^d` **with the sign `δ` predicted by
  the note's congruences (1), (2)**, in every case, at both places;
- mixed: the note's `n' = j/gcd(j, 2k)` equals N9's `n'` and the resultant is `(2^{n'} ± 1)^{d'}`, 82,944 + 82,944 cases.
No case is classified differently.

Range of Theorem 124 (`k, l ≤ 124`, N9's table of `p² | 2^n ± 1`, `n ≤ 248`, re-verified entry by entry for its four
primes): in BB, 366 tuples `(k, l, g, h, p, q)`, `p ≠ q`, pass the first step at both places (N9 closed them by
187,392 exact evaluations); the note's four inequalities reject all 366. In mixed-π with `k ≤ 124`, 420 tuples
`(k, g, j, h, q)` pass the first step at `σ`; `p^{2g} < q^h` and `p^{2k−2g} ≤ 7q^h` reject all 420 already for the
smallest possible `p`. Both proofs agree on that range.

## 6. Search for a counter-example to Lemma H(b) (`search_counter.py`)

`π`, `σ` any primitive Gaussian integers (prime or composite, `π, π̄, σ, σ̄` pairwise coprime) with norms up to 4000
(`k, l ≤ 2`), 1000 (`≤ 3`), 200 (`≤ 5`), 60 (`≤ 8`): 1,589,552 quadruples `(π, σ, k, l)`, 3,453,376 tests of
`x(S1) = c1x(X1) + c2x(X2)` (`c1, c2 ∈ {±1, ±2}`, wider than any pattern needs) and as many of
`x(S2) = ±x(X1) ± x(X2)`. **No solution of either single relation, hence none of both.** So Lemma H(b) was not
tested on a solution, and Lemma X's integrality of `λ, μ` neither. Absence proves nothing.

## 7. Verdict

### 7.1 Per step
| step | verdict |
|---|---|
| N9 1.2 to 1.4 (parametrisation, Step U, primitivity, support, normalisation) | holds |
| Lemma X (i), (ii), non-vanishing, sizes | holds |
| Lemma H: (1), trinomial, (2), `M`, `M2`, bounds, non-vanishing, (b) | holds (wording fixes 2 to 6 below) |
| Section 4 (BB), incl. the table to `n ≤ 26` | holds |
| Section 5 (mixed) | holds (wording fixes 7 to 9) |
| Section 6 (AA) | holds |
| Theorem T2 | holds, given the above |

### 7.2 Wording that is wrong or loose (conclusions unaffected)
1. Section 0, last sentence: "at least three distinct prime factors, all `≡ 1 (mod 4)`" is true for squares with
   coprime entries; in general: at least three distinct primes `≡ 1 (mod 4)` divide the centre root.
2. Lemma H(a): "`p^{2g}` divides a non-zero integer `κ^n ± 1`" has content only for `|κ0| = 2` (BB); in the mixed
   patterns `κ0 = ±1` and the integer can be 0. `n = 2l/d` is N9's FS2 exponent only in BB.
3. Lemma H, proof: "exchanging `π` and `π̄` (conjugate everything)" and "the appropriate one of `T`, `T̄`" hide the
   bookkeeping. Cleaner: stay at `π`; use `Ū` instead of `U` when `S2 = (α, +l)`; always use `T̄ ≡ 0 (mod π^{4k})`.
4. "`κ0 ≠ 0` because `ω` is a unit" is right but weaker than the truth: `κ0 = ±2` (BB), `±1` (mixed) identically,
   because `R3 = R1 + R2`, `R4 = R1 − R2`.
5. "`|κ0| + |κ1| ≤ 5`", constant 7: true; the real maximum is 3, constant 5 (then `l, k ≤ 12` in section 4).
6. The 60 hand-listed coefficient cases of `lemma_h_check.py` (2) include 40 that never occur (`κ0 = ±3`, half the
   signs) — harmless; the exceptional factorisation of `M2` never occurs. Its part (1) tests congruence (1) only,
   not the divisibility of `M`, `M2` (done here). Its docstring names a folder that does not exist yet.
7. Section 5: "the two relations that involve `S2`": three relations involve `S2`; `R1` and `R2` are meant.
8. Section 5: the claim `κ0 = ±1` needs no congruence and no `p ≥ 5`; likewise "the value 0 is excluded".
9. Section 5: `n' ≤ 2k − 1` (not `2k`); for `k = 1`, `n' = 1` (not `≤ 2`).
10. Lemma X, "Sizes": the constant 3 is for unit coefficients only (said, but easy to misread for `R3`, `R4`).
11. Section 1 should say that `(0, −l)` is not a separate support and that `p, q ≡ 1 (mod 4)` gives `p, q ≥ 5`.

### 7.3 What exactly is proved, and on what it rests
**Statement.** Let `p ≠ q` be primes `≡ 1 (mod 4)` and `k, l ≥ 1`. There is no 3×3 magic square whose nine entries
are distinct squares without a common factor and whose centre is `(p^k q^l)²`.
**Consequence** (with Lemma R1 and N9 1.1): in any 3×3 magic square of nine distinct squares, at least three distinct
primes `≡ 1 (mod 4)` divide the centre root.
**Rests on:** unique factorisation in `ℤ[i]`; N9 1.1 to 1.4; Lemma X; Lemma H; N9's Lemma S; the finite check that 5
is the only prime `≡ 1 (mod 4)` with `p² | 2^n ± 1` for some `n ≤ 26`; two one-line inequalities. No factor table
beyond that, no enumeration of cases is logically needed (the 24 role assignments reduce to four patterns by hand;
the scripts here confirm the bookkeeping). Lemma R1 (Lean) is needed only for the consequence.

### 7.4 Not done
No Lean. No independent (non-model) reader. Lemma X and Lemma H(b) were tested as identities on non-solutions and by
hand derivation, never on a true solution (none known, none found). The coefficient enumeration was run for
`k, l ≤ 6` only; the identities for `k, l ≤ 4` with primes below 150; that the coefficient pattern is independent of
`k, l` is by inspection of the definitions, not by a script for all `k, l`. N9 section 2 (full elimination) and
sections 3 to 4 (Theorem 124) were not re-reviewed beyond what section 5 above uses. Prior art was not searched (added by the
integrator, run 15: reviews z34 and z35 found the statement claimed earlier, by a different method, in the AI-generated,
unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026; see `../nine_two_primes_all/` §7).
