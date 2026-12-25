Written with Claude (an AI model) for this project (agent PACKQ, integration INT095, 24 December 2026 UTC), from the
research of 23–24 December 2026 (reports `lawq`, not copied into this repository, and `proof_g`, `proof_g2`, which are records in `history/wall_2026-12-24/`) and its four separate AI reviews (rev_lawq,
rev2_wk, rev_trace, REV_PG); the research was led by Drew Carlson.

# The sign law for the twisted surfaces `W_k` (surface W; tier D)

**Status.** Tier D: one AI-written proof of Theorem R and two AI-written proofs of the rest of the sign −1 theorem (proof A through Cassels' pairing, proof B through Hilbert reciprocity on class covers), resting on quoted theorems (section 5), each checked by separate AI reviews,
not peer review; nothing here has been read by a person, and nothing is in Lean. A separate AI review of the folder, REVQ (`reviews/review_revq.md`), found that it holds with gaps (no FATAL); its findings are applied below, each marked [REVQ]. Not counted; no census count of the
repository changes. **Label: extends** the rows "The corner law, the twisted surfaces `W_k` and Lemma P (surface W)"
(the reduction to `W_k`) and "Theorem C4 (surface W)" (proof A generalises C4 to C4_d) of `LEDGER.md`, sections "The
surface W" and "The surface W, continued"; it also bears on the tier-C rows "Theorem B (forced class)" and "Theorem B′
(forced class)" (section 8.2).

**Prior art.** C. D. Long, github long-mathematics/magic-square-of-squares, commit 1699c2ee (December 2026),
`notes/diagonal-sign.md`, dated 12 December 2026 ("Proposed proof, AI-assisted and unrefereed"), states the one-diagonal
form of the sign −1 theorem below (Theorem 2.3 (c)) under weaker hypotheses (he assumes only `x` odd, `y` even, coprime, and derives from his local classification that primes `≡ 5 (mod 8)` occur in `x² + y²` to even exponent and `4 | y`) [REVQ SHOULD 8], adds a clause at the primes `≡ 5 (mod 8)`,
and proves it by a third, elementary argument (section 8.1). **No novelty is claimed.** What this folder adds is a
restatement in the repository's notation, one written proof of Theorem R and two of the rest, with their reviews, the class-level Law R_k for
both signs (not stated in `diagonal-sign.md`; Long's `eight-progressions.md` and `quartic-reciprocity.md`, which the record
bm_r3 §3.10 says state the law, have not been compared with it), and a checker.

Notation as in `LEDGER.md`, section "The surface W", and `../class_census/CLASS_CENSUS.md`. `K = ℚ(i)`, `N` the norm
from `K`, `x̄` the conjugate. Symbols: `(x/p)` Legendre, `(x/p)₄ = x^{(p−1)/4} mod p ∈ {±1}` for `p ≡ 1 (mod 4)` and
`(x/p) = 1`; `[α/𝔭]₄` the quartic residue symbol of `ℤ[i]`. For `k = ∏ p`: `(x/k)₄ := ∏_{p|k}(x/p)₄`, and the
**sign of `k`** is `(2/k)₄ = ∏_{p|k}(2/p)₄`.

## 1. The twisted surfaces and the reduction

**Admissible data.** `k > 1` squarefree, every prime `p | k` with `p ≡ 1 (mod 8)`; `π ∈ ℤ[i]` with `N(π) = k`, written
`π = ∏_{p|k} π_p` (either conjugate for each `p`). Since `k ≡ 1 (mod 8)`, `π` can be taken with odd real part and
imaginary part `≡ 0 (mod 4)`; then `−π` or `π` is primary.

**The surface `W_k`** (the row "The corner law, the twisted surfaces `W_k` and Lemma P"): pairs `τ, σ ∈ K*` (as points of
`ℙ¹ × ℙ¹` over ℚ: `τ = r + is`, `σ = u + iv`) with `πτ² = λ·T`, `πσ² = μ·S`, `λ, μ ∈ ℚ*`, `T = s1 + is2` and `S = t1 + it2`
primitive Gaussian integers, such that the four **corners**
`Z1 = s1S + s2S̄`, `Z2 = s1S − s2S̄`, `Z3 = t1T + t2T̄`, `Z4 = t1T − t2T̄`
have `N(Z1), …, N(Z4)` nonzero squares of ℚ. On the fibre of a fixed `τ` (the **τ-fibre**) `σ` varies. Then
`s1² + s2² = kN²` and `t1² + t2² = kN′²` with `N, N′ ∈ ℤ`; `s1s2t1t2 ≠ 0` (else `k` would be a square); `s1` odd and
`4 | s2` once `N(τ)` is odd (lawq §1; `τ ↦ (1 + i)τ` keeps every class, so this is no restriction). With
`T = πτ²/g` primitive, `g | k` and `N(τ) = gN` (lawq §1).

**Classes.** Every corner with square norm lies in `ℚ*·K*²` (Hilbert 90; `i = (1 + i)²/2 ≡ 2` modulo `K*²`), so
`e := [Z1Z2]` and `f := [Z3Z4]` are classes in `ℚ*/(ℚ* ∩ K*²) = ℚ*/±ℚ*²`. **Every quartic symbol of a class is evaluated
at its squarefree representative** (either sign: `(−1/p)₄ = 1` for `p ≡ 1 (mod 8)`); `(x/k)₄` is not a function of the
class in `ℚ*/±ℚ*²`, since `(c²x/p)₄ = (x/p)₄(c/p)`. Theorem R, Law R_k and C4_d are stated for that representative
(C4_d more generally for any `d` all of whose odd primes `q` have `(k/q) = 1`).

**Lemma 1.1 (the reduction; AI-written proof, rev2_wk Task 1, rev_lawq §1).** For any Gaussian integers
`T = s1 + is2`, `S = t1 + it2`, put `α = (1 + i)T`, `β = S` (ε = 1) or `α = T`, `β = (1 + i)S` (ε = 0), `m + in = α`,
`m′ + in′ = β`, `b + ih = αβ̄`, `d + if = αβ`, `e² = N(T)N(S)`, `a² = n²m′² + m²n′²`, `i² = m²m′² + n²n′²`,
`c² = e² − 2mnm′n′`, `g² = e² + 2mnm′n′`. Then the array `a² b² c² / d² e² f² / g² h² i²` has all eight line sums `3e²`,
identically, its corners `{a², i², c², g²}` are `{N(Z1), N(Z2), N(Z4), N(Z3)}` (ε = 1) or `{N(Z3), N(Z4), N(Z2), N(Z1)}`
(ε = 0), and `(b + d) : (h + f) = m : n` (`check_sign.py` part 1a, exact). Conversely, by Lean's
`IsMSS.primitive_factorization` (tier A), a primitive 3×3 magic square of squares with roots `a b c / d e f / g h i`,
`b ≠ d`, `h + f ≠ 0`, `f ≠ h`, has `b + ih = αβ̄`, `d + if = αβ`, `2e² = N(α)N(β)` with `m : n = (b + d) : (h + f)`,
`m′ : n′ = (b + d) : (f − h)` in lowest terms; exactly one of `N(α), N(β)` is even, and removing `1 + i` from it gives
primitive `T, S` of odd norm. `e` rational ⟺ `N(T)N(S)` a square ⟺ `[T] = [S]` in `K*/ℚ*K*²` (the norm is injective
there: `N(x) ∈ ℚ*²` ⇒ `x ∈ ℚ*K*²`). Let **`c`** be the odd squarefree part of `m² + n²`; it is also that of `m′² + n′²`
and of the edge ratios of every rotation and reflection (rev2_wk Task 1; rev_lawq §1). Taking `k = c` and any `π` of norm
`c` (all lie in one class of `K*/ℚ*K*²`: `π̄ = π·π̄²/k`; the choice of `π_p` or `π̄_p` per prime is absorbed in `τ` and `σ` up to ℚ*), there are `τ, σ` with `πτ² ∈ ℚ*T`, `πσ² ∈ ℚ*S`. **So every primitive magic square of squares with `c > 1` gives a
rational point of `W_c`, and `c = 1` is the corner law (the surface W itself).** By Lemma L1 (Lean `IsMSS.edge_norm` gives every prime `≡ 5 (mod 8)` to even exponent; odd primes of a sum of two coprime squares are `≡ 1 (mod 4)`), every prime of such a `c` is `≡ 1 (mod 8)`. [REVQ MUST 1, with the integrator's text:] Conversely a point of `W_k` gives a magic square of rational squares with nonzero corners (Lemma 1.1). Remark (a separate AI review, REVQ; re-derived by hand by the integrator; tier D): writing a 3×3 magic square as `E+a, E−a−b, E+b / E−a+b, E, E+a−b / E−b, E+a+b, E−a`, two entries coincide only if `a = 0`, `b = 0`, `a = ±b`, `a = ±2b` or `b = ±2a`; the last three put four distinct squares in arithmetic progression (five or seven terms), which is impossible (Fermat; Euler). So a magic square of nine rational squares with a repeated entry is, up to symmetry, `y² x² z² / z² y² x² / x² z² y²` with `x² + z² = 2y²` (or constant); there the edge ratio `m : n` is `1 : 1` or `(x − z) : (x + z)`, of norm `2` or `2(x² + z²) = 4y²`, so `c = 1`. Hence for `k > 1` the square of a point of `W_k` has no repeated entry (an edge entry may still be 0).

## 2. The statements

**Theorem 2.1 (Theorem R; lawq §2.3, with rev2_wk SHOULD 2 and rev_lawq SHOULD 1).** Let `k` be admissible, `π` as in
section 1, `τ` a fibre of `W_k` (`T = πτ²/g = s1 + is2` primitive), and let `f` be squarefree. Suppose that at 2, at every
odd prime `l | s1² + s2²` and at every odd prime `q | f` the τ-fibre has a local point (a `σ` over `ℚ_v` with `N(Z3)`,
`N(Z4)` nonzero squares in `ℚ_v`; `k(t1² + t2²)` is then a square identically) whose class `Z3Z4` lies in `f·K_v*²`.
Then `f` is odd, `(f/p) = 1` for every `p | k`, and `(f/k)₄ = +1`; equivalently `(2f/k)₄ = (2/k)₄`. Only local points
enter (no global point), so it holds for every fibre.

**Theorem 2.2 (Law R_k; lawq VERDICT 1, rev_lawq).** Every rational point of `W_k` has
`(2e/k)₄ = (2f/k)₄ = (2/k)₄`. (Theorem R on the τ-fibre gives the `f` part; on the σ-fibre, by the swap of section 3.4,
it gives the `e` part.)

**Theorem 2.3 (the sign −1 theorem).** Let `k > 1` be squarefree, every prime factor `≡ 1 (mod 8)`, with
`(2/k)₄ = ∏_{p|k}(2/p)₄ = −1`, and `π ∈ ℤ[i]` of norm `k`.
- (a) There are no Gaussian integers `T = s1 + is2`, `S = t1 + it2` with `N(T), N(S) ∈ kℚ*²` (equivalently `T, S ∈ πℚ*K*²`)
  such that `N(t1T + t2T̄)` and `N(t1T − t2T̄)` are both squares; by the mirror argument, none with `N(s1S + s2S̄)` and
  `N(s1S − s2S̄)` both squares. (Nonzero is automatic: `s1s2t1t2 ≠ 0`.)
- (b) Hence `W_k(ℚ) = ∅`, and every 3×3 magic square of squares (if one exists; nine distinct squares of integers; scaled to be primitive; in an orientation and with signs of the roots for which `b ≠ d`, `h + f ≠ 0`, `f ≠ h`, which exist when the entries are distinct) [REVQ MUST 1] has `c = 1` or `(2/c)₄ = +1`, `c` the odd
  squarefree part of `m² + n²`, `m : n = |b + d| : |h + f|` (the same `c` for `(b + d) : (f − h)` and for every rotation
  or reflection). The converse of (b) is not claimed (a point of `W_k` is a magic square of rational squares, possibly
  with repeated entries).
- (c) More strongly: no 3×3 magic square (all eight lines) whose centre, four edge-middles and the two corners of one
  diagonal are squares has such a `c` of sign −1 (the other two corners are rational numbers, not required to be
  squares). In the labels of the τ-fibre, the chain of section 3.7 uses only `N(Z3)` and `N(Z4)`: Theorem R on the
  τ-fibre and the trace on the σ-fibre, whose corners they are; the mirror chain uses only `N(Z1)` and `N(Z2)`. So
  `V34_k(ℚ) = V12_k(ℚ) = ∅`.

By Lemma L1 every `c` of a magic square of squares already has all `p ≡ 1 (mod 8)`, so the only hypothesis that bites is
the sign. Hypotheses used (rev_lawq): `k` squarefree (step (4) of C4 needs `p ∥ k`), `p ≡ 1 (mod 8)` (primary
normalisation, `(2/p) = 1`, `4 | Im π_p`), the shape `T = πτ²`, `S = πσ²` with the same `π` (norm injectivity), nothing
else: no Selmer-group dimension, rank, finiteness of Sha, root number, or the conditions at 7, 31, 47.

**Which `k` this adds for the corner law.** `W_k` is already locally empty when `(k/7)`, `(k/31)` or `(k/47) = −1` (the
row "The corner law, the twisted surfaces `W_k` and Lemma P"; Lean `isSquare_ratio_norm` at 7, 31, 47). Examples of sign
−1: 17, 41, 97, 1241 = 17·73 (already locally empty) and 977, 2713, 2753, 4561, 1513 = 17·89, 602809 = 617·977 (the
`k` with `(k/7) = (k/31) = (k/47) = 1`, where the theorem adds something). Whether the congruences at 7, 31, 47 also
empty the one-diagonal variety of (c) was not checked (they are Lean theorems for full squares).

**What the law gives at sign +1, and on W.** At sign +1 Theorem R and the trace law coincide: the law excludes exactly
the class covers `X^(d)` with `(d/k)₄ = −1` (the `β_d` obstruction of section 4) and carries nothing else (lawq VERDICT 3;
bm_r3 REPORT §§3.6–3.10: no further reciprocity law was found on any sign +1 surface within the spans searched). On W
itself (`k = 1`) there is no sign law: no prime of `k`, no quartic symbol, and the trace class is trivial.

## 3. Proof A (agent LAWQ, 23 December 2026; reviews rev_lawq, rev2_wk; the trace step and C4_d: rev_trace)

### 3.1 Identity 2.1
For an odd prime `q` put `χ_q(α) := ∏_{𝔮|q}[α/𝔮]₄` and `[q/π]₄ := ∏_{p|k}[q/π_p]₄`.

**Lemma 3.1.** For odd `q | s1s2`: `[q/π]₄ = χ_q(π) = (2/q)^{[q|s1]}·(N(τ)/q)` (split `q`: the two symbols of a rational are conjugate).
*Proof.* For rational `x` prime to `q`, `χ_q(x) = 1`; `χ_q(i) = (2/q)`; `χ_q(τ)² = (N(τ)/q)` (both splitting types).
`q ∤ N(τ)` because `N(T) ≡ s_j² ≢ 0 (mod q)`. If `q | s2`: `πτ² = gT ≡ g·s1 (mod q)`, so `χ_q(π) = χ_q(τ)^{−2} =
(N(τ)/q)`. If `q | s1`: `πτ² ≡ i·g·s2`, so `χ_q(π) = (2/q)(N(τ)/q)`. Quartic reciprocity (`π` primary up to sign,
`[−1/q]₄ = 1`; `−q` primary if `q ≡ 3 (mod 4)`, `q = λλ̄` with `λ` primary if `q ≡ 1 (mod 4)`; the sign factor is 1 since
`(p − 1)/4` is even for `p ≡ 1 (mod 8)`) gives `[q/π]₄ = χ_q(π)`. ∎ *Checked:* part 2 of `check_sign.py` (both equalities,
exactly).

### 3.2 The local lemmas (τ-fibre fixed; `P` a local point at the place named)
- **(a) At 2.** `Z3Z4 ∈ K₂*²`, hence `f ∈ ±ℚ₂*²` (odd, `≡ ±1 (mod 8)`). *Proof.* `Z3Z4 = T²(t1² − t2²ρ²)` with
  `ρ = T̄/T ≡ 1 − 2i s2/s1 (mod 16)`, so `ρ² ≡ 1 (mod 16)`. Since `k(t1² + t2²)` is a square, `k ≡ 1 (mod 8)` and
  `(t1, t2)` is scaled to be primitive in `ℤ₂`, one `t_j` is odd and the other `≡ 0 (mod 4)`. If `t1` is odd, `t1² − t2²ρ² = t1²(1 + 16w)`;
  if `t2` is odd, it is `(i t2 ρ)²(1 + 16w′)`; and `1 + 16w ∈ ℤ₂[i]*²` (Hensel, `v(2) = 2` in `ℤ₂[i]`); finally
  `ℚ₂* ∩ K₂*² = ±ℚ₂*²`. ∎ The argument uses none of the conditions on the corners (REV_PG objection 10); `k(t1² + t2²) = (kN(σ)/h)²` holds identically.
- **(b, c) At every odd `l | s1² + s2²`** (every `p | k` and every `l | N`): `f ∈ ℚ_l*²`. *Proof.* `l` splits,
  `α ↦ (α₊, α₋)`; exactly one of `T₊, T₋` (say `T₋`) is divisible by `l`; `Z3Z4 ↦ (t1²T₊² − t2²T₋², t1²T₋² − t2²T₊²)`
  and `f` is the class of either component. If `t1` is a unit the component `t1²T₊² − t2²T₋²` is `t1²T₊²(1 − x²)` with `x ∈ lℤ_l`; otherwise the
  other is `−t2²T₊²(1 − x²)`; and `−1 ∈ ℚ_l*²`. ∎ (Only the class is used.)
- **(d) At odd `q | s1s2`:** `v_q(f)` odd ⇒ `(2/q) = 1`. *Proof* (`q | s1`; `q | s2` alike). `X3, X4 ≡ 0 (mod q)`,
  `Y3 = s2(t1 − t2)`, `Y4 = s2(t1 + t2)`. If `t1 ≢ ±t2` both `Z3, Z4` are `q`-units. If `t1 ≡ ±t2`, the condition
  `k(t1² + t2²) ≡ 2kt1²` a nonzero square, with `(k/q) = 1` (`q | s1` gives `s2² ≡ kN² (mod q)`, `q ∤ s2`), gives `(2/q) = 1`. ∎ (It uses `C5 = k(t1² + t2²)`, not `C1`.)
- **(e) At odd `q ∤ s1s2(s1² + s2²)`:** `v_q(f)` is even. *Proof.* Inert `q`: `Z3, Z4` are `q`-units (`q | Z3` forces
  `q | t1 + t2` and `q | t1 − t2`). Split `q`, components `Z3± = t1T± + t2T∓`, `Z4± = t1T± − t2T∓`: if `q | Z3+` then
  `Z4+ ≡ 2t1T+` (`t1` a unit: `q | t1` and `q | Z3+` would give `q | t2`) and `Z3− ≡ t1(T−² − T+²)/T−` are units (`T+ ≢ ±T−` as `q ∤ s1s2`), so `v(Z3+) = v(N(Z3))` is even because
  `N(Z3)` is a square; likewise for `Z4+` with `N(Z4)`. ∎ It uses `N(Z3)` and `N(Z4)` squares separately (not only
  their product). The same conclusion in local form: at odd `q ∤ s1s2`, `q ∤ gcd(X_j, Y_j)` (`j = 3, 4`) since `(t1, t2)`
  is primitive, so `Z3, Z4` have class of even `q`-valuation (inert `q`: units; split `q`: both components have the same
  valuation parity and are not both divisible by `q`).

### 3.3 Theorem R
*Proof of Theorem 2.1.* By (a) `f` is odd; by (b, c) and (e) every odd `q | f` divides `s1s2`; by (b) `(f/p) = 1` for `p | k`.
In Gaussian symbols, `(f/k)₄ = [f/π]₄ = ∏_{q|f}χ_q(π) = ∏_{q|f}(2/q)^{[q|s1]}(g/q)(N/q)` (quartic reciprocity and
Lemma 3.1, with `N(τ) = gN`) `= (g/f)(N/f)` (by (d): `(2/q) = 1` whenever `q | s1` divides `f`) `= (f/g)(f/N)` (Jacobi
reciprocity; `g, N ≡ 1 (mod 4)`) `= 1` by (b, c), since every prime of `g` and of `N` divides `s1² + s2²`. ∎
*Checked:* the core identity `[f/π]₄ = (g/f)(N/f) = (f/g)(f/N)` exactly (part 2); the lemmas and the theorem at sampled
local points (part 3; a test).

### 3.4 The swap
With `T = s1 + is2 = πτ²/g` and `S = t1 + it2 = πσ²/h`, exchanging the roles of `τ` and `σ` exchanges
`Z1 = s1S + s2S̄ ↔ Z3 = t1T + t2T̄` and `Z2 ↔ Z4` (an exact relabelling; part 1b); the σ-fibre has the same `k` and `π`
(`t1² + t2² = k(N(σ)/h)²`), and C4 needs only `t1, t2` coprime with that property (`t1t2 ≠ 0` because `k` is not a
square). Rational rescalings and units change classes by squares only. So `e_σ = f_τ` and `f_σ = e_τ`; the swap carries
the phantom class.

### 3.5 The trace (X6 of gapmap, re-derived in rev_trace and rev2_wk)
Let `P` be a point of `W_k` with `s1 + is2 = πτ²/g` and `Z1Z2 ∈ d·K*²` (`d` squarefree: the e-class of `P` on the
fibre of this `τ`; in 3.7 this is applied with the roles of `τ` and `σ` exchanged). Put `S := t1 + it2 = uπ′σ²/h` (any
`π′` of norm `k`, any unit `u`, `h ∈ ℚ*`), `ρ = uπ′/conj(uπ′)`, `W = σ/σ̄`, `S1 = s1ρ`. Then, identically:
- `Z1Z2 = S̄²(S1²W⁴ − s2²)`, so `(W, y)` with `d·y² = S1²W⁴ − s2²` is a `K`-point;
- `Q = (dS1²W², d²S1²Wy)` lies on `Y² = X³ − (dS1s2)²X`;
- `ρ = kλ²` with `λ = uπ′/k`, so `φ(X, Y) = (X/λ², Y/λ³)` lands on the ℚ-curve `E_m: y² = x(x − m)(x + m)`, `m = d·s1s2·k`;
- `X′ ∓ m = dS1·Z_{2,1}/(S̄λ²)` (`X′ = X/λ²`), `N(S) = kN(σ)²/h²`, `N(ρ) = 1`.
Hence `R := Q + Q̄ ∈ E_m(ℚ)` and `δ(R) = cor δ_K(Q) = (1, k·N(Z2), k·N(Z1)) = (1, k, k) =: A` (the Kummer map commutes
with corestriction, tier E), because `N(Z1), N(Z2)` are squares and `N(S̄) ∈ kℚ*²`. `R = O`, `R ∈ 2E(ℚ)` or `R`
torsion are impossible on `W_k`, because the identity forces `δ(R) = A ∉ δ(E[2])` (and `E_core(ℚ)_tors = E[2]`); on W (`k = 1`) the degenerate points
give `R = O` or `δ(R) = 1`. *Checked:* every identity exactly, for the four units and any `π′` (part 1c).

### 3.6 Theorem C4_d (rev_trace MUST 2; lawq §2.4)
**Statement.** Let `k`, `s1`, `s2` be as in C4 (`s1² + s2² = kN²`, coprime), `d` squarefree (either sign),
`m = d·s1s2·k`, `E: y² = x(x − m)(x + m)`, `A = (1, k, k)`, `B = (k, k, 1)` (classes of `x, x − m, x + m`).
(i) `A ∈ Sel²(E/ℚ)` iff `p ∤ d` and `(d/p) = 1` for every `p | k`, and `(k/q) = 1` for every odd prime `q | d` with
`q ∤ s1s2`; then also `B ∈ Sel²`. (ii) Then `⟨A, B⟩ = ∏_{p|k}(2d/p)₄` (Cassels' pairing; see 3.7 for what of it is used).
**Proof.** (i) At `p | k`, `p ∤ d`: `(s1s2/p) = 1` (Lemma A1 of C4), so `δ_p(T1) ≡ (1, dk, dk)`, the other torsion images
have ramified first coordinate, and the local image is the torsion span (`p` odd, `p | m`); so `A` is local iff
`(d/p) = 1`, and then `C_B ∋ (√(−ds1s2), √(−2ds1s2), 0)`. At `p | gcd(d, k)`: `E_core` has good reduction at `p` and `A` is
ramified there, so `A ∉ Sel²`. At odd `q | d`, `q ∤ s1s2`: `A, B` are trivial if `(k/q) = 1`, and if `(k/q) = −1`,
`A = (1, u, u)` with `u` a non-residue unit is not in the torsion span. Odd `q | s1s2`, 2, ∞ and the other `q`: as in C4.
(ii) The steps (2)–(5) of C4's proof (`twists_c4/`, the row "Theorem C4 (surface W)") with `s1s2` replaced by `ds1s2`:
the conic `Q_2: z1² − kz3² + mz0² = 0` has a primitive point `R = (R0, R1, R3)` (Hasse–Minkowski; `C_A` is locally
soluble); `p | R1`, `p ∤ R0`, `R3² ≡ ds1s2R0² (mod p)`; odd `q | R0` has `(k/q) = 1`. Every place where `k` is a local
square contributes 1, which under (i) includes every `q | m`; `q ∤ 2km` with `(k/q) = −1` contributes 1 by C4's step (3)
(Hasse–Weil for `q ≥ 11`; an exhaustive check for `q = 3, 5, 7`). At `p | k`, the point
`P = (1 : 0 : ι√(ds1s2) : −δ√(ds1s2)) ∈ C_A(ℚ_p)` (`ι² = −1`, `δ = ±1` with `R3 ≡ δ√(ds1s2)R0`) has
`H1(P) = √(ds1s2)(ι + δ)`, `H2(P) = kU`, `U ≡ 2ds1s2R0 (mod p)`, and `(√(ds1s2)/p) = (ds1s2)^{(p−1)/4} =
(d/p)₄(−1)^{(p−1)/8}(s2/p)`, so `factor_p = (2d/p)₄(s2/p)(R0/p)`. Jacobi reciprocity as in C4 (step (5)) gives
`∏_{p|k}(s2/p)(R0/p) = 1`. ∎ (The formula is well defined: `(−1/p)₄ = 1`, and `d` is the squarefree representative.)
*Checked:* step (3) at `q = 3, 5, 7` exhaustively (part 6). The pairing value itself is not rerun here (section 6).

### 3.7 The combination
Let `P ∈ W_k(ℚ)` and `f = f_τ(P)` (squarefree). By Theorem R on the τ-fibre, `f` is odd, `(f/p) = 1` and `(f/k)₄ = 1`;
every odd `q | f` divides `s1s2`, so `(k/q) = 1`. By the swap, `d := e_σ(P) = f`. By the trace on the σ-fibre,
`R ∈ E_core(d·t1t2·k)(ℚ)` with `δ(R) = A`; the hypotheses of C4_d (i) hold for `d` on the σ-fibre. (They also follow from `A = δ(R) ∈ Sel²` and C4_d (i); what Theorem R contributes to proof A is only `(d/k)₄ = +1`.) [REVQ SHOULD 2] Lift `R` to a rational point of the 2-covering `C_A` at which every tangent form `H_i` is nonzero (one exists: `R` has infinite order, since `E_core(ℚ)_tors = E[2]` and `δ(R) ∉ δ(E[2])`, so `C_A(ℚ)` is infinite) [REVQ SHOULD 3]; take that point at every place. By Cassels 1998 each local factor of his formula is
independent of the local point, so the product of the local factors equals `⟨A, B⟩ = (2d/k)₄`; by Hilbert reciprocity
the product at the global point is 1. So `1 = (2d/k)₄ = (2/k)₄(d/k)₄ = (2/k)₄`. At sign −1 this is a contradiction,
so `W_k(ℚ) = ∅`, for every `π` of norm `k` (the proofs use only `N(π) = k`). At sign +1 there is no contradiction, and
Law Q_k (`(2e/k)₄ = (2f/k)₄ = +1`) follows from Theorem R alone. No Selmer dimension, rank, finiteness of Sha or
projection formula is needed. *Checked:* part 3 (at the sampled admissible classes, the contradiction at sign −1 on
every class and none at sign +1).

## 4. Proof B (agent PROOF_G, session bm_r3, 24 December 2026; review REV_PG)

### 4.1 The class covers
Notation of proof B: `T = πτ0² = s1 + is2`, `S = πσ0² = t1 + it2`, `A = t1 + t2`, `B = t1 − t2`,
`Z3 = As1 + iBs2 = t1T + t2T̄`, `Z4 = Bs1 + iAs2 = t1T − t2T̄`, `Z_j = X_j + iY_j`, `F_j = y_j²` (`F_j = N(Z_j)`),
`M = kN(τ0)N(σ0)`, `y34 = y3y4`, `Z34 = Z3Z4 = X34 + iY34`. For squarefree `d`, the **class cover** `X^(d)` is `W_k` with
`w34² = 2d(y34 + X34)`. `U^(d) ⊂ X^(d)` is the open set where `s1s2·y3(y3 + X3)(y3 + Y3)(y4 + X4)·w34·N(τ0) ≠ 0`.

**S1 (the reduction; REV_PG: holds).** Rational points lie in `U`: for every `k > 1`, `s1s2t1t2 ≠ 0`; `A, B, a, b ≠ 0`
(otherwise `2k` would be a square); `F3 > 0`; each of `y3 ± X3`, `y3 ± Y3`, `y4 ± X4` and `y34 ± X34` has a nonzero square
as its product with its partner (`(Bs2)²`, `(As1)²`, `(As2)²`, `(2N(S)s1s2)²`); `N(τ0) > 0`. `W_k(ℚ)` is the union of the
images of the `X^(d)(ℚ)` over squarefree `d > 0` (Hilbert 90: `Z34 = (y34/N(w))w²`; the sign of `y4` is fixed by
`N(ξ) = ±y34/d`, and the other sign gives `X^(−d) ≅ X^(d)` through I6). For a class `b` that is a sum of quaternion
symbols with entries regular and nonzero on `U`, at `P ∈ U(ℚ)` Hilbert reciprocity gives `Σ_v inv_v b(P) = 0`; so if
`inv_v b` is constant `= c_v(b)` on `U(ℚ_v)` for every `v` and `Σ_v c_v(b) = 1`, then `U(ℚ) = X^(d)(ℚ) = ∅`. (At points
of `U^(d)(ℚ_v)` where `y4 = 0`, `y1 = 0` or `y2 = 0`, or that are singular on `X^(d)`, constancy follows from local
constancy of the evaluation on `U(ℚ_v)`, all entries being nonzero and regular there.) What the argument gives is exactly this:
**no point of `U^(d)(𝔸_ℚ)` has total invariant 0**, given constancy on `U^(d)(ℚ_v)`; no smooth compactification, no
unramifiedness and no Cassels–Tate input are used.

### 4.2 Identities (hand derivations; checked exactly by `check_sign.py` part 1d, and by PROOF_G and REV_PG modulo large primes)
I0 `N(T) = kN(τ0)²`, `N(S) = kN(σ0)²`. I1 `F3 + F4 = 2N(S)N(T) = 2M²`. I2 `2(y + X)(y + Y) = (X + Y + y)²` when
`y² = X² + Y²`. I4 `N(y3 + Z3) = 2y3(y3 + X3)`, `N(y3 − iZ3) = 2y3(y3 + Y3)`, `(y + Z)² = 2Z(y + X)` for `y² = N(Z)`.
I5 `X34 = AB(s1² − s2²)`, `Y34 = 2N(S)s1s2`, `Z4Z̄3 = AB·N(T) + 4i·t1t2s1s2`. I3 `ζ = (y34 + Z34)/w34` has `ζ² = Z34/d`,
`N(ζ) = y34/d`; `η := (y3 + Z3)(y4 + Z4)w34/(2(y34 + Z34))` satisfies **`d(y3 + X3)(y4 + X4) = η²`**, and `η` is real
(`η/η̄ = (Z3/y3)(Z4/y4)(y34/Z34) = 1`). I6 `w′ = 2dY34/w34` has `w′² = 2d(y34 − X34)`. I7 `ξ = ζZ̄3/y3` has
`ξ² = Z4Z̄3/d`, `N(ξ) = y34/d`, so `2d(y34 + kN(τ0)²AB) = (2d·Re ξ)²` (with I5).

### 4.3 The classes
[REVQ SHOULD 4:] Write `Γ1 = (2k, y3) + (s1s2, y3(y3 + Y3)) + (2, s1)`; by I2, `(y3 + X3)(y3 + Y3) ∈ 2ℚ*²`, so `(s1, y3(y3 + X3)) = (s1, y3(y3 + Y3)) + (2, s1)`. By I3, `(d, y4 + X4) = (d, −1) + (d, y3 + X3)`, so the class `Γ_d = Γ1 + (d, y3) + (d, y4 + X4) + (k, w34)` found by
bm_r3 is `Γ_d = Γ′_d + (d, −1)` with
**`Γ′_d = (2k, y3) + (d·s1, y3(y3 + X3)) + (s2, y3(y3 + Y3)) + (k, w34)`**
(`(d, −1)` is constant with total 0). The second class is **`β_d = (d, N(τ0))`** (wildE §2), the Brauer form of
Theorem R.

### 4.4 Local invariants of `Γ′_d` (REV_PG: each holds; Part 2 closes L_2, L_d, L_good)
- **∞ (S6):** `d, k > 0` and `|X3|, |Y3| ≤ |y3|`, so every symbol is 0.
- **`p | k` (S7):** `p ∤ d`, `d ∈ ℚ_p*²`, and `inv_p Γ′_d = [p ≡ 9 (mod 16)] + [(d/p)₄ = −1]` at every point of
  `U^(d)(ℚ_p)`, including `p | N(τ0)N(σ0)` (proof_g §4.2: scaling `T ↦ λT`, `S ↦ μS` changes `Γ′_d` by `(2, μ)`, which is
  0 at `p`; the reductions `s1s2 ≡ ±ι(T_u/2)²`, `Z34± ≡ c²`, `y3 ≡ ζ8·c`; the branch `y34 ≡ −c²` in one line:
  `(k, Y34)_p = (k, 2s1s2N(S))_p = (k, N(S))_p = (k, k)_p = (k, −1)_p = 0`).
- **2 (S8, S9 = L_2):** `k ∈ ℚ₂*²`, so `inv_2 Γ′_d(P) = inv_2 Γ1(P)` with `Γ1 = (2k, y3) + (s1s2, y3(y3 + Y3)) + (2, s1)`,
  using lemma (a) (by lemma (a), every point of `W_k(ℚ₂)` with `Y34 ≠ 0` lifts to `X^(d)(ℚ₂)` for every `d ∈ ±ℚ₂*²`, so
  L_2 is a statement about `Γ1` on all of `W_k(ℚ₂)`, independent of `d`). **L_2:** `inv_2 Γ1 = flag(π)` at every point
  of `W_k(ℚ₂)` in `U`, where `flag(π) = [a0 ≡ ±3 (mod 8)] + [b0 ≡ 4 (mod 8)]` for `π = a0 + b0i`. *Proof (by exhaustive
  computation):* everything at 2 depends on `π` modulo `4(1 + i)` (units `≡ 1 mod λ⁵` are squares); admissible `π` fall
  into four classes, represented by `(a0 mod 8, b0 mod 8) ∈ {(1,0), (3,0), (5,0), (7,0)}` up to `(4, 4)`, `(8, 0)`; `flag`
  is constant on each; `ℙ¹(ℚ₂)²` is split into residue cells until on every cell either a defining condition fails or
  every point, with both signs of `y3`, has the same invariant. [REVQ SHOULD 5:] On a cell every value is known modulo the power of 2 given by the cell; a symbol whose second entry is a square class on the cell is 0 whatever its first entry, and the class of `y3 + Y3` is read from `y3 − Y3` when that is better determined (their product is `X3²`). Without the first rule the cells around the points of `ℙ¹(ℚ₂)` where `s1s2 = 0` (they exist: `Im(πτ²) = 0` has discriminant `4k`, a 2-adic square) never stabilise. The programs evaluate `Γ1` as `(2, y3) + (s1, y3(y3 + X3)) + (s2, y3(y3 + Y3))`. No cell fails a defining condition: every point of `ℙ¹(ℚ₂)²` off `s1s2t1t2 = 0` lies in `W_k(ℚ₂)`. Two programs: proof_g2's `l2_exhaust.py` (12 `π`) and
  REV_PG's `l2_indep.py` (15 `π`, a different precision method), both 0 undecided cells and one value `= flag(π)`, and a
  third here (`check_sign.py` part 4, after REV_PG's method: 8 `π`, two per class).
- **Good `p ∤ 2kd` (S10, S11 = L_good):** `inv_p Γ′_d = 0` off the 25 corner points (proof_g §4.4; the corner curves `C3`,
  `C4` are smooth mod `p`, REV_PG objection 8: `2Z3+` is a diagonal biquadratic form of coefficient determinant `2ιk²`);
  at the 25 corner points by the case analysis of proof_g2 §C, in which the corners `(T = 0, t1)` and `(T̄ = 0, t2)` are
  `C3 ∩ C4` corners covered by C.4 through `ι ↦ −ι` (so "13 trivial + 12", REV_PG P2-1).
- **`q | d` (S12 = L_d):** `q ∤ k`, `(k/q) = (2/q) = 1`, every point lies over a corner point, and `inv_q Γ′_d = 0` by the
  four configurations of proof_g2 §B (independently in REV_PG §4; the `≡ … (1 + O(q))` error terms not written out). [REVQ MUST 3, with the integrator's text:] The hand analyses cited in this section (proof_g §4.2 and §4.4, proof_g2 §B and §C) are in `history/wall_2026-12-24/proof_g.md` and `proof_g2.md` as records (AI-written, tier D, copied unedited; they cite programs that are not in the repository), reviewed by REV_PG (`reviews/review_rev_pg.md`) and not re-derived by REVQ.

### 4.5 Assembly (S13) and conclusion (S15)
`Σ_v c_v(Γ′_d) = flag(π) + Σ_{p|k}[p ≡ 9 (mod 16)] + Σ_{p|k}[(d/p)₄ = −1]`. On admissible `π`, `π mod 8 ∈ {1, 3, 5, 7} ×
{0, 4i}` and multiplication is componentwise, so `flag` is a homomorphism; `[p_j ≡ 9 (mod 16)] = [a_j ≡ ±3 (mod 8)]`;
Gauss's criterion (`(2/p)₄ = 1` iff `8 | b`) gives `flag(π) + Σ[p_j ≡ 9 mod 16] = Σ[(2/p_j)₄ = −1]`. So **the total of
`Γ′_d` is `[(2d/k)₄ = −1]`** for every admissible `k`, prime or composite. **`β_d`** (S14): constant local invariants,
nonzero only at `q | d`, where `inv_q β_d = (N(τ_q)/q) = χ_q(π) = [q/π]₄` (identity 2.1 and lemma (d), local), with total
`∏_{q|d}[q/π]₄ = (d/k)₄` (quartic reciprocity): this is Theorem R. Two local facts it needs at every `ℚ_q`-point of
`X^(d)`, `q | d`, are true locally (REV_PG objection 9): `q ∤ N(τ0)` (lemma (c) would make `Z34±` squares, against
`v_q(d) = 1`) and `q | s1s2` (odd `v(Z34±)` forces `Z3 ≡ 0` or `Z4 ≡ 0` in both components, hence `As1 ≡ Bs2 ≡ 0` or
`Bs1 ≡ As2 ≡ 0`); REV_PG writes that lemma (d) needs `F1` to be a square, so that `β_d`'s constancy uses the full `W_k`, not just
`{F3, F4}` squares; lawq's proof of (d) also gives the route through `C5 = k(t1² + t2²)`, which is a square identically,
and rev_lawq ("uses C5, not C1") and rev2_wk (its one-diagonal test drops `C1`, `C2`) use that route (3.2 (d)). Lemma (d) as proved in §3.2 uses only that `k(t1² + t2²)` is a square in `ℚ_q`, which holds identically on the fibre; so `β_d`'s constancy does not need `F1` (re-derived by REVQ, a separate AI review) [REVQ SHOULD 6]. Since `(2d/k)₄(d/k)₄ = (2/k)₄`, at sign −1 one of the two totals is 1 for every `d`; by S1, `X^(d)(ℚ) = ∅` for
every `d`, so `W_k(ℚ) = ∅`. *Checked:* the assembly on 1,800 admissible `π` (part 5).

## 5. What this rests on

Quoted (tier E; read by AI models, not re-derived here):
- (a) **quartic reciprocity** in `ℤ[i]` and its supplementary laws, and **Jacobi reciprocity** (both proofs; Lemma 3.1,
  Theorem R, C4 step (5), `β_d`);
- (b) **Hilbert reciprocity** for quaternion algebras over ℚ (both proofs);
- (c) **Gauss's criterion** for `(2/p)₄` (proof B's assembly; row "Gauss's criterion" of the quoted results);
- (d) **Cassels 1998** (J. W. S. Cassels, *Second descents for elliptic curves*, J. reine angew. Math. 494 (1998)
  101–127): only that the local factors `(H_i(P_v), b_i)_v` of his formula are constant on `C_A(ℚ_v)` for `b ∈ Sel²`
  (plus Hilbert reciprocity at the global point `R`), with the index convention "the conic omitting `z_i` pairs with
  `b_i`", read in Wang–Zhang, arXiv:2303.05058, §2.3 (by rev_c4k; Cassels 1998 itself has not been opened by anyone in this project, as the tier-E row of `LEDGER.md` records) and fixed twice independently by computation (C4K: the only alternating form; rev2_wk: the only matching that kills `δ(E(ℚ))` on curves with rank 1 and `Sha[2] ≠ 0`). The per-place constancy used in §3.7 is the statement that makes Cassels' formula independent of the local points; it was not read in the source [REVQ MUST 2]. "Cassels' pairing = Cassels–Tate pairing" is not needed (proof A only);
- (e) **Hasse–Minkowski** (a rational point on the conic `Q_2`) and **Hasse–Weil** for the genus-1 curve `C̄_A` at
  `q ≥ 11` (proof A, C4 step (3));
- (f) **functoriality of the Kummer map under corestriction**, `cor ∘ δ_K = δ ∘ Tr` (proof A, the trace);
- (g) **Hilbert 90** (both proofs: classes rational; the descent to the `X^(d)`); Lean `IsMSS.primitive_factorization`,
  `IsMSS.edge_norm` (tier A) for the reduction from a magic square.
Written proofs (tier D, AI-written, reviewed by AI models): Lemma 1.1, Lemma 3.1, lemmas (a)–(e), Theorem R, the swap,
the trace, C4_d, the combination (proof A); S1, I0–I7, S3, S6–S8, S10, L_good, L_d, S13 (proof B).
Computed: proof B's L_2 (an exhaustive 2-adic computation, three programs); C4's step (3) at `q = 3, 5, 7` (exhaustive).

**Shared by the two proofs:** the reduction from a square to `W_k` (Lemma 1.1); the descent to the classes `f`
(`X^(d)`); Theorem R, its identity 2.1 and its local lemmas (proof A uses them as Theorem R; proof B as `β_d`, cited from
lawq/wildE, S14); quartic, Jacobi and Hilbert reciprocity. **Independent:** the second half. Proof A uses the swap, the
trace to `E_core(d·t1t2·k)` and C4_d (Cassels' local constancy); proof B uses the class `Γ′_d` on `X^(d)` (no Cassels
input; one exhaustive 2-adic computation). So proof B is a second proof of the half that needs Cassels; it is not a
second proof of Theorem R.

## 6. What `check_sign.py` checks, and what it does not

`check_sign.py` (standard library, exact arithmetic, 6.5 s and 18 MB on 2 cores; output `check_sign.txt`):
1. exact symbolic identities (its own polynomial arithmetic over `ℚ(i)`): Lemma 1.1 for both choices of `1 + i`; the
   swap; the trace identities of 3.5 for the four units and a general `π′`; I1–I7 of 4.2 (I2, I3, I4, I6, I7 at the
   generic point of `{y3² = N(Z3), y4² = N(Z4), w34² = 2d(y34 + X34)}` through conic parametrisations);
2. Lemma 3.1 (both equalities) for every odd `q | s1s2` and the core identity of 3.3 for every admissible squarefree `f`
   made of primes of `s1s2`, on 1,118 fibres of 13 values of `k` (`r ≤ 14`): 3,230 and 4,254 cases;
3. **a test, not the proof:** lemmas (a)–(e) at local points of 80 fibres of 8 values of `k` found by sampling 400
   `σ ∈ ℤ[i]` per fibre (each sampled point is a genuine local point: the squareness of `N(Z3)`, `N(Z4)` is tested
   exactly in `ℚ_v`), and Theorem R on the classes `f` that the sample shows locally admissible at 2, at the primes of
   `s1² + s2²` and at the primes of `f` (candidates: `±1, ±2` times products of the odd primes of `s1s2` and two
   auxiliary primes): 106 classes on sign −1 fibres (26 with `|f| > 1`), 98 on sign +1 fibres (18), no violation; the
   chain's contradiction (`(2f/k)₄ ≠ +1`) on all 106 at sign −1 and on none of the 98 at sign +1 (this verdict follows algebraically from Theorem R's `(f/k)₄ = +1` on the same classes and is not an independent control [REVQ SHOULD 7]);
4. L_2 by exhaustion for two `π` in each of the four classes mod `4(1 + i)` (1,632 cells each, 0 undecided, one value
   `= flag(π)`), and the mutation control (`(2, y3)` dropped: both values on 672 and 960 cells);
5. the assembly of proof B on all 1,800 admissible `π` of 191 values of `k` with one to three primes below 1,200;
6. C4's step (3) at `q = 3, 5, 7`: every configuration has a good point.
Four planted faults must be refused (`--plant id21`: the factor `(2/q)^{[q|s1]}` dropped from Lemma 3.1; `reduction`: the
sign of `2mnm′n′` in `c²`; `l2`: the term `(2, y3)` dropped; `admissible`: the conditions at the primes of `s1² + s2²`
dropped from the admissibility test, which lets classes with `(f/p) = −1` through); each ends `REFUSED`, exit 1.

**Not rerun here:** Cassels' pairing `⟨A, B⟩ = (2d/k)₄` of C4_d and its local constancy (the reviewers' own evaluators:
rev2_wk `cas.py`, `const_test.py`, 496 pairings and 889 places × 6 points; rev_trace `t7_cassels.py`, 16,052 random
`(k, τ, d)`; rev_lawq `locconst.py`; PARI `ellrank` as falsifier in all three; programs in `reviews/checks/`); proof B's
local invariants at `p | k`, good `p` and `q | d` on sampled points of `X^(d)` (REV_PG sets A, C, E: 105, 97 and 132
`(k, d, p)` jobs, 0 failures); the falsifier searches for rational points (rev2_wk Task 3, rev_lawq §1; vacuous: no
point of `V34_k` or `W_k` was found for any `k > 1` of either sign).

## 7. What this does not establish, and its weak points

- **Read by AI models only.** Both proofs and all four reviews are AI-written; no person has checked a step; nothing is
  in Lean. Tier D.
- **At tier D it bears on the corner law only for `c` of sign −1.** Sign +1 (e.g. `k` = 617, 2857, 3761, 5233, 12377; 697 is already locally empty at 31 and 47) [REVQ SHOULD 11] and
  `c = 1` (the surface W) are untouched; nothing is excluded for the magic square beyond these `c`. At sign +1 the law
  excludes only the covers with `(d/k)₄ = −1`.
- **No known rational point can test the chain.** Every control is degenerate (`k = 1`, where the chain correctly
  predicts nothing) or vacuous: the searches find no point of `V12_k`, nor even of the product variety
  `N(Z3)N(Z4) = □`, for any `k > 1` of either sign (rev_lawq §1; rev2_wk Task 3: `V34_k` is of general type and the
  unobstructed sign +1 twists are empty in the same boxes). The falsifier hunts have little power.
- **Proof A rests on one quoted property of Cassels' formula** (local constancy) and on its index convention, fixed
  numerically twice; an elementary proof of C4_d along `C_A(ℚ) ≠ ∅ ⟺ Im(π²ρ⁴) ∈ −Dℚ*²` was attempted in rev2_wk and not
  finished.
- **Proof B is not independent of Theorem R** (section 5; the hand analyses L_good and L_d are in `history/wall_2026-12-24/proof_g.md` and `proof_g2.md` as records, AI-written, tier D, copied unedited, citing programs that are not in the repository; reviewed by REV_PG and not re-derived by REVQ [REVQ MUST 3]): its `β_d` (S14) is cited from lawq and wildE §2, an unreviewed
  sketch that omits two local facts (REV_PG objection 9 supplies them; its verdict on S14 is "holds with gaps"). Proof B's
  hand case analyses (L_good, L_d) are reviewed only by REV_PG, who did not re-derive all 25 corners of L_good and did not
  write out the error terms of L_d; L_2 rests on three programs of the same method family (cells and exact 2-adic
  precision). **Unramifiedness of `Γ′_d` is not established**: residues in codimension 1 are trivial (REV_PG: holds), but
  L_sing (the exceptional divisors over the singular points) is only argued and is not used; what the argument gives is the
  constancy on `U^(d)(ℚ_v)` and the empty adelic set of 4.1, not an obstruction on a smooth proper model. Whether the
  obstruction is the algebraic Brauer–Manin obstruction of `W_k` itself was not determined.
- **Hasse principle (a consequence, with the record's caveat).** The LEDGER row on `W_k` records `W_1513` and `W_2753`
  as locally soluble at every place (rev010_B: explicit at 2, ∞ and every prime `≤ 10⁴`; beyond, a Weil-bound sketch). If both the local solubility beyond `10⁴` (sketched) and this tier-D theorem hold, a smooth proper model of `W_1513` and of `W_2753` would be a counterexample to the Hasse principle. The obstruction found is a descent obstruction (2-coverings, then quaternion algebras `(H_i, k)` split by `ℚ(√k)` in proof A, classes on the covers `X^(d)` in proof B); whether it comes from `Br(W_k)` was not determined [REVQ SHOULD 12].
- **The tables of lawq §3.1–3.2 at `k = 17, 41, 1241`** test the fibre-local lemmas only: those surfaces are locally empty
  at 7, 31 or 47.
- **The e-side is free on its own fibre:** Law R_k's e-part is Theorem R on the σ-fibre; for example the phantom class
  `(core(ab), 1)` passes the τ-local tests on some sign −1 fibres (rev_lawq SHOULD 4).
- **The sampled test of part 3** uses small `σ` and finitely many places; a class it calls admissible is admissible at
  those places, but it does not enumerate all admissible classes.
- **Prior art (section 8)** was found by the comparison FRONTIER of 24 December 2026 after the reviews; none of the four
  reviews read Long's note, and rev2_wk's search ("nothing found that states or implies the result") did not cover it.

## 8. Prior art and relation to the repository

### 8.1 C. D. Long, `notes/diagonal-sign.md` (headed 12 December 2026, committed 13 December 2026 UTC; read here at commit 1699c2ee)
**His statement.** For coprime `x, y > 0`, `x` odd, `y` even, `L = x² + y²`: if `F = x²b² + y²a²`, `G = y²b² + x²a²` and
`H = L(a² + b²)/2` are squares at a rational `(a : b)`, then (every prime `≡ 5 (mod 8)` occurs in `L` to even exponent and
`4 | y`, by his local classification) `∏_{p|d}Q_p(2) = (−1)^{y/4 + s(L)} = 1`, where `d` is the squarefree part of `L`,
`Q_p(2) = 2^{(p−1)/4} mod p = (2/p)₄` and `s(L) = Σ_{p≡5 (8)} v_p(L)/2`; moreover, if `s(L)` is odd, some prime
`p ≡ 5 (mod 8)` dividing `L` has `(d/p) = 1`. He notes that it "extends" the repository owner's edge-ratio paper (Carlson,
aiXiv 2612.02330, Theorems B, 6.2, 6.3) by removing the condition (E2), and that the calculations allow repeated entries. He also gives the ratio 4667 : 644 (`L = 5⁴·17·2089`, (E2) fails, Theorem 6.3's sign +1, `y/4` odd) and an infinite family of locally soluble ratios from its powers, excluded on the diagonal by this sign [REVQ SHOULD 9; checked against his note by the integrator].
**Dictionary (checked here by hand).** With `T = x + iy` (`s1 = x`, `s2 = y`), `a = t1 − t2 = B`, `b = t1 + t2 = A`:
`F = (As1)² + (Bs2)² = N(Z3)`, `G = (Bs1)² + (As2)² = N(Z4)`, `H = N(T)N(S)`, and `d = k`. So his hypothesis is that of
Theorem 2.3 (a) (one diagonal, `N(T)N(S)` a square, i.e. `N(S) ∈ kℚ*²`), and his main conclusion is `(2/k)₄ = 1`:
**the same statement** as Theorem 2.3 (a), (c). His second clause (the primes `≡ 5 (mod 8)` when `s(L)` is odd) is
**stronger** in that direction and has no counterpart here. Theorem R and Law R_k at the level of classes, for both
signs, are not stated in his note (his local identities are per prime; his note "eight-progressions.md" was not read
here). **His argument is different from both proofs here:** the gcds `B, C, D, S±` of five three-term progressions in the
coefficient grid `E + iA0 + jB0` (seven cells), Legendre characters of them at each prime (local identities), Jacobi
reciprocity, and Gauss's criterion for the reading of the sign; no Cassels pairing and no Brauer class. The comparison
FRONTIER (`history/wall_2026-12-24/FRONTIER.md`, row L21) reached the same reading ("SAME; independent proofs; same
hypotheses"), and bm_r3 REPORT §3.10 records that Long's `eight-progressions.md` and `quartic-reciprocity.md` state the
law and prove it by elementary reciprocity with no explicit Brauer class. His note is AI-assisted and unrefereed.

### 8.2 The repository's own Theorem B and Theorem B′ (forced class; tier C, owner's decision of 7 December 2026)
On the family F (`{r, s}` from the edge ratio, every prime of `N = r² + s²` `≡ 1 (mod 8)`, `N` not a square), Theorem B
gives `⟨c, s0⟩ = ∏_{p^e∥N}(2/p)₄^e = (−1)^{s/4}`, and Corollary 2 excludes the edge ratio when this is −1; Theorem B′
extends this outside F under (E1) and (E2). Since the primes of `N` to even exponent contribute 1, this sign is `(2/c)₄`
for the `c` of section 1. So, for squares whose edge ratio lies in F or satisfies (E1) and (E2), the conclusion of
Theorem 2.3 (b) was already in the repository at tier C. What Theorem 2.3 adds for full squares is the case where `N` has a prime `≡ 5 (mod 8)` (to even exponent) with `(d/p) = −1`, as in Long's note; where every such `p` has `(d/p) = −1`, the edge-ratio paper's Theorem 6.3 (the opposite-parity law, sign `(−1)^{Σ v_p(N)/2}`) already excludes the ratios of sign −1 for that other sign, so the two exclusions overlap only in part there [REVQ SHOULD 10]; and it adds the one-diagonal form (c),
Law R_k and the twisted-surface formulation. (This comparison is the integrator's reading of the two LEDGER rows and of the paper's statements, checked by one separate AI review, REVQ.)

### 8.3 Searched by the reviews
rev2_wk Task 4 (23 December 2026): A. Auel, B. Singer, arXiv:2609.09351 (geometry of V; no Brauer group, quartic symbols
or Cassels–Tate pairing); J. P. Robertson, Math. Mag. 69 (1996); A. Bremner, Acta Arith. 88 (1999), 99 (2001) (the
seven-square square is not in the one-diagonal family); Z. Wang, arXiv:1511.03810; Wang–Zhang, arXiv:2303.05058;
S. Zhang, arXiv:2303.05059; Lei–Xu, arXiv:2609.23419 (method-adjacent); Rome–Yamagishi, arXiv:2406.09364 (`n ≥ 4`);
Hill, arXiv:2510.08286 (claims non-existence; not examined). rev_trace SHOULD 6: the trace step is standard (field change
for the Cassels–Tate pairing: arXiv:2206.13403); C4+ not found in Wang, Wang–Zhang or the quartic-symbol literature on
`y² = x(x² − k²)` (e.g. math/0202311); the twisting framework of Smith and Morgan–Paterson (arXiv:2011.04374) was not
read. rev_c4k (Theorem C4): Smith 2016, Morgan–Paterson and Harpaz not checked. rev_lawq: Mynka's aiXiv:2612.04758
(`Br(X)/Br(ℚ)` of order 8) not read. This folder made no further search; "not found in the sources searched" applies only
to the sources listed.

## 9. The reviews' findings and where they went

Reviews: rev_lawq (`reviews/review_rev_lawq.md`; HOLDS, tier D; 2 MUST, 7 SHOULD), rev2_wk (`reviews/review_rev2_wk.md`;
HOLDS; 1 MUST, 5 SHOULD), rev_trace (`reviews/review_rev_trace.md`; holds; 3 MUST, 6 SHOULD; it reviewed the trace step,
C4+ and Law Q_k, which proof A uses), REV_PG (`reviews/review_rev_pg.md`; no FATAL or SERIOUS error; holds at tier D modulo S14 (`β_d`: holds with gaps); objections 1–10, P2-1); REVQ (`reviews/review_revq.md`, of this folder: holds with gaps, no FATAL; its MUST, SHOULD and NIT items are applied in place, marked [REVQ] where they add a sentence). Applied texts are restated in this note's notation without bracketed quotations.

| Finding | Where it went |
|---|---|
| rev2_wk MUST 1 = rev_lawq MUST 2 (the representative of a class) | §1 "Classes", up to notation (both texts merged: "squarefree representative, either sign") |
| rev2_wk SHOULD 1 ("consequently", repeated entries) | Theorem 2.3 (b), last sentence; Lemma 1.1, last sentence |
| rev2_wk SHOULD 2 = rev_lawq SHOULD 1 (lemma (e), and its local form) | §3.2 (e), both texts; §3.3 cites (e) |
| rev2_wk SHOULD 3 (labels of the one-diagonal extension) | Theorem 2.3 (c), word for word; rev_lawq MUST 1's sentence on the labels is replaced by it (not applied as worded, see below) |
| rev2_wk SHOULD 4 (what is quoted) | §5 (d) |
| rev2_wk SHOULD 5 (scope) | §2 "Which `k` this adds" and §7 second item |
| rev_lawq MUST 1 (the conclusion) | Theorem 2.3 (its accepted statement), §2 "Which `k` this adds" (the examples) |
| rev_lawq SHOULD 2 (drop the conditional; name the inputs) | §3.7 is unconditional; §5 |
| rev_lawq SHOULD 3 (falsifier (v)) | §7 third item, and the folder README ("What would falsify it") |
| rev_lawq SHOULD 4 (e-side free) | §7 |
| rev_lawq SHOULD 5 (Hasse principle; Brauer–Manin type) | §7 |
| rev_lawq SHOULD 6 (k = 17, 41, 1241 locally empty) | §7 |
| rev_lawq SHOULD 7 (tier, not claimed) | Status; §7 |
| rev_trace MUST 2 (Theorem C4_d) | §3.6, statement and proof |
| rev_trace MUST 3 (Law Q_k stated exactly) | §3.7 (Law Q_k at sign +1); the local clauses are C4_d (i) |
| rev_trace SHOULD 2 (unit case vacuous) | §1 "Classes" |
| rev_trace SHOULD 3 (classes sharing a prime with `k`) | C4_d (i) ("`A ∉ Sel²`") |
| rev_trace SHOULD 4 (the swap is formal) | §3.4 |
| rev_trace SHOULD 5 (the elementary form of the deduction) | §3.7; §3.5 last sentence |
| rev_trace SHOULD 6 (prior art) | §8.3 |
| REV_PG objection 3 (state the empty set on `U`) | §4.1, last sentence |
| REV_PG objections 5, 6, 7, 8, 9, 10; P2-1 | §4.1; §4.4; §4.5; §4.4 good `p` |
| REV_PG objection 4 (drop "(i) and (ii) stand or fall together") | not restated (the sentence is not used here) |

**Not applied, and why.** rev_lawq MUST 1's sentence "The proof uses only `N(Z1)`, `N(Z2)` squares on the fibre of the
trace (`N(Z3)`, `N(Z4)` on the fibre of Theorem R)" is replaced by rev2_wk SHOULD 3, which says it mixes the labels of the
two fibres; the statement it supports (Theorem 2.3 (c)) is unchanged. rev_trace MUST 1 and SHOULD 1 concern texts of
`gapmap.md` and `wildD` that this note does not restate (the withdrawn "observation on C4"; the label "zero-slack class
1"). REV_PG objections 1 and 2 concern proof_g's own status table and blind test, superseded by Part 2 and by REV_PG's
sets A to E; they are recorded in §7. lawq's own table rows and logs are not restated.
