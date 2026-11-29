# Seven squares, centre root `p^k q^l`: the far-fetched routes

Written by an AI model, not read by a person. Theorem HgCyc, Corollary HgCyc1, Lemmas HgT and HgQ4: tier C (written proofs; reviewed by a separate hostile AI
agent, z38, run 15: hold); counts tier D (reproduced exactly by z38); route 2 computed (PARI), no closure rests
on it. Derived by sub-agent `ff` on 28 November 2026 (round 11). Names changed after review z38 (old names in
parentheses): Theorem HgCyc (C), Corollary HgCyc1 (C1), Lemmas HgT (T), HgQ4 (Q); round 10's Lemmas HgA (A), HgB (B),
Theorems HgSide (M), Hg41 (P4), Hgl1 (L1); the scripts keep the old names. "Proved" = written out below step by step, with the dependencies named and the computational steps
done by the exact scripts of this folder. "Computed (PARI)" = output of PARI through cypari2. "Tested" = an
experiment, with its count. "By citation" = a published theorem that was not checked here. No priority is
claimed for anything; no prior-art search was made in this round beyond `PRIOR_ART_7.md` of round 10.

**The two-prime theorem for seven squares is still not proved.** Starting point: the 153 residual supports of
round 10 for `k, l ≤ 6` (`input_residual_k6_l6.txt` minus the two closed by Theorem Hg41): 53 interior, 46 side, 54
of shape 2b. Notation of `SEVEN_TWO_PRIMES.md` (round 10); here a side family is written `(K, AL, e₁, e₃)`,
`X` is a Gaussian prime above the prime `p` that carries three different exponents, `Y` above the other prime
`q`, `L` the exponent of `q`, `g = K − AL`, and

    U(X) = e₁X^{4K} + X̄^{4K} + e₃X^{2(K+AL)}X̄^{2g} = μ·Y^{4L},   μ ∈ ℤ,   P(z) = e₁z^{2K} + e₃z^{K+AL} + 1 = U/X̄^{4K},  z = (X/X̄)².     (X)

(`lslib.side_normal_form` re-derives this normal form and verifies the formal identity
`T₆ = ±(Ȳ^{4L}U − Y^{4L}Ū)` for each of the 178 open side sign patterns of the three round-10 lists.)

## 0. Counts (per distinct support, of the 153)

| route | removed, complete argument | removed by citation | remark |
|---|---|---|---|
| 1. trinomials, cyclotomic factors, primitive divisors | **22** (Theorem HgCyc; all side) | 0 | BHV, Mann, Ljunggren proper: 0 |
| 2. descent on the first open cases | 0 | 0 | curves written, Jacobians simple (computed (PARI)), no rank |
| 3. higher-order congruences (2b) | 0 | 0 | the single-prime congruences are exhausted (§3) |
| 4. modular method / ternary equations | 0 | 0 | one sub-case by citation, no whole support |
| 5. conditional | 0 | 0 | one heuristic paragraph only |

**Remaining: 131 = 53 interior + 24 side + 54 of shape 2b.** The 24 side supports are exactly the families
`(5, 4, +1, ±1)` and `(6, 5, +1, ±1)` (12 σ-side, 12 π-side), now with `μ = ±3` exactly (Lemma HgT).

## 1. Route 1: trinomials, cyclotomic factors, primitive divisors

### 1.1 Theorem HgCyc (proved): a cyclotomic factor makes `q^{2L}` too small

Let `G ∈ ℤ[z]` be a monic common divisor of `P` and `P*(z) = z^{2K}P(1/z)` of degree `d ≥ 1` (for instance the gcd),
`Q = P/G ∈ ℤ[z]`, and `L₁` the sum of the absolute values of the coefficients of `Q`.

**Theorem HgCyc.** If (X) holds with primes `p ≠ q`, both `≡ 1 (mod 4)`, then `q^{2L} ≤ L₁·p^{2K−d}` and

    e₁ = +1:  p^{8g+d−2K} ≤ 4L₁;        e₁ = −1:  p^{4g+d−2K} ≤ 2L₁.

