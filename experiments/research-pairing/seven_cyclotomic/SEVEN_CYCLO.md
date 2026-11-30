Written by an AI model, not read by a person.

# Seven squares, centre root p^k q^l: Theorem HC at both primes, a cyclotomic first step, and pinched supports

Research session, 28 November 2026 (round 12). Read by no person. Reviewed by a separate hostile AI agent
(z41, run 16): 7C-T, 7C-A, 7C-B and the reduction of 7C-P hold (tier C); counts and eliminations are computed
(tier D) and were reproduced with independent code after two fixes (F1, F2 of `reviews/review_z41.md`).
No priority is claimed; §8 says what was searched. Names in this folder carry the prefix "7C-".
Depends on: Theorem HC (`../hourglass_fixed_cofactor/FIXED_COFACTOR.md`, review z37), the support
classification and the residual list of round 10 (`../seven_two_primes/`, review z38), Theorem HgCyc of
`../hourglass_long_shots/` (round 11), and the sweep (HC2) of `../hourglass_fixed_prime_power/`.

The two-prime problem for seven squares is **not** proved here. What is new in this folder is in §0.

## 0. Summary

Notation: `p = ππ̄`, `q = σσ̄`, lines `(m, n)`, `|m| ≤ k`, `|n| ≤ l`, deviation
`x(m, n) = p^{2(k−|m|)} q^{2(l−|n|)} Im(π^{(4m)} σ^{(4n)})`; a primitive configuration has shape 2a
`(k, l), (k, −l), (m, n)` or 2b `(k, l), (k, n₂), (m₃, l)`. Put `j = k − |m|` (resp. `k − |m₃|`), `h = l − |n|` (resp. `l − |n₂|`).

1. **Trichotomy (7C-T, restating HC).** A line is *full at q* if `|n| = l`, *full at p* if `|m| = k`. No configuration is
   full at both primes. Side supports are full at exactly one prime (Step A of HC there, Step B at the other);
   interior, axis and 2b supports are full at neither (Step B at both). So the question "what do the two Step-A
   identities give together" has no instance; the residue of rounds 10–11 is: side supports with twist `±3`
   (Step A), and "full at neither" supports near a corner.
2. **7C-A (cyclotomic first step; proved, §2).** In Step B at `q` the prime power `q^{2h}` divides the value at
   `(π, π̄)` of one *irreducible factor over `ℚ(i)`* of an explicit binomial `Xⁿ ∓ Yⁿ`, provided `q ∤ n`; such a value
   is a rational integer times a unit times `1` or `1 + i`, of absolute value at most `L·p^{d/2}` (`d` the degree, `L` the
   sum of the absolute values of the coefficients). Round 10's Lemma A is the case of the factor of largest
   degree when `n` is a power of 2; for other `n` the exponent drops from `n/8` or `n/4` to `d/2` with
   `d ≤ φ(2n)/2`. The same at `p`.
3. **7C-P (pinched supports; method proved, each case an exact computation, §4).** When the two first-step
   degrees satisfy `d₁d₂ = 16jh` and the inequalities bound both cofactors, the two divisibilities become
   equations and, with the relation, a zero-dimensional system in `(π, σ)` up to scaling, independent of the
   primes; its rational solutions are found by a resultant. This closes boundary cases (`8jh = kl` in round-10
   terms) for all primes not dividing the indices `n_q`, `n_p`, without any search; a prime `≡ 1 (mod 4)` dividing an
   index (5, 13 or 17 when `k, l ≤ 6`) is left to the sweep (HC2).
