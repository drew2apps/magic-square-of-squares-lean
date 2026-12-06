Written by an AI model, not read by a person.

# Scouting: does the method of M3-12 apply to the perfect cuboid surface? (sub-agent g4, round 17, 30 Nov 2026)

Theory and prior art only; no claim of novelty. "As read" = taken from an automatic summary of the arXiv PDF
(the PDFs could not be downloaded here, see `NOTES.md`); such numbers must be checked against the papers.
`Υ ⊂ ℙ⁶`: `a² + b² = d₁²`, `a² + c² = d₂²`, `b² + c² = d₃²`, `a² + b² + c² = g²`; `S → Υ` the minimal resolution.

**Verdict (kill test).** The *framework* applies and is even simpler than for magic squares: `Υ` is an abelian
cover branched on lines, its orbifold Chern numbers satisfy `c₁² = 1/4 > c₂ = 1/8`, and symmetric differentials
regular on the smooth locus exist from `m = 2` in closed form (G4-3). The *decisive step fails as far as checked*:
Riemann–Roch forces **no** symmetric differential regular on `S` (leading coefficient `−32/9 < 0`: 48 nodes against
a threshold of 73), there is none for `m ≤ 3`, and none at `m = 4` in the five characters with `|T| ≤ 1` (G4-4, by
hand). Whether one exists for larger `m` is not known; the literature has none. So: **"no reason to work; not
excluded"**. Most of the set-up is prior art (section 4).

## 1. The surface (literature, as read)

