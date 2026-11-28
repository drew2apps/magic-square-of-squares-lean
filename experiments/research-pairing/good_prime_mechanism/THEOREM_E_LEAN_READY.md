# Theorem E in Lean-ready form: integers, divisibility, valuations, Legendre symbols

Written by an AI model, not read by a person. Nothing here is in Lean. Reviewed by z29 (run 14,
`reviews/review_z29.md`): the lemmas hold (tier C, a written proof read by one AI reviewer); the case `u = 0` is added
in §3.
Source: Theorem E of round 7 (`pairing_conjecture/PAIRING_CONJECTURE.md`, C2), whose proof works in `ℚ_p ⊗ ℚ(i)`.
**New here:** the statement and every lemma are rewritten over `ℤ` (no Gaussian integers, no `p`-adic numbers, no
tuples), with proofs written out; these `ℤ`-proofs are mine and are tested only as listed in §5. Decision procedure
and tests: `theorem_e.py`.

## 1. Definitions

Throughout `m > n > 0` are coprime integers.

- `H2(m, n)`: `4 | mn`, or (`m`, `n` odd and `m ≡ ±n (mod 8)`).
- `P₃(m, n)`: the primes `p | mn` with `p ≡ ±3 (mod 8)` and `v_p(mn)` odd. `P₁(m, n)`: the primes `p | mn` with
  `p ≡ ±1 (mod 8)`.
- `base(m, n) = ε·∏_{p ∈ P₃} p`, with `ε = 2` if `mn` is even and `v₂(mn)` is even, `ε = 1` otherwise.
- `Q(m, n)`: the primes `q ≡ 1 (mod 4)` dividing `(m² − n²)(m² + n²)`.
- `Cand(m, n)` (a finite set of positive squarefree integers; empty if `H2` fails):

      Cand(m, n) = { δ = base·∏_{p ∈ T} p :  T ⊆ P₁,
                     (a) if mn is odd then δ ≡ ±1 (mod 8),
                     (b) for every q ∈ Q:  legendreSym q δ = 1 }.

- `partner(m, n) = (m + n, m − n)` if `mn` is even, `((m + n)/2, (m − n)/2)` if `mn` is odd (coprime, `M > N > 0`).
- For integers `u, v`: `F0 = m²v² + n²u²`, `F8 = n²v² + m²u²`, `L = (m+n)²(u−v)² + (m−n)²(u+v)²`,
  `U = (m−n)²(u−v)² + (m+n)²(u+v)²`.

## 2. Statement

**Theorem E (integer form).** Let `m > n > 0` be coprime, `u, v` coprime integers with `v ≥ 0`, and `f0, f8, l, r`
positive integers with `f0² = F0`, `f8² = F8`, `l² = L`, `r² = U`. Put

    X0 = f0 + m·v,    X8 = f8 + n·v,    N = m·n·X0·X8      (all positive).

Then `H2(m, n)` holds and there are `δ ∈ Cand(m, n)` and a positive integer `k` with `N = δ·k²`.

**Corollary E′.** If `Cand(m, n) = ∅` or `Cand(partner(m, n)) = ∅`, there are no coprime integers `u, v` with
`F0, F8, L, U` all squares. (No non-degeneracy condition is needed: `(u, v) ≠ (0, 0)` makes the four forms positive,
and `v ≥ 0` is arranged by `(u, v) ↦ (−u, −v)`. At the degenerate ratios `Cand` is non-empty, as it must be.)

Link with round 7: `2X0·(mv + i·nu) = (X0 + i·nu)²` and `2X8·(nv − i·mu) = (X8 − i·mu)²` in `ℤ[i]`, so `2X0`, `2X8` are
the classes `d0`, `d8` and `sqf(N) = δ08`. Tested: `2·X0·X8·(g + w)` is a square at 3,533 of 3,533 points, 3,303 of
them on the axes (`g`, `w` of Lemma C1 there).

