Written with Claude (an AI model) for this project (agent ms).

> Integrator's note (I25, release 0.8.5; an AI model, not read by a person): Lemma F's multiplicities and its two-map Demjanenko–Manin closures **extend Result 4 of `docs/G1_FULL_SYSTEM.md`** (its table of multiplicities is in the repository since release 0.3.2: `E0L` four times in the Jacobian of the genus-49 curve, `E04` and `D1` twice, `E_a` twice since run 13; the Demjanenko–Manin closures of the census rest on it); what this note adds is the bookkeeping over the whole group `G` of order 128 (39 atoms, 20 isotypic classes) and the conjugation signs. The mirror symmetry of §2 is the partner map of `MagicSquareOfSquares/CensusPartners.lean`. Otherwise unedited.

# Lemma F: the symmetry decomposition of the edge-ratio curves of 3×3 magic squares of squares

A standalone note, tier D (one AI agent; not reviewed). Scripts in `ms/item16/` (`atoms.py`, `jexc.py`, `twist04.py`),
outputs beside them; context in `MS.md` §11–§16. Status words: **proved** = written proof here; **proved given the
computation** = a written argument whose finite input is a named PARI computation (one program).

## 1. The curves

Fix coprime integers `m, n`, `S = m² + n²`, `W = m⁸ + 14m⁴n⁴ + n⁸`, and the five binary quadratic forms in `t`

    F₀ = m² + n²t²,   F₈ = n² + m²t²,   F_L = (m+n)²(t−1)² + (m−n)²(t+1)²,
    F_U = (m−n)²(t−1)² + (m+n)²(t+1)²,   F₄ = 2S(t² + 1).

A 3×3 magic square of nine rational squares with edge ratio `(b + d) : (h + f) = m : n` gives a rational `t` at which
all five are squares (`F₀ = 4a²`, `F₈ = 4i²`, `F_L = 16c²`, `F_U = 16g²`, `F₄ = 16e²`, from `b, d, f, h = (mu ± nv)/2,
(nu ± mv)/2`, `t = u/v`). Let `C = C(m:n)` be the smooth projective curve with function field
`ℚ(t)(y₀, y₈, y_L, y_U, y₄)`, `y_j² = F_j(t)`. **If `mn(m⁴ − n⁴)W ≠ 0` the ten roots of the five forms are distinct
and `C` is a `(ℤ/2)⁵`-cover of `P¹` branched at ten points, of genus 49** (Riemann–Hurwitz: `2g − 2 = 32·(−2) +
10·16`). Over `ℚ` this excludes exactly `m/n ∈ {0, ∞, 1, −1}` (`W > 0`, and `m⁴ = n⁴` forces `m = ±n`).

## 2. The group

- `A = (ℤ/2)⁵`: the sign changes of the `y_j` (deck group of `C → P¹`).
- `σ : t ↦ −t`, `y₀, y₈, y₄` fixed, `y_L ↔ y_U` (since `F_L(−t) = F_U(t)` and `F₀, F₈, F₄` are even).
- `τ : t ↦ 1/t`, `y₀ ↦ y₈/t`, `y₈ ↦ y₀/t`, `y_L ↦ y_L/t`, `y_U ↦ y_U/t`, `y₄ ↦ y₄/t` (since `t²F₀(1/t) = F₈(t)` and
  `t²F_j(1/t) = F_j(t)` for `j = L, U, 4`).

`G = ⟨A, σ, τ⟩` has order 128, all of it defined over `ℚ`; `H = G/A ≅ (ℤ/2)²` acts on the five indices by
`σ = (L U)`, `τ = (0 8)`. (The mirror symmetry of the square, `(m, n, u, v) ↦ (m + n, m − n, u + v, u − v)`, multiplies
the nine entries by 4 and permutes them, `d ↔ f`, `a ↔ c`, `i ↔ g`; it maps `C(m:n)` isomorphically onto
`C(m+n : m−n)`: it pairs fibres and is not an automorphism of one fibre (`MS.md` §12.4).)