4. **Residual list `k, l ≤ 6`** (`update_residual.py`, exact rational certificates): 153 supports in round 10 → 131 after round 11 →
   **84 now** (20 side, 25 interior, 39 of shape 2b). Of the 47 closed here: 18 by the inequalities alone (no relation
   evaluated), 16 by the inequalities plus the sweep (HC2), 13 by 7C-P (of these, (2,5), (3,3), (3,5) 2b, (5,2), (5,3)
   2b, and the two supports (3,−5),(3,5),(2,−4) and (5,−3),(5,3),(4,−2) also use (HC2) for a prime 5 dividing an
   index). Round 12's run gave 86: it eliminated the 2a supports only with third sign `+1` (`update_residual.normal_form`),
   and it left the last two supports open because a cofactor bound (44) exceeded its cap of 40; review z41 eliminated
   all of these with independent code (no admissible rational point). (Rounds 13/13b, `../seven_goal_eliminations/`,
   reduce the 84 to 54; review z47.) **For `k + l = 6` only the two side supports with twist ±3 remain (`(5,1), (5,−1),
   (4,±1)` and its mirror): so, given rounds 10–11, Theorem HC, the sweep (HC2) and the exact eliminations of §4 (PARI),
   there is no configuration with centre root `p²q⁴`, `p⁴q²` or `p³q³`, for any distinct primes (computed, tier D; (HC2)
   is used for the 2b supports `(2,4),(2,−3),(1,−4)`, `(4,2),(4,−1),(3,−2)` and for `p = 5` or `q = 5` in
   `(3,3),(3,−2),(2,−3)`); `p⁵q` and `pq⁵` have one open support each.** For `k + l = 7`: six supports
   (four side with twist ±3; the 2b supports `(3,4),(3,−3),(2,−4)` and `(4,3),(4,−2),(3,−3)`, which are genuine cones).
   44 sign patterns (21 supports, all with `k + l > 8`) met a pinched alternative that was not computed (cap) and stay open.
5. **For all exponents** (§5): the statements that hold for every `(k, l)` are listed with their status; the
   supports left open are exactly those where the first-step degrees satisfy `d₁d₂ > 16jh` in some alternative
   (a genuine cone in `(log p, log q)`), 2b supports of the same kind, and side supports with twist `±3`.
6. **Side supports with twist ±3 (§6).** A congruence sieve on `π` cannot prove anything (a trivial point passes
   every modulus). The condition at the second prime is written out (7C-Q2); with Lemma Q of round 11 it
   restricts `(p, q)` but there is no contradiction between the two. Recorded as a dead end with its reason.

## 1. The trichotomy (7C-T)

Let `p ≠ q` be primes `≡ 1 (mod 4)` and let a configuration with centre root
`p^k q^l` be three distinct lines with non-zero deviations, primitive at both primes (`max |m| = k`, `max |n| = l`;
otherwise divide by `p²` or `q²`, HC §1; a prime 2 or `≡ 3 (mod 4)` is divided out first). By Lemma 1 of HC (applied
to `q` with cofactor `p^k`, and to `p` with cofactor `q^l`) it has at least two lines full at `q` and at least two
full at `p`. A line full at both is a corner `(±k, ±l)`; up to
conjugation there are two corners, `(k, l)` and `(k, −l)`. Hence:

| support | full at `q` | full at `p` | HC step at `q` / at `p` |
|---|---|---|---|
| 2a, third line `(m, ±l)`, `|m| < k` (σ-side) | all three | two | A / B |
| 2a, third line `(±k, n)`, `|n| < l` (π-side) | two | all three | B / A |
| 2a, third line interior or on an axis | two | two | B / B |
| 2b | two (`L1`, `L3`) | two (`L1`, `L2`) | B / B |

Three lines full at both primes would be three corners, impossible. So "Step A at both primes" never occurs.

## 2. 7C-A: the first step, cyclotomic form

**Setting.** Step B of HC at `q`: the two lines full at `q` have `W₁, W₂` (norm `p^{4k}`), `κ = ε₁W₁ + ε₂W₂`, and
`σ̄^{2h} | κ`. In the two-prime case `κ` is a power of `π` times the value at `(X, Y) = (π, π̄)` of a binomial:

| support | `κ_q` | binomial at `(π, π̄)` | `κ_p` | binomial at `(σ, σ̄)` |
|---|---|---|---|---|
| 2a, signs `(1, e₂, ·)` | `π^{4k} − e₂π̄^{4k}` | `X^{4k} − e₂Y^{4k}` | `σ^{4l} + e₂σ̄^{4l}` | `X^{4l} + e₂Y^{4l}` |
| 2b, signs `(1, e₂, e₃)`, `m₃ ≥ 0` | `π^{4k−2j}(π^{2j} + e₃π̄^{2j})` | `X^{2j} + e₃Y^{2j}` | | |
| 2b, `m₃ < 0` | `π^{2j}(π^{4k−2j} + e₃π̄^{4k−2j})` | `X^{2t} + e₃Y^{2t}`, `t = 2k − j` | | |
| 2b, `n₂ ≥ 0` / `n₂ < 0` | | | `σ^{4l−2h}(σ^{2h} + e₂σ̄^{2h})` / … | `X^{2s} + e₂Y^{2s}`, `s = h` / `2l − h` |