*Proof.* (i) The roots of `G` are common roots of `P` and `P*`, hence roots of unity (round 10, proof of Theorem
HgSide(d): `ζ^{2AL} = ∓1`), different from `±1` because `P(±1)` is odd. As `G ∈ ℤ[z]` and its roots lie on the unit circle, they come in pairs `ζ, ζ̄ = 1/ζ`, so `d` is even
and `z^dG(1/z) = G(z)`. Hence `N_c := X̄^{2d}G(z) ∈ ℤ[i]` equals its conjugate `X^{2d}G(1/z)`: `N_c ∈ ℤ`. `N_c ≠ 0`
because `z` is not a root of unity. (ii) `U = N_c·U'` with `U' = X̄^{2(2K−d)}Q(z) ∈ ℤ[i]`, a sum of monomials of
absolute value `p^{2K−d}`: `|U'| ≤ L₁p^{2K−d}`. (iii) `N_c | μ`: a prime power `ℓ^a ∥ N_c` divides `μY^{4L}`; if `ℓ ≠ q`
it divides `μ` (`Y^{4L}` is prime to `ℓ`); if `ℓ = q` then `Ȳ^a | μY^{4L}`, so `Ȳ^a | μ` and `q^a | μ`. So
`q^{2L} = |U|/|μ| ≤ |U|/|N_c| = |U'|`. (iv) `p ∤ μ` because `U ≡ X̄^{4K} (mod X)`. For `e₁ = +1`:
`Im U = e₃p^{2g}·Im(X^{4AL})` (the first two terms are conjugate), so `p^{2g} | Im(Y^{4L}) = 4AB(A − B)(A + B)` with
`Y^L = A + Bi`; the four factors are non-zero and pairwise coprime up to powers of 2, so `p^{2g} ≤ |A| + |B| ≤ √2·q^{L/2}`,
i.e. `p^{8g} ≤ 4q^{2L}`. For `e₁ = −1`: `Re U = e₃p^{2g}·Re(X^{4AL})`, `p^{2g} | Re(Y^{4L}) = (A' − B')(A' + B')` with
`Y^{2L} = A' + B'i`, so `p^{4g} ≤ 2q^{2L}`. (This is Lemma HgA of round 10.) Combine with (iii). ∎

Depends on: Lemma X of round 9/10 (the identity (X); re-verified formally here), the root-of-unity statement of
Theorem HgSide(d), unique factorisation in `ℤ[i]`. Exact checks (`cyclo_sizes.py` part 3, 9384 cases
(family, prime, orientation), 0 failures): `N_c ∈ ℤ`, `U = N_cU'`, `|U'| ≤ L₁p^{2K−d}`, `N_c |` content of `U`, the two
formulas for `Im U`, `Re U`.

**Corollary HgCyc1 (proved, all `g ≥ 1`, all `L ≥ 1`).** The families `(4g, 3g, +1, ±1)` and `(5g, 3g, −1, +1)` have no
solution. *Proof.* `P_{(4g,3g)}(z) = P_{(4,3)}(z^g)` and `z⁸ + e₃z⁷ + 1 = (z² + e₃z + 1)(z⁶ − z⁴ + e₃z³ − e₃z + 1)` (checked with sympy in `cyclo_sizes.py`; `L₁ = 5`). Take
`G = z^{2g} + e₃z^g + 1`: `d = 2g`, `L₁ = 5`, exponent `8g + 2g − 8g = 2g`: `p^{2g} ≤ 20`, so `p < 5`. Likewise
`−z^{10} + z⁸ + 1 = −(z⁴ − z² + 1)(z⁶ − z² − 1)`, `G = z^{4g} − z^{2g} + 1`, `d = 4g`, `L₁ = 3`, exponent `8g + 4g − 10g = 2g`:
`p^{2g} ≤ 6`. ∎ For `g = 1`, `L = 1` the first family is Theorem Hg41 of round 10; the argument here does not need
its finite check (round 10 bounded `|N_c|` through `|U| < 3p⁸`, here `|U'| ≤ 5p⁶` is used).