| item | value | source |
|---|---|---|
| singularities of `Υ` | 48 points, all `A₁` | Stoll–Testa (arXiv:1009.0388v3, "Curves on the surface of cuboids", Lemma 2.1); van Luijk's thesis (not opened) |
| `S` | minimal, general type, `K_S = O(1)` big and nef, `Υ` its canonical model | Stoll–Testa §2 |
| `K²`, `c₂`, `χ`, `p_g`, `q` | 16, 80, 8, 7, 0 | Stoll–Testa §2, §7; recomputed here from the complete intersection (2,2,2,2) |
| `h^{1,1}`, Picard number | 64, 64 (maximal); `Pic S` free | Stoll–Testa Thm 1.2, Prop. 3.3 |
| `π₁(S)`, `π₁(Υ)` | trivial | Enriquez–Jarossay–Saettone–Svoray, arXiv:2310.12710 (abstract) |
| `Aut` | order 1536, `1 → (ℤ/2)⁶ → G → S₄ → 1` | Stoll–Testa Thm 1.1, Prop. 2.2 |
| known curves of genus ≤ 1 | 48 exceptional; 32 conics (in `a b c g = 0`); 12 + 48 curves of genus 1; these 140 generate `Pic S` | Stoll–Testa Def. 3.2, Thm 3.4; van Luijk via Bruin–Thomas–Várilly-Alvarado Lemma 7.1 |
| classification | the integral curves with `C·K ≤ 6` are exactly these (Cor. 7.4); a rational curve that is not a conic has `C·E ≥ 8`, a curve of genus 1 has `C·E ≥ 4` (Lemma 7.7). **Whether all curves of genus ≤ 1 are among the 140 is their open Question 7.5.** | Stoll–Testa §7 |
| fibrations | 28 by curves of genus 5 (Prop. 5.1); K3 quotients of Picard number 20 (§6) | Stoll–Testa |
| product structure | `Υ ≅ (X × X)/(ℤ/2)³`, `X = X(8)` of genus 5, over `ℚ(i)`; the nodes are images of fixed points | Stoll–Testa §4 (Beauville's construction); Freitag–Salvati Manni arXiv:1303.6495, Thm 2.4 |
| rational points | open whether a point with `abc ≠ 0` exists; no algebraic Brauer–Manin obstruction to weak approximation (Stoll–Testa Thm 3.6); `L`-function and Galois module `Pic`: arXiv:2512.22520 (abstract only) | |
| Bogomolov | `K² = 16 < 80 = c₂`: fails on `S` (also stated by Stoll–Testa) | |

Not opened: van Luijk (2000), Beukers–van Geemen (1995). No statement above rests on them directly.

## 2. The covers (G4-1, G4-2: proved; `g4_checks.py` items 1, 2)

**G4-1 (seven lines; proved).** `Υ → ℙ² = {(x : y : z) = (a² : b² : c²)}` is the quotient by the sign changes
`(ℤ/2)⁷/±1 = (ℤ/2)⁶`: degree 64 `= (2H)² = 4·16` (the map is given by quadrics). It is branched with index 2 on the
seven lines `x, y, z, x+y, x+z, y+z, x+y+z` (the non-Fano arrangement: four general lines and the three diagonals
of their quadrilateral). They meet in **6 triple points** `(1:0:0), (0:1:0), (0:0:1), (1:−1:0), (1:0:−1),
(0:1:−1)` and **3 double points** `(1:−1:−1), (1:−1:1), (1:1:−1)`; no point on four. Over a triple point the
three lines satisfy `l₃ = l₁ + l₂`, the cover is locally the cone `z₃² = z₁² + z₂²`: `6 × 64/8 = 48` nodes. Over
double points `Υ` is smooth. Characters: the 64 even subsets of the seven lines.

*Orbifold numbers of `(ℙ², ½ Σ lines)`, nodes as `ℤ/2`-points (local group of order 16 at a triple point):*
`c₁² = (−3 + 7/2)² = 1/4`; `e(ℙ² ∖ D) = 4`, `e(D ∖ special) = −10` (the lines carry 3, 3, 3, 4, 4, 4, 3 special
points), so `c₂ = 4 − 5 + 3/4 + 6/16 = 1/8`. Checks: `64·¼ = 16 = K²`; `64·⅛ = 8 = c₂ − (3/2)·48`.
**`c₁² = 2c₂ > c₂`**: the orbifold inequality holds (magic squares: `9/4 > 3/2`), and `c₁² = 2c₂` is the
proportionality of a quotient of a product of curves. On `S`: `16 < 80`, Bogomolov's count fails.

**G4-2 (twelve lines on a quadric; proved; in substance García-Fritz–Urzúa §3 and Stoll–Testa §4, as read).**
The quadric `Q: a² + b² + c² = g²` is `ℙ¹ × ℙ¹` by `(g−c : a+ib : a−ib : g+c) = (1 : t : t′ : tt′)`, and

    d₁² = t t′,   d₂² = (t²+1)(t′²+1)/4,   d₃² = (t²−1)(t′²−1)/4.

So **`Υ → Q` is the `(ℤ/2)³`-cover (sign changes of `d₁, d₂, d₃`) branched on the 12 rulings `t = γ`, `t′ = γ`,
`γ ∈ {0, ∞, ±1, ±i}`** (octahedron vertices = cusps of `X(4)`; pairs `q₁ = t`, `q₂ = t²−1`, `q₃ = t²+1`). Over a
crossing `(γ, γ′)` with `γ, γ′` roots of the same `q_s` (12 points) there are 4 nodes; over the other 24 crossings
`Υ` is smooth. `X = {w_s² = q_s(t)}` is `X(8)`, and `Υ = (X × X)/(ℤ/2)³`. The conics lie over `t′ = t, −t, 1/t,
−1/t` (`b, a, c, g = 0`; 8 each); the 12 curves of genus 1 are the reduced fibres `t = γ`, `t′ = γ`. The two
rulings are conjugate over `ℚ(i)`: for real cuboids `t′ = t̄`. `ℙ²` of G4-1 is `Q` divided by the sign changes of
`a, b, c` (each of which exchanges the rulings). `K_S = π*O(1,1)`; the fibre of `t` over a cusp is `2B + Σ(8
exceptional curves)`, `B` of genus 1 (derived here; consistent with `F² = 0`, `B² = −4`, `K·F = 8`).

## 3. Riemann–Roch, the local conditions, and what CUB should run

**Counts.** Orbifold (regular on the smooth locus of `Υ`): leading term `(16 − 8)/6·m³ = (4/3)m³` for all
characters together, i.e. `m³/48` for the trivial character on `ℙ²`. Orbifold Riemann–Roch (Kawasaki's
correction `(−1)^m(m+1)/8` per node, as used in round 16; `h² = 0` for `m ≥ 3` assumed):
`χ(m) = (m+1)(4m² − 16m + 6)/3 + 6(−1)^m(m+1)` = 8, −32, 40, 16, 168, 192, 456 for `m = 2, …, 8`. On `S`:
`(16 − 80)/6 + (4/27)·48 = 4/3 − (11/108)·48 = −32/9` (Bruin–Thomas–Várilly-Alvarado's two local terms, as read;
their threshold for four quadrics in `ℙ⁶` is 73 nodes). **No degree is forced on `S`.**

**G4-3 (all orbifold differentials in closed form; proved given `Υ = (X×X)/(ℤ/2)³`).** For `T ⊂ {1,2,3}` put
`w_T = ∏_{s∈T} w_s`. The `χ_T`-part of `H⁰(X, K^j)` is `{R(t) w_T dt^j}`, `R` with poles of order at most
`⌊(j + ε_γ)/2⌋` at the six cusps (`ε_γ = 1` if the pair of `γ` is in `T`) and regular elsewhere; its dimension is
`h_j(T) = j + 1 − |T|` (`j` even), `j − 2 + |T|` (`j` odd), 0 if negative (`h₀ = 1, 0`). The symmetric
`m`-differentials regular on the smooth locus of `Υ` are

    ⊕_{i=0}^{m} ⊕_T  { Σ A(t) B(t′) · w_T(t) w_T(t′) · dt^i dt′^(m−i) },   A ∈ H⁰(K^i)_T, B ∈ H⁰(K^(m−i))_T,

of total dimension `D(m) = Σ_i Σ_T h_i(T) h_{m−i}(T)` = **13, 8, 68, 80, 220, 280, 532, 672, 1068** for
`m = 2, …, 10` (0 for `m = 1`). `D(2) = 13` is the number computed by Bruin–Thomas–Várilly-Alvarado (§7, Table 7.1,
as read): 7 = (linear forms of `ℙ⁶`)·`dt dt′/(d₁d₂d₃)` (their `ω₇` is the tensor of the two rulings; its integral
curves, the tangent lines of the conic `g = 0` in the `(a:b:c)`-plane, are the rulings) and 3 + 3 pulled back from
the two factors. Every such tensor is a binary form in `dt, dt′`: its "web" is `Σ_i Φ_i(t, t′) dt^i dt′^(m−i) = 0`.

**G4-N (exact criterion at a node; proved, and tested on 12 cases `(m, d)`, `m ≤ 7`, `g4_checks.py` item 4).** Let
`ω = Σ_d ω_d` be a `±1`-invariant regular symmetric `m`-tensor on `(ℂ²_ξ, 0)`, `ω_d` the part with coefficients
homogeneous of degree `d`, and `u = ξ₁dξ₂ − ξ₂dξ₁`. Then `ω` is regular on the resolution of `ℂ²/±1` **iff for
every `d < m` the part `ω_d` is divisible by `u^((m−d)/2)`**; in particular `ω_d = 0` for `d < m/3`. *Proof.* In
the chart `ξ₁ = ζ, ξ₂ = ζh, z = ζ²`: the coefficient of `dz^(m−k) dh^k` is `ζ^(k−2(m−k))·ω(E^(m−k), ∂₂^k)`, `E` the
radial field, and `ω_d(E^j, ·)` is homogeneous of degree `d + j`; so regularity means `ι_E^j ω_d = 0` whenever
`2j > m + d` (different `d` cannot cancel). In fibre coordinates `(v₁, β = ξ₁v₂ − ξ₂v₁)` this says that `ω_d` has
degree at most `(m+d)/2` in `v₁`, i.e. is divisible by `β^((m−d)/2)` (Gauss' lemma). ∎ This is the "if" of the
erratum (`d ≥ m`: no condition) made into an equivalence; the erratum's example is `u·dξ₁²`. Its count of
conditions is `(11/108)m³` per node, the coefficient of Bruin–Thomas–Várilly-Alvarado (as read).
At a node of `Υ`: `ξ₁² ∝ t − γ`, `ξ₂² ∝ t′ − γ′`, `dt²/q_s ∝ dξ₁²`.

**G4-4 (proved by hand given G4-3 and G4-N; not machine-checked except the last step, item 5).**
(a) *The pure parts `i = 0, m` of a tensor regular on `S` vanish* (the coefficient of `dξ₂^m` in `u^e P′` vanishes
on `ξ₁ = 0`, so `B dt′^m` would vanish to order `m` at all 24 cusps of `X`: degree `8m − 24m < 0`). So every
regular tensor is divisible by `dt·dt′` and vanishes on all fibres of both rulings.
(b) Each character part of a regular tensor is regular, and vanishes on the four curves `t′ = ±t, ±1/t`.
(c) **`H⁰(S, S^mΩ_S) = 0` for `m = 1, 2, 3`.** `m = 2`: the mixed part is (linear form)·`dt dt′/(d₁d₂d₃)` with
`d = 0` part a unit times `dξ₁dξ₂`; the form must vanish at the 48 nodes, which span `ℙ⁶`. `m = 3`: the six mixed
tensors `κ_c(t)θ_c(t′)`, `θ_c(t)κ_c(t′)` (`θ_c = dt/(w_a w_b)`, `κ_c = θ_c·dt/q_c`) have at a node of another pair
leading part `λUξ₁dξ₁²dξ₂ + μU′ξ₂dξ₁dξ₂²`, never a multiple of `u·dξ₁dξ₂`.
(d) **`m = 4`, characters with `|T| ≤ 1`: none.** Only type (2,2) occurs: `F(t,t′)·w_T w_T′ dt²dt′²/(Q(t)Q(t′))`,
`F` of bidegree `(2,2)` (`T = ∅`) or `(1,1)`; G4-N forces `F` singular at the 12 (resp. 8) special points, so
`F = 0` (rank 9 of 9, item 5). This is where `ω₄` lives for magic squares. **Not examined:** `m = 4`, `|T| = 2, 3`
(37 dimensions), and all `m ≥ 5`.

**Recipe for CUB.** Work on `Q` with the 8 characters (not on `ℙ²` with 64): unknowns = coefficients of the basis
of G4-3 for one `T` and all `1 ≤ i ≤ m−1`; at one node over each of the 12 special points (the deck group
permutes the four) expand in `ξ₁ = w_s(t)`, `ξ₂ = w_s(t′)` to degree `m − 1` and impose G4-N (or the chart
conditions of p18's `sdx.node_conditions`); arithmetic in `ℚ(i, √2)` or modulo `p ≡ 1 (mod 8)`; the group of order
1536 cuts the work. Controls: `D(m)` above; 13 at `m = 2`; zero for `m ≤ 3`; conditions per node per `(m, d)` as in
item 4. On `ℙ²` (if preferred): `Q(dx,dy)·√(∏_T l)/∏ l^{e}`, pole of `(dl)^k` at most `⌊k/2⌋`, resp. `⌊(k+1)/2⌋`
for `l ∈ T`; `Σ_T dim H_m^T` over the 64 even subsets must equal `D(m)`; at a triple point `ν = 4δ + 3m ≥ m`
is sufficient, G4-N is exact.

**Guess (heuristic).** Per character there are about `m³/6` unknowns against `(11/18)m³` conditions; nothing is
expected in low degree unless the conditions are very dependent, and no structural source is visible (`q = 0`,
`π₁ = 1`, the pure parts die, the K3 and Kummer quotients carry no tensors). If a regular tensor exists it is
mixed, divisible by `dt dt′`, and by (c), (d) first possible at `m = 4` in the characters `|T| = 2, 3` or at
`m ≥ 5`. Without one, the method gives only what is already published: tensors with poles on exceptional curves
bound the number of nodes on a curve of genus ≤ 1 (Bruin–Thomas–Várilly-Alvarado Thm 1.2: a rational curve other
than the 32 conics passes through at least 7 nodes spanning `ℙ⁶`; García-Fritz–Urzúa; Stoll–Testa Lemma 7.7).

## 4. Prior art (what was opened is in `NOTES.md`)

- **Symmetric differentials on `Υ` have been computed**: Bruin–Thomas–Várilly-Alvarado (Algebra Number Theory 16
  (2022), arXiv:1912.08908, §7): `h⁰ = 13` in degree 2 on the smooth locus, explicit table, integral curves; other
  degrees not computed; with 48 < 73 nodes they do **not** prove quasi-hyperbolicity of `Υ` (they prove it for the
  magic-squares surface); finitely many curves of genus ≤ 1 through at most 13 nodes (as read).
- García-Fritz–Urzúa (Math. Z., arXiv:1804.07671, §3): `Υ` as a tower of double covers of `ℙ¹ × ℙ¹` branched on
  6 + 6 fibres, 48 nodes over 12 points, twisted differentials and their integral curves; curves of genus ≤ 1
  contain at least two nodes; a rational curve not exceptional and not in `abcg = 0` has `C·E ≥ 8`.
- Freitag–Salvati Manni: modular description; curves with bijective normalisation have `deg ≤ 176 + 16g`.
- Stoll–Testa: classification for `C·K ≤ 6`; Question 7.5 open. **No source read proves finiteness or a
  classification of all curves of genus ≤ 1 on `Υ`, and none has a symmetric differential regular on `S`.**
- Not found (searches in `NOTES.md`): G4-N in this form (the count 11/108 is known), G4-3's dimension formula,
  G4-4 (c), (d). Not claimed new: all are short consequences of the product structure.