(`lemma_check.py`: on 150 480 small exact cases, whenever `q^{2h}` divides the relation it divides the stated
binomial value, 328 times at each prime, and never with the opposite sign.)

**Statement 7C-A.** Let `B(X, Y) = Xⁿ − sYⁿ` (`s = ±1`, `n` even) be the binomial of the table and
`B = ∏ Ψ_i` its factorisation into irreducible polynomials over `ℚ(i)`. Then:
(a) each `Ψ_i(π, π̄)` equals `u·(1+i)^e·F_i` with `u` a unit, `e ∈ {0, 1}`, `F_i` a non-zero rational integer, and
`|F_i| ≤ L(Ψ_i)·p^{deg Ψ_i / 2}`;
(b) if `q ∤ n` and `σ̄^{2h} | B(π, π̄)` then `q^{2h} | F_i` for exactly one `i`; hence `q^{2h} ≤ L(Ψ_i)·p^{deg Ψ_i/2}` for some `i`;
(c) for every odd prime `q` (also `q | n`), `q^{2h} ≤ K·p^{b}` with `(K, b) = (√2, n/4)` if `s = −1`, `(√2, n/8)` if `s = +1`
and `4 | n`, `(1, n/4)` if `s = +1` and `n ≡ 2 (mod 4)` (this is Lemma A of round 10).
The factors: for each `d | n` (`s = +1`) or `d | 2n`, `d ∤ n` (`s = −1`): one factor of degree `φ(d)` if `4 ∤ d`, two of degree
`φ(d)/2` if `4 | d`.

*Proof.* (a) `Ψ_i(X, Y) = ∏_{ζ ∈ Z_i} (X − ζY)` for a set `Z_i` of roots of unity stable under `Gal(ℚ̄/ℚ(i))`. Then
`conj Ψ_i(π, π̄) = ∏(π̄ − ζ̄π) = (∏ −ζ̄)·∏(π − ζπ̄)` (the set `Z_i` is the same), so `conj Ψ_i(π, π̄) = c·Ψ_i(π, π̄)` with `c` a
root of unity in `ℚ(i)`. A Gaussian integer `G ≠ 0` with `Ḡ = cG`, `c ∈ {±1, ±i}`, is a rational integer times `1`, `i` or
`1 ± i`. `G ≠ 0` because `π/π̄` is not a root of unity. `|X − ζY| ≤ 2√p` termwise gives a bound; the coefficient-sum
bound `L·p^{deg/2}` follows from `|π| = |π̄| = √p`.
(b) Modulo `σ̄` the ratio `z = π/π̄` is defined (`p ≠ q`). If `σ̄` divided two different `Ψ_i(π, π̄)`, `z` would be a
common root modulo `σ̄` of two coprime factors of `Tⁿ − s`, which is separable modulo `q` when `q ∤ 2n`; `q` is odd.
So `σ̄^{2h}` divides one `Ψ_i(π, π̄) = u(1+i)^e F_i`, and a power of `σ̄` dividing a rational integer `F_i` (`q` odd) gives
`q^{2h} | F_i`.
(c) `X^{2m} − Y^{2m} = (X^m − Y^m)(X^m + Y^m)` with values `2i·Im π^m`, `2·Re π^m`, coprime outside 2;
`X^{2m} + Y^{2m} = (X^m − iY^m)(X^m + iY^m)` with values `(1 ∓ i)(Re π^m ∓ Im π^m)`, coprime outside 2. ∎

Examples. `k = 3`, sin–cos: `Im π^{12}` has the factors `a, b, a ± b, a² − 3b², 3a² − b², a² ± 4ab + b²` (`π = a + bi`): degree
at most 2 where Lemma A has degree 3. `k = 6`: degree at most 4 instead of 6.

**Second step (7C-B, from HC Step B (iii)).** `q^{2(l−h)} ≤ 3p^{2k}` when `l > h`, and `p^{2(k−j)} ≤ 3q^{2l}` when `k > j`; for a
side support, Step A gives `q^{2l} ≤ 3p^{2k}` (σ-side) or `p^{2k} ≤ 3q^{2l}` (π-side).