**Computed (script applying Theorem HgCyc, `cyclo_sizes.py` part 2).** Of the 54 families with `K ≤ 16` and `d ≥ 1`, 41
have a positive exponent and in all 41 the bound is below 5, so no prime is left (the finite-check branch of the
script was never entered). Not covered (exponent `≤ 0`): `(7,6)`, `(10,9)`, `(13,12)`, `(16,15)` (`e₁ = +1`, `d = 2`),
`(11,9,±1,+1)`, `(13,9,−1,−1)`, `(14,12,+1,±1)`.

**Supports removed (22 of the 153).** σ-side `(4, l), (4, −l), (3, ±l)` for `l = 2, …, 6` (5) and
`(5, l), (5, −l), (3, ±l)` for `l = 1, …, 6` (6); π-side `(k, 4), (k, −4), (k, ±3)` for `k = 2, …, 6` (5) and
`(k, 5), (k, −5), (k, ±3)` for `k = 1, …, 6` (6). In each of them every sign pattern that round 10 left open is of
one of the two families of Corollary HgCyc1. In the strip `l = 1`, `k ≤ 16`: 7 of 32 closed (one of the 7, `(4,1)`,
was already closed by Theorem Hg41), 25 left; in `l ≤ 2`, `k ≤ 10`: 8 of the 24 side supports (again including `(4,1)`).

Consequence for the first open exponent pairs: for `p⁵q` (and `pq⁵`) one support is left,
`(5, 1), (5, −1), (4, ±1)` with `ε_a = −ε_b`; for `p⁶q` one, `(6, 1), (6, −1), (5, ±1)`.

### 1.2 Lemma HgT and Lemma HgQ4 (proved): the residual twist is exactly `±3`

**Lemma HgT.** In (X) with `e₁ = +1`: `v₃(μ) ≤ 1`, and `3 | U` exactly when `e₃ = ε^g`, where `ε = ±1`, `ε ≡ Re(X⁴) (mod 3)`.
With `e₁ = −1`: `3 ∤ μ`. *Proof.* `X⁴ = x₁ + ix₂` with `3 | x₂` (the unit group of `𝔽₉` has order 8), so
`x₁² ≡ p⁴ (mod 9)`, `x₁ ≡ εp² (mod 9)`, and `Re(X^{4j}) ≡ x₁^j ≡ ε^jp^{2j} (mod 9)`. For `e₁ = +1`:
`Re U = 2Re(X^{4K}) + e₃p^{2g}Re(X^{4AL}) ≡ ε^Kp^{2K}(2 + e₃ε^g) (mod 9)`, and `2 + e₃ε^g ∈ {1, 3}`. `μ | Re U`. For `e₁ = −1`:
`Re U = e₃p^{2g}Re(X^{4AL}) ≢ 0 (mod 3)`. ∎ With Theorem HgSide(d) of round 10 (`μ = ±3^j`, `j` odd, when `gcd(P, P*) = 1`,
`e₁ = +1`): **`μ = ±3`**, which round 10 had computed for `K ≤ 12` only. Tested: the cases with `e₁ = +1` and `e₁ = −1` among the 9384 of
`cyclo_sizes.py` part 3; content of `U` equal to 1 or 3 in 1 328 720 cases and equal to 3 exactly when `e₃ = ε^g` in 80 000
(`side_search.py` part 2).

**Lemma HgQ4.** In (X), `μ` is a fourth power modulo `p`. *Proof.* `U − X̄^{4K} = X^{2(K+AL)}(e₁X^{2g} + e₃X̄^{2g})`, so
`μ·Y^{4L} ≡ X̄^{4K} (mod X)`, and `ℤ[i]/X = 𝔽_p`. ∎ (Round 10 had "a square"; the congruence is checked in 11 400
cases.) So in the 24 residual side supports: `μ = ±3`, `p ≡ 1 (mod 12)`, `μ` a quartic residue modulo `p`, `e₃ = ε^g`.

### 1.3 Dead ends of route 1

