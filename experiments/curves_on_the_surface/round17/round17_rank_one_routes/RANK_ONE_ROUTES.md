Written by an AI model, not read by a person.

# G2B: more rank-one routes of the M2-U kind, and the map of everything Demjanenko–Manin can do on the fibre curve

**Kill-test verdict.** The kill test ("no pair of independent maps to a generic-rank-1 curve other than `E_a`'s
exists, or none yields a finite list uniformly in `T`") is **not met**. Over `ℚ` the Jacobian of the fibre curve
contains, besides `E_a`, **five more elliptic isogeny classes of multiplicity 2 and generic rank exactly 1**
(`V`, `W`, `E⁺`, `E⁻` of the square type, `D`), each with two explicit maps whose abscissas satisfy
`X′ = (m²/n²)·X`, `X·X′ = c²` or `X + X′ = A`, and each gives a theorem of the form of M2-U with a finite list
that does not depend on the ratio (G2B-1 to G2B-4; for `V` the list is **empty**: no polynomial has to be solved).
One class, `E_mix`, has multiplicity 4 and generic rank exactly 3 (G2B-5): Demjanenko–Manin applies to it whenever
its rank is 3, but that case was not made explicit (obstacle). Of the 11 pairs with `r ≤ 120` that had no route
after round 16, a new route applies at **9** (without a candidate route: (61,54), (90,17)); of the 4 pairs with `r ≤ 500`, at **3**
(without: (349,116)). "Applies" means: PARI's rank bound is 1, the section is saturated at the primes tested, `K` is
below the threshold; **full saturation is certified only where `G2B_demo.py` ran**: route `V` at (25,24), (73,40),
(104,33), (104,61), (113,48), (119,8), (120,71), (329,16) (and (56,5) as a control) in exact arithmetic with the
repository's own descent, and at (321,64) given PARI's rank bound (the repository's descent refuses there).

Sub-agent "g2b" of round 17, 30 November 2026. Tier D (experiment) with written arguments (tier C at best: read by
no person and no reviewer). The census and its counts are not changed; no existing file was edited; nothing was
sent or published. No novelty or priority is claimed (section 9). Status words: **proved** (written out here,
dependencies named), **proved given X**, **computed** (exact computation by a script of this folder), **tested on
N** (experiment on N distinct cases), **heuristic**, **conjecture**, **obstacle**.

Notation as in the session's rules and in `round16_moonshot/moonshot_m2_surfaces/MOONSHOT_M2.md` ("R16"): ratio `(m : n)`, `S = m² + n²`; pair `(r, s)`,
`T = r/s`; square type `(m, n) = (r² − s², 2rs)`, `S = k²`; twice-square type
`(m, n) = (r² + 2rs − s², r² − 2rs − s²)`, `S = 2k²`; `k = r² + s²`; `M = max(r, s)`. Forms in `t`:
`F0 = m² + n²t²`, `F8 = n² + m²t²`, `F4 = S(t² + 1)/2` (class of `2S(t² + 1)`),
`L = 2(St² − 4mnt + S)`, `U = L(−t)`. In `x = t²`: `LU = 4(S²x² + (2S² − 16m²n²)x + S²)`.

## 1. The table: isogeny decomposition of the fibre curve and the multiplicities `μ_K(E)` (task 1; coordinator's tip)

The fibre curve `C: y_i² = F_i(t)` (`i = 0, 8, 4, L, U`) is a `(ℤ/2)⁵`-cover of `ℙ¹` of genus 49, and
`Jac C ~ ∏_I Jac(Y_I)` over the 31 non-empty subsets `I`, `Y_I: y² = ∏_{i∈I} F_i` (10 of genus 1, 10 of genus 2,
5 of genus 3, 1 of genus 4) (standard: the isotypic decomposition for the characters of `(ℤ/2)⁵`).
The involutions `ι: t → −t` (`L ↔ U`), `τ: t → 1/t` (`F0 ↔ F8`), `ιτ` permute the forms; the partner map
`(m, n, t) → (m + n, m − n, (t+1)/(t−1))` exchanges `(F0, F8)` with `(L, U)` and `ι` with `τ`, so the quotients by
`τ` at a ratio are the quotients by `ι` at its partner. For an elliptic curve `E/K` put
`μ_K(E) = rank Hom_K(Jac C, E)`. **Demjanenko–Manin** (quoted: Demjanenko 1966, Manin 1969; Serre, *Lectures on
the Mordell–Weil theorem*, §5.2; not opened): if `rank E(K) < μ_K(E)` then `C(K)` is finite and effectively bounded.

**G2B-0 (the table; exact multiplicities computed at 8 ratios, `G2B_decomp.py`; the lower bounds proved at every
ratio by the explicit quotient maps of section 2).** At each of 3 square-type ratios, 3 twice-square ratios and 2
generic ratios, with 13 good primes each: exactly **16 elliptic isogeny classes over `ℚ`** occur, they account for
**29 of the 49 dimensions**, and the multiplicities are the same at all 8 ratios.
*Method, and what it does and does not prove (review, item 4).* An isogeny factor `E^k` of `Jac(Y_I)` forces the
Frobenius polynomial of `E` to divide that of `Y_I` `k` times at every good prime, so the least multiplicity over
the primes used is an upper bound for `k`. A few small primes do **not** by themselves give a sharp bound (the
reviewer gets bounds of 3 to 6 from the 10 smallest good primes for classes of multiplicity 2). The table is exact
at a ratio because of three things together: (a) for each quotient `Y_I` the elliptic dimension is pinned by a
prime at which the rest of the Frobenius polynomial, after removing the factors found, has no factor of degree 2
(printed per quotient; the script asserts that the bounds per class add up to at most the genus); (b) the
classes among the 29 explicit candidate curves are separated by an exact computation (`ellisomat`), not by traces;
(c) the explicit maps give that many independent maps. What is **not** proved: the exact multiplicities at ratios
other than the 8 (a special ratio could have more coincidences; fewer is impossible). The reviewer confirmed the
values for 10 of the 16 classes at two further ratios with 25 primes above 500; the other 6 classes (`D2T`,
`D1a–c`, `E^±` of the twice-square type) and the twist statement were not re-checked. Per pair `(r, s)` (the two ratios of a
pair share the classes, by the partner map):

| class (name in the scripts) | sits in | `μ_ℚ` | `μ_ℚ(i)` | `μ_ℚ(√2)` | `μ_ℚ(√−2)` | generic rank over `ℚ(T)` | DM criterion `rank < μ_ℚ` |
|---|---|---|---|---|---|---|---|
| `E_mix` (`Mix`) | `Jac(F0L) = Jac(F0U) = Jac(F8L) = Jac(F8U)` | 4 | 4 | 4 | 4 | **3** (G2B-5) | rank exactly 3 |
| `V` | `Jac(F0F4) = Jac(F8F4)` at the square-type ratio (`= Jac(F4L), Jac(F4U)` at the partner) | 2 | 2 | 2 | 4 | **1** | rank 1: **G2B-1** |
| `W` | `Jac(F0F4) = Jac(F8F4)` at the twice-square ratio | 2 | 2 | 2 | 4 | **1** | rank 1: **G2B-2** |
| `E_a` sq (`EaS`) | `Jac(F0F8F4)` at the square-type ratio, twice | 2 | 2 | 2 | 2 | 1 (R16) | rank 1: M2-U |
| `E_a` tw (`EaT`) | `Jac(F0F8F4)` at the twice-square ratio, twice | 2 | 2 | 2 | 2 | 1 (R16) | rank 1: M2-U |
| `E⁺`, `E⁻` of the square type (`BpT`, `BmT`) | `Jac(F0LU)`, `Jac(F8LU)` at the twice-square ratio (`= Jac(F0F8L), Jac(F0F8U)` at the square-type ratio) | 2 each | 2 | 2 | 2 | **1** each | rank 1: **G2B-3** |
| `E⁺`, `E⁻` of the twice-square type (`BpS`, `BmS`) | `Jac(F0LU)`, `Jac(F8LU)` at the square-type ratio | 2 each | 2 | 2 | 2 | 2 (R16; `UNIFORM_RANK.md` Thm 2: `≥ 2` at every ratio) | never |
| `D` (`D2S`) | `Jac(F0F4LU)`, `Jac(F8F4LU)` at the square-type ratio | 2 | 2 | 2 | 2 | **1** | rank 1: **G2B-4** |
| `D2T` | the same at the twice-square ratio | 2 | 2 | 2 | 2 | not determined; least PARI upper bound seen: 3 (16 pairs) | none seen |
| `E_08`, `E_LU` | `Jac(F0F8)`, `Jac(LU)` | 1 each | 2 | 1 | 1 | PARI upper bound 0 at many pairs (G2B-6) | rank 0 only (the pair-curve route) |
| `D1a`, `D1b`, `D1c` | the three elliptic quotients of `y² = F0F8LU` | 1 each | 1 | 1 | 1 | least PARI upper bound seen: 1 (16 pairs) | rank 0 only |

The other 20 dimensions: an abelian surface `A1` with multiplicity 4 (`Jac(F0F4L)` and its three images; no
elliptic factor over `ℚ`: an irreducible quartic factor of Frobenius at some prime), surfaces `A2`, `A3` with
multiplicity 2 (inside `Jac(F0F8F4L)`, `Jac(F0F4LU)`), and `Jac(F0F8F4LU) ~ A4²`.

Reading of the table.
1. *Twists (computed).* `E_LU` is the twist of `E_08` by `−1` and `W` is isogenous to the twist of `V` by `−2`;
   there is **no other** relation by twists with `−1, 2, −2` among the 16 classes. In particular `E_a^(−1)` is not
   in `Jac C`: `μ_ℚ(i)(E_a) = 2`, and the coordinator's cases "rank `E_a(ℚ) = 3`, `E_a^(−1)` of rank 0, `μ ≥ 4`" do
   not occur. Twists by other `d` were not searched. **Over `K = ℚ(i), ℚ(√2), ℚ(√−2)` the decomposition is not
   finer as far as elliptic curves go (computed at the 8 ratios):** each of the nine non-elliptic parts has, for
   each `K`, a prime `p < 260` split in `K` at which its Frobenius polynomial has no factor of degree 2, so no
   elliptic curve over `K`, defined over `ℚ` or not, occurs in the other 20 dimensions. Hence
   `μ_K(E) = μ_ℚ(E) + μ_ℚ(E^(d))` (`K = ℚ(√d)`) is the whole table over these fields, and it is the table above.
2. *The quadratic fields give nothing new (proved given the table, which is computed at 8 ratios, at the ratio
   in question, and given G2B-1, G2B-2; review, item 6).* Over `ℚ(i)`:
   `rank E_08(ℚ(i)) = rank E_08(ℚ) + rank E_LU(ℚ) < 2` forces one of the two ranks to be 0, which is the pair-curve
   route. Over `ℚ(√−2)`: `rank V + rank W < 4` with both ranks `≥ 1` (the sections of G2B-1, G2B-2 have infinite
   order at every ratio) means `{1, 1}`, `{1, 2}`: in each case a rank-1 curve is present and G2B-1 or G2B-2
   applies over `ℚ`. For all other classes `μ_K = μ_ℚ` and `rank E(K) ≥ rank E(ℚ)`. So generic ranks over
   `ℚ(i)(T)` are not needed and were not computed.
3. *Scope.* The table is about `Jac C` only. The second-descent chain's 54 classes (R16) live in the Jacobian of
   an unramified abelian 2-cover of `C` defined by the Gaussian linear forms, and are reached from a solution only
   through the class step; their two-map classes (R16 M2-16: classes 8–11, 30–33, 7, 16, 29, 50) were **not**
   treated here: the maps `P ± σP` are not functions of `t`, and the only relation I found,
   `ĥ(P + σP) + ĥ(P − σP) = 4ĥ(P)` over `ℚ(i)`, bounds a sum of two heights on two different curves, not their
   difference (**obstacle**, the one R16 names).
4. *The parity obstruction (proved given the 2-parity theorem quoted in R16 M2-8 and the generic ranks).* Each
   route curve has generic rank `ρ = μ − 1`. At a ratio where its `ρ` sections are independent, if its root number
   is `(−1)^{ρ+1}`, the `2^∞`-Selmer corank is `≥ ρ + 1 = μ`, and the criterion `rank < μ` cannot be proved by
   descent (and fails unless `Ш[2^∞]` is infinite). So a pair at which
   `w(V) = w(W) = w(EaS) = w(EaT) = w(E⁺) = w(E⁻) = w(D) = +1` and `w(E_mix) = +1` is beyond every elliptic
   Demjanenko–Manin argument on `Jac C` (given that `D2T` is dead, which is observed, not proved).
   **(90,17) is such a pair** (section 6).

## 2. The maps (task 1)

All identities below are checked by sympy in `ℤ[m, n, t]` (`G2B_sections.py`, part A, 14 of 14) and numerically at
12 (ratio, `t`) per route (`G2B_checks.py`, C2).

- `V`, `W` (`I = {0, 4}` and `{8, 4}`): `Y² = X(X + 2Sm²)(X + 2Sn²)`;
  `φ1(t) = (2Sn²t², 2Sn²t·y0·y4)` from `y² = F0F4`, `φ2(t) = (2Sm²t², 2Sm²t·y8·y4)` from `y² = F8F4`:
  **`X(φ2) = (m²/n²)·X(φ1)`**. (Equivalently `φ2 + (0,0)` has abscissa `2Sn²/t²`: the pair `(x, 1/x)`.)
  Small models: square type `Y² = X(X + 2m²)(X + 2n²)`; twice-square type `Y² = X(X + m²)(X + n²)`.
- `E⁺` (`I = {0, L, U}` and `{8, L, U}`; in the scripts `B+`): `Y² = (X + m²S²)(X² + (2S² − 16m²n²)n²X + S⁴n⁴)`;
  `φ1 = (n²S²t², ·)` from `y² = F0·LU`, `φ2 = (n²S²/t², ·)` from `w² = t²·F8·LU`: **`X(φ1)X(φ2) = (n²S²)²`**.
  `E⁻` (`B-`): the same with `m ↔ n`.
- `D` (`I = {0, 4, L, U}` and `{8, 4, L, U}`): quartic `y² = q(x) = F0F4LU(x)`, and `x⁴q(1/x) = F8F4LU(x)`; with
  the Weierstrass point `x = −1` at infinity, `X = A/(x + 1)`: `φ1` at `x = t²`, `φ2` at `x = 1/t²`:
  **`X(φ1) + X(φ2) = A`**.
- `E_a` (R16): `X(φ1)X(φ2) = c²`.
- `E_mix`: four maps `ψ(σt)`, `σ ∈ {1, ι, τ, ιτ}`, `ψ: y² = F0L → Jac`, `X∘ψ = 3g4(t)/(4F0L)` (2-covering map,
  degree 4 in `t`).

*Independence (proved).* In each case the two (four) maps factor through quotients `Y_I`, `Y_{I′}` with `I ≠ I′`
(different characters of `(ℤ/2)⁵`), or through the two quotients `Y_I/ι`, `Y_I/ιh` of one curve (`h` the
hyperelliptic involution); the pullbacks of the invariant differential lie in different eigenspaces of
`H⁰(C, Ω)`, hence are linearly independent, hence the maps are independent in `Hom(Jac C, E)`. (Also visible in
the degree forms: all maps of a class have the same degree and are orthogonal.) Degrees in `t` of `X∘φ`: 2, 2 for
every pair of the list (equal degrees: the inequality bounds a difference of squares), 4 for `E_mix`.

## 3. The theorems (tasks 2, 3)

`B, U`: `h(X(P)) − ĥ(P) ≤ B`, `ĥ(P) − h(X(P)) ≤ U` on the named integral model (the repository's
`exact_last_pair.height_bounds`: Silverman 1990, Theorem 1.1, doubled for PARI's normalisation; quoted; the
paper was opened by nobody in this chain: not by me, not by this folder's reviewer (review, item 9), and round
16's reviewer saw only a scan through a fetch tool with garbled coefficients; 96 of 96 multiples respect them on each route, `G2B_checks.py` C1). In each proof, step (1) is the
2-descent class, step (2) the height inequality, step (3) the list.

**Theorem G2B-1 (route `V`; proved given Silverman's theorem as quoted and the injectivity of the 2-descent map;
no computation over `ℚ(T)` is needed).** Let `(m, n)` be a square-type ratio, `S = k²`,
`V: Y² = X(X + 2m²)(X + 2n²)`, `G = (2n², 4n²k)`, `K_V = (B + U + 2·log max(m, n))/ĥ(G)`. Suppose
(H1) `V(ℚ) = ⟨G⟩ ⊕ V[2]` and (H2) `K_V < 16`.
Then every rational `t` at which `F0, F8, F4` are squares is `t = ±1`. (The partner ratio is closed with it, by
Lean's `partner_forms`. No class step. `L, U` are not used.)
*Proof.* (1) `X(φ1) − e = (2n²t², 2F0, 4n²F4/S)`, `X(φ2) − e = (2m²t², 4m²F4/S, 2F8)` (`e = (0, −2m², −2n²)`,
`t ≠ 0`): at a solution the classes are `(2, 2, 1)` and `(2, 1, 2)`. `G = φ1(1)` has class `(2, 2, 1)` and `T0 = (0, 0)` has class `(1, 2, 2)`. By (H1) and
injectivity on `V(ℚ)/2V(ℚ)`: `φ1 = aG`, `φ2 = a′G + T0` with `a, a′` odd. (2) `X(φ2) = (m²/n²)X(φ1)` gives
`|ĥ(φ1) − ĥ(φ2)| ≤ B + U + log max(m, n)²`, i.e. `|a² − a′²| ≤ K_V < 16`. (3) If `|a| = 1` then
`X(φ1) = X(G) = 2n²`, `t² = 1`. If `|a′| = 1` then `X(φ2) = X(G + T0) = 4m²n²/2n² = 2m²`, `t² = 1`. If
`|a| = |a′|` then `φ2 = ±φ1 + T0`, `(m²/n²)X² = 4m²n²`, `X = ±2n²`, `t² = 1`. Otherwise `|a|, |a′|` are distinct
odd numbers `≥ 3` and `|a² − a′²| ≥ 25 − 9 = 16`. ∎
*Proved besides:* `G ∉ 2V(ℚ) + V[2]` and `V` has no point of order 4, at every square-type ratio (the class
`(2, 2, 1)` differs from the classes `(1, 2, 2)`, `(−2, ·, ·)`, `(−2, ·, ·)` of the 2-torsion; `2m²`, `2n²` are
not both squares). So `rank V(ℚ) ≥ 1` always, and (H1) is: rank 1, no point of order 3, saturation at odd primes. (To conclude that `G` is not torsion one adds: points of odd order lie in `2V(ℚ)`, so
every torsion point lies in `2V(ℚ) + V[2]`; review, item 8.)

**Theorem G2B-2 (route `W`; proved given the same and one exact computation over `ℚ(T)`).** Let `(m, n)` be a
twice-square ratio, `S = 2k²`, `W: Y² = X(X + m²)(X + n²)`, `G_W = (−k², k(m² − n²)/2)`,
`T4 = (mn, mn(m + n))` (order 4, `2T4 = (0,0)`), `K_W = (B + U + 2·log max(m, n))/(4ĥ(G_W))`. Suppose
(H1) `W(ℚ) = ⟨G_W⟩ ⊕ ⟨T4⟩ ⊕ ⟨(−m², 0)⟩` and (H2) `K_W < 5`.
Then every rational `t` at which `F0, F8, F4` are squares is `0` or `∞`.
*Proof.* (1) Now `2S` is a square and `φ1 = (n²t², ·)`, `φ2 = (m²t², ·)` both have the trivial class:
`φ1 = 2bG_W + εT0`, `φ2 = 2b′G_W + ε′T0` (`T0 = (0,0)`). (2) `|b² − b′²| ≤ K_W`. (3) `b = 0` or `b′ = 0` is
`t = ∞, 0`. `|b| = |b′|`: `φ2 = ±φ1` gives `m² = n²`; `φ2 = ±φ1 + T0` gives `X = ±n²`, `t² = 1`, where
`F4 = S` is not a square. Otherwise `{|b|, |b′|} = {1, 2}` (the only pair with `3 ≤ |b² − b′²| < 5`), and
`T = r/s` is a rational root of one of `m²X₄ − n²X₂`, `m²X₂ − n²X₄`, `X₂X₄ − m⁴`, `X₂X₄ − n⁴`
(`X_j = X(jG_W)` over `ℚ(T)`); these four polynomials cover all 8 combinations of the order of `(b, b′)` and of
the translates `ε, ε′` by `T0` (the cases `ε = ε′` give the first two, `ε ≠ ε′` the last two). **Computed:** the
four numerators are non-zero, of degrees 36, 36, 32, 32, and have no rational root off the bad fibres
`T = 0, ±1`. (In the normalisation above they have no rational root at all; if the mixed cases are written as
`m²n⁴/X₄ − m²X₂` and its mirror, the numerators have degree 42 and the roots `T = 0, ±1`, which are bad fibres:
review, item 7.) ∎ (For `K_W < 3` the list is empty; observed `K_W ∈ [2.93, 4.60]`, below 3 for large `M`.)
*Proved besides:* `G_W` has class `(−1, D′, −D′)`, `D′ = (m² − n²)/2`, outside the classes of `⟨T4, (−m², 0)⟩`
(`a⁴ + b⁴ = 2c²` has only trivial solutions; quoted, classical). **The torsion of `W` is exactly `ℤ/4 × ℤ/2` at
every twice-square ratio (proved given Mazur's theorem and that quartic; the argument is the reviewer's, review
item 8):** the torsion contains `⟨T4, T1⟩`, `T1 = (−m², 0)`, so by Mazur it is `ℤ/2 × ℤ/4` or `ℤ/2 × ℤ/8`; a
point of order 8 would make one of the points of order 4, `±T4` or `±(T4 + T1)`, twice a rational point; the
class of `T4` is `(mn, m(m + n), n(m + n))`, trivial only if `m`, `n` (coprime) are squares, which with
`m² + n² = 2k²` is the quartic above; `T4 + T1` has abscissa `−mn < 0`, not a square. So `rank W(ℚ) ≥ 1` at every
twice-square ratio with no computation (it was also computed: `ℤ/4 × ℤ/2` at all 1,025 curves of rank bound 1). On this type the degenerate points `t = 0, ∞`
map to torsion; the section `G_W` is not the image of a degenerate solution.

**Theorem G2B-3 (routes `E⁺`, `E⁻` of the square type, stated at the twice-square ratio of the pair; proved given
the same, `UNIFORM_RANK.md` Theorem 1's values of the 2-isogeny map, and 13 exact computations).** Let `(m, n)` be
a twice-square ratio, `E: Y² = (X + k⁴m²)(X² + 2n²(k⁴ − 2m²n²)X + k⁸n⁴)`, `T = (−k⁴m², 0)`,
`Q0 = (0, k⁶mn²)`, `c = n²k⁴`, `K_B = (B + U + 2 log c)/ĥ(Q0)`. Suppose (H1) `E(ℚ) = ⟨R⟩ ⊕ ⟨T⟩` with `2R = Q0`,
(H1′) `α(R), α(T), α(R + T)` are non-squares (`α = X + k⁴m²` modulo squares; proved for every ratio in
`UNIFORM_RANK.md` by its Lemmas B and D, for its model; tested here on all 1,505 curves `E^±` of rank bound 1, 0 exceptions),
and (H2) `K_B < 20`. Then every rational `t` at which `F0`, `F8` and `L·U` are squares is `0` or `∞`. The same for
`E⁻` (exchange `m` and `n`).
*Proof.* (1) `α(φ1) = k⁴F0`, `α(φ2) = k⁴F8/t²`: squares; by (H1′) the kernel of `α` on `⟨R⟩ ⊕ ⟨T⟩` is `⟨Q0⟩`:
`φ1 = bQ0`, `φ2 = b′Q0`. (2) `X(φ1)X(φ2) = c²`: `|b² − b′²| ≤ K_B < 20`. (3) `b = 0`, `b′ = 0`: `t = ∞, 0`.
`|b| = |b′|`: `X² = c²`, `t² = 1`, where `F0 = S` is not a square. Otherwise `(b, b′)` (unordered) is one of the
13 pairs with `b > b′ ≥ 1`, `b² − b′² < 20` (`b ≤ 10`), and `T` is a rational root of the numerator of
`X_bX_{b′} − c²`. **Computed:** the 13 numerators are non-zero (degrees 24 to 492) with no rational root, for `E⁺`
and for `E⁻`. ∎

**Theorem G2B-4 (route `D`; proved given the same and 13 exact computations).** Let `(m, n)` be a square-type
ratio, `q(x) = 2(n²x + m²)(x + 1)(S²x² + (2S² − 16m²n²)x + S²)`, `E` the Weierstrass model of `y² = q(x)` with
`x = −1` at infinity (`X = A/(x + 1)`, `A = q′(−1) = 32m²n²(m² − n²)`), `T1` its rational point of order 2
(`x = −m²/n²`), `G_D` the image of `(x, y) = (1, 4k(m² − n²))`, `K_D = (B + U + log 2|A|)/ĥ(G_D)`. Suppose
(H1) `E(ℚ) = ⟨G_D⟩ ⊕ ⟨T1⟩`, (H1′) `S²(m² − n²)² + 16m⁴n⁴` (the class of `α(T1)`) is not a square, (H2) `K_D < 20`.
Then every rational `t` at which `F0F4`, `F8F4` and `LU` are squares is `t = ±1`.
*Proof.* (1) `α(φ1) = AF0/((t² + 1)(m² − n²)) ≡ F0F4`, `α(φ2) ≡ F8F4`, `α(G_D) ≡ 1`: `φ1 = aG_D`, `φ2 = a′G_D`.
(2) `X(φ1) + X(φ2) = A`: `|ĥ(φ1) − ĥ(φ2)| ≤ B + U + log 2|A|`. (3) `a = 0` or `a′ = 0` is impossible: `φ_i = O`
means `x = −1`, i.e. `t² = −1` or `1/t² = −1` (this case was missing in the first version; review, item 3).
`|a| = |a′|` or `1 ∈ {|a|, |a′|}`: `X = A/2`, `t² = 1`. Otherwise one of 13 pairs (`a ≤ 10`): **computed**, the numerators of `X_a + X_{a′} − A` are
non-zero (degrees 16 to 720); their only rational roots are `T = 0, ±1` (bad fibres), for the pairs (3,1), (5,3). ∎

**What is proved, computed, tested, fitted** (all four theorems).
- *Proved by hand:* the steps (1)–(3) from the identities of section 2. *Computed exactly:* the identities
  (sympy), the 4 + 13 + 13 + 13 polynomials and their rational roots (PARI `ellmul` over `ℚ(T)`, `nfroots`;
  `G2B_sections.txt`). **Second check, ratio by ratio in exact rational arithmetic** (`G2B_listcheck.py`): at
  every curve of rank bound 1 among the 2,941 pairs (1,025 for `W`, 750 and 755 for `E^±`, 701 for `D`) every
  equation of the list fails: 0 of 32,778 (curve, equation) tests. For `V` (1,019 curves): each odd multiple
  `aG`, `a = 3, 5, 7, 9`, is `φ1(t_a)` with `t_a` rational and `F0(t_a)`, `F4(t_a)` squares (so `F0, F4` are
  squares together at infinitely many `t`), and `F8(t_a)` is a square in 0 of 4,076 cases, as G2B-1 says.
- *A direct search that bears on G2B-1, G2B-2:* round 16's CK2-7 (all 5,860 exceptional ratios with `r ≤ 120`,
  `t` of height `≤ 10⁶`) found no non-degenerate `t` with `F0, F8, F4` squares at any ratio, of any rank; so, as
  for M2-U, a search cannot tell these theorems from the bolder guess that no such `t` exists at all.
- *Generic rank exactly 1 for `V, W, E⁺, E⁻, D`* (proved given the criterion of Gusić–Tadić as quoted in R16 and
  PARI's bound at one specialisation each; `G2B_generic.py`): the specialisation is injective at (7,4), (6,1),
  (6,1), (7,4), (7,6) resp., where PARI's upper bound is 1 and the section has positive height.
- *(H2) is one number per ratio.* **Tested:** over all rank-bound-1 cases among 2,941 pairs (all 2,930 with
  `r ≤ 120` and 11 more to `r ≤ 500`): `K_V ∈ [11.26, 12.61]` (1,019 curves), `K_W ∈ [2.93, 4.60]` (1,025),
  `K_{E⁺} ∈ [13.25, 14.76]` (750), `K_{E⁻} ∈ [14.30, 15.53]` (755), `K_D ∈ [15.25, 17.08]` (701): **(H2) never
  fails**, and on the same curves the torsion is the expected one, the candidate generator is divisible by no
  prime `≤ 19`, and (H1′) holds (0 exceptions each); so in this range "applicable" is the same as "PARI's rank
  bound is 1"; at five pairs up to `r = 30001`: 11.2–11.7, 2.84–3.25, 14.0–14.7, 14.7–15.1, 15.0–16.6
  (`G2B_checks.txt` C3). **Fitted, not proved:** `ĥ(section)/log M → 2, 2, 16/3, 16/3, 4` (the Shioda heights,
  read off numerically, not computed exactly) and `(B + U + rel)/log M → about 23, 23, 79, 79, 60–66`; a proof
  that (H2) holds for all `M` (as R16 did for `B + U + 2 log c ≤ 82 log M + C`) was **not done**.
- *(H1) is a per-ratio certificate with three parts* (rank bound, torsion, saturation at every prime), exactly as
  REVIEW_M2U says for M2-U. If the section is `N` times a generator the proofs give nothing uniform.

**G2B-5 (`E_mix`: four maps, generic rank 3; proved given Gusić–Tadić Theorem 1.1 as quoted and PARI's `ellrank`
upper bound at (7,6); the Demjanenko–Manin step is quoted and was not made explicit: obstacle).** (a) `y² = F0·L` has the rational points `t = m/n`
(`F0L(m/n) = (2m(m² − n²)/n)²` at **every** ratio), `t = (m + n)/(m − n)`, and on the square type `t = ±1`. (b) On
the square type their images under the 2-covering map generate a group of rank exactly 3 at (7,6) and (12,1)
(largest 3×3 regulator 13285 and 18579, 4×4 determinant 0), where the specialisation is injective by the
criterion and PARI's upper bound is 3. The criterion and the upper bound are taken on the model
`y² = x(x − 2(C² − AB))(x − 2(C² + AB))`, the points live on `Jac(y² = F0L)`: the two curves are **isomorphic over
`ℚ(T)`** (equal `j`, and `c4′/c4 = u⁴`, `c6′/c6 = u⁶` with `u² ∈ ℚ(T)*²`; the first version had only "same isogeny
class at three ratios"; the gap was found and closed by the review, item 2; now also in `G2B_generic.py`), and
`F0L` is a square in `ℚ(T)` at the four values of `t`. Hence **the generic rank of `E_mix` over `ℚ(T)` is exactly 3.** (c) So at a ratio where the three sections stay independent (all but finitely many ratios, by Silverman's
specialisation theorem, quoted; checked at the three pairs without a candidate route, `G2B_generic.txt`),
`rank E_mix(ℚ) < μ_ℚ = 4` iff the rank is exactly 3, which needs `w(E_mix) = −1`; then `C(ℚ)` is finite by
Demjanenko–Manin (quoted). PARI's upper bound is 3 at (56,5), (25,24), (56,39), and 5 at (61,54),
(349,116), (329,16) (upper bounds only: PARI's lower bounds depend on its random state, review item 1). (d) **Obstacle to an M2-U form:** with rank 3 the four points `ψ(σt)` have canonical heights
within `B + U + O(1)` of `4h(t)` (each `X∘ψ∘σ` has degree 4 in `t`), but a finite list needs in addition that the
four vectors are nearly orthogonal, i.e. explicit bounds for `ĥ(ψ(σt) ± ψ(σ′t))`, which are heights of functions
on the genus-3 curves `Y_{0L} ×_{ℙ¹} Y_{0U}` etc. with an error term `O(√h)`, not `O(1)`. Explicit theorems of
this kind exist (E. Viada, arXiv:1609.04615, abstract read: explicit height bounds for curves in products of
elliptic curves and "an explicit version of the Manin–Dem'janenko method"; Checcoli–Veneziano–Viada,
arXiv:1602.04097, title seen); whether their hypotheses hold here and what the bound is was **not checked**.

## 4. What the routes use, and what they do not

None of G2B-1..4 uses the class step, the Gaussian forms or the chain. `V` and `W` use only `F0, F8, F4`
(the same three forms as `E_a`: they are the two pair curves inside the genus-2 curve `y² = F0F8F4`'s
neighbourhood, `Jac(F0F4) ≅ Jac(F8F4)` by `τ`); `E^±` use `F0, F8, LU`; `D` uses all five.
**G2B-6 (the pair-curve rank-0 route, for the record; proved given PARI's rank bound and torsion; counted on all
2,930 pairs with `r ≤ 120`).** At every ratio the curves `y² = F0F8` and `y² = LU` have the eight rational points
`t = 0, ∞, ±1`. So if `E_08 = Jac(F0F8)` or `E_LU = Jac(LU)` has rank 0 and torsion of order 8, every `t` at
which the five forms are squares is degenerate, with no class step. This is the classical pair-curve argument; it
is not among R16's 17 routes (R16's scope note says so). Counts (`G2B_ranks.py --only=E08,ELU`, PARI effort 1):
rank bound 0 for `E_08` at 623 pairs, for `E_LU` at 885, the torsion has order 8 in all these cases, and one of
the two has rank bound 0 (so the argument applies, given PARI's bound) at **1,286 of 2,930 pairs (43.9 %)**, among them 5 of R16's list of 25 ((64,57), (70,17), (108,67),
(116,21), (119,8)), and (407,126) of the twelve (PARI bound 0 there; its torsion order was not recorded). So
R16's set `𝓡` is the residual of the 17 chain routes, not of all rank-0 arguments. `D1a–c` (also `μ = 1`) were
not scanned.

## 5. Coverage (task 4)

Rule for "applicable" (as asked): PARI's rank bound (`ellrank`, effort 1) is 1; torsion as in the theorem; the
candidate generator not divisible by any prime `≤ 19` modulo torsion; (H1′); `K` below the threshold.
**Full saturation is not certified by this rule.** `G2B_coverage.txt` has every number below.

- *The 25 pairs with `r ≤ 120` left by the 17 rank-0 routes* (R16 M2-9.6): `E_a` (M2-U) applies at 14, a new
  route at 20, some rank-one route at **23**; none at 2: **(61,54), (90,17)**.
  The 11 pairs without a route after round 16, one by one: (25,24): `V, W`; (56,39): `D`; (61,54): none;
  (73,40): `V, E⁻`; (90,17): none; (104,25): `E⁻`; (104,33): `V, D`; (104,61): `V, E⁻`; (113,48): `V, W, E⁺, D`;
  (119,8): `V, W` (and `E_08` of rank 0); (120,71): `V, D`.
- *The twelve pairs with `r ≤ 500` and all 17 root numbers `−1`* (R16 M2-9.4): the 8 that round 16 closed with
  `ea_dm.py` on `E_a` also have a
  new route; of the other four: (321,64): `V`; (329,16): `V`; (407,126): `E⁺, E⁻, D` (and `E_08` of rank 0);
  **(349,116): none**.
- *The obstruction at the three pairs without a candidate route* (PARI's proved upper bound `hi` and the root
  number `w`; `G2B_coverage.txt` part C; no lower bound of PARI is quoted, they depend on its random state: review,
  item 1; the first version printed them):
  - (90,17): upper bounds `V 2`, `W 4`, `E_a 2` at both ratios, `E⁺ 4`, `E⁻ 2`, `D 2`, `E_mix 4`,
    **all with root number +1**: every class with `μ ≥ 2` has `2^∞`-Selmer corank `≥ μ` by parity and the generic ranks
    (`D`: `2^∞`-Selmer corank `≥ 2`; `E_mix`: `≥ 4`, its four explicit points having a 3×3 regulator `> 0` there,
    `G2B_generic.txt`). No elliptic Demjanenko–Manin argument on `Jac C` can be certified by descent at this pair
    (table, reading 4).
  - (61,54): `V`, `W`: `w = +1`, upper bound 2; `E_a` sq: `w = −1`, upper bound 3; `E⁻`: `w = −1`, upper bound 3;
    `E_mix`: `w = −1`, upper bound 5: a route would apply if one of these three had the least rank its parity
    allows (rank 1 behind `Ш[2]`, or rank 3 on `E_mix`); not decided.
  - (349,116): `V`: `w = −1`, upper bound 3; `W`: `w = +1`, upper bound 4; `E_a` tw: `w = −1`, upper bound 3;
    `E_mix`: `w = −1`, upper bound 5: the same remark (for `V`, `E_a` tw, `E_mix`).
- *All 2,930 pairs with `r ≤ 120`* (`G2B_K.py`, complete; `G2B_coverage.txt` part F): `V` applicable at 1,014
  (34.6 %), `W` 1,021 (34.8 %), `E⁺` 747 (25.5 %), `E⁻` 753 (25.7 %), `D` 699 (23.9 %); `E_a` (M2-U) 1,559
  (53.2 %); **some new route 2,380 (81.2 %); some rank-one route 2,645 (90.3 %); none 285 (9.7 %).** The new
  routes are nearly independent of `E_a` (both: 1,294, against 1,266 expected). These 2,645 pairs **have a
  candidate rank-one route, which needs no class step** (the 17 rank-0 routes need it, and it was not run in
  R16); "candidate" because the count rests on PARI's rank bound and on saturation tested at the primes `≤ 19`
  only (for `E_a`: on round 16's table); a closure needs (H1) in full (review, item 5).
- *Combined statement (r ≤ 120; computed counts, with the caveats above):* 2,905 pairs have a rank-0 route among
  the 17 (R16; class step not run); of the other 25, 23 have a candidate rank-one route; **2 of 2,930 have no
  candidate route**. For `r ≤ 500`: of the twelve pairs of `𝓡`, **1 has no candidate route**.
  *Without the class step:* a candidate rank-one route or a pair curve of rank bound 0 (G2B-6) exists at **2,761 of 2,930 pairs
  (94.2 %)**; the other 169 depend on the chain's routes and its class step (167) or have no candidate route (2).
- *Heuristic density of the final residual.* If "no rank-0 route" (25/2930 = 0.85 % at this range) and "no
  rank-one route" (9.7 %) were independent: `8.3·10⁻⁴`; observed `2/2930 = 6.8·10⁻⁴` (2 of 25 = 8 %),
  and 1 of 12 = 8 % on the root-number residual `𝓡` of R16, so for `𝓡` (R16: about `2·10⁻⁴` observed, `2⁻¹⁶`
  conjectured) the residual after all rank-one routes is about a tenth of that: `≈ 2·10⁻⁵` of all pairs at this
  range (1 of 50,765). Why 9.7 % and not `2⁻⁷`: each of the five new curves has root number `−1` at 49–50 % of
  the pairs, but rank bound 1 only at 48–70 % of those (`V, W`: 70 %; `E^±, D`: about 50 %; the rest have a
  larger 2-Selmer group: rank 3 or `Ш[2]`). All five root numbers are `+1` at 66 pairs (2.3 %; `2⁻⁵ = 3.1 %`).
  **Heuristic.**
  The parity-dead pairs of reading 4 (all eight root numbers `+1`) would have density `2⁻⁸` if independent, and
  `2⁻²⁴` jointly with `𝓡`: conjecturally still a positive proportion, so the routes of this note do not reach a
  uniform statement either.

## 6. Demonstration (task 5)

`G2B_demo.py` runs **route `V` in exact arithmetic** with the routines of `experiments/census/ea_dm/ea_dm.py` (torsion by
point counts; complete 2-descent and Cassels–Tate pairing of `rank_second.py`; enclosure of `ĥ(G)`; the lower
bound `lam_exact` for heights on a minimal model; saturation at 2 and at every odd prime `≤ 97`; then (H2) with
exact upper bounds of the logarithms). Result (`G2B_demo.txt`): (H1) and (H2) hold, hence by G2B-1 every solution
at the ratio (and at its partner) is degenerate, at **(25,24), (73,40), (104,33), (104,61), (113,48), (119,8),
(120,71)** (7 of the 11) and at **(329,16)** (one of the 4), and at (56,5) (control; closed in R16 by `E_a`);
`K_V ≤ 11.27 … 11.97`. At **(321,64)** the repository's descent refuses in step (3) ("no local point found" at 2:
its sampling of local points fails; a refusal, not a counterexample; six orderings of the roots tried); with
PARI's upper bound 1 in its place (the rank is `≥ 1` by G2B-1's class argument) the other steps pass. So (321,64) is closed **given PARI's rank bound**.
`G2B_demo2.py` (PARI only): routes `E⁺, E⁻, D, W` at (56,39), (73,40), (104,25), (104,33), (104,61), (113,48),
(119,8), (120,71), (25,24), (407,126): PARI's upper bound 1, torsion, saturation at the primes `≤ 97`
(`ellisdivisible`), (H1′), `K`, and the list evaluated at the ratio: 14 of 14 as required. For these there is
**no** proved lower bound for the height, so saturation above 97 is not certified: (56,39), (104,25) and
(407,126), where only these routes apply, are "reached, not closed".
Status of the pairs, strongest first: closed with an exact certificate: 7 of the 11 and (329,16); closed given
PARI's rank bound: (321,64); reached, saturation not certified: (56,39), (104,25), (407,126); not reached:
(61,54), (90,17), (349,116). The exact certificates of `G2B_demo.py` were **not** re-verified by the review.

## 7. Not done

A reading by a person or by a reviewing agent. A proof of (H2) for all `M` (Shioda heights exactly, the hand
bound for `B + U + rel`). Exact rank and saturation certificates for the curves with one point of order 2
(`E^±`, `D`) and for `W` (torsion `ℤ/4 × ℤ/2`): `ea_dm.py`'s descent is written for torsion `E[2]`. The explicit
Demjanenko–Manin on `E_mix` (rank 3, four maps). The abelian surfaces `A1` (multiplicity 4: Demjanenko–Manin
would need rank `≤ 3`), `A2, A3, A4`: no ranks. The in-chain two-map classes of R16 M2-16. Twists by `d` other
than `−1, ±2`. Generic rank of `D2T`, `E_08`, `E_LU`, `D1a–c`. The rank-0 pair-curve route at (119,8), (407,126).
The class step anywhere. A second implementation of the polynomials over `ℚ(T)`. Opening Demjanenko, Manin,
Serre, Silverman 1990, Gusić–Tadić (quoted through R16). Nothing in Lean.

## 8. Dependencies of the statements

G2B-1..4 depend on: the identities (computed, sympy); injectivity of the 2-descent map and of the 2-isogeny map
on `E(ℚ)/2E(ℚ)`, resp. `E(ℚ)/φ̂E′(ℚ)` (standard, quoted); Silverman's height bounds as the repository uses them
(quoted); specialisation being a homomorphism on good fibres (standard); PARI for the polynomials and roots; and,
per ratio, the certificates (H1), (H1′), (H2). G2B-0 depends on PARI's `hyperellcharpoly`, `ellap`, `ellisomat`.
G2B-5 on Gusić–Tadić Theorem 1.1 (quoted through R16; the reviewer read part of the ar5iv page), the isomorphism
over `ℚ(T)` of the two models of `E_mix` (computed), PARI's `ellrank` upper bound at (7,6), (12,1) and
`ellheightmatrix`. Every "generic rank exactly" statement and every coverage count rests on PARI's `ellrank`
upper bounds; no statement uses PARI's lower bounds.

## 8a. Review

A hostile review by a separate AI agent with its own code (`REVIEW_G2B_by_g2bcheck.md`, copied unchanged into this
folder) found no error affecting a theorem and asked for 9 corrections, all applied here (table in `NOTES.md`).
It did **not** check: the exact certificates of `G2B_demo.py`; `G2B_listcheck.py`; the `E_a` counts (1,559; 2,645;
2,761) and the pair-curve counts of G2B-6; 6 of the 16 classes of G2B-0 and the twist statement; `UNIFORM_RANK.md`
Lemmas B, D; the fitted asymptotics of `K`; the quoted sources.

## 9. Prior art searched; no novelty claimed

Searched (web search tool, 30 November 2026): "Demjanenko–Manin explicit two independent morphisms elliptic curve
rank one family"; "Kulesz Matera Schost uniform bounds genus 2"; "magic square of squares Demjanenko Manin".
Found, by title or abstract only: L. Kulesz, G. Matera, É. Schost, *Uniform bounds on the number of rational
points of a family of curves of genus 2* (J. Number Theory 2004; title seen, not opened: a family of genus-2
curves with Jacobian isogenous to a square of an elliptic curve, treated by Demjanenko–Manin; the same mechanism
as `E_a`); M. Girard, L. Kulesz, *Computation of sets of rational points of genus-3 curves via the
Dem'janenko–Manin method* (LMS J. Comput. Math.; title seen); E. Viada, arXiv:1609.04615 (abstract read);
S. Checcoli, F. Veneziano, E. Viada, arXiv:1602.04097 and arXiv:2006.02538 (titles seen). Auel–Singer,
arXiv:2609.09351 appeared in the results (already recorded in R16; not reopened). **Not searched:** Zenodo,
GitHub, MathPages, multimagie.com for these particular quotient curves; Kepler71's notes (`UNIFORM_RANK.md`
records that the curve `y² = F0F8·GL` and its two quotients are there). The decomposition of the Jacobian of a
`(ℤ/2)ⁿ`-cover into the Jacobians of its hyperelliptic quotients, the splitting of genus-2 Jacobians with extra
involutions, and Demjanenko–Manin with several maps are standard; applying them to this fibre curve is routine
and I do not claim it is new.