## 3. Action on differentials and the decomposition

**Characters.** `V = H⁰(C, Ω¹)` (dimension 49) splits under `A` into the isotypic pieces `V_T` of the characters
`χ_T`, `T ⊂ {0, 8, L, U, 4}`; `V_T = π_T^* H⁰(C_T, Ω¹)` where `C_T = C/ker χ_T : y² = ∏_{j∈T} F_j(t)` has genus
`|T| − 1`. Hence (Kani–Rosen for `A`, or directly: `π_{T'*}π_T^* = 0` for `T ≠ T'`) **`J(C) ~ ∏_{|T|≥2} J(C_T)` over
`ℚ`**, dimensions `10·1 + 10·2 + 5·3 + 1·4 = 49`.

**`H` on the characters.** `h ∈ H` maps `V_T` to `V_{hT}` and gives a `ℚ`-isomorphism `C_T ≅ C_{hT}`. On a piece fixed
by an involution `s ∈ H`, the induced `s̄` and the hyperelliptic `ι` generate a Klein group, and
`J(C_T) ~ J(C_T/s̄) × J(C_T/s̄ι)`. For `σ` (`∏_T F_j = g(t²)`): `C_T/σ̄ : y² = g(x)`, `C_T/σ̄ι : y² = x g(x)`, `x = t²`.
For `τ` (`∏_T F_j` palindromic of formal degree `d`): after `t = (1 + s)/(1 − s)` the form `(1 − s)^d ∏F_j` is even in
`s`, and the same recipe applies with `X = s²`.

**Conjugation signs (proved by direct substitution).** On a piece of `|T|` forms, `τ̄σ̄τ̄ = σ̄ι^{|T|}` (because
`y ↦ y/t^{|T|}` and `(−1/t)^{|T|}`), and likewise `σ` conjugates `τ̄` to `τ̄ι^{|T|}` between `C_{08L}` and `C_{08U}`. So for
odd `|T|` the two quotients of an `H`-fixed piece are exchanged (isomorphic), for even `|T|` they are preserved.

**The 39 atoms and 20 isotypic classes** (the generic fibre, over `K = ℚ(r)`, `r = m/n`):

| `|T|` | pieces (orbit) | atoms (genus) | class | multiplicity |
|---|---|---|---|---|
| 2 | `0L, 0U, 8L, 8U` | 4 × (1) | `E_0L` | **4** |
| 2 | `04, 84` | 2 × (1) | `E_04` | **2** |
| 2 | `L4, U4` | 2 × (1) | `E_L4` | **2** |
| 2 | `08` | (1) | `E_08` | **1** |
| 2 | `LU` | (1) | `E_LU` | **1** |
| 3 | `084` | `σ`-quotients (1)+(1), exchanged by `τ` | `E′` | 2 |
| 3 | `LU4` | `σ`-quotients (1)+(1), exchanged by `τ` (here even the same Weierstrass model) | `E″` | 2 |
| 3 | `LU0, LU8` | `σ`-quotients; `τ` sends `LU0/σ̄` to `LU8/σ̄ι` | `E₁`, `E₂` | 2, 2 |
| 3 | `08L, 08U` | `τ`-quotients; `σ` sends `08L/τ̄` to `08U/τ̄ι` | `E_τ1`, `E_τ2` | 2, 2 |
| 3 | `0L4, 0U4, 8L4, 8U4` | 4 × genus-2 piece | `A₂` (simple, see below) | 4 |
| 4 | `08LU` | `σ`-quotient (1); `σ̄ι`-quotient (2) split by `τ` into (1)+(1) | `E(08LU)`, `E_a`, `E_b` | 1, 1, 1 |
| 4 | `LU04, LU84` | `σ`-quotients (1)+(2), preserved by `τ` | `E(LU04)`, `B(LU04)` | 2, 2 |
| 4 | `08L4, 08U4` | `τ`-quotients (1)+(2), preserved by `σ` | `E(08L4)`, `B(08L4)` | 2, 2 |
| 5 | `08LU4` | `σ`-quotients (2)+(2), exchanged by `τ` | `B(all)` | 2 |