- **Bilu–Hanrot–Voutier.** For `e₁ = +1` the relation gives the exact pair
  `μ·Im(Y^{4L}) = e₃p^{2g}·Im(X^{4AL})`, `μ·Re(Y^{4L}) = 2Re(X^{4K}) + e₃p^{2g}Re(X^{4AL})`, and `Im(Y^n)/Im(Y)` is the Lucas
  sequence of the pair `(Y, Ȳ)`. A primitive prime divisor of the term `4L` exists for `4L > 30` (by citation, not
  checked here), but it only has to be `p` or a divisor of `Im(X^{4AL})`, a number about which nothing is known:
  no term of either sequence is forced to be free of primitive divisors. Supports removed: 0. The rank of
  apparition of `p` gives back Lemma HgA and nothing more.
- **Ljunggren (trinomials).** By citation (not checked here) the non-cyclotomic part of `x^n ± x^m ± 1` is
  irreducible over `ℚ`; computed (PARI, `curves_pari.py` part 5): for all 480 families
  with `K ≤ 16` the cofactor `P/gcd(P, P*)` is irreducible over `ℚ` and over `ℚ(i)`. So (X) has no further
  factorisation into two forms over `ℤ[i]` (which would have forced one factor to be `±1` or `±3`), and Theorem HgCyc
  uses the only algebraic factor there is. Supports removed beyond Theorem HgCyc: 0.
- **Mann.** The vanishing three-term sums of roots of unity are what Theorem HgSide(d) of round 10 already
  classifies (the common roots of `P`, `P*`). Interior and 2b supports give sums in two multiplicatively
  independent numbers `z, w` of absolute value 1, not roots of unity; no theorem on lacunary sums was found
  that applies to a single specialisation. Supports removed: 0.

## 2. Route 2: the first open cases as curves (`p⁵q^l`, `p⁶q^l`, side support, `μ = ±3`)

With `c = cos 4θ = Re(X⁴)/p²` and Chebyshev polynomials `T_j`:

    |U|² = p^{4K}·D(c),    D(c) = 4T_K(c)² + 4e₃T_K(c)T_{AL}(c) + 1      (degree 2K; exact check, 844 cases).

A solution gives a rational point `(c, y) = (Re(X⁴)/p², 3q^{2L}/p^{2K})`, `−1 < c < 1`, on `C: y² = D(c)` (genus `K − 1`),
with `(1 − c)/2`, `(1 + c)/2` and `y/3` rational squares; hence also points on `y² = 2(1 − c)D`, `y² = 2(1 + c)D`,
`y² = (1 − c²)D` and on `9v⁴ = D(c)` (genus 13 for `K = 5`, by Riemann–Hurwitz, not computed by a script). All
exponents `L` at once.

Computed (PARI), `curves_pari.py`, for `(K, AL, e₃) = (5, 4, ±1), (6, 5, ±1)`: `D` is squarefree and irreducible
over `ℚ`; the rational points of `C` of naive height `≤ 10⁵` have `c ∈ {−1, 0, ±1/2, 1}` (`K = 5`) or `c ∈ {−1, 1}`
(`K = 6`), none with the three square conditions; and for each of the four hyperelliptic curves above the
Frobenius polynomial modulo 7 and modulo 13 is irreducible of degree `2·genus`, so **each Jacobian is simple
over `ℚ`: none of these curves maps to an elliptic curve over `ℚ`**, and `ellrank` cannot be used on them. No
rank of a Jacobian of genus 4, 5 or 6 can be computed with PARI alone; no Chabauty was done. This route is a
recorded dead end with the tools of this sandbox, not a proof of anything.

Tested (`side_search.py`, exact, uniform in `q` and `L`): for the four families and all 332 180 primes
`p ≡ 1 (mod 4)` below `10⁷`, `U` is never `μ·unit·Y^{4L}` (1 328 720 cases); for all 264 families with `K ≤ 12` and
all 4783 primes below `10⁵`, never (1 262 712 cases). Given round 10's Theorem Hgl1 this says: a primitive
seven-square configuration with centre root `p⁵q` or `p⁶q` has `p > 10⁷` (tested, not proved).