*Scope.* This is Theorem E for integer solutions. Round 7's Theorem E also covers tuples that are only locally
soluble at every prime (residual tuples); the proofs below do not give that, and T2 tests that local form. For
integer solutions the two conclusions agree (`d0 = sqf(2X0)`, `d8 = sqf(2X8)` by the identities below), Cand is the
same set, H2 is derived here (L0) instead of assumed, and `U` is used only for the partner (L8). Corollary E′ is
round 7's corollary.

## 3. Lemmas (each with its exact hypotheses)

Notation: `Y0 = f0 − mv`, `Y8 = f8 − nv`, so `X0·Y0 = n²u²`, `X8·Y8 = m²u²`, `X0 − Y0 = 2mv`, `X8 − Y8 = 2nv`.

*Convention.* If `u = 0` then `v = 1`, `f0 = m`, `f8 = n`, `X0 = 2m`, `X8 = 2n`, `N = (2mn)²`, `δ = 1`, and every lemma
below holds trivially (for L7: then `L = 2(m² + n²)` is a square, so every odd prime of `mn` is `≡ ±1 (mod 8)` by L3
and `1 ∈ Cand`). From here on `u ≠ 0`, so `Y0, Y8 ≠ 0` (review z29).

### About an odd prime (valuations and residues only)

**L1.** Hyp.: `f0² = F0`, `gcd(u, v) = 1`, `p` an odd prime, `p ∤ mn`. Then `v_p(X0)` is even. Same for `X8` with `f8`.
*Proof.* If `v_p(X0)` is odd then, as `v_p(X0) + v_p(Y0) = 2v_p(nu)`, also `p | Y0`; so `p | 2mv` and `p | 2f0`, hence
`p | v` and `p | f0`, hence `p | n²u²`, hence `p | u`. Contradiction. ∎

**L2.** Hyp.: `f0² = F0`, `f8² = F8`, `p` an odd prime, `p | mn`, `p ∤ uv`. Then `v_p(X0)` and `v_p(X8)` are even.
*Proof.* Say `p | m` (so `p ∤ n`). `X0·Y0 = n²u²` is a unit at `p`: `v_p(X0) = 0`. If `v_p(X8)` is odd then `p | Y8`
(as `v_p(X8) + v_p(Y8) = 2v_p(mu)`), so `p | 2nv`: contradiction. The case `p | n` is symmetric. ∎

**L3.** Hyp.: `l² = L`, `gcd(u, v) = 1`, `p` an odd prime, `p | mn`, `p | uv`. Then 2 is a square modulo `p`, so
`p ≡ ±1 (mod 8)`. *Proof.* Say `p | m`, `p | u`: `L ≡ n²v² + n²v² = 2n²v² (mod p)`, a unit. The other three cases
are the same. ∎ (Second supplementary law.)

**L6.** Hyp.: `f0² = F0`, `f8² = F8`, `gcd(u, v) = 1`, `q ≡ 1 (mod 4)` prime, `q | (m − n)(m + n)(m² + n²)`.
Then `v_q(N)` is even and `N/q^{v_q(N)}` is a non-zero square modulo `q`.
*Proof.* `q ∤ 2mn`. Evenness is L1. Fix `ι` with `ι² ≡ −1 (mod q)`. The identity

    (X0 + s·ι·nu)² = 2·X0·(mv + s·ι·nu) + (ι² + 1)·n²u²        (s = ±1; `ring` after f0² = F0)