## 3. Certificates

An inequality `p^a ≤ K q^b` is linear in `(log p, log q)`. `cyc7.infeasible` finds non-negative rational multipliers of
two or three inequalities whose combination reads `1 ≤ ∏ K_i^{λ_i}` with `∏ K_i^{λ_i} < 1`, the last comparison in exact
integer arithmetic (no floating point). For each support, sign pattern and choice of factors `(Ψ_q, Ψ_p)`:

- **proof**: the inequalities with `p, q ≥ 5` are infeasible, or (`no_prime_pair`) `p ≥ 200` is infeasible, for each prime
  `p₀ < 200` the system with `p = p₀`, `q ≥ 200` is infeasible, and no pair of primes `≡ 1 (4)` below 200 satisfies all
  inequalities (exact). No relation is evaluated.
- **C2**: infeasible together with `p^k ≥ 10⁹` and `q^l ≥ 10⁹`; then the sweep (HC2) applies. Also used for a prime
  dividing the index `n` (7C-A (b) is not available): the engine then requires that prime power to be `≤ 10⁹`.
- **pinch**: §4.
- otherwise **open**.

## 4. 7C-P: pinched supports

Let a support and sign pattern be full at neither prime, and `(F₁, F₂)` a pair of factors as in 7C-A with
`q^{2h} | F₁(π)`, `p^{2j} | F₂(σ)`, of degrees `d₁, d₂`. Write `F₁(π) = ±r₁q^{2h}`, `F₂(σ) = ±r₂p^{2j}` with positive integers
`r₁, r₂` (the cofactors).

**Statement 7C-P.** Suppose `d₁d₂ = 16jh` and the inequalities of §§2–3 are infeasible together with
`(R₁+1)·q^{2h} ≤ L₁p^{d₁/2}`, and with `(R₂+1)·p^{2j} ≤ L₂q^{d₂/2}`. Then `r₁ ≤ R₁`, `r₂ ≤ R₂`, and with
`π = λ(1 + τi)`, `σ = μ(1 + ρi)` (`τ, ρ ∈ ℚ`), `f₁(τ) = F₁(1, τ)`, `f₂(ρ) = F₂(1, ρ)`:

    R(τ, ρ) = 0   (the relation; it is bihomogeneous, so λ, μ drop out)
    f₁(τ)^{4j} · f₂(ρ)^{d₁} = ± r₁^{4j} r₂^{d₁} (1 + ρ²)^{8jh} (1 + τ²)^{2jd₁}        (sign + if d₁ is even).

*Proof.* `λ^{d₁}f₁(τ) = ±r₁μ^{4h}(1+ρ²)^{2h}` and `μ^{d₂}f₂(ρ) = ±r₂λ^{4j}(1+τ²)^{2j}`. Raise the first to the power `4j`, the
second to the power `d₁`, multiply, and cancel `λ^{4jd₁}μ^{16jh}` using `d₁d₂ = 16jh`. ∎