Check: `(4+2+2+1+1) + 2·6 + 4·2 + 3 + 2·(1+2) + 2·(1+2) + 2·2 = 49`. Names in `atoms.py`: `E'(084)`, `E''(LU4)`,
`E1(0LU)`, `E2(0LU)`, `Et1(08L)`, `Et2(08L)`, `A2(0L4)`, `E(08LU)`, `Ea(08LU)`, `Eb(08LU)`, `E(0LU4)`, `B(0LU4)`,
`E(08L4)`, `B(08L4)`, `B5` (= `B(all)`).

**Theorem F1 (lower bounds; proved).** For every `(m, n)` with `mn(m⁴ − n⁴)W ≠ 0`, `C(m:n)` has, over `ℚ`, `k`
independent maps to each class with `k` the multiplicity in the table (4 to `E_0L`, 2 to `E_04`, 2 to `E_L4`, 1 each
to `E_08`, `E_LU`, 2 to `E′`, …, 4 to `A₂`, 2 to `B(all)`); the same over `K = ℚ(r)`. *Proof.* The maps are the composites
`C → C_T → (quotient)`, transported by elements of `H` (defined over `ℚ`, hence `ℚ`-isomorphic targets). Two such maps
`f, f′` pull the invariant differentials back into different isotypic subspaces of `V` for `⟨A, σ⟩` or `⟨A, τ⟩`
(distinct characters of `A`, or the two eigenspaces of `σ̄` resp. `τ̄` inside one `V_T`), so `f′_* f^* = 0` and the
Cassels pairing `⟨f, f′⟩ = ½(deg(f + f′) − deg f − deg f′)` vanishes: the Gram matrix of the `k` maps is
`diag(deg f_i)`, non-singular, which is Cassels' criterion for independence (no non-trivial `Σ n_i f_i` is constant). ∎
Representation-theoretically: the sum of the `V_T` over an `H`-orbit of characters of size `k` is the induced
representation `Ind_{G_T}^{G}`, of dimension `k·dim V_T`, and the multiplicity is the orbit size (times 1 or 2
`σ̄`/`τ̄`-eigenspaces); for the genus-1 pieces this is `4, 2, 2, 1, 1`.

**Theorem F2 (exactness over `K`; proved given the computation).** The 20 classes are simple, pairwise
non-isogenous over `K`, and the multiplicities in the table are exact: `J(C_η) ~ E_0L⁴ × E_04² × E_L4² × E_08 × E_LU ×
E′² × E″² × E₁² × E₂² × E_τ1² × E_τ2² × A₂⁴ × E(08LU) × E_a × E_b × E(LU04)² × B(LU04)² × E(08L4)² × B(08L4)² ×
B(all)²`. *Proof.* An isogeny
decomposition over `K` specialises to one over `ℚ` at every good rational `r` (abelian schemes over the smooth locus;
homomorphisms specialise injectively). At `r = 12201/7360` (`atoms.py`, 40 good primes `p ≤ 239`): (a) for each of
the 26 pieces the Frobenius polynomial equals the product of its atoms' (so the splittings are right); (b) the atoms of
one class have equal polynomials; (c) every pair of classes has different polynomials at some `p` (so they are not
`ℚ`-isogenous, hence not `K`-isogenous); (d) each genus-2 class has an irreducible Frobenius polynomial at some `p`
(simple over `𝔽_p`, hence over `ℚ` and over `K`). By Poincaré reducibility the multiplicity of each simple class is its
number of atoms. ∎ The same four checks pass at all 18 sampled rows (`atoms_18.out`), so **at each of those ratios the
specialised multiplicities equal the generic ones** (no exceptional row among them). (This corrects `MS.md` §11/§12.3,
where larger Frobenius upper bounds at some rows came from 12 primes and from counting `min_p v_p`, which coincidences in
different atoms at different primes keep high: at (11792, 3255) `min_p v_p(E_LU) = 2` with 40 primes, although no atom
is isogenous to `E_LU` there.)

