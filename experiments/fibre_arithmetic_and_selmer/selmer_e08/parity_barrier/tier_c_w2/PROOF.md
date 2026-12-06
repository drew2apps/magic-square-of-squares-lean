# Closed forms of the root numbers of E_08, E_LU (all ratios) and E′ (when 4 | mn)

**Written by an AI model (Claude), not read by a person; proposed tier C.** Reviewed by review r2 (a separate AI
agent, `tier-promotions/reviews/r2/REVIEW.md`): "holds, with gaps G2.1–G2.6 (wording and one unnamed standard input;
no mathematical change)"; those gaps are addressed in this revision (5 December 2026; see `../FIXES.md`).
4 December 2026. Writer: session "w2". Python 3.13 standard library only; every decision exact.

This re-derives, independently and in full, `experiments/selmer_e08/parity_barrier/PARITY_NOTE.md` Result 1 (for
`E_08`, `E_LU`, `E′`) and `parity_barrier/prime2/PRIME2_NOTE.md` Steps 1–5. Nothing here concerns `E″`, nor `E′`
when `v₂(mn) = 1`: those local factors at 2 remain from data (see §6).

## 0. Setting and the curves

`m, n ∈ ℤ`, `gcd(m, n) = 1`, `m − n` odd, `mn ≠ 0`; `a = m² − n²`, `b = m² + n²`, `c = 2mn`, `A = a²`, `B = b²`.
Every odd prime divides at most one of `m, n, a, b`; every odd `q | b` is `≡ 1 (mod 4)`; `a, b` are odd. For an odd
prime `p | b` put `b_p = b/p^{v_p(b)}`. For `d ∈ ℚ*`, the twist of `y² = (x − e₁)(x − e₂)(x − e₃)` by `d` is
`d·y² = ∏(x − eᵢ)`, isomorphic (`x ↦ x/d`, `y ↦ y/d²`) to `y² = ∏(x − d·eᵢ)`; write `F^{(d)}`.

Definitions (the repository's: `parity_barrier/models.gp`; `docs/G1_FULL_SYSTEM.md` Result 3, where `E′` is the
curve `f0·g4·f8`):
- `E_08` = Jacobian of `y² = F₀(t)F₈(t)`, `F₀ = m² + n²t²`, `F₈ = n² + m²t²`;
- `E_LU` = Jacobian of `y² = F_L(t)F_U(t)`, `F_L = (m+n)²(t−1)² + (m−n)²(t+1)²`, `F_U = (m−n)²(t−1)² + (m+n)²(t+1)²`;
- `E′` : `y² = g(X) = (m² + n²X)(n² + m²X)·2b(X + 1)` (the σ-quotient `X = t²` of `y² = F₀F₈F₄`, `F₄ = 2b(t² + 1)`).

Auxiliary curves: `L : y² = x(x − A)(x − B)`; `D : y² = x(x + m²)(x − n²)`.

## 1. Theorems

Write `(·/p)` for the Legendre symbol, `ω`-products over distinct primes.