and its analogue `(X8 − s·ι·mu)² = 2·X8·(nv − s·ι·mu) + (ι² + 1)·m²u²` give, modulo `q`:
(α) if `q ∤ u`: `X0` is a unit (`X0Y0 = n²u²`) and `X0 ≡ 2(mv + sιnu)·□` for each sign `s` with `mv + sιnu ≢ 0`;
(β) if `q | u` (then `q ∤ v`): `f0 ≡ ±mv (mod q^{2v_q(u)})`; either `X0 ≡ 2mv` is a unit, or `Y0 ≡ −2mv` is a unit and
`X0 = n²u²/Y0` has unit part `≡ −2mv·□ ≡ 2mv·□` (`−1` is a square). In both cases the unit part of `X0` is
`2(mv + sιnu)·□` for every `s` (the bracket is `≡ mv`). The same for `X8` with `nv − sιmu`.
So, up to squares modulo `q`, `N ≡ mn·(mv + sιnu)(nv − s′ιmu)` for any signs with both brackets non-zero:
- `q | m − n`: take `s′ = −s`: `m²·m(v + sιu)·m(v + sιu)`, a square; one of `v ± ιu` is non-zero.
- `q | m + n`: `s′ = −s`: `(−m²)·m(v − sιu)·(−m)(v − sιu)`, a square.
- `q | m² + n²`, `m ≡ ειn`: `s′ = s`: `ειn²·ιn(εv + su)·n(v + sεu) = ε²ι²n⁴(v + sεu)² = −(n²(v + sεu))²`, a square
  because `q ≡ 1 (mod 4)`; one of `v ± u` is non-zero. ∎

### About the prime 2

**L0 (parities; gives H2).** Hyp.: all four squares, `gcd(u, v) = 1`.
(i) If `mn` is even: `u, v` are odd (otherwise `L ≡ 2 (mod 4)`), and `4 | mn` (if `m` is even, `F0 ≡ m² + 1 (mod 8)`
forces `4 | m`; if `n` is even use `F8`).
(ii) If `mn` is odd: exactly one of `u, v` is even and it is divisible by 4 (`u, v` odd gives `F0 ≡ 2 (mod 8)`; `u`
even gives `F0 ≡ 1 + u² (mod 8)`; `v` even: `F8`). And `m ≡ ±n (mod 8)`: `L/4 = M²(u−v)² + N²(u+v)²` with
`(M, N) = ((m+n)/2, (m−n)/2)` of opposite parity and `u ± v` odd is `≡ 1 (mod 8)` only if `4 | MN`.

**L4.** Hyp.: `f0² = F0`, `f8² = F8`, `mn` even, `u, v` odd. Then `4 | mn` and `v₂(X0) + v₂(X8)` is odd; so
`v₂(N) ≡ v₂(mn) + 1 (mod 2)`.
*Proof.* Say `m` even (`4 | m` as in L0). `f0` is odd and `mv` even: `X0` is odd. `f8` and `nv` are odd, `X8·Y8 = m²u²`,
`X8 − Y8 = 2nv ≡ 2 (mod 4)`: exactly one of `X8, Y8` is `≡ 2 (mod 4)`, so `{v₂(X8), v₂(Y8)} = {1, 2v₂(m) − 1}`: odd.
`n` even: symmetric (`X8` odd, `v₂(X0)` odd). ∎

**L5.** Hyp.: `f0² = F0`, `f8² = F8`, `gcd(u, v) = 1`, `mn` odd. Then `v₂(N)` is even and `N/2^{v₂(N)} ≡ ±1 (mod 8)`.
*Proof.* By L0(ii) (which uses only `F0`, `F8`) one of `u, v` is `≡ 0 (mod 4)`, the other odd.
*`u` even, `s = v₂(u) ≥ 2`.* `X0, Y0` are even, `X0 − Y0 = 2mv ≡ 2 (mod 4)`, `X0Y0 = n²u²`: `{v₂(X0), v₂(Y0)} = {1, 2s − 1}`.
Write `X0 = 2^a x`, `Y0 = 2^b y`, `x, y` odd; `xy` is an odd square, so `y ≡ x (mod 8)`. From `2mv = 2^a x − 2^b y`:
if `a = 1`, `x(1 − 2^{2s−2}) ≡ mv (mod 8)`; if `a = 2s − 1`, `x(1 − 2^{2s−2}) ≡ −mv (mod 8)`. So `x ≡ ±κ·mv` with
`κ = 1` (`s ≥ 3`) or `κ = 5` (`s = 2`), `κ² ≡ 1`. The same for `X8 = 2^{a′} x′`: `x′ ≡ ±κ·nv`, same `κ`. Hence
`v₂(N) = a + a′` is even and `mn·x·x′ ≡ ±(mn)²v² ≡ ±1 (mod 8)`.
*`v` even, `4 | v`.* `X0`, `X8` are odd. `f0² ≡ n²u² (mod 16)` gives `f0 ≡ ±nu (mod 8)`; likewise `f8 ≡ ±mu (mod 8)`; and
`mv ≡ nv ≡ 4c (mod 8)`. So `X0·X8 ≡ (±nu + 4c)(±mu + 4c) ≡ ±mn·u² + 4c·u(±n ± m) ≡ ±mn (mod 8)` (`±n ± m` is even),
and `N ≡ ±1 (mod 8)`. ∎

