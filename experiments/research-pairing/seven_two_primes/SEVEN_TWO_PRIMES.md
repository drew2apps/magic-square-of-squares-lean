# Seven squares, two primes: `e = p^k q^l` with one relation

Written by an AI model, not read by a person. Tier C for the written proofs, tier D for the counts: derived by sub-agent `sev` on 28 November 2026; reviewed by a separate hostile AI agent
(z38, run 15): the proofs hold, and the residual table was reproduced exactly with independent exact code.
Names (changed in run 15 after review z38, old names in parentheses): Lemmas HgA (A), HgB (B); Theorem HgSide (M) with
Corollary HgSide (S) and Corollaries HgA, HgB (A, B); Theorems Hg21 (P), Hg41 (P4), Hgl1 (L1), Hg5 (E), HgFin (F). The
scripts and their outputs keep the old names. S2's rule letters (C, L, F, I, P, Q, E) are unchanged.
"Proved" means: written out below step by step, with the dependencies named; the computational steps are the exact
scripts of this folder (no PARI anywhere in this note). "Computed" means: output of a script that applies the
proved lemmas. "Tested" means an experiment, with its count. No priority is claimed; see `PRIOR_ART_7.md`.

**The two-prime theorem for seven squares is not proved.** What is proved: the centre roots `p^k q^l` with
`k + l ≤ 5` are impossible (`p²q` and `p⁴q` by hand plus one finite check, the others by a script that applies the
lemmas); three lemmas that close explicit infinite families of supports for all
exponents; a complete description of what can survive when `l = 1`; and finiteness (ineffective) for the side
families that survive.

## 0. Results

Seven-square configuration: `e²`, `e² ± a`, `e² ± b`, `e² ± (a + b)` squares, `a, b, a + b ≠ 0`; `p ≠ q` primes
`≡ 1 (mod 4)`. Notation of `../sunit_r2/SUNIT_R2.md` (S2), recalled in §1.