The exponent pairs `(4,2)`, `(3,3)`, `(2,4)` (one interior and one 2b support each, after Theorem HgCyc) were not
written as curves: they are curves in two rational parameters `(tan θ, tan φ)` without an exact identity.

## 3. Route 3: higher-order congruences

For any support let `S = Σ ε_xG_x²` (the relation says `S` is real) and `D₀` the greatest common monomial of the three
`G_x²`. Then `S = D₀·N`, and `S` real forces `N = r·D̄₀'` with `r ∈ ℤ` (`D₀'` the part of `D₀` prime to its conjugate).
For the 2b support `(3,3), (3,−2), (2,−3)`: `ε_aπ²σ^{12} + ε_bπ²σ²σ̄^{10} + ε_cπ̄²σ̄^{12} = r·π̄^{10}`, `0 < |r| ≤ 3q⁶/p⁴`.
Reading this identity modulo `π̄²` gives Lemma HgA, modulo `π̄^{10}` gives Lemma HgB (and `v_p = 2g` exactly in Lemma
A); the valuations of the six terms at `π` are `0, 0, 2g, 2(k+α_c), 4k, 4k`, so after the first two steps the next
congruence is the relation itself. Reading it modulo `π²` and `σ²` determines `r` modulo `p²q²`, which is
compatible with the size of `r`. **No second inequality was found**; the analogue of Lemma H of the nine-square
case needs the second relation, which seven squares do not have. Supports removed: 0. This paragraph was derived
by hand for one support and was not checked by a script.

## 4. Route 4: ternary equations (by citation, not checked here)

- M. A. Bennett, J. S. Ellenberg, N. C. Ng, "The Diophantine equation A⁴ + 2^δB² = Cⁿ" (Int. J. Number Theory,
  2010; the author's PDF was opened, the journal data are from memory): no coprime solution of `A⁴ + B² = Cⁿ`
  with `n ≥ 4` (Theorem 1 there). J. S. Ellenberg, arXiv:math/0311497 (2003): the same equation for prime
  exponents `≥ 211`. Use here: in Lemma HgA the prime power `p^{2g}` divides one of `A, B, A ± B` (`Y^L = A + Bi`,
  `A² + B² = q^L`). If it divides `A` (or `B`) and the cofactor is a perfect square, then `A⁴ + B² = Cⁿ`-type
  solutions with `n = L ≥ 4` would arise, which the cited theorem excludes. This removes a sub-case of every
  sign pattern of type "Im" with `L ≥ 4`, but **no whole support**: the cofactor is not known to be a square.
- No sub-equation of signature `(n, n, 2)` over `ℚ` (Darmon–Merel, Bennett–Skinner) was found. The natural
  one, from two conjugate linear factors of the norm form `U'`, is `aΓ₁^{4L} + bΓ₂^{4L} = cX̄²` over the field
  `ℚ(i, ζ)` of degree `2·deg(P/G) ≥ 20`, outside the range of the published modular method.
- The pages of Bilu–Hanrot–Voutier, Darmon–Merel, Bennett–Skinner, Bruin, Dahmen were not opened in this run.

## 5. Route 5: conditional (heuristic only)

For a fixed side family, `U/3` has norm about `p^{4K}` and must be a unit times a `4L`-th power of a Gaussian
prime; the number of such values of norm up to `N` is about `N^{1/(4L)}`, against about `N` Gaussian integers, so
the expected number of solutions with `p > P₀` is about `Σ_{p > P₀} p^{1 + K/L − 4K}`, far below 1 already for
`P₀ = 5`. With the search of §2 this is the only evidence for the 24 residual side supports. No abc or
Bombieri–Lang statement was written.

## 6. Not done

- No argument for the 53 interior and 54 2b supports; no argument for the 24 side supports with `μ = ±3`.
- No rank, no Chabauty, no Mordell–Weil sieve; the curves of §2 are quotients only.
- §3 has no script.
- Theorem HgCyc was not tried on shapes other than side supports (it needs the exact identity (X)).
- Reviewed in run 15 by a separate hostile AI agent (z38: the written proofs hold); no Lean; no prior-art search for
  Theorem HgCyc or Lemma HgT.