### Assembly and the partner

**L7 (assembly).** From L0 to L6: `v_p(N)` is odd only for `p | 2mn` (L1); for `p ∈` "primes `≡ ±3 (mod 8)` of `mn`",
`p ∤ uv` by L3, so `v_p(N) ≡ v_p(mn)` by L2; at 2, L4 or L5. Hence `N = δ·k²` with
`δ = base·∏_{p ∈ T} p`, `T = {p ∈ P₁ : v_p(N) odd}`. (a): for `mn` odd, `δ ≡ N/2^{v₂(N)} ≡ ±1 (mod 8)` because odd
squares are `≡ 1`. (b): for `q ∈ Q`, `q ∤ δ` and `δ ≡ (N/q^{v_q(N)})·□`, a square by L6. ∎

**L8 (partner).** With `(M, N₁) = (m + n, m − n)` and `(u′, v′) = (u + v, u − v)`: `F0(M, N₁; u′, v′) = L`,
`F8(…) = U`, `L(…) = 16·F0`, `U(…) = 16·F8` (four `ring` identities). The forms are homogeneous of degree 2 in
`(M, N₁)` and in `(u′, v′)`, so dividing `(M, N₁)` by 2 (when `mn` is odd) and `(u′, v′)` by `gcd(u′, v′) ∈ {1, 2}`,
and changing the sign of both `u′, v′` if `v′ < 0`, gives a solution for `partner(m, n)`. Corollary E′ follows from
Theorem E applied to both ratios. ∎

## 4. What would be awkward in Lean / Mathlib (names of Mathlib lemmas are from memory and must be checked)

Review z29 found every fact needed in Mathlib (checkout 0df444a, August 2026): `ZMod.exists_sq_eq_two_iff`,
`ZMod.exists_sq_eq_neg_one_iff`, `legendreSym.eq_one_iff`, `legendreSym.mul`, `ZMod.euler_criterion`,
`padicValNat.mul`, `padicValInt.mul`, `Nat.exists_eq_pow_mul_and_not_dvd`, `Nat.exists_eq_two_pow_mul_odd`,
`Int.sq_mod_four_eq_one_of_odd`, `Nat.sq_mul_squarefree_of_pos`. Still missing for a blueprint: each lemma restated
with Lean types and explicit decompositions in place of "unit part", and the WLOG steps as separate lemmas.

1. **Squarefree part.** There is no convenient `sqf` function; state the conclusion as `∃ δ ∈ Cand m n, ∃ k, N = δ * k^2`
   (as above) and never define `δ08`.
2. **`Cand` as a `Finset`.** `Nat.primeFactors`, a powerset image and a decidable filter with `legendreSym`. For a
   concrete ratio, `decide` through `Nat.primeFactors` is slow in the kernel: supply the factorisations of `mn` and
   of `(m² − n²)(m² + n²)` as certificate data, as the repository does elsewhere.
3. **Unit parts.** L5 and L6 speak of `N/2^{v₂(N)} mod 8` and `N/q^{v_q(N)} mod q`. Mixing `padicValNat` with residues
   is clumsy; better to carry explicit decompositions (`X0 = 2^a * x`, `x` odd; `N = q^(2j) * t`, `q ∤ t`).