**Hidden identities over `K` (proved given the computation; `jexc.py`, `twist04.py`).** `j(E_08) = j(E_LU)` and
`E_LU ≅ E_08^{(−4)}` (quadratic twist by `ℚ(i)`); `Φ₂(j(E_04), j(E_L4)) ≡ 0` and `E_L4 ≅ (E_04/C₂)^{(−8)}` (twist by
`ℚ(√−2)` of a 2-isogenous curve; `E_04` has full rational 2-torsion over `K`). Checked symbolically over `ℚ(r)` (equal
`j`, twist parameter `−16` resp. `−2` modulo squares) and at `r = 12201/7360` with PARI's `elltwist`/`ellisomat`. So
over `ℚ(i)(r)` the classes `E_08, E_LU` merge (multiplicity 2), over `ℚ(√−2)(r)` the classes `E_04, E_L4` merge
(multiplicity 4); over `ℚ` they stay apart (Theorem F2).

## 4. Specialisation and exceptional parameters

- **Theorem F1 holds at every rational `r ∉ {0, ∞, 1, −1}`** (exactly the singular fibres over `ℚ`).
- **Exactness (Theorem F2) can fail only on a thin set of `r`**: where two classes become `ℚ`-isogenous, or a
  genus-2 class becomes non-simple or isogenous to a product of the others. What is determined:
  - the twisted pairs never merge over `ℚ` at rational `r`: `E_08(r) ~ E_LU(r)` over `ℚ` iff `E_08(r)` has CM by an
    order of `ℚ(i)` (`j ∈ {1728, 287496}`), and `E_04(r) ~ E_L4(r)` iff `E_04(r)` has CM by `ℚ(√−2)` (`j = 8000`); none
    of these `j` is taken at a rational `r` (`nfroots`, `jexc.out`, `twist04.py`);
  - for the 16 elliptic classes and every prime `N ≤ 19`, `Φ_N(j_X(r), j_Y(r))` has **no rational root `r`** with
    `mn(m⁴ − n⁴)W ≠ 0` (pairs `X ≠ Y`; `j` equality `N = 1` included; the two pairs with `Φ_N ≡ 0`, `(E_08, E_LU)` at `N = 1` and
    `(E_04, E_L4)` at `N = 2`, are the twisted pairs of the previous item) (`jexc*.out`);
  - **not determined:** composite isogeny degrees (4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 21, 25, 27; PARI's
    `polmodular` is prime-level only), the primes 37, 43, 67, 163, and the loci where a genus-2 class degenerates.
    At the 18 sampled rows there is no jump (above).

## 5. Use: Demjanenko–Manin

If a class `E` (elliptic) has `k` independent maps from `C` and `rank E(ℚ) < k`, then `C(ℚ)` is finite with an
effective height bound (Dem'janenko 1968, Manin 1969; Cassels, J. London Math. Soc. 43 (1968) 61–66, for the independence
criterion; explicit versions and examples: Kulesz 1999 and Girard–Kulesz, LMS J. Comput. Math. 8 (2005) 267–300, as
cited in R. Hernandez, arXiv:2510.17791, Thm 2.3). For `k = 2`, rank 1 and a Möbius
relation between the `x`-coordinates of the two maps, the census program `experiments/census_extended/census_1000_3000/dm_pari.py` turns this
into a complete enumeration; that is how 12201 : 7360 and 13348 : 3795 were closed with the pair of `E″` (`MS.md`
§14–§16, where the exact statement used and its hypotheses are listed).