For a Gaussian prime of odd norm, `τ ∉ {0, ±1, ∞}` and likewise `ρ`. `pinch.py` computes the resultant of the two
polynomials in `ρ` (PARI, exact), its rational roots, and for each root the common rational roots in `ρ`. **If for
every `r₁ ≤ R₁`, `r₂ ≤ R₂` and sign there is no such rational point, the support with this sign pattern and this
pair of factors has no solution for any primes.** (If a resultant vanished identically the case is reported
undecided; this did not happen.) In round 12's run (`update_residual.py`) the 2a supports reached this step with signs `(1, e_a e_b, 1)`, correct for
the inequalities but not for the relation when the normalised third sign is `−1` (10 sign patterns); a cofactor bound
above 40 left a pattern open without a log line (two supports with `k + l = 8`). Review z41 redid both with its own
elimination (relation from the residual file's own lines and signs): no admissible rational point.

Control (`pinch_control.py`): 30 planted solutions (third line weighted by a rational number, rational cofactors
read off the plant; supports of both shapes) are all returned by the same elimination (the control calls `case_data` directly; it does not exercise
`update_residual.normal_form`).

First example. `(k, l) = (2, 4)`, third line `(1, ±3)`, sin–cos: `q² | a² ∓ 2ab − b²` and `p² | Re σ⁸ ± Im σ⁸`, the
inequalities force `p ≈ q²` (`q²/√2 ≤ p ≤ 2^{1/4}q²`), the cofactors are at most 2 and 4, and the system has no admissible
rational point. (With cofactors 1 the two norm equations alone give `2t² − 1 = □`, `2 − t⁴ = □`, `t = p/q²`: a genus-3
curve whose three elliptic quotients have rank 1 (PARI), so ranks do not decide it; the relation does.)

## 5. What is proved for all `(k, l)`, what is a finite check, what is open

Status words: "proved" = written proof in the file named (all tier D or C as recorded there; none read by a
person); "computed" = exact script.

| statement | for all `k, l`? | status |
|---|---|---|
| a configuration with centre root `p^k q^l` is, up to powers of `p, q`, of shape 2a or 2b; no prime-power centre | yes | proved (round 8 S1/S2 step U; Lean has Lemma R1; prior art: Voronsbekher, uwe-schwarz) |
| 7C-T: full at exactly one prime (side) or at neither (interior, axis, 2b) | yes | proved here from HC Lemma 1 |
| first step 7C-A and second step 7C-B at each prime where the support is not full | yes | proved here / HC |
| side supports: Step-A identity; quotient `μ` not `±1`, not a square; `α ≥ 3k/4` etc. (Theorem M); `μ = ±3` exactly, a fourth power mod `p` (Lemmas T, Q); families `(4g, 3g)`, `(5g, 3g)` empty for all `g` and all exponents of the other prime (Corollary C1) | yes | rounds 10, 11 (unreviewed) |
| interior/axis: no solution when the inequalities are infeasible; in round-10 form `8gh ≥ kl + 2 min(k, l)`; with 7C-A the degrees `k/2, l` (or `k, l/2`) are replaced by `d₁/2, d₂/2` | yes (a criterion per support) | proved; the criterion is evaluated by exact certificates |
| pinched supports (`d₁d₂ = 16jh`, bounded cofactors) | each case for all primes not dividing an index (the others by (HC2)) | computed (exact elimination, PARI), §4; reproduced by review z41 with independent code |
| `e = p^k q` (`l = 1`): only σ-side supports, one narrow family | all `k` | round 10 Theorem L1 |
| no configuration with `min(p^k, q^l) ≤ 10⁹` | all exponents in that range | computed, (HC2) |
| no configuration with `k + l ≤ 5` | — | round 10 (finite checks included) |

**Open** (exactly): (i) side supports with twist `±3` or a cyclotomic factor not covered by Theorem HgCyc; for `k, l ≤ 6`
these are the families third line `(k−1, ±l)` with `k = 5, 6` and mirrors; (ii) supports full at neither prime for
which some pair of first-step factors has `d₁d₂ > 16jh` and the second-step bounds do not close the cone
(third line next to a corner: `j, h ∈ {1, 2}` for `k, l ≤ 6`, except the 2b supports `(6,6),(6,−5),(3,−6)` and `(6,6),(6,−3),(5,−6)` with
`(j, h) = (3, 1), (1, 3)`), four patterns of `(5,6),(5,−4),(4,−6)` and its mirror whose bounded region contains only
the prime pairs `(29,13)`, `(37,17)` (closed by (HC2), not used by the engine), and pinched cases with cofactor bounds above the cap;
(iii) all of this beyond the exponents tabulated. `landscape_12.txt` lists, for every `(k, l)` with `k, l ≤ 12`, how
many sign patterns of supports full at neither prime are closed by inequalities, by (HC2), or open (without the
pinch step).

## 6. Side supports with twist ±3: the second prime's condition, and why a sieve cannot prove

σ-side support `(k, l), (k, −l), (m, ±l)`, `g = 2(k − m) = 2j`: Step A reads `π̄^{4k}·T(z) = ±c·u·σ̄^{4l}` with `z = π/π̄`,
`T(z) = z^{4k} + a z^{2k+2m} + b` (`a, b = ±1`), `c ∈ {1, 3}` the content, `u` a unit.

- At `p` (Lemma Q of round 11): `±c·u` is a fourth power modulo `π`.
- **7C-Q2 (at `q`).** `z` is a root modulo `σ^{4l}` of `T*(z) = b z^{4k} + a z^{g} + 1`, and modulo `σ`

      T(z) ≡ −ab · z^{−g} (z^{2g} + a z^{g} + 1),

  because `z^g T(z) + ab(z^{2g} + az^g + 1)` is divisible by `T*(z)` (`q2_identity.py`: 144 identities) (in fact `z^gT + ab(z^{2g} + az^g + 1) = b(z^g + a)T*` for all `k, m, a, b`; review z41). Since
  `z^g + a + z^{−g} = (2 Re π^{4j} + a p^{2j})/p^{2j}`, the integer `D = 2 Re π^{4j} + a p^{2j}` (a value of `Φ₃` or `Φ₆` at
  `(π^{2j}, π̄^{2j})`) satisfies: **`∓ab·c·u·D·p^{2j}` is a fourth power modulo `σ`** (in `𝔽_q`).
- No contradiction follows from the two conditions: they concern different primes and each, heuristically, cuts the admissible
  `(p, q)` by a factor about 4. Quartic reciprocity relates `[π/σ]₄` and `[σ/π]₄`, but the identity only contains
  `σ̄^{4l}`, a fourth power, so no symbol of `σ` modulo `π` survives.
- A congruence sieve on `π` alone cannot prove emptiness: for `a = b = 1` the point `z = 1` has `T = 3`, and for
  `a = −1, b = 1` and `k + m` odd (the residual families have `m = k − 1`) the point `z = i` has `T = 3`; so for every modulus prime to 6 the class of a rational integer
  (resp. of `1 + i` times one) satisfies "`T(z)/3` is a unit times a fourth power". The curve has rational points; an
  obstruction, if any, is not local.

So for these families nothing was gained beyond rounds 10–11; what would decide a fixed `(k, m)` is a rank or
Chabauty computation on a curve of genus 4 or more (no tool here), or the fixed-prime-power sweep for bounded `p^k`.

## 7. Files, run times, not done

See `NOTES.md`. Not done: reviewed only by an AI agent (z41); no Lean; the pinch step is capped (cofactor
bounds at most 40, `k + l ≤ 8`, at most 64 systems per pair of factors, 100 for `k + l ≤ 6`);
7C-A (b) is not proved for primes dividing the index (handled through (HC2) only); supports are taken from the
round-10 list, which is itself under review; the landscape table beyond `6` does not include side supports.

## 8. Prior art (bounded search)

Searched 28 November 2026: uwe-schwarz/magic-squares-of-squares at commit d35c18f, `research/prime-support/*.md`,
by text search for "cyclotomic", "Phi_", "resultant", "zero-dimensional": no occurrence of "cyclotomic", "Phi_" or "zero-dimensional"; "resultant"
occurs once, in `dominant-identity-scan.md`, for the sums `H`, not for an elimination (rechecked by review z41); their
`two-block-exponent-one.md` §9 has the factorisation into `r ± s`, `r`, `s` (Lemma A) for the nine-square problem.
Voronsbekher's PDF was not opened. arXiv and MathPages were searched in rounds 10–11 for the hourglass with
two-prime centres (nothing on this). No claim of novelty is made for 7C-A or 7C-P. **Prior art found later (review z44, run 16):** over `ℚ`, 7C-A (b) is
classical Lucas-sequence theory (`Xⁿ − Yⁿ = ∏ Φ_d(X, Y)`; a prime `q ∤ n` divides `Φ_d(π, π̄)` for at most one `d | n`:
Lucas 1878, Carmichael 1913; Stewart, arXiv:1008.1274, Lemma 1); uwe-schwarz `research/three-block-p2qr.md` §9 and
the paper (line 344, "divisibility by one cyclotomic factor") have small-level instances (levels ≤ 8, nine squares,
`p²qr`), including the level-6 factor list of §2's example. 7C-P and 7C-T have nine-square counterparts: Samieinejad–
Wolinski (github.com/ksamiein-eng/magic-squares-agents, paper dated 5 Oct 2026: two corners, one deficient line per
prime; exact resultant elimination in prime-free slope coordinates for `k + ℓ ≤ 7`, `≤ 10` in their v3) and
uwe-schwarz `coupled-curves.md` §1 (23 Aug 2026: slope coordinates, resultant elimination for curves). Not found: the
`ℚ(i)` refinement of 7C-A, its seven-square use, and the pinched cofactor system for seven squares.