1. **Theorem Hg21 (proved, by hand; §5.1).** There is no seven-square configuration with centre root `p²q` or `pq²`.
   Depends on: S2 (step U and rules C, L, F, I, which leave one support), Lemma X(ii) of round 9 (one relation;
   the identity is also in uwe-schwarz's `block-balance.md` §7, review z34), Lemma HgA (the factorisation of `Im σ'⁴`), unique
   factorisation in `ℤ[i]`. With Theorem S1 and S2(d) this holds for all distinct primes `p, q` and without the
   primitivity assumption.
2. **Theorem Hg5 (proved lemmas + computed; §6.5).** No seven-square configuration has centre root `p^k q^l` with
   `k + l ≤ 5`, i.e. `(k, l) ∈ {(1,1), (2,1), (1,2), (3,1), (1,3), (2,2), (3,2), (2,3), (4,1), (1,4)}`. `(3,2)` and `(2,3)`
   use an exact finite check of the prime pairs that the inequalities leave (boxes up to `p ≤ 512`, `q ≤ 512`); the boxes follow from Lemmas HgA and HgB; the
   floating-point polygon test of `seven_rules.py` was redone in exact arithmetic by review z38 (`resid.py`), with
   the same decisions;
   `(4,1)` and `(1,4)` are **Theorem Hg41** (§5.2: by hand, down to `p = 5`, `313 ≤ q < 625`, tested exactly). The
   first exponent pairs not closed are those with `k + l = 6`: `(5,1)`, `(4,2)`, `(3,3)`, `(2,4)`, `(1,5)`.
3. **Lemma HgA (factorised first step), Lemma HgB (second step), Theorem HgSide (side families)** (proved; §2–§4), valid
   for all `k, l`:
   - shape 2a with third vector `(α, β)` not on a side, `g = k − α`, `h = l − |β|`: no solution if
     `8gh ≥ kl + 2·min(k, l)`; if only `8gh > kl`, then `p ≤ 2^{(2h+l)/(8gh−kl)}` and `q ≤ 2^{(2g+k)/(8gh−kl)}`;
   - shape 2b: the two divisibilities give `p^{16gh − uu'} ≤ 2^{4h+u}`, `q^{16gh − uu'} ≤ 2^{4g+u'}` (worst sign pattern),
     so "`4gh ≥ uu'`" of rule I becomes essentially "`16gh > uu'`";
   - side families `(k, l), (k, −l), (α, ±l)`: the exact identity `U = μσ^{4l}` has `|μ| ≥ 3`, `|μ|` not a square,
     `μ` a square modulo `p`, `q^l < p^k`; the type `ε_a = ε_b` is impossible unless a cyclotomic exception holds
     (`v_2(k − α) > v_2(α)` and `v_3(α) > v_3(k − α)`), and the type `ε_a = −ε_b` is impossible if `α < 3k/4`, or if
     the sign `e_3 = −1`, `k − α` is even and `v_3(α) ≤ v_3(k − α)`; otherwise `μ = ±3^j`, `j` odd, `p ≡ 1 (mod 12)`,
     or a cyclotomic exception. Mirror statement for `(k, l), (k, −l), (k, β)`.
4. **Theorem Hgl1 (proved; §6.4).** For `e = p^k q` (any `k ≥ 2`): a primitive solution has support
   `(k, 1), (k, −1), (α, ±1)` with `3k/4 ≤ α < k` and `ε_a = −ε_b`, or `k/2 ≤ α < k`, `ε_a = ε_b` and the cyclotomic
   exception. None for `k ≤ 4` (`k = 4` by Theorem Hg41). (Script: confirmed for `k ≤ 16`.)
5. **Theorem HgFin (finite, ineffective; §7).** For fixed `(k, α)` and signs there are only finitely many `(p, q, l)`
   with a solution of support `(k, l), (k, −l), (α, ±l)` (Faltings over `ℚ(i)` for a curve of genus
   `6(2k − deg gcd(P, P*)) − 3 ≥ 3`; when the gcd is 1 this is `12k − 3` (the coordinator's `12l − 3` is the same count for the mirrored π-side family)). In particular for
   every `k` only finitely many `(p, q)` have a seven-square configuration with centre root `p^k q`.
6. **Table for `k, l ≤ 6` (computed; §8).** Of the 1654 supports open in S2 (845 up to `σ ↔ σ̄`), 1344 are closed
   (1300 by the lemmas, 44 after an exact finite check of 368 912 prime pairs in total); **310 remain, 155 up to
   `σ ↔ σ̄`**: 53 interior, 24 + 24 side, 54 of shape 2b. List: `residual_k6_l6.txt`. Two of the 155 (the supports
   of `(4,1)` and `(1,4)`) are closed by Theorem Hg41, which the script does not know: **153**.

Not done: no curve was made explicit over `ℚ`, no rank, no Chabauty (ideas 2 and 3 of the brief became
unnecessary for `p²q`, and were not tried for the residual side families); reviewed in run 15 by a separate hostile
AI agent (z38: the proofs hold), read by no person.

## 1. Set-up (from S2 §0; nothing new)

`e = p^k q^l`, `π | p`, `σ | q` Gaussian primes. A support is three vectors `v_x = (α_x, β_x)` modulo sign with
`max α_x = k`, `max|β_x| = l`; `G_x² = π^{2(k+α_x)} π̄^{2(k−α_x)} σ^{2(l+β_x)} σ̄^{2(l−β_x)}`, `|G_x²| = e²`, and the relation is

    T₆ := Σ_x ε_x (G_x² − Ḡ_x²) = 0,   ε_x = ±1  (four sign patterns modulo a global sign).          (E)

S2 (tier C, reviewed): after relabelling the support is of shape **2a** `(k, l), (k, −l), (α, β)` or **2b**
`(k, l), (k, β_b), (α_c, ±l)`; rules C, L, F, I close sub-shapes. In shape 2a the type `ε_a = ε_b` is called sin–cos and
`ε_a = −ε_b` cos–sin. Third vector of 2a: on the **π-side** if `α = k` (`0 < |β| < l`), on the **σ-side** if `|β| = l`
(`0 < α < k`), on an **axis** if `αβ = 0`, else **interior**. Exchanging the primes exchanges the two sides and the
two types (`(k, −l)` becomes `−(l, −k)`, so `ε_b` changes sign).

Of the 845 open supports of S2 (`k, l ≤ 6`, up to `σ ↔ σ̄`): 36 axis, 225 interior, 90 π-side, 90 σ-side, 404 of
shape 2b (`seven_rules_6_6.txt`: 36, 450, 180, 180, 808 before the identification; the axis supports are fixed by it).
So 180 of the 845 are of the two side types of the brief; 665 have no exact identity.

## 2. Lemma HgA: the first step, factorised

**Lemma HgA.** Let `σ` be a Gaussian prime above `q ≡ 1 (mod 4)`, `u ≥ 1`, `σ^u = A + Bi`. Then `AB ≠ 0`, `gcd(A, B) = 1`,
`A + B` is odd, `gcd(A − B, A + B) = 1`, and

    Re(σ^{2u}) = (A − B)(A + B),        Im(σ^{2u}) = 2AB.

If a power `p^a` of an odd prime divides `Re(σ^{2u})` it divides `A − B` or `A + B`, so `p^a ≤ √2·q^{u/2}`. If it divides
`Im(σ^{2u})` it divides `A` or `B`, so `p^a < q^{u/2}`; if moreover `u` is even, with `σ^{u/2} = A' + B'i`, then
`A = (A' − B')(A' + B')`, `B = 2A'B'`, and `p^a` divides one of `A' − B'`, `A' + B'`, `A'`, `B'`, so `p^a ≤ √2·q^{u/4}`.

*Proof.* A common prime of `A, B` would divide `σ^u` and `σ̄^u`. `A² + B² = q^u` is odd. `AB = 0` would make `σ^u`
associate to its conjugate. `gcd(A − B, A + B)` divides `2A, 2B` and is odd. The two identities are the real and
imaginary part of `(A + Bi)²`. A prime power dividing a product of pairwise coprime integers divides one of them;
`|A ± B| ≤ √2·|σ^u|`. ∎ (`ident_check.py` (1): 2648 cases.)

*Use.* The first step of S2 says: if exactly two of the six terms of `T₆` are `π`-units and the next `π`-valuation
is `a₁`, then `π^{a₁}` divides `2Re(σ^{2u})` (equal signs) or `2i·Im(σ^{2u})`, hence `p^{a₁}` divides `Re` resp. `Im`. S2 used
only `p^{a₁} < q^u`. With Lemma HgA:

    Re:  p^{a₁} ≤ √2·q^{u/2};     Im, u odd:  p^{a₁} < q^{u/2};     Im, u even:  p^{a₁} ≤ √2·q^{u/4}.                (A)

Same at `σ` with the primes exchanged. In shape 2a (`u = 2l`, `a₁ = 2g`, `g = k − α`; `u' = 2k`, `2h`, `h = l − |β|`):

    sin–cos:  p^{2g} ≤ √2·q^l,   q^{2h} ≤ √2·p^{k/2};        cos–sin:  p^{2g} ≤ √2·q^{l/2},   q^{2h} ≤ √2·p^k.        (A2a)

Tested as an unconditional equivalence (`p^{a₁} | relation ⇔ p^{a₁} | Re/Im ⇔ p^{a₁} |` one factor): 36 000 cases
(support, signs, `p`, `q`, place), the divisibility holds in 160 of them (`ident_check.py` (2)).

## 3. Lemma HgB: the second step

**Lemma HgB.** Suppose exactly two terms of `T₆` are `π`-units, exactly one has the next valuation `a₁`, and the next
valuation after that is `a₂`. Let `D` be the greatest common monomial (in `π̄, σ, σ̄`) of these three terms and `M` their
sum divided by `D`. Then `M` is a non-zero Gaussian integer divisible by `π^{a₂}`, and `|M| ≤ 3e²/|D|`. Hence
`p^{a₂/2} ≤ 3e²/|D|`.

*Proof.* The other three terms are divisible by `π^{a₂}`, `T₆ = 0`, and `D` is prime to `π`. The three terms have the
same absolute value `e²`; three numbers of equal absolute value with sum zero have ratios that are primitive cube
roots of unity, which are not in `ℚ(i)`. ∎ (`ident_check.py` (2): the congruence, `M ≠ 0` and the bound in 24 480 cases.)

In shape 2a with `1 ≤ α < k` this gives `p^{2α} ≤ 3q^{2l}`; in shape 2b with `v_c = (α_c, l)`: `p^{2α_c} ≤ 3q^u`; with
`v_c = (α_c, −l)`: `p^{2α_c} ≤ 3q^{2l}`. Same at `σ`.

## 4. Theorem HgSide: the side families

**Lemma X (round 9, one relation).** If the three vectors have `|β_x| = l` (σ-side: `(k, l), (k, −l), (α, ±l)`,
`0 < α < k`), then after possibly exchanging `π` and `π̄` and changing a global sign, with `n = k + α`, `g = k − α`:

    U := e₁π^{4k} + π̄^{4k} + e₃π^{2n}π̄^{2g} = μ·σ'^{4l},     σ' ∈ {σ, σ̄},   μ ∈ ℤ ∖ {0},   e₁ = −ε_aε_b,  e₃ = ±1.           (X)

So `e₁ = −1` is the sin–cos type and `e₁ = +1` the cos–sin type. (Formal identity `T₆ = ±(σ^{4l}Ū' − σ̄^{4l}U')` checked for
384 side supports with signs, `ident_check.py` (3).) Put `z = (π/π̄)²`, `P(z) = e₁z^{2k} + e₃z^n + 1 = U/π̄^{4k}`,
`P*(z) = z^{2k} + e₃z^g + e₁ = Ū/π̄^{4k}`.

**Theorem HgSide.** In the situation (X):

(a) `μ` is odd and prime to `p`; `|μ|·q^{2l} = |U| < 3p^{2k}`.

(b) `|μ|` is not a perfect square. In particular `|μ| ≥ 3` and `q^l < p^k`.

(b') `μ` is a quadratic residue modulo `p`.

(c) Every prime `ℓ | μ` is different from `p`, and `z` modulo a prime of `ℤ[i]` above `ℓ` is a common root of `P` and `P*`.

(d) Type sin–cos (`e₁ = −1`): if `gcd(P, P*) = 1` in `ℚ[z]` there is no solution, for any `l`, `p`, `q`. And
`gcd(P, P*) ≠ 1` if and only if `v_2(g) > v_2(α)`, `v_3(α) > v_3(g)`, and (`e₃ = +1` exactly when `v_2(g) = v_2(α) + 1`).
Type cos–sin (`e₁ = +1`): if `gcd(P, P*) = 1` then `μ = ±3^j` with `j` odd, `p ≡ 1 (mod 12)`, and `e₃ = +1` or `g` is odd;
`gcd(P, P*) ≠ 1` if and only if `v_3(α) > v_3(g)` and (`e₃ = +1` or `v_2(g) ≤ v_2(α)`).

*Proof.* (a) `π ≡ π̄ ≡ 1 (mod 1 + i)`, so `U ≡ 1`. `U ≡ π̄^{4k} (mod π)`. Equality in `|U| ≤ 3p^{2k}` would make the three
monomials equal up to sign.

(b) Identity (I): `U − π̄^{4k} = π^{2n}(e₁π^{2g} + e₃π̄^{2g})`, so `μσ'^{4l} ≡ π̄^{4k} (mod π^{2n})`. Suppose `|μ| = m²`. Then
`m²X⁴ ∓ Y⁴ ≡ 0 (mod π^{2n})` with `X = σ'^l`, `Y = π̄^k`, and the left side is `(mX² − κY²)(mX² + κY²)`, `κ ∈ {1, i}`. The two
factors are non-zero (`σ'^{2l}` is not a rational multiple of a unit times `π̄^{2k}`), and their gcd divides `2mX²` and
`2Y²`, hence 2 (`m` is prime to `p`). So `π^{2n}` divides one factor: `p^{k+α} ≤ m·q^l + p^k = √|U| + p^k < (√3 + 1)p^k`,
`p^α < 2.74`. Contradiction. Then `|μ| ≥ 3` by (a), and `3q^{2l} ≤ |U| < 3p^{2k}`.

(b') `K = ℚ(i, √μ)` is biquadratic. If `μ` is not a square modulo `p`, `π` is inert in `K/ℚ(i)`. The numbers
`Φ_± = √μ·X² ± Y²` have product `≡ 0 (mod π^{2n})` and difference `2Y²`, so `π^{2n}` divides one of them, `Φ`, in the ring
of integers of `K`. `Φ/π^{2n}` is a non-zero algebraic integer all of whose four conjugates have absolute value at
most `(√|U| + p^k)/p^{k+α} < 1`. Its norm is a non-zero integer of absolute value less than 1. Contradiction.

(c) If a prime `𝔩 | ℓ` divided `π` it would divide `U − π̄^{4k}`, hence `π̄`. So `z` is a unit at `𝔩`, and `𝔩` divides `U`, `Ū`.

(d) Let `ζ` be a common root of `P, P*` in a field of characteristic `c ≥ 0`.
Type sin–cos: `P + P* = e₃z^g(z^{2α} + 1)`, so `ζ^{2α} = −1`, and then `P(ζ) = Φ₆(e₃ζ^g)`, `Φ₆(y) = y² − y + 1`. If `c ∉ {2, 3}`,
`ζ` is a root of unity of some order `d` prime to `c`, and the two conditions (`ζ^{2α}` of order 2, `e₃ζ^g` of order 6) depend
on `d` only; so a primitive `d`-th root of unity in `ℂ` is a common root, and `gcd(P, P*) ≠ 1`. If `c = 3`: the residue
field is `𝔽₉`, conjugation is the Frobenius, `z = π^{−4} = ±1`, and `z^{2α} = 1 ≠ −1`. `c = 2` is excluded by (a). So if
`gcd(P, P*) = 1`, no prime divides `μ`, `μ = ±1`, contradicting (b). The order conditions `d/gcd(d, 2α) = 2`,
`d/gcd(d, g) ∈ {6 (e₃ = 1), 3 (e₃ = −1)}` have a solution `d` exactly under the stated 2-adic and 3-adic conditions.
Type cos–sin: `P − P* = e₃z^g(z^{2α} − 1)`, so `ζ^{2α} = 1` and `P(ζ) = Φ₆(−e₃ζ^g)`. For `c ∉ {2, 3}` the same lifting argument
applies (`d | 2α`, `d/gcd(d, g) ∈ {3 (e₃ = 1), 6 (e₃ = −1)}`). For `c = 3`: `Φ₆(y) = (y + 1)²`, so `ζ^g = e₃` with `ζ = ±1`: possible
only if `e₃ = 1` or `g` is odd. So if `gcd = 1`, `μ = ±3^j`; `j` is odd by (b); `3` is a square modulo `p` by (b'). ∎

Checked by `contents.py` for all 264 families `(k, α, e₁, e₃)` with `k ≤ 12`: `P` is squarefree, `gcd(P, P*)` is non-trivial
exactly when the criterion says (computed with sympy), and when it is trivial the possible contents of `U`
(exhaustive lifting modulo prime powers) are `{1}` for `e₁ = −1` and `{1}`, `{3}` or `{1, 3}` for `e₁ = +1`, with 3 possible
exactly when `e₃ = +1` or `g` is odd (58 families `{1, 3}`, 24 families `{3}`); the contents seen for 737 primitive `π`
agree. 156 of the 264 families are closed by Theorem HgSide alone. `v_3(μ) ≤ 1` is computed for `k ≤ 12`, not proved.

**Corollary HgSide (σ-side, all `l`).** With (A2a) and (b):
- cos–sin: `p^{2g} ≤ √2·q^{l/2} < √2·p^{k/2}` gives `p^{4g−k} < 2`, so `4g ≤ k`: **impossible if `α < 3k/4`**.
- sin–cos: impossible unless the cyclotomic condition of (d) holds; and then `p^{2g} ≤ √2·q^l < √2·p^k` gives `α ≥ k/2`.

The mirror (π-side `(k, l), (k, −l), (k, β)`, identity `T = λπ̄'^{4k}`, with the types exchanged): the cos–sin type is
impossible unless the cyclotomic condition holds for `(l, |β|)`; the sin–cos type is impossible if `|β| < 3l/4`, and
otherwise `λ = ±3^j` (`j` odd), `q ≡ 1 (mod 12)`, `p^k < q^l`, or a cyclotomic exception.

## 5. Theorems Hg21 and Hg41: `e = p²q` and `e = p⁴q`

### 5.1 `e = p²q`

**Theorem Hg21.** No seven-square configuration has centre root `p²q` (or `pq²`).

*Proof.* Primitive case, `k = 2`, `l = 1`. By S2 (Corollary `e = p²q`: step U, rules C, L, F, I for the shape, P and Q for
the axis vector `(1, 0)`) the support is `(2, 1), (2, −1), (1, ±1)`; the axis vector is also excluded by (A2a) alone:
sin–cos `p² ≤ √2q`, `q² ≤ √2p` and cos–sin `p² ≤ √2·q^{1/2}`, `q² ≤ √2p²` are both contradictory for `p, q ≥ 5`.
By Lemma X, `F = μσ'⁴` with `μ` a non-zero integer prime to `p` and (`π⁴ = x₁ + ix₂`, `E = ±1`)

    sin–cos:  F = S = Eπ⁸ + π²π̄⁶ − Eπ̄⁸ = p²x₁ + i·x₂(4Ex₁ − p²);        cos–sin:  F = T = π⁸ + π̄⁸ − Eπ²π̄⁶,   Im T = E·p²·x₂

(`ident_check.py` (4): the two forms are those of this support, formally; `|S|, |T| < 3p⁴`).

*cos–sin.* `μ·Im(σ'⁴) = ±p²x₂` and `p ∤ μ`, so `p² | Im(σ'⁴) = 4ab(a − b)(a + b)`, `σ' = a + bi`. The four factors are non-zero and
pairwise coprime up to 2, so `p²` divides one of them: `p² ≤ |a| + |b| ≤ √(2q)`. But `q² ≤ |μ|q² = |T| < 3p⁴`. So
`p⁴ ≤ 2q < 2√3·p²`, `p² < 3.47`. Contradiction.

*sin–cos.* `S` is primitive: `gcd(x₁, x₂) = 1`, `p ∤ x₁x₂`, `gcd(x₁, 4Ex₁ − p²) = 1`, `gcd(p², x₂(4Ex₁ − p²)) = 1`. `σ'⁴` is primitive. So
`μ = ±1`. Now `S − Eπ⁸ = π̄⁶(π² − Eπ̄²)`, so `σ'⁴ ∓ π⁸ ≡ 0 (mod π̄⁶)`, i.e. `(σ'² − κπ⁴)(σ'² + κπ⁴) ≡ 0` with `κ ∈ {1, i}`. The factors are
non-zero with gcd dividing 2, so `π̄⁶` divides one: `p³ ≤ q + p² < (√3 + 1)p²` (as `q² = |S| < 3p⁴`). Contradiction.

`pq²`: exchange the primes. Imprimitive configurations reduce to centre roots `p, p², q, pq` (S1, S2(d)); if a
prime is 2 or `≡ 3 (mod 4)`, S1 applies. ∎

Tested: 0 solutions among 2 593 710 ordered pairs of primes below 30 000 (`small_search.py`); 64 990 cases
`(π, E)` for the primitivity of `S`, the content of `T` (1 in 32 495 cases, 3 in 32 495) and the identities.

Remark. The sin–cos argument is Theorem HgSide(b) with `μ = ±1`, the cos–sin argument is Corollary HgSide. The second also
shows that the case `δ = 3` of review z27 does not need separate treatment.

### 5.2 Theorem Hg41: `e = p⁴q`

**Theorem Hg41.** No seven-square configuration has centre root `p⁴q` (or `pq⁴`).

*Proof.* Primitive case. By Theorem Hgl1 (§6.4, which does not use this section) the support is `(4, 1), (4, −1), (3, ±1)`
with `ε_a = −ε_b` (for `ε_a = ε_b` the cyclotomic condition fails for `α = 2` and `α = 3`). So `(k, α) = (4, 3)`, `g = 1`, `e₁ = +1`,
`P = z⁸ + e₃z⁷ + 1`, `P* = z⁸ + e₃z + 1`, `gcd(P, P*) = z² + e₃z + 1`, and the cofactors have resultant `±1`
(`p4q_check.py` (1)). Hence `U = N_c·U'` with `N_c = π⁴ + e₃π²π̄² + π̄⁴ ∈ ℤ` and `U'` a Gaussian integer of content 1; as `σ'⁴`
is primitive, `U' = ±σ'⁴` and `μ = ±N_c`. Sizes: Lemma HgA gives `p² ≤ √(2q)` (as in §5.1), and `|μ|q² = |U| < 3p⁸`, so
`|N_c| < 12`. With `π = m + ni`, `m > n > 0` coprime of opposite parity (`N_c` does not change under units and
conjugation): for `e₃ = −1`, `N_c = (m² − 4mn + n²)(m² + 4mn + n²)` and the second factor is at least 13; for `e₃ = +1`,
`N_c = (3m² − n²)(m² − 3n²)`, and `3m² − n² ≤ 11` forces `(m, n) = (2, 1)`: `p = 5`, `N_c = 11`. Then `5⁴/2 ≤ q < 5⁴` (the upper
bound is HgSide(b)), and for the 25 primes `q ≡ 1 (mod 4)` in that range the relation has no solution (400 cases:
orientation of `σ`, third vector `(3, ±1)`, signs; `p4q_check.py` (4)). More directly (review z38): `|U| = 11q² < 3·5⁸` gives
`q ≤ 326`, and for each `π | 5` the integer `|U|²/121` is not a fourth power (`p4q_direct.py`). `pq⁴`: exchange the primes. Imprimitive
configurations reduce to `k + l ≤ 4`. ∎

Tested independently: for `p = 5` and all 16 531 primes `q ≡ 1 (mod 4)` below `5⁸`, no `x₁ + x₂ = x₃` among the 13
values. The same method (cyclotomic value forced small by the sizes) was not tried on other exceptions; for
`(k, α) = (5, 3)` it leads to `|x₁² − 3x₂²| < 6p²` with `π⁴ = x₁ + ix₂`, a Thue-type inequality (finitely many `π`, not
determined here).

## 6. Consequences for the other shapes

### 6.1 Shape 2a, third vector `(α, β)` with `g = k − α ≥ 1`, `h = l − |β| ≥ 1` (interior or axis)

From (A2a), eliminating: sin–cos `p^Δ ≤ 2^{2h+l}`, `q^Δ ≤ 2^{2g+k/2}`; cos–sin `p^Δ ≤ 2^{2h+l/2}`, `q^Δ ≤ 2^{2g+k}`; `Δ = 8gh − kl`.

**Corollary HgA.** If `8gh > kl` then `p ≤ 2^{(2h+l)/Δ}` and `q ≤ 2^{(2g+k)/Δ}`. If `8gh ≥ kl + 2·min(k, l)` there is no solution
(`5^{2l} > 2^{3l} ≥ 2^{2h+l}`, resp. `5^{2k} > 2^{3k}`). In particular a third vector with `α ≤ k/2`, `|β| ≤ l/2`, `(k, l) ≠ (1, 1)`,
or on an axis with `α ≤ 5k/8` (resp. `|β| ≤ 5l/8`) never occurs. For `k, l ≤ 6` the 36 axis supports left open by rules
P, Q, E are all closed, and those three rules are not needed (0 sign patterns rest on them; so nothing here
depends on PARI).

### 6.2 Shape 2b

`g = k − α_c`, `h = l − |β_b|`, `u = l − β_b`, `u' = g` or `2k − g`. By (A), in the worst sign pattern (`Re` at both places)
`p^{2g} ≤ √2·q^{u/2}`, `q^{2h} ≤ √2·p^{u'/2}`, so

**Corollary HgB.** `p^{16gh−uu'} ≤ 2^{4h+u}` and `q^{16gh−uu'} ≤ 2^{4g+u'}`. No solution if `16gh − uu' > 0.431·min(4h + u, 4g + u')`
(`0.431 > log 2/log 5`). The other three sign patterns satisfy stronger inequalities. Lemma HgB adds
`p^{2α_c} ≤ 3q^u` or `3q^{2l}`, and its mirror.

### 6.3 What the script does

`seven_rules.py` derives, for each support and sign pattern, the inequalities (A), Lemma HgB at both places and
`q^l < p^k` (or its mirror) for side supports, as half-planes in `(log p, log q)` with `p, q ≥ 5`, `max(p, q) ≥ 13`.
Empty polygon: closed. Bounded polygon: all prime pairs in the bounding box are tested exactly. Then Theorem HgSide(d)
for side supports. The polygon test is floating point with tolerance `10⁻⁹` (coefficients are rationals with
denominators at most 4 and the determinants are at least 1/16 in absolute value; no interval arithmetic).

### 6.4 `l = 1`

**Theorem Hgl1.** Let `e = p^k q`, `k ≥ 2`, primitive. Then the support is `(k, 1), (k, −1), (α, ±1)`, `0 < α < k`, and either
`ε_a = −ε_b` and `α ≥ 3k/4`, or `ε_a = ε_b`, `α ≥ k/2`, `v_2(k − α) > v_2(α)` and `v_3(α) > v_3(k − α)`. Moreover `p < q < p^k`.
**No solution for `k ≤ 3`**; for `k = 4` the only survivor is `(4, 1), (4, −1), (3, ±1)`, cos–sin type, closed in §5.2; the
first open case is `p⁵q` (supports `(5, 1), (5, −1), (4, ±1)` cos–sin with `μ = ±3`, and `(5, 1), (5, −1), (3, ±1)` sin–cos
with the cyclotomic factor `Φ₁₂`).

*Proof.* By S2 the supports are σ-side, axis `(α, 0)`, or 2b `(k, 1), (k, 0), (α_c, −1)`.
Axis, sin–cos: `p^{2g} ≤ √2q`, `q² ≤ √2·p^{k/2}`, and Lemma HgB: `p^{2α} ≤ 3q²`. So `p^{4α−k} ≤ 18` (`4α ≤ k + 1`) and `p^{8g−k} ≤ 8`
(`8g ≤ k + 1`, `α ≥ (7k − 1)/8`): `5k ≤ 3`. Axis, cos–sin: `p^{2g} ≤ √2·q^{1/2}`, `q² ≤ √2p^k`, `p^{2α} ≤ 3q²`: `8g ≤ k + 1` and `2α ≤ k`:
`3k ≤ 1`. Shape 2b: `p^{4g} ≤ 2q`, `q² ≤ √2·p^{k−g/2}`, and Lemma HgB: `p^{2(k−g)} ≤ 3q²`. So `17g ≤ 2k + 2` and `3g ≥ 2k − 1`: `28k ≤ 23`.
σ-side: Corollary HgSide. `p < q` is S2(b); `q < p^k` is HgSide(b). ∎ (`seven_rules_16_1.txt`: for `k ≤ 16` all 34 axis and
90 2b supports closed; 32 σ-side supports up to `σ ↔ σ̄` remain, `residual_k16_l1.txt`.)

### 6.5 Theorem Hg5

`seven_rules_6_6.txt`: no open support is left for `(k, l) ∈ {(1,1), (1,2), (1,3), (2,1), (2,2), (2,3), (3,1), (3,2)}`;
`(4,1)` and `(1,4)` are Theorem Hg41. Together: every `(k, l)` with `k + l ≤ 5`.
For `(3,2)` the 2b supports `(3, 2), (3, −1), (2, −2)` and `(3, −2), (3, 1), (2, 2)` (and the mirror for `(2,3)`) have
bounded polygons in three sign patterns (`p ≤ 128`, `q ≤ 512` at most), tested exactly. Imprimitive configurations
reduce to smaller exponent pairs in the same list or to prime powers. Independent test: 0 solutions for
`p³q` (370 272 ordered pairs of primes below 10 000), `p²q²` (370 272), `p³q²` (107 912 pairs below 5000).

## 7. Theorem HgFin: finiteness for the residual side families

**Theorem HgFin.** Fix `k ≥ 2`, `0 < α < k`, `e₁, e₃`. The set of `(p, q, l)` for which (E) has a solution with support
`(k, l), (k, −l), (α, ±l)` and these signs is finite. (Mirror: fixed `(l, β)`, finitely many `(p, q, k)`.)

*Proof.* By (X), `Ū/U = (σ̄'/σ')^{4l}`, so `(τ, Ξ) = (π/π̄, (σ̄'/σ')^l)` is a `ℚ(i)`-point of `C: Ξ⁴ = P*(τ²)/P(τ²)`.
`P` is squarefree: a double root `ζ` would satisfy `ζ^g = −e₁e₃n/(2k)` and `ζ^n = −2ke₃/g`, so `|ζ| < 1` and `|ζ| > 1`.
`P* ≠ ±P` because `n ≠ g`. With `G = gcd(P, P*)` (`G* = ±G`), `f = (P*/G)/(P/G)` has `m = 2k − deg G ≥ 1` simple zeros and `m`
simple poles in `z`, none at `0, ∞`; in `τ`, `2m` of each. `f` is not a square in `ℂ(τ)`, so `C` is absolutely irreducible;
Riemann–Hurwitz: `2g_C − 2 = −8 + 3·4m`, `g_C = 6m − 3 ≥ 3`. Faltings: `C(ℚ(i))` is finite. A point determines `π` up to
units and rational scalars, hence `p`, and `σ'^l` likewise, hence `(q, l)`. ∎ **Finite, ineffective.** The real
structure (unit circles) is not needed for finiteness. For `(k, α) = (2, 1)`: genus 21 = `12·2 − 3`.

Not done: equations over `ℚ`, quotients, ranks. For the cos–sin residual the twist is known (`μ = ±3^j`), so the
natural next object is the genus-3 curve `9V⁴ = |P(z)|²` over the conic, and `K = ℚ(i, √3)`, in which `π` splits.

## 8. Table: support family → status (all `k, l` unless said)

| family | status |
|---|---|
| fewer than two vectors on a side; two equal vectors; rules L, F, I | impossible (S2) |
| 2a axis `(α, 0)`, `(0, β)` | impossible if `8gh ≥ kl + 2min(k, l)` (Cor. A); all 36 open ones with `k, l ≤ 6` closed; `l = 1`: closed for all `k` |
| 2a interior | impossible if `8gh ≥ kl + 2min(k, l)`; bounded primes if `8gh > kl`; else **open** |
| 2a σ-side `(α, ±l)`, sin–cos | impossible unless `v_2(k−α) > v_2(α)` and `v_3(α) > v_3(k−α)` (Thm HgSide); then **open**, finite for fixed `(k, α)` |
| 2a σ-side, cos–sin | impossible if `α < 3k/4`, or if `e₃ = −1`, `k − α` even, `gcd(P, P*) = 1`; else **open** with `μ = ±3^j`, `p ≡ 1 (mod 12)`, or cyclotomic; finite for fixed `(k, α)` |
| 2a π-side `(k, β)` | the mirror (types exchanged) |
| 2b | impossible if `16gh − uu' > 0.431·min(4h+u, 4g+u')` (worst pattern); `l = 1`: closed for all `k`; else **open** |

Counts for `k, l ≤ 6` (supports; `σ ↔ σ̄` images counted separately; `seven_rules_6_6.txt`):

| family | open in S2 | closed by lemmas | closed after finite check | still open |
|---|---|---|---|---|
| 2a axis | 36 | 36 | 0 | 0 |
| 2a interior | 450 | 328 | 16 | 106 |
| 2a π-side | 180 | 132 | 0 | 48 |
| 2a σ-side | 180 | 132 | 0 | 48 |
| 2b | 808 | 672 | 28 | 108 |
| total | 1654 | 1300 | 44 | 310 |

A support counts as closed only if all four sign patterns are. Up to `σ ↔ σ̄`: 155 open (53, 24, 24, 54); the
exchange of the primes pairs most of them again. `residual_k6_l6.txt` lists them with the status of each sign
pattern (for side supports: `mu in ±[3]` or "cyclotomic factor"). Per `(k, l)`: 1 for `(4,1)` (closed by Theorem
Hg41), 2 for `(5,1)`, 1 for `(6,1)`, 2 for `(3,3)`, 3 for `(4,2)`, 14 for `(6,6)`.

## 9. The coordinator's ideas, one by one

1. Exact identity for one relation: yes (Lemma X uses one relation). Curve and genus: §7; when
   `gcd(P, P*) = 1` the genus is `12k − 3` (the coordinator's `12l − 3` is the same count for the mirrored π-side family). Faltings over `ℚ(i)` suffices. Side types among the 845: 90 + 90.
2. `l = 1`: the π-side family is empty (`β = 0` is rule F); the supports are σ-side, and Theorem Hgl1 answers the
   question without curves. Rational points of the curves: not determined.
3. `e = p²q`: closed by sizes (Theorem Hg21). No congruence modulo 16, 5, 13 can work (the trivial point `π = σ = 1`
   satisfies every coprimality condition). No rank was needed or computed.
4. (a) not pursued. (b) Lemma HgB. (c) Lemma HgA and Corollaries HgA, HgB, HgSide.
5. `PRIOR_ART_7.md`.

## 10. Open, and not done

- **Residual list**: `residual_k6_l6.txt` (155), `residual_k16_l1.txt` (32, `l = 1`, `k ≤ 16`), `residual_k10_l2.txt`
  (49; its 2 untested bounded cases, the support `(8, 2), (8, 1), (7, −2)` and its `σ ↔ σ̄`
  image, signs `(1, 1, −1)`, box `p ≤ 32`, `q ≤ 5.25·10⁵`, were tested exactly by review z38 with 0 solutions: 48). Types: side supports with `μ = ±3^j` or a cyclotomic
  factor; interior vectors near a corner (`8gh ≤ kl`); 2b with `16gh ≲ uu'`.
- The side residual with `μ = ±3`: e.g. `p⁵q` with `(α, e₁) = (4, +1)`: `±3σ'⁴ = π^{20} + π̄^{20} ± π^{18}π̄²` (when 3 divides the
  right side). No method here beyond finiteness.
- Reviewed by a separate hostile AI agent (z38, run 15; `reviews/review_z38.md`): every proof holds; Theorems Hg21, Hg41,
  HgSide, Hgl1 were re-derived by hand; Theorem Hg5 and the table rest on S2 and on `seven_rules.py` (floating-point
  polygons, tolerances on the safe side), whose decisions review z38 reproduced in exact arithmetic
  (`experiments/referee_z38/resid.py`).
- Not done: Lean; interval arithmetic for the polygons in `seven_rules.py` itself (done independently by review z38); a proof that `v_3(μ) ≤ 1`; the 2-adic condition of S2 §4.3
  combined with the new inequalities; the general rank-2 case with non-coprime norms (Lemma HgA needs primes:
  a prime power dividing a product of coprime factors divides one of them).