4. **L5 is the hardest elementary step**: a congruence modulo `2^{a+3}` with `a` unknown, the split `s = 2` / `s ≥ 3`,
   and four sign cases. No single `decide` over `ZMod 8` does it, because of the division by `2^a`.
5. **L6, case (β)** (`q | u`): the unit part of `X0 = n²u²/Y0`; again a decomposition lemma, not a residue computation.
   Case (α) is a `linear_combination` in `ZMod q` once `ι` exists (`ZMod.exists_sq_eq_neg_one_iff`).
6. **"Exactly one of `X, Y` is `≡ 2 (mod 4)`, so the valuations are `{1, 2e − 1}`"** (L4, L5): `omega` does not see
   valuations; needs `padicValNat.mul` and a small lemma.
7. **WLOG steps**: the sign of `(u, v)`, `p | m` versus `p | n`, `u` even versus `v` even, and in L8 the two
   divisions by 2 with coprimality of the results.
8. `IsSquare` over `ℤ` versus positive roots in `ℕ`; positivity of `X0`, `X8`.
9. Second supplementary law in L3 (`ZMod.exists_sq_eq_two_iff`).

Not needed at all: `ℚ(i)`, unique factorisation in `ℤ[i]`, `ℤ_p`, Hensel's lemma, Hilbert symbols, elliptic curves.
(The round-7 proof needs `ℚ_p ⊗ ℚ(i)` and Hensel at 2; the route above avoids both.)

## 5. Decision procedure and tests (`theorem_e.py`; computed)

`cand(m, n)`: trial division, Euler's criterion; no PARI. Tests (all `# matches`):

- **T1** (`theorem_e_t1.txt`; `m ≤ 60`, `|u| ≤ 60`, `0 ≤ v ≤ 60`): 3,533 points with `F0`, `F8` squares, of which
  3,303 are the axis points `u = 0` (1,101) and `v = 0` (2,202), where every lemma is immediate; 230 have `uv ≠ 0`
  (L5: 60 of its 1,152 cases). L1 (as E-i):
  162 cases; L6: 8,664 cases; L2: 418; L4: 82; L5: 1,152. Points with `F0, F8, L` squares: 43, all with `U` a square
  too and all at degenerate ratios; there E-ii (44 cases), E-iii (43) and `sqf(N) ∈ Cand` (43) hold. So L3, L7 and
  the full statement are tested on degenerate ratios only at this level.
- **T2a** (`theorem_e_t2a.txt`): every coprime ratio `m ≤ 150` (6,857; 3,414 with H2), against the repository's
  residual-tuple code (`referee_z16/z16_five.residual`, four forms, every bad prime). `Cand` is empty on a side at
  2,164 H2 ratios; 116 ratios have a residual tuple (44 of them degenerate), 362 tuples; all 362 have
  `sqf(mn·d0·d8) ∈ Cand(m, n)` and `sqf(MN·dL·dU) ∈ Cand(partner)`; no ratio outside H2 or with an empty `Cand` has a
  residual tuple.
- **T2b** (`theorem_e_t2b.txt`): the 548 non-degenerate tier-A passers `m ≤ 2000`: `Cand` empty on a side at 283;
  9 ratios with residual tuples, 50 tuples, 50 of 50 in `Cand` on both sides.

T2 tests the conclusion on local objects (residual tuples), which is stronger than the theorem needs; it does not
test the `ℤ`-proofs of §3 step by step. Review z29 tested L1, L2, L4, L5, L6 on 5,688 points with `F0`, `F8` squares
and `uv ≠ 0`, `t ≠ ±1`, built from pairs of Pythagorean ratios (L5 on 1,172, 363 with `v₂(u) = 2`): no failure
(`experiments/referee_z29/gen_f0f8.py`).

## 6. Not done

- No Lean. The proofs of L4, L5, L6 over `ℤ` are new here; reviewed by z29 (run 14), not by a person.
- Theorem G (the radical of `Θ`) is not rewritten; it needs the pairing formula and is not elementary.
- T1's box is small; no point with `F0, F8, L` squares at a non-degenerate ratio was available to test L3 and L7.
