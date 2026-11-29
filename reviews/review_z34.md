> Integrator's note (I15b, run 15): paths under `/home/claude/conductor/z34/` are the reviewer's working copy; its six scripts and its outputs are committed in `experiments/referee_z34/` (outputs with the shell's `time` lines removed). Replacement texts R1 to R10 are applied in `experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md` (revision 3). Written by an AI model, not read by a person.

Written by an AI model (z34), not read by a person.

# Review z34: Theorem T2 (NINE_TWO_PRIMES_ALL.md)

Started: Sat Nov 28 2026 (UTC, see log below)

## Log
Sat Nov 28 18:55:15 UTC 2026
- 18:55 read BRIEF_COMMON15, NINE_TWO_PRIMES_ALL.md (rev 2), N9 §1 and §3, review_z33 §1, CHECK_T2.md, the three scripts.
- 19:10 hand derivation of Lemma X, Lemma H, §4–§6 done (notes below); reruns of the author's three scripts: all
  `# matches`, outputs byte-identical to the stored .txt (times: lemma_h_check 0.14 s, check_endgame 0.31 s,
  check_x_h 25.7 s; `nice -n 10 python3 -I -B` from the repository root, nothing written to int15).
- 19:15 own formal enumeration `z34/z34_formal.py 13` (own derivation of e1, e2, c1, c2, c3, m, κ0, κ1 per
  orientation; own route for the signs via the binomials of R1, R2 mod π^{2g}; §5 σ-side merged trinomial; §6):
  5,483,712 configurations (k, l ≤ 13, all supports, 24 roles, 8 signs), no failure, 4 min 41 s. Patterns 4/4/8/8;
  |κ0| = 2 (BB), 1 (mixed) identically; max |κ0| + |κ1| = 3; M, M2 never can vanish; the "identically factored"
  M2 case never occurs; κ0 = −c3·sign(ω^m) and sign(ω^{2l}) = e1 agree with the binomial route whenever the binomial
  system mod π^{2g} is consistent (half the mixed (case, orientation) pairs are already inconsistent mod π^{2g}).
- 19:20 prior art: cloned github.com/uwe-schwarz/magic-squares-of-squares to /home/claude/untrusted/z34/repo (read
  only, nothing run): single commit 20 Aug 2026 publishing `research/prime-support/`. Read two-block-exponent-one.md
  (1092 lines) and block-balance.md §5–§9.
- 19:25 own identity/universal checks `z34_numeric.py 5 13 60` (no failure, 89 s), own local-solution tests
  `z34_local.py` (no failure; mutations caught), own end game `z34_endgame.py` (no failure, 0.5 s).
- 19:40 writing up.

## 0. Bottom line

Theorem T2 **holds** (tier C: a written proof whose computational steps — the list of `p ≡ 1 (mod 4)` with
`p² | 2^n ± 1`, `n ≤ 26`, and two threshold inequalities — I recomputed exactly by a different method), given N9 §1.1–§1.4
(reviewed by z33: holds; I re-derived §1.3–§1.4 by hand and agree). I found **no mathematical error affecting a
conclusion**. Gaps are of statement and wording: Lemma H is stated more generally than its proof covers (constant 7
and the non-vanishing list need "at most one corner coefficient is ±2", which is what §4–§5 use); the normalisation
phrase "(conjugate everything)" is wrong if read literally; "What is new here: Lemma X" **fails as a novelty
statement**: the same exact identity (a three-term relation among `p`-unit offsets equals a non-zero rational integer
times `π̄^{4k}`) is in uwe-schwarz/magic-squares-of-squares, `research/prime-support/block-balance.md` §7 (eqs. (5),
(9)), published 20 Aug 2026, and that repository's `two-block-exponent-one.md` (same date) claims T2's statement by a
different method. One simplification found: in pattern BB, (2) mod `π` forces `±2` to be a square mod `p`, so
`p ≡ 1 (mod 8)`; with `l ≤ 13` that alone closes BB (the mirror and `k ≤ 13` are not needed).

## 1. The claims, restated with every hypothesis

- **T2.** `p ≠ q` primes `≡ 1 (mod 4)`, `k, l ≥ 1`: no 3×3 magic square of nine distinct squares, entries with no
  common factor, centre `(p^k q^l)²`.
- **Corollary.** With Lemma R1 (Lean, `FewSplitPrimes`) and N9 §1.1: the centre root of a primitive 3×3 magic square
  of nine distinct squares has at least three distinct prime factors, all `≡ 1 (mod 4)`; hence for any 3×3 magic
  square of nine distinct squares (primitive or not) at least three distinct primes `≡ 1 (mod 4)` divide the centre
  root (scaling: the primitive centre root divides the original one).
- **Lemma X.** (i) For a relation `Σ c_x x = 0` (one of R1–R4) on three deviations with `α_x = k` (necessarily
  `X1, X2, S1`): `T := Σ c_x s_x σ^{2(l+β_x)} σ̄^{2(l−β_x)} = λ π̄^{4k}`, `λ ∈ ℤ∖{0}`. (ii) For one on three deviations
  with `|β_x| = l` (`X1, X2, S2`): `U = μ σ^{4l}`, `μ ∈ ℤ∖{0}`. Sizes `p^{2k} ≤ (Σ|c|) q^{2l}`, `q^{2l} ≤ (Σ|c|) p^{2k}`.
- **Lemma H.** Hypotheses: a relation on `X1, X2, S2` with all coefficients `±1`; a relation on `X1, X2, S1` with
  coefficient `±1` on `S1`, corner coefficients in `{±1, ±2}`. Conclusions: (1) `ω^{2l} ≡ e1(1 + e1e2 t)`,
  (2) `c3 ω^m ≡ −(κ0 + κ1 t)` mod `π^{4k−2g}`; (a) `|κ0| = 2` ⇒ `p^{2g} | 2^n ± 1`, `n = 2l/gcd(m, 2l) ≤ 2l`;
  (b) `p^{2k−2g} ≤ 7 q^h`.
- §4 (BB), §5 (mixed-π; mixed-σ by the mirror), §6 (AA): no solution, all `k, l`.

## 2. Line by line (my derivation first, then compared with the note)

**Set-up (N9 §1.2–§1.4).** `G_x² = π^{2(k+α)}π̄^{2(k−α)}σ^{2(l+β)}σ̄^{2(l−β)} = e² z0^α w0^β` (checked:
`e² z0^α = π^{2k+2α} π̄^{2k−2α} σ^{2l}σ̄^{2l}`); `x = s Im(G²)`, `2i x = s(G² − Ḡ²)`. Step U (unique term of least
valuation, coefficients `±1, ±2` units at `π, σ`), primitivity (`max α = k`, `max |β| = l`), counting (≥ 3 vectors at
`α = k`, ≥ 3 at `|β| = l`, so exactly two corners, `S1 = (k, β)`, `|β| < l`, `S2 = (α, εl)`, `α < k`), distinctness
(`v = ±v'` ⇒ `|x| = |x'|`): **holds** (agrees with z33 §1).

**Lemma X (i).** For `α_x = k`, `G_x² = π^{4k}Σ_x`, so for any data `2i Σ c_x x = π^{4k}T − π̄^{4k}T̄` (I tested this
identity exactly, §3). At a solution `π^{4k}T = π̄^{4k}T̄`, `π̄^{4k} | T` (coprimality), `T = λπ̄^{4k}`, and
substituting back `λ = λ̄ ∈ ℤ`. *Why D ≠ 0:* `D·w0^l` is the value at `w0 = σ²/σ̄²` of a three-term polynomial
`c_{X1}s W^{2l} + c_{S1}s W^{l+β} + c_{X2}s` with `0 < l + β < 2l`; `σ̄²W − σ²` is primitive (σ, σ̄ coprime) and, by
Gauss's lemma in the UFD `ℤ[i]`, divides it in `ℤ[i][W]`; the constant term gives `σ² | c_{X2}s ∈ {±1, ±2}`,
impossible as `N(σ²) = q² ≥ 25`. (A one-line alternative: `T ≡ c_{X2}s_{X2} σ̄^{4l} ≢ 0 (mod σ)`.) **Holds.**
**Lemma X (ii).** The `σ̄^{4l}`-terms of `Σ c s (G² − Ḡ²)` are `G²` for `β = −l` and `−Ḡ²` for `β = +l`, giving
`2i Σ c x = σ̄^{4l}U − σ^{4l}Ū` (tested exactly); at a solution `σ^{4l} | U`, `U = μσ^{4l}`, `μ ∈ ℤ`; `U ≢ 0 (mod π)`
since its only `π`-unit monomial is `π̄^{4k}` (the `S2` monomial has `π`-valuation `2g ≥ 2` or `4k − 2g ≥ 2k`).
**Holds.** Sizes: `|T| = |λ|p^{2k} ≥ p^{2k}`, `|T| ≤ Σ|c| q^{2l}`: **holds** (constant 3 only for R1, R2).

**Lemma H.** The `S2` monomial of `U` is `π^{2(k+α)}π̄^{2(k−α)}` (`π`-valuation `2(k+α) = 4k − 2g`) if `ε = −1` and
`π^{2(k−α)}π̄^{2(k+α)}` (valuation `2g`) if `ε = +1`; for `α = 0` it is `p^{2k}`, valuation `2k = 4k − 2g`, both
orientations legitimate. If `ε = +1` one must pass to `Ū = μσ̄^{4l}`, whose `S2` monomial has valuation `4k − 2g`;
equivalently re-choose the prime above `p` as `π̄` **keeping `σ`** (this maps `(α, β) ↦ (α, −β)` after
renormalisation, so `ε ↦ −ε`, `β ↦ −β`, and the names `X1, X2` exchange; the relation on `X1, X2, S1` stays a relation
on the three vectors with `α = k` with the same role coefficients, so **it is compatible with the other relation**).
[wording] "(conjugate everything)", read literally, is wrong: conjugating all the data (π and σ) fixes every vector
and flips all signs, so it cannot change `ε`. Then `U ≡ π̄^{4k}` (mod `π^{4k−2g}`) and `Ū ≡ π̄^{4k}(e1 + e2t)` (even
mod `π^{4k}`); with `Ū/U = (σ1/σ̄1)^{4l}` this is (1). **Holds.**
The trinomial: in both orientations it must come from `T̄ ≡ 0 (mod π^{4k})`: `T̄/σ̄^{4l} = Σ cs ω^{l−β}` if `σ1 = σ`,
`T̄/σ^{4l} = Σ cs ω^{l+β}` if `σ1 = σ̄`; `T ≡ 0 (mod π̄^{4k})` divided by `σ̄1^{4l}` gives a congruence at the wrong
place (or, conjugated, the mirror-image trinomial in `ω^{-1}`). [wording] "dividing the appropriate one" should read
"dividing `T̄`". Then (2) with `κ0 = c1e1 + c2`, `κ1 = c1e2`: **holds**. `κ0 ≠ 0`: mod `π` the left side of (2) is a
unit and `κ1 t ≡ 0`: **holds**.
(a): mod `π^{2g}`, `ω^{2l} ≡ e1`, `ω^m ≡ −c3κ0`; `(ω^m)^{2l/d} = (ω^{2l})^{m/d}` gives `2^n ≡ δ (mod π^{2g})` in BB
with `δ = (−c3κ0/2)^n e1^{m/d}`; the non-zero rational integer `2^n − δ` is divisible by `π^{2g}`, hence by `p^{2g}`.
**Holds** (my formal enumeration computes `δ` in every BB case; both signs occur equally often; my local tests at
`p = 17`, `l = 34`, `n = 68` confirm `17² | 2^68 − δ` with the predicted `δ` on 13,440 constructed instances).
(b): `M = σ̄1^{2m}π̄^{2g}(c3ω^m + κ0 + κ1t)`, `M2 = σ̄1^{2j}π̄^{2g}(c3e1(1 + e1e2t) + ω^j(κ0 + κ1t))`, `j = 2l − m`,
both `≡ 0 (mod π^{4k−2g})`. I derived my own cofactor identities (valid for all data, `R' := σ̄1^{4l}V̄' − σ1^{4l}V'
= ∓2iB r_U` exactly):
  `σ̄1^{2j} π̄^{4k−2g} M ≡ π̄^{4k}T̄ + c1 R'`,  `σ̄1^{4l} π̄^{4k−2g} M2 ≡ σ1^{2j}π̄^{4k}T̄ + (c1σ1^{2j} + c3σ̄1^{2j}) R'`
(mod `π^{4k−2g}`), with `π̄^{4k}T̄ ≡ −2i r_T (mod π^{4k})`; so `v_π(M), v_π(M2) ≥ min(4k − 2g, v_p(r_T), v_p(r_U))`.
(My M2 identity differs in form from the checker's; both hold.) Bounds `|M| ≤ (1 + |κ0| + |κ1|)q^m p^g`,
`|M2| ≤ (2 + |κ0| + |κ1|)q^j p^g`: **hold**. Non-vanishing: `M = 0` ⇒ `|κ0 + κ1t| = 1` ⇒
`Re t = (1 − κ0² − κ1²)/(2κ0κ1)`; `M2 = 0` ⇒ `(2κ0κ1 − 2e1e2) Re t = 2 − κ0² − κ1²`. For the triples that occur
(BB `(±2, ±1)`; mixed `(±1, ±1)`, `(±1, ±2)`) this gives `Re t ∈ {±1, ±1/2, ±3/2}`, none a non-torsion point of
`ℚ(i)` on the circle (`1 − R²` not a rational square, or `t = ±1`). The "identically equal" case
(`|κ0| = |κ1| = 1`, `κ0κ1 = e1e2`) **never occurs** (my enumeration, `k, l ≤ 13`); if it did, `M2` factors as the note
says and is non-zero. `lemma_h_check.py` (2): its 60 cases = 20 `(κ0, κ1)` pairs × {`M`, `M2` with `e1e2 = ±1`};
the code is correct; 40 of them (`κ0 = ±3`, half the signs) never occur — harmless. "Take the one with exponent h":
`min(m, 2l − m) = h` (checked on all 2,952,768 (case, orientation) pairs, `k, l ≤ 13`); a non-zero multiple of
`π^{4k−2g}` has modulus `≥ p^{2k−g}`; so `p^{2k−2g} ≤ (2 + |κ0| + |κ1|) q^h ≤ 5 q^h`. **Holds in the situations of
§4–§5.** [gap, statement] As stated, Lemma H allows both corner coefficients `±2`; then `|κ0| = 4`, `|κ1| = 2` and the
constant becomes 8, and the 60-case list does not cover `(±4, ±2)` (it is harmless: those give `|Re t| > 1` or
`t = ±1`). No relation R1–R4 has two coefficients `±2`, so nothing in §4–§5 is affected; fix in the statement (R5).

**§4 (BB).** Relations: `{X1, X2} = {a, b}`, `S1 ∈ {c, d}`: R1 if `S1 = c`, R2 if `S1 = d`; the other on `S2`. All
coefficients `±1`, `κ0 ∈ {0, ±2}` ⇒ `±2`. Chain: `q^{2l} ≤ 3p^{2k}` (Lemma X(ii)) `= 3p^{2k−2g}p^{2g} ≤ 21q^h(2^n + 1) ≤
21q^h(4^l + 1)`; `h ≤ l` ⇒ `q^l ≤ 21(4^l + 1)` ⇒ with `q ≥ 5`, `l ≤ 13` (exact: `(5/4)^{13} ≤ 21(1 + 4^{−13})`,
`(5/4)^{14} > 21(1 + 4^{−14})`, monotone; with the true constant 5, `l ≤ 12`). Mirror: the coordinate exchange with
renormalisation maps the support to a support, `S1 ↔ S2`, `g ↔ h`, same deviations (checked exactly on 240,000
configurations, §3), and BB to BB, so `q^{2h} | 2^{n'} ± 1`, `q^{2l−2h} ≤ 7p^g`, `k ≤ 13`. The list: from the complete
factorisations of `2^n ± 1`, `n ≤ 26` (sympy `factorint`; a different method from the author's residues and the
checker's `2^n mod p²`): squares divide only for `r = 3, 5, 7`; among `r ≡ 1 (mod 4)` only `5` (`2^{10} + 1`,
`2^{20} − 1`, exponent exactly 2). So `p = 5` **and, by the mirror, `q = 5`**: contradiction with `p ≠ q`. **Holds.**
*Simplification (new in this review, optional):* (2) mod `π` reads `c3ω^m ≡ −κ0 = ∓2`, and `ω = (σ1/σ̄1)²` is a
square mod `π`, so `±2` is a quadratic residue mod `p`, i.e. `p ≡ 1 (mod 8)` (for `p ≡ 1 (mod 4)`, `(2/p) = (−2/p)`).
No prime `≡ 1 (mod 8)` has `p² | 2^n ± 1` with `n ≤ 26`, so BB closes at `π` alone once `l ≤ 13` (which uses only
Lemma H at `π` and Lemma X(ii)). This is the same constraint as uwe-schwarz's "an exceptional edge forces
`p ≡ 1 (mod 8)`". My local search confirms it: no BB first-step instance at `p = 5, 13`; instances at `p = 17`.

**§5 (mixed-π).** Relations: on `X1, X2, S2`: R2 if `S1 = c`, R1 if `S1 = d` (unit); on `X1, X2, S1`: R3 if `S2 = b`,
R4 if `S2 = a` (`±2` on `X_ab`): checked on 1,827,904 configurations. `κ0 = ±1`: identically (my enumeration, all
`k, l ≤ 13`), and also by the note's congruence argument; with my own binomial route the sign agrees
(`κ0 = −c3·sign(ω^m)`) wherever the binomial system mod `π^{2g}` is consistent. `d = gcd(m, 2l)` divides `m` and
`2l − m`, so `d ≤ h`: **holds**. Lemma S: `π^{2g} | σ1^{2d} ∓ σ̄1^{2d} = 2Re`/`2i Im` of `σ1^{2d}`, non-zero, `< q^d`:
`p^{2g} < q^h`. With (b): `p^{2k} < 7q^{2h}`. At `σ`: the unit part of `x` mod `σ^{4l}` is `−s`, `+s z0^{2k}`,
`−s z0^g` (`ε = 1`) or `+s z0^{2k−g}` (`ε = −1`) for `X1, X2, S2` (my derivation); the unit relation containing `S1`
is on `{S1, X_ab, S2}` (checked), giving `ζ^j ≡ ±1`, `j ∈ {m', 2k − m'}`, `1 ≤ j ≤ 2k − 1`; merging into the
`U`-relation gives coefficients `{±1, ±2}` (never 0) in all 1,827,904 configurations, i.e. `ζ^{2k} ≡ ±2` or `±1/2`;
`n' = j/gcd(j, 2k) ≤ 2k − 1`; `q^{2h} ≤ 2^{n'} + 1 ≤ 4^k + 1`. `25^k < 7(4^k + 1)` only for `k = 1` (exact), and then
`n' = 1`, `q^{2h} | 1` or `3`: impossible. (With `q^{2h} ≤ 2^{2k−1} + 1` even `k = 1` fails: `25 ≥ 21`.) **Holds.**
Mixed-σ is the mirror (mixed-σ ↦ mixed-π under the exchange): **holds**.

**§6 (AA).** R1 = `{S1, S2, X_c}`, R2 = `{S1, S2, X_d}` (checked): binomials at both places, `gcd(m, 2l) ≤ h`,
`gcd(m', 2k) ≤ g` (checked), `p^{2g} < q^h`, `q^{2h} < p^g`, `p^{4g} < p^g`: **holds** (N9's Proposition A).

**Exhaustion.** `S1 ∈ {a,b}` or `{c,d}` × `S2 ∈ {a,b}` or `{c,d}`: AA 4, BB 4, mixed-π 8, mixed-σ 8 = 24 role
assignments (my enumeration). **Holds.**

**Edge cases.** `g = k` (`α = 0`, `S2 = (0, l)`, `ε = 1`): both orientations admissible, (b) empty, §5: `j = k`,
`n' = 1`; covered. `h = l` (`β = 0`): `m = l`, `d = l`, BB gives `n = 2`, `p^{2g} | 3` or `5`: impossible; covered.
`k = 1` forces `g = 1`; `l = 1` forces `h = 1`, `m = 1`: covered. `ε = ±1`: both orientations enumerated.
`S2 = (0, l)`: not duplicated by `(0, −l)` (my enumeration uses `ε = 1` only at `α = 0`). **Nothing lost.**

## 3. Independent checks (my code: `/home/claude/conductor/z34/`, no import of the author's or checker's code)

| script | what | result | time |
|---|---|---|---|
| `z34_formal.py 13` | every configuration `k, l ≤ 13` (5,483,712; signs with `s_a = 1`): patterns, relations per triple, Lemma H applicability at both places, `e1, e2, c1, c2, c3, m, κ0, κ1` per orientation, sign cross-check by binomials, `min(m, 2l−m) = h`, `d ≤ h`, BB `δ`, `M, M2` non-vanishing, §5 σ-side merged values and `j, n'`, §6 gcd bounds | no failure; max `|κ0| + |κ1| = 3`; identically-factored `M2` case 0 times | 281 s |
| `z34_numeric.py 5 13 60` | (a) Lemma X identities, `T, U ≠ 0`, sizes; my two cofactor identities for `M`, `M2` mod `π^{4k−2g}`; `R' = ∓2iB r_U`; graded valuation; `M, M2 ≠ 0` and their size bounds; mirror gives the same deviations. All 240,000 configurations `k, l ≤ 5` with **all 16 signs**, random Gaussian primes `< 400` and associates; plus 10,140 random configurations `k, l ≤ 13` (universal claims; identities to 8) | no failure; 487,680 X-identity and 292,804 H-identity tests; `π^{4k−2g} | M` on only 64 of 288,000 non-solutions | 89 s |
| `z34_local.py` | (c) **Lemma H on data where its hypotheses hold**: σ (composite allowed) constructed by a digit-by-digit `π`-adic search and lattice reduction so that `p^N | r_T`, `p^N | r_U`; then everything recomputed exactly from `(π, σ)` | no failure. `3 8 5,13,17`: 1,531,392 instances, 223,695 at full precision `4k − 2g` (208 with `g < k`, where (b) is non-trivial), 472,581 mixed first-step instances (`ω^m ≡ ±1`, Lemma S checked); `4 4 5`: 230,784; `3 6 17,41,73`: 1,003,776; BB: `2 34 17 '' 34 BB`: 13,440 first-step instances `17² | 2^68 − δ` | 131 s, 18 s, 97 s, 4.4 s |
| `z34_endgame.py` | (d) factorint list `n ≤ 26`; thresholds exact; QR remark; PARI sanity check of uwe-schwarz's two curves | no failure; list = {3, 5, 7}, `≡ 1 (mod 4)`: {5}, `≡ 1 (mod 8)`: none; `l ≤ 13` (7), `l ≤ 12` (5); `k = 1` only | 0.5 s |

(b) Fake data / mutations, all caught: `z34_numeric.py … k1` (κ1 sign flipped in `M`): I1, I2 fail 20,783 times;
`… e2`: I2 fails; `… m` (m+1): I1 and the size bound fail; `z34_local.py 3 6 5 k1|e2|m`: the graded test (G) fails
7,562 / 7,562 / 136,499 times; `z34_formal.py` with R3's coefficient `−2 → +2`: 3 claims fail. Honest limit: a
sign flip of `κ1` alone is *not* caught by `z34_formal.py` (it checks `|κ1|` and non-vanishing only); it is caught
by the identity and local tests. Two bugs of my own test construction were found and fixed on the way (a unit `σ`
gave exact "solutions" — excluded `N(σ) = 1`; `ω` must be taken from the actual `σ`, not the search residue);
neither concerned the note.
Not done: a local-solution test of the σ-side of §5 (only formal); Lemma H(b) in BB with `g < k` on hypothesis-
satisfying data (none found: BB needs `p ≡ 1 (mod 8)` and `p² | 2^n ± 1`, so `p = 17`, `l = 34`; there, for `k = 2`,
`g = 1`, the search reached precision 3 of the 6 needed). BB is covered by the identity tests only.

## 4. The author's scripts

Read all three. Rerun from the repository root with `nice -n 10 python3 -I -B` (nothing written to int15): all
`# matches`, output byte-identical to the stored `.txt`. Mutations (copies in `z34/mut/`): `lemma_h_check.py` with
`e2 → −e2` in (1): `False`, `# DIFFERS`; with `C = 70`: `l ≤ 23`, `# DIFFERS`; `check_endgame.py` with `n ≤ 68`:
assertion error (17 enters); `check_x_h.py` (at `KC, KI = 3, 3`) with `κ1 = −c1e2` in `h_common.py`: 10,368 identity
failures, `# DIFFERS`; with R3's `−2 → −1`: coefficient and pattern claims fail, `# DIFFERS`. Remarks:
`lemma_h_check.py` (1) tests only the trivial congruence (1), not `M, M2` (as the checker says); its (3) message says
"n ≤ 2 … at most 5" where the note now says `n' = 1`, `≤ 3` (cosmetic); `check_endgame.py` (3) uses
`gcd(h, 2l)` for `gcd(m, 2l)` — equal, since `m ∈ {h, 2l − h}`.

## 5. Prior art: comparison with uwe-schwarz/magic-squares-of-squares

Cloned to `/home/claude/untrusted/z34/repo` (nothing run); the whole `research/prime-support/` archive is one commit,
20 Aug 2026. Read `two-block-exponent-one.md` in full and `block-balance.md` §1–§9.
- **Shared:** the Gaussian encoding and the "one exceptional offset per prime" structure (= N9's support: their
  `p`-exception is our `S2`, the `q`-exception our `S1`, "corner"/"edge" = role in `{a,b}`/`{c,d}`, so AA, mixed, BB
  are their corner/corner, corner/edge, edge/edge); **Lemma X** (their block-balance §7: `H = π̄^{4k} n`,
  `n ∈ ℤ∖{0}`, with the size bounds (6)–(8); two-block (10), (17), (34)); an analogue of N9's Lemma S (block-balance
  §9 (18)–(19): `p^{2h} | U`, `p^{2h} < √2 M`).
- **Different:** they exclude balanced exceptions first (Fermat's `X² + Y⁴ = Z⁴`, a quartic via `Y² = z(z−1)(z+7)`),
  then use a dominant-block analysis with mod-8 and Legendre conditions to force edge/edge, then **couple the two
  edge identities as norm equations (archimedean)**, eliminate to `y² = t⁴ − 10t² + 1`, and close it by a 2-isogeny
  descent on `y² = x³ − x² − 2x` (rank 0, torsion of order 4), after a mod-16 step giving `|ν| ∈ {1, 3}`. T2 instead
  works **π-adically**: Lemma H (the relation holds to precision `π^{4k−2g}`), N9's FS2 (`p^{2g} | 2^n ± 1`) and a
  finite table `n ≤ 26`; no elliptic curve, no descent, no mod-8 input. Sanity check only (PARI, my code): both of
  their curves have `ellrank` `[0, 0]` and torsion of order 4 (conductors 96 and 56), as they state. I did not
  review their proof.
- **Coverage:** the same statement (no primitive square with centre root `p^k q^l`, all `k, l`); neither covers more
  of it. Theirs adds structural by-products (e.g. edge exceptions only for `p ≡ 1 (mod 8)`, `p ≡ 1 (mod 24)` in a
  branch); ours yields the bounds `p^{2k−2g} ≤ 5q^h`, `l, k ≤ 12` in BB, which theirs does not state. Their repository
  also treats three blocks (`pqr` excluded, `p²qr` reduced), outside T2. T2 is therefore **not new as a statement**
  (claimed there earlier, unrefereed); per the conductor's note, Voronsbekher (Zenodo, 13 Aug 2026) covers the
  semiprime centre `pq`, i.e. T2 with `k = l = 1` (not read by me).

## 6. Verdicts

| claim | verdict |
|---|---|
| N9 §1.1–§1.4 (support), as used | holds (z33; my re-derivation agrees) |
| Lemma X (i), (ii), `D ≠ 0`, `λ, μ ∈ ℤ∖{0}`, sizes | holds (not new: block-balance.md §7) |
| Lemma H (1), (2), `κ0 ≠ 0`, (a) | holds |
| Lemma H (b), `M`, `M2`, bounds, non-vanishing | holds in the situations of §4–§5; **holds with a gap as stated** (both corner coefficients `±2` not covered; fix R5) |
| Normalisation "(conjugate everything)", "the appropriate one" | holds with wording fixes (R6, R7) |
| §4 BB (`l, k ≤ 13`, `n ≤ 26`, list `{5}`, `p = q = 5`) | holds |
| §5 mixed, §6 AA, exhaustion, edge cases | holds |
| **Theorem T2** | **holds** (given N9 §1.1–§1.4) |
| Corollary (≥ 3 primes `≡ 1 (mod 4)`) | holds; wording for non-primitive squares (R3) |
| "What is new here: Lemma X …" (§0) | **fails** as a novelty statement (prior art above) |
| §7 prior-art paragraph | incomplete (R9) |

**Tier:** C ("experiment with a written proof", not counted), scoped "nine squares, two primes, all exponents";
the computational steps are exact and were re-run by this review by a different method. It supersedes Theorem 124's
bound for nine squares (Theorem 124 stays as an independent computational check for `k, l ≤ 124`). No "first" claim:
the statement was claimed earlier by uwe-schwarz (different method, unrefereed). The census does not change.

## 7. Exact replacement text (NINE_TWO_PRIMES_ALL.md, line numbers of revision 2)

- **R1 (line 3):** `Written by an AI model, not read by a person. Tier C (written proof; reviewed by a separate AI agent, z34: holds). Derived by the research session on 28 November 2026.`
- **R2 (lines 7–9):** `It builds on agent N9's `nine_two_primes/NINE_TWO_PRIMES.md` (set-up and support, §1.1 to §1.4 there; reviewed by z33: holds); everything else used from N9 (Proposition A, Lemma S, Proposition FS2) is re-proved here in the form needed, so that the dependence is on N9's §1 only.`
- **R3 (line 19, after the semicolon):** `; hence for every 3×3 magic square of nine distinct squares, with or without a common factor, at least three distinct primes ≡ 1 (mod 4) divide the centre root.**`
- **R4 (line 21, first sentence):** `New relative to N9: Lemma X (the two relations are *exact* identities `T = λ·π̄^{4k}`, `U = μ·σ^{4l}` with integers `λ, μ`; the same identity, with the same size bound, is in uwe-schwarz/magic-squares-of-squares, `research/prime-support/block-balance.md` §7, 20 Aug 2026) and Lemma H (the relation at `π` holds to precision `π^{4k−2g}`, not only `π^{2g}`, which gives `p^{2k−2g} ≤ 7q^h`; the true constant is 5).`
- **R5 (line 73–74, second hypothesis):** `- a relation on `X1, X2, S1` with coefficient `±1` on `S1`, coefficients in `{±1, ±2}` on `X1, X2`, at most one of them `±2` (as for R1 to R4) (so Lemma X(i) applies: `T = λπ̄^{4k}`).`
- **R6 (lines 79–80):** `*Proof.* `U` has three monomials: `±π^{4k}`, `±π̄^{4k}` and `±π^{2(k±α)} π̄^{2(k∓α)}`. Replacing `U = μσ^{4l}` by `Ū = μσ̄^{4l}` if necessary (equivalently: exchanging `π` and `π̄` while keeping `σ`, which replaces `ε, β` by `−ε, −β` and exchanges the names `X1, X2`; conjugating all the data would change nothing), the third is `e2·π^{2(k+α)} π̄^{2(k−α)}`, of `π`-valuation `4k − 2g`;`
- **R7 (lines 87–88):** `` `T̄ = λπ^{4k} ≡ 0 (mod π^{4k})`; dividing `T̄` by `σ̄1^{4l}` (in both orientations) gives a trinomial ``
- **R8 (optional, after line 124):** `Remark (review z34). (2) modulo `π` gives `c3ω^m ≡ −κ0 = ∓2`, and `ω = (σ1/σ̄1)²` is a square modulo `π`; so `±2` is a square modulo `p`, i.e. `p ≡ 1 (mod 8)`. No prime `≡ 1 (mod 8)` has `p² | 2^n ± 1` with `n ≤ 26`, so pattern BB is already closed at `π` once `l ≤ 13`; the mirror is not needed.`
- **R9 (lines 174–175):** `- Prior art: github.com/uwe-schwarz/magic-squares-of-squares (AI-generated, unrefereed; `research/prime-support/`, 20 Aug 2026) claims this theorem (`two-block-exponent-one.md`: the two edge relations coupled as norm equations, a genus-one curve, a 2-isogeny descent; a different method) and contains Lemma X (`block-balance.md` §7); V. Voronsbekher (Zenodo, doi:10.5281/zenodo.21910218, 13 Aug 2026) excludes centres `p^k` and `pq` for magic hourglasses; MathPages kmath417 states "more than two primes" with an outline that covers at most four representations of the centre. No claim of priority is made.`
- **R10 (line 26):** `Status: a written proof; reviewed by a separate AI agent (z34: holds; statement and wording fixes applied); not read by a person.`

Suggested LEDGER tier C row (new row after Theorem 124): `**Theorem T2 (nine squares, two primes, all exponents): for all k, l ≥ 1 no 3×3 magic square of nine distinct squares with coprime entries has centre (p^k q^l)², p ≠ q primes ≡ 1 (mod 4); with Lemma R1 (Lean), at least three distinct primes ≡ 1 (mod 4) divide the centre root of every 3×3 magic square of nine distinct squares** (run 15; not released; research round 9; reviewed by a separate AI agent, z34: holds, statement and wording fixes; tier C, scoped to nine squares; the seven-square two-prime case stays open). Prior art: claimed earlier (20 Aug 2026) by uwe-schwarz/magic-squares-of-squares with a different method (descent on a genus-one curve), unrefereed; its Lemma X is in that repository too; no claim that it is new. What must be trusted: the written proof and N9 §1.1–§1.4 (read by AI agents only); the finite list of p ≡ 1 (mod 4) with p² | 2^n ± 1, n ≤ 26 (three exact scripts by two methods). | experiments/research-pairing/nine_two_primes_all/, nine_two_primes_check/; reviews/review_z34.md | lemma_h_check.py, check_endgame.py, check_x_h.py; z34's scripts (below)`

## 8. CI lines (times on this container, one core, `nice -n 10`)

Existing (from the repository root):
```
python3 -I experiments/research-pairing/nine_two_primes_all/lemma_h_check.py     # 0.14 s, ends "# matches"
python3 -I experiments/research-pairing/nine_two_primes_check/check_endgame.py   # 0.31 s, "# matches"
python3 -I experiments/research-pairing/nine_two_primes_check/check_x_h.py       # 25.7 s, "# matches"
```
Mine, if copied to `experiments/referee_z34/` (six files: `z34_gauss.py`, `z34_formal.py`, `z34_formal_lib.py`,
`z34_numeric.py`, `z34_local.py`, `z34_endgame.py`; exit status 0 = pass):
```
python3 -I experiments/referee_z34/z34_formal.py 6                    # 11.8 s  "# z34 formal: OK"
python3 -I experiments/referee_z34/z34_numeric.py 4 8 30              # 30.9 s  "# z34 numeric: OK"
python3 -I experiments/referee_z34/z34_local.py 2 4 5,13,17           # 12.2 s  "# z34 local: OK"
python3 -I experiments/referee_z34/z34_local.py 2 34 17 '' 34 BB      #  4.8 s  "# z34 local: OK"
python3 -I experiments/referee_z34/z34_endgame.py                     #  0.5 s  (sympy, cypari2)
! python3 -I experiments/referee_z34/z34_numeric.py 2 2 5 k1          #  ~2 s   negative control: must exit 1
! python3 -I experiments/referee_z34/z34_local.py 2 3 5 k1            #  ~2 s   negative control: must exit 1
```
Full runs recorded here: `z34_formal.py 13` 281 s; `z34_numeric.py 5 13 60` 89 s; `z34_local.py 3 8 5,13,17` 131 s,
`4 4 5` 18 s, `3 6 17,41,73` 97 s. Outputs: `z34/*.txt`.

## Final
Written by an AI model (z34), not read by a person. T2 holds (tier C), no error affecting a conclusion; one
statement gap in Lemma H (scope of the corner coefficients), two wording slips in the normalisation, the novelty
sentence and the prior-art paragraph must change (uwe-schwarz has Lemma X and claims T2 earlier, different method).
Sat Nov 28 19:40:20 UTC 2026