**What `w` means here (review r2, G2.2).** Throughout, `w(E)` is the **global root number defined as the product of
the local root numbers**, `w(E) := ∏_v W_v(E)` over all places (Rohrlich's (R0); this is also what PARI's
`ellrootno` returns). The theorems below are statements about this product and use nothing else. Reading `w(E)` as
the **sign of the functional equation** of `L(E, s)` is a further step that needs modularity of `E` (Wiles 1995;
Taylor–Wiles 1995; C. Breuil, B. Conrad, F. Diamond, R. Taylor, "On the modularity of elliptic curves over ℚ: wild
3-adic exercises", *J. Amer. Math. Soc.* 14 (2001) 843–939), tier E — the LEDGER's tier E row "Modularity of
elliptic curves over ℚ (Wiles; Taylor–Wiles; Breuil, Conrad, Diamond, Taylor 2001), Carayol's theorem …,
Atkin–Lehner theory …". This item does not make that identification. The parity barrier's use of these signs
(2-descent cannot prove rank 0 where `w = −1`) rests on the 2-parity theorem (Monsky 1996; Dokchitser–Dokchitser
2010), which the repository already lists as tier E (LEDGER row "The Cassels–Tate pairing on Sel² …; the 2-parity
theorem for elliptic curves over ℚ"); that use is outside this item and is not re-checked here.

**Theorem 1 (E_08).** `w(E_08) = −w₂ · ∏_{p | mn, p odd}(−1) · ∏_{p | b}(−1) · ∏_{p | a}(−(−1/p))`,
with `w₂ = +1` if `v₂(mn) = 1` and `w₂ = −1` if `4 | mn`.

**Theorem 2 (E_LU).** `w(E_LU) = ∏_{p | a}(−1) · ∏_{p | b}(−1) · ∏_{p | mn, p odd}(−(−1/p))`.

**Theorem 3 (E′, 4 | mn).** `w(E′) = − ∏_{p | mn, p odd}(−(2/p)) · ∏_{p | a, v_p(a) odd}(−1/p) ·
∏_{p | b, v_p(b) even}(−(b_p/p))`.

These are exactly the closed forms of PARITY_NOTE.md Result 1 for `E08`, `ELU`, `E'` (for `E′` with `B(m, n, 1)`),
restricted for `E′` to `4 | mn`. Local factors (proved below): `w_∞ = −1`; for `E_08`, `w_p = −1` at odd `p | mn`
and `p | b`, `w_p = −(−1/p)` at `p | a`, `w₂` as stated; for `E_LU`, `w_p = −1` at `p | ab`, `w_p = −(−1/p)` at odd
`p | mn`, `w₂ = −1`; for `E′`, `w_p = −(2/p)` at odd `p | mn`, `(−1/p)` at `p | a` with `v_p(a)` odd, `+1` at
`p | a` with `v_p(a)` even, `+1` at `p | b` with `v_p(b)` odd, `−(b_p/p)` at `p | b` with `v_p(b)` even, `w₂ = +1`.

## 2. Inputs from the literature (tier E)

**Rohrlich 1993**: D. E. Rohrlich, "Variation of the root number in families of elliptic curves", *Compositio Math.*
87 (1993) 119–151. *How read:* the numdam PDF (`numdam.org/item/CM_1993__87_2_119_0.pdf`) was read through a web
fetch tool that converts the PDF to text and answers questions with a small model; several displayed formulas were
illegible in that extraction, and the wording below is what that tool quoted. Direct `curl` download was blocked by
this session's proxy, so **I did not see the PDF itself**. *Second reading (review r2, G2.4):* review r2 fetched the
same numdam PDF through a page reader of the same kind (PDF-to-text; `curl` refused there too, so the PDF itself was
again not seen; the formulas of Prop. 2(iii), Prop. 2(v) and the display of Prop. 3(ii)'s odd case were illegible
there) and confirmed the quotations (R1)–(R4) below, including that the twist formula in the proof of Prop. 5(i)
carries no restriction on `p`. In addition, every local factor used below was recomputed by PARI per place in review
r2 (`ellrootno(E, p)`, 1,271,390 local factors; §7a). Used:
- **(R0)** the root number is the product of the local factors over all places (§1, eq. (1.1); the formula itself was
  illegible, the surrounding sentence was quoted).
- **(R1)** `W_∞(E) = −1` (Prop. 1).
- **(R2)** good reduction over `ℚ_p` ⇒ `W_p(E) = 1` (Prop. 2(iv)), any `p`.
- **(R3)** Prop. 3 (any `p`, stated for `E` with potentially multiplicative reduction, `E ≅` twist of `E_Tate` by
  `d` over `ℚ_p`): (ii) if `E` has additive reduction (equivalently `χ_{d,p}` ramified), `W_p(E) = χ_{d,p}(−1)`;
  (iii) if multiplicative (`χ_{d,p}` unramified), `W_p(E) = −1` (split), `+1` (non-split).
- **(R4)** in the proof of Prop. 5(i): if `E` acquires good reduction over an abelian extension of `ℚ_p`, then
  `W_p(E_d) = χ_{d,p}(−1) W_p(E)` for all `d ∈ ℚ_p*`. With (R2): **`E` good over `ℚ_p` ⇒ `W_p(E^{(d)}) = χ_{d,p}(−1)`
  for every `d`, every `p` (including 2 and 3).** (This is a sentence inside a proof, as quoted by the tool.)

**Rizzo 2003** (Trans. AMS 355) was **not needed and not read**: every local factor below at `p = 2, 3` is a twist of a
semistable curve, covered by (R3)/(R4). Rohrlich's Prop. 2(v) (`p ≥ 5`, potentially good, `e = 2, 3, 4, 6`) is not
used either; its `e = 2` case is the special case of (R4).

**Standard facts, stated from memory (not re-read):**
- **(H)** `χ_{d,p}(x) = (d, x)_p` (local class field theory), and Serre, *A Course in Arithmetic*, III Thm 1:
  for `p` odd, `(p^α u, p^β v)_p = (−1)^{αβ(p−1)/2}(u/p)^β(v/p)^α`; for `p = 2`,
  `(2^α u, 2^β v)₂ = (−1)^{ε(u)ε(v) + αω(v) + βω(u)}`, `ε(u) = (u − 1)/2`, `ω(u) = (u² − 1)/8`. Consequences used:
  `χ_{d,p}(−1) = (−1/p)^{v_p(d)}` for odd `p`; `(2, −1)₂ = 1`; `(u, −1)₂ = (−1)^{(u−1)/2}` for odd `u`;
  `(5, −1)₂ = 1`; units have `(u, −1)_p = 1` for odd `p`.
- **(TC)** Tate: `E/ℚ_p` with split multiplicative reduction is ℚ_p-isomorphic to a Tate curve; non-split
  multiplicative reduction means `E ≅ E_Tate^{(u)}` with `u` an unramified non-square; a multiplicative curve is split
  iff the slopes of the two tangent lines at the node of the reduction lie in `𝔽_p`. [Silverman, *Advanced Topics*,
  V.5.3; *AEC* VII.5.]
- **(TC′)** (named at review r2's request, G2.3; used in Lemmas O and F) *A Weierstrass model over `ℤ_p` (any `p`,
  including 2) whose `c₄` is a unit is minimal, and its reduction is good iff `Δ` is a unit, multiplicative
  otherwise.* Minimality: a change of variables with scale `u` has `Δ′ = u⁻¹²Δ`, `c₄′ = u⁻⁴c₄` [Silverman, *AEC*
  (2nd ed., GTM 106), III.1, Table 3.1]; a model with smaller `v(Δ)` needs `v(u) > 0`, and then `c₄′` is not
  integral, so it is not an integral model. Reduction type of a minimal model: good iff `v(Δ) = 0`; multiplicative iff
  `v(Δ) > 0` and `v(c₄) = 0`; additive iff both positive [Silverman, *AEC*, Prop. VII.5.1; Tate].
- **(T5)** The Jacobian of `y² = q(t)`, `q` quartic with invariants `I, J`, is `y² = x³ − 27Ix − 27J` [Cremona 2001;
  An–Kim–Marshall–Marshall–McCallum–Perlis 2001]; curves with `c₄′ = u⁴c₄`, `c₆′ = u⁶c₆` are isomorphic [AEC III.1].
- Root numbers are invariants of the ℚ_p-isomorphism class (Rohrlich §1: "an invariant of the isomorphism class").

## 3. Step 1: models (exact identities, `identities.py`)

- **E_08 ≅ L.** `F₀F₈ = m²n²t⁴ + (m⁴ + n⁴)t² + m²n²` (S1a). Its `I, J` give `c₄ = 1296I = 3⁴c₄(L)` and
  `c₆ = 23328J = 3⁶c₆(L)` identically in `m, n` (S1b, S1c). By (T5), `E_08 ≅ L`.
- **E_LU ≅ L^{(−1)}.** With `t = (1 + s)/(1 − s)`: `(1 − s)⁴F_L F_U = 16·F₀F₈|_{(m,n)→(m−n, m+n)}(s)` (S2a–S2c). So
  `(s, y(1 − s)²/4)` maps `y² = F_LF_U` birationally onto `y² = F₀F₈(m − n, m + n; s)`; Jacobians are isomorphic, and
  by Step S1 (an identity in `m, n`, valid at `(m − n, m + n)`) `E_LU ≅ L(m − n, m + n)`. Here `a′ = −4mn`, `b′ = 2b`
  (S2d, S2e), so `L(m−n, m+n) : y² = x(x − 16m²n²)(x − 4b²)`; `x = 4(b² − u)`, `y = 8v` turns it into
  `−v² = u(u − A)(u − B)` (S2f, using `b² − 4m²n² = a²`), which is `L^{(−1)}`.
- **E′ ≅ D^{(2ab)}.** With `k = 2bm²n²`, `X = x/k − 1`, `y = Y/k`: `y² = g(X)` becomes
  `Y² = x(x + 2abm²)(x − 2abn²)` (S3), i.e. `D^{(2ab)}`.

## 4. Step 2: one lemma on twists of semistable curves (from (R2)–(R4), (H), (TC))

**Lemma T.** Let `F/ℚ_p` have good or multiplicative reduction, `d ∈ ℚ_p*`.
(a) If `χ_{d,p}` is ramified, `W_p(F^{(d)}) = χ_{d,p}(−1)`.
(b) If `χ_{d,p}` is unramified: if `F` is good, `W_p(F^{(d)}) = 1`; if `F` is multiplicative, `F^{(d)}` is
multiplicative, split iff (`F` split) xor (`d` a non-square).
*Proof.* `F` good: (R4) gives `χ_{d,p}(−1)`, which is `1` for unramified `d` (H: `d` a unit times a square at odd `p`;
`d ∈ {1, 5}` at `p = 2`). `F` multiplicative: by (TC) `F ≅ E_Tate^{(d₀)}`, `d₀` unramified; `F^{(d)} ≅ E_Tate^{(dd₀)}`.
If `χ_d` is ramified so is `χ_{dd₀}`, and (R3)(ii) gives `χ_{dd₀,p}(−1) = χ_{d,p}(−1)χ_{d₀,p}(−1) = χ_{d,p}(−1)`
(H: `(d₀, −1)_p = 1`). If `χ_d` is unramified, (R3)(iii) applies to `E_Tate^{(dd₀)}`, split iff `dd₀` is a square. ∎

**Lemma O (odd p, node).** Let `p` be odd and `F : y² = (x − e₁)(x − e₂)(x − e₃)`, `eᵢ ∈ ℤ_p`, with exactly one pair
`eᵢ ≡ eⱼ (mod p)` and `e_l` the third. Then `F` has multiplicative reduction at `p` and is split iff `(eᵢ − e_l)` is a
square mod `p`. *Proof.* `Δ = 16∏(eᵢ − eⱼ)²` has positive valuation and `c₄ ≡ 16(eᵢ − e_l)² ≢ 0` (for full 2-torsion
`c₄ = 16(e₁² + e₂² + e₃² − e₁e₂ − e₁e₃ − e₂e₃)`), so the model is minimal and multiplicative (TC′); near `x₀ = ēᵢ` the
reduction is `y² = (x₀ − ē_l)(x − x₀)² + (higher)`, tangent slopes `±√(x₀ − ē_l)` (TC). ∎ If all three are distinct mod
`p`, `F` is good (Δ a unit).

## 5. Steps 3–5: the local factors

### Odd primes

*E_08 = L, roots 0, A, B.* Bad odd primes: `p | abc` (S0: `B − A = c²`), exactly one collision each (coprimality).
- `p | a`: `0 ≡ A`, third root `B`: coefficient `0 − B = −b²`: split iff `(−1/p) = 1`: `w_p = −(−1/p)`.
- `p | b`: `0 ≡ B`, third `A`: `−a²`; `(−1/p) = 1`: split, `w_p = −1`.
- odd `p | mn`: `A ≡ B`, third `0`: `A − 0 = a²`: split, `w_p = −1`.

*E_LU = L^{(−1)}.* At odd `p`, `−1` is a unit: Lemma T(b): split flips iff `(−1/p) = −1`. So `p | a`: L split iff
`(−1/p) = 1`, hence `L^{(−1)}` split always, `w_p = −1`; `p | b`: `(−1/p) = 1`, still split, `−1`; odd `p | mn`: L
split, `L^{(−1)}` split iff `(−1/p) = 1`: `w_p = −(−1/p)`.

*E′ = D^{(2ab)}, D roots 0, −m², n²* (differences `m², n², b`). D is good at odd `p ∤ mnb`; by Lemma O at `p | m`
(`0 ≡ −m²`, coefficient `0 − n² = −n²`: split iff `(−1/p) = 1`), `p | n` (`0 ≡ n²`, coefficient `m²`: split),
`p | b` (`−m² ≡ n²`, coefficient `n² − 0`: split).
- odd `p | m`: `2ab ≡ 2(−n²)(n²) = −2n⁴` is a unit, class `−2`: Lemma T(b): split iff `(−1/p)(−2/p) = (2/p) = 1`:
  `w_p = −(2/p)`.
- odd `p | n`: `2ab ≡ 2m⁴`, class `2`; D split: `w_p = −(2/p)`.
- `p | b`, `v = v_p(b)` odd: `χ_{2ab}` ramified: Lemma T(a): `w_p = (2ab, −1)_p = (−1/p)^v = 1` (`p ≡ 1 mod 4`).
- `p | b`, `v` even: `2ab ≡ 2a·b_p` mod squares, a unit; `n² ≡ −m²` gives `2a ≡ 4m²`, a square; class `b_p`;
  D split: `w_p = −(b_p/p)`.
- `p | a`: D good. `v_p(a)` odd: ramified, Lemma T(a): `w_p = (−1/p)^{v_p(a)} = (−1/p)`. `v_p(a)` even: unramified,
  Lemma T(b): `w_p = 1`.
- odd `p ∤ abmn`: D good, `2ab` a unit: `w_p = 1`.

(No restriction `p ≥ 5`: `p = 3` is covered by Lemmas T and O.)

### The prime 2

**Lemma F (Frey shape).** Let `α, β ∈ ℤ₂`, `α ≡ 3 (mod 4)`, `v₂(β) ≥ 4`, and `F : y² = x(x − α)(x + β)`. Then
`x = 4X`, `y = 8Y + 4X` give `M : Y² + XY = X³ + a₂X² + a₄X`, `a₂ = (β − α − 1)/4`, `a₄ = −αβ/16` (S4), both in `ℤ₂`;
`b₂ = β − α` is odd (S7a), so `c₄ = b₂² − 24b₄` is odd; `Δ(M) = α²β²(α + β)²/256` (S7b), of valuation `2v(β) − 8`.
So `M` is minimal (TC′); `v(β) = 4` ⇒ good; `v(β) ≥ 5` ⇒ multiplicative (TC′), and then `ā₄ = 0`, `M̃ : Y² + XY = X³ + ā₂X²` has
its node at `(0, 0)` (`∂_Y = X`, `∂_X = Y + X²` over `𝔽₂`), tangent cone `Y² + XY + ā₂X²`, slopes the roots of
`T² + T + ā₂`, which lie in `𝔽₂` iff `ā₂ = 0`: **split iff `a₂` is even** (TC). ∎

- **E_08.** `x ↦ x + A` gives `x(x + A)(x − c²)` (S5): `α = −A ≡ 7 (mod 8)`, `β = −c²`, `v(β) = 2γ = 2 + 2v₂(mn)`.
  `v₂(mn) = 1`: good, `w₂ = +1`. `4 | mn`: multiplicative; `a₂ = (A − 1)/4 − (mn)²`, `8 | A − 1`, `mn` even: `a₂` even,
  split, **`w₂ = −1`**.
- **E_LU = L^{(−1)}.** L is semistable at 2 (above); `−1` is ramified at 2: Lemma T(a): `w₂ = (−1, −1)₂ = −1`.
- **E′, 4 | mn.** If `n` is even (so `4 | n`, `m` odd): `D = x(x − α)(x + β)` with `α = −m² ≡ 7 (mod 8)`, `β = −n²`,
  `v(β) ≥ 4` (S6a): semistable. `2ab` is ramified: `w₂ = (2ab, −1)₂ = (2, −1)₂(ab, −1)₂ = (−1)^{(ab−1)/2} = +1`, as
  `ab = m⁴ − n⁴ ≡ 1 (mod 16)`. If `m` is even (`4 | m`, `n` odd): `D^{(−1)} = x(x − m²)(x + n²) = x(x − α)(x + β)` with
  `α = −n²`, `β = −m²` (S6b): semistable; `E′ = (D^{(−1)})^{(−2ab)}`, `w₂ = (−2ab, −1)₂ = (−1)^{(−ab−1)/2} = +1` as
  `−ab = n⁴ − m⁴ ≡ 1 (mod 16)`.

### Assembly (R0)

`w = w_∞ · w₂ · ∏_{p odd} w_p` with `w_∞ = −1` (R1) gives Theorems 1–3. ∎

## 6. What is not done, and comparison with the repository

- `E″` (all ratios) and `E′` with `v₂(mn) = 1`: not treated. There **no quadratic twist semistable at 2 was found
  (search, not proved)**: the generic search of `rootnum.py` finds none on all 10,092 such ratios it met, and review
  r2 (its data, `reviews/r2/outputs/ep_v2one.out`) found the conductor exponents at 2 of `E′`, `E′ ⊗ χ₋₁`, `E′ ⊗ χ₂`,
  `E′ ⊗ χ₋₂` to be `(6, 6, 3, 4)` on all 845 ratios with `v₂(mn) = 1` it tried — evidence, not a proof. So (R3)/(R4)
  are not known to apply there; Rizzo's or Dokchitser–Dokchitser's 2-adic tables would be needed. So **PARITY_NOTE's formulas for `E″` and for `E′` at
  `v₂(mn) = 1` stay "from data"**.
- **No error found** in PRIME2_NOTE Steps 1–5 or in PARITY_NOTE Result 1 for these three curves. Small points:
  PRIME2_NOTE (F2) ascribes the twist rule to Weil–Deligne representations; here it rests on Rohrlich's (R3)/(R4).
  PARITY_NOTE says "the 2-adic factors and the additive cases were read off data"; for `E_08, E_LU, E′ (4 | mn)` the
  additive odd cases are exactly the ramified twists of Lemma T(a) and are proved here.
- The repository's PARI check (`chkf.gp`) computes `ellrootno` on `ellminimalmodel` of the Jacobians built by PARI's
  `ellfromeqn`, so its agreement also covers Step 1 at those ratios.

## 7. Checks (`compare_rootnum.py`, output `compare_rootnum.out`)

Three implementations: **(A)** Theorems 1–3; **(B)** a generic local computation on the models
`x(x − A)(x − B)`, `x(x + A)(x + B)`, `x(x + 2abm²)(x − 2abn²)` that uses only (R0)–(R4), (H), (TC), Lemma O at odd `p`
(after scaling roots by `p^k`, `k` the least valuation of a root difference, and twisting by `p` when `k` is odd), the
point count `a_p = p + 1 − #F̃(𝔽_p)` as a second split test for `p < 3000`, and at 2 a search over the 8 twist classes,
the root put at 0 and scalings by `4^j` for a model satisfying Lemma F's hypotheses, whose Weierstrass coefficients,
`Δ`, `c₄` and `𝔽₂`-point count are computed exactly; **(C)** PARITY_NOTE Result 1 implemented from its prose.

| set | E_08 | E_LU | E′ (4∣mn) |
|---|---|---|---|
| all `1 ≤ n < m ≤ 300` (18,281 = `chkf.out`'s set): A = C | 18,281 | 18,281 | 9,169 |
| same: A = B | 18,281 | 18,281 | 9,169 |
| 2,000 random ratios `m < 10⁷` (seed 20261204): A = B = C | 2,000 | 2,000 | 1,020 |
| `w₂` of (B) = PRIME2 values that PARI's local root numbers matched (`loc2.out`, `m ≤ 150`) | 4,582 | 4,582 | 2,278 |

No disagreement; 387,138 split/non-split decisions confirmed by point counts. Negative control: (B) rejects two
deliberately wrong variants of Theorem 1 on about half of 2,000 ratios each. This writer ran no PARI: my own programs
meet PARI only in committed outputs (`chkf.out` reports 0 mismatches of (C) against `ellrootno` on the ratio set
where (A) = (C) above; `prime2/loc2.out`). The direct comparison with PARI, per ratio and per place, is review r2's
(§7a). My 2,000 random ratios are a different sample from `bigchk.out`'s, checked by (B) only.

### 7a. Review r2's PARI comparison (the reviewer's data, not this writer's)

Review r2 (`reviews/r2/REVIEW.md`, Item 2, "Independent computation"; `reviews/r2/scripts/r2_pari.py`,
`reviews/r2/outputs/rn_*.out`) reports, **as the reviewer states it**: PARI/GP 2.19.1 global root numbers
(`ellrootno`) and every local root number (`ellrootno(E, p)` at 2 and at every prime of the minimal discriminant) of
curves built by PARI's `ellfromeqn` (as `models.gp`), then `ellminimalmodel` — not this folder's models — against the
reviewer's own transcription of the local factors of Theorems 1–3:

| set (reviewer's) | ratios | `E_08` | `E_LU` | `E′` (`4 ∣ mn`) | local factors compared |
|---|---|---|---|---|---|
| all `n < m ≤ 300` | 18,281 | 18,281 | 18,281 | 9,169 | 388,827 |
| 3,000 random `m < 10⁷` (seed 3) | 3,000 | 3,000 | 3,000 | 1,545 | 99,792 |
| 1,600 targeted `m < 10⁷` (seed 4) | 1,600 | 1,600 | 1,600 | 907 | 54,436 |
| 20,000 random `m < 10⁹` (seed 5) | 20,000 | 20,000 | 20,000 | 9,979 | 728,335 |

Total, as stated there: **42,881 ratios; 107,362 global root numbers; 1,271,390 local factors (all `p = 2` and
`p = 3` factors among them); 0 mismatches**; negative controls caught (`w₂(E_08)` flipped: 300/300; `E_LU`'s
`(−1/p)` at odd `p ∣ mn` dropped: 151/300); `ellfromeqn`'s curves ℚ-isomorphic to `L`, `L^(−1)`, `D^(2ab)` on 631/631
ratios each. I have not rerun the reviewer's programs.

## 8. Step → how checked

| step | how checked |
|---|---|
| Step 1 models (E_08 ≅ L, E_LU ≅ L^(−1), E′ ≅ D^(2ab)) | `identities.py` S0–S6 exact polynomial identities (+ negative control); E_08, E_LU given (T5) |
| Lemma T | by hand from (R2)–(R4), (H), (TC) (tier E, Rohrlich 1993 read through a PDF-to-text tool; quotations confirmed again by review r2 through a page reader) |
| Lemma O | by hand; tangent test re-done by point counting in (B) (387,138 cases) |
| odd-prime factors, all three curves | by hand; (B) = (A) on 20,281 ratios |
| Lemma F (Frey model at 2) | `identities.py` S4, S7a, S7b; per instance, (B) recomputes Δ, c₄ and the 𝔽₂ point count |
| `w₂`: E_08, E_LU, E′ (4∣mn) | by hand; (B) = (A); (B) = loc2.out's PARI-checked values on 4,582 ratios |
| Hilbert symbols | `arith.hilbert` (Serre's formulas), used by (B) |
| Lemmas O, F (minimal model, reduction type) | given (TC′) (AEC III.1 Table 3.1, Prop. VII.5.1) |
| assembly, Theorems 1–3 | (A) = (B) = (C); (C) = PARI in the committed `chkf.out`; review r2 (§7a): PARI 2.19.1 global and local root numbers, 42,881 ratios, 1,271,390 local factors, 0 mismatches; every step checked by hand there: "holds" |
