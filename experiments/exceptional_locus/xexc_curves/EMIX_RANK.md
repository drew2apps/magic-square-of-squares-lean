Written by an AI model, not read by a person.

# The generic rank of E_mix (and of E_c1, E_c2) over the base of X_exc

Sub-agent `curv`, 27 November 2026. Tier D; reviewed by z30 (run 14, `reviews/review_z30.md`): the ranks hold with
gaps (equalities rest on PARI's upper bounds, not certified by a second system); text fixes applied. No count of the census changes. Status words: **proved
here** = an argument written out, with what it rests on; **computed** = output of a script of this folder;
**tested on N cases**; **read** = from a web page opened in this session through a summarising reader.
Scripts: `emix_rank.py`, `specialise.py`, `emix_exc_ranks.py` (outputs `.txt`).

    E_mix:  y² = X (X − 2H⁺)(X − 2H⁻),   H^± = C² ∓ AB = x⁴ ∓ 2x³ + 2x² ± 2x + 1,   x = m/n.

`E_mix` is the Jacobian of each of the four quartics `y² = F_i·F_j`, `i ∈ {0, 8}`, `j ∈ {L, U}`; it is the curve `E0L`
of `G1_FULL_SYSTEM.md` and `FOUR_POINTS.md` (`C: y² = F0·GL`, base point `t = m/n`).

## 1. Result

| field | rank of `E_mix` | status |
|---|---|---|
| ℚ(x) | **1** | `1 ≤ rank ≤ 2` proved here from computations (§3, §4); `= 1` by an injective specialisation (§5), which rests on Gusić–Tadić, arXiv:1211.3851, Theorem 2.2 (read by review z30 through a summarising reader; hypotheses checked) and PARI's upper bounds |
| ℚ(y), `x = (y² − 1)/(2y)` (the base of X_exc) | **3** | `3 ≤ rank ≤ 4` proved here from computations; `= 3` by §5: Gusić–Tadić, arXiv:1211.3851, Theorem 2.2 (read by review z30 through a summarising reader; hypotheses checked) and PARI's upper bounds |
| ℚ̄(x) | between 3 and 5 | `≤ 6` Shioda–Tate; `≤ 5` by comparing discriminants at 5 and 7 (by hand from the printed polynomials); `≥ 3` |
| ℚ̄(y) | between 5 and 9 | `≤ 14` Shioda–Tate; `≤ 9` as above; the sections `t = 0, ∞` over ℚ(√2)(y) were not computed |

| curve | rank over ℚ(x) = rank over ℚ(y) | status |
|---|---|---|
| `E_c1`, `E_c2` (each twice in the Jacobian of the fibre) | **1** | `≥ 1` computed (10 ratios each); `≤ 1` two ways: comparison of discriminants (§4), injective specialisation (§5) |

**Consequence.** With `N` the multiplicity in the Jacobian of the fibre (4 for `E_mix`, 2 for `E_c1` and `E_c2`;
no further copy or quadratic twist occurs among the other 21 quotients, review z30), the generic rank on the
base of X_exc is exactly `N − 1` in each case. A Demjanenko–Manin argument on `E^N` over ℚ needs `rank E(ℚ) ≤ N − 1`.
So at an exceptional ratio where specialisation is injective it applies exactly when the rank does not jump,
i.e. when `E(ℚ) ⊗ ℚ` is spanned by the specialised generic sections. Ranks do jump (exactly certified at 33:56,
55:48, 35:12 for `E_mix`), so this argument can never cover all exceptional ratios: there is no slack.

## 2. Structure (proved here; identities checked in `emix_rank.py` §1, §2)

1. **Fibres over the x-line.** Twelve `I₂` (at the roots of `H⁺`, `H⁻` and at `x = 0, ±1, ∞`); Euler number 24, K3;
   trivial lattice of rank 14; `rank ≤ 6` over ℚ̄(x). (Rule used: for `y² = X(X − Da)(X − Db)`, orders
   `(μ, μ, μ + n)` of `(Da, Db, D(a − b))` give `I_{2n}` for `μ` even and `I*_{2n}` for `μ` odd.)
2. **Descent to `w = x − 1/x`.** `H^± = x²(w² ∓ 2w + 4)`, so `E_mix` is the pull-back of
   `R: y² = X(X − 2(w² − 2w + 4))(X − 2(w² + 2w + 4))`, a **rational** elliptic surface with six `I₂`, of rank
   exactly 2 over ℚ̄(w) (`ρ = 10` for a rational surface). Since `w² + 4 = ((x² + 1)/x)²`,

       E_mix(ℚ(x)) ⊗ ℚ = R(ℚ(w)) ⊗ ℚ  ⊕  R′(ℚ(w)) ⊗ ℚ,   R′ = twist of R by w² + 4

   (`R′`: six `I₂` and two `I₀*`, K3, trivial rank 16, `rank ≤ 4`).
3. **The base of X_exc.** `ℚ(y)/ℚ(x)` is the quadratic extension by `√(x² + 1)`, so

       E_mix(ℚ(y)) ⊗ ℚ = E_mix(ℚ(x)) ⊗ ℚ  ⊕  E″(ℚ(x)) ⊗ ℚ,   E″ = twist of E_mix by x² + 1

   (`E″`: twelve `I₂` and two `I₀*`, Euler number 36, `χ(O) = 3`, `p_g = 2`, trivial rank 22, `rank ≤ 8`). The
   surface over the y-line has 24 `I₂`, Euler number 48, `χ(O) = 4`, `p_g = 3`, trivial rank 26, `rank ≤ 14`; it
   is not K3. `y ↦ (y − 1)/(y + 1)` lifts `x ↦ −1/x` and has order 4, so ℚ(y)/ℚ(w) is cyclic of degree 4 and
   `E″(ℚ(x)) ⊗ ℚ` is a module over ℚ(i): **its rank is even**.
4. **The partner.** `C′² ∓ A′B′ = 4(C² ∓ AB)` at `(m + n, m − n)`: `E_mix` at the partner ratio is the same curve
   over ℚ (an identity, by hand; also tested on 8 ratios). So the two types of exceptional ratio give the same curves `E_mix`; the partner
   exchanges `E_c1` and `E_c2` (tested on 5 ratios, `emix_exc_ranks.py`).
5. **Centre curves.** `E_c1: y² = X(X − 2C(x−1)²)(X − 2C(x+1)²)` and `E_c2: y² = X(X − 16C)(X − 16Cx²)`, `C = x² + 1`,
   are K3 over the x-line (two `I₂`, two `I₄`, two `I₀*`; `rank ≤ 2`), and their twists by `x² + 1` are rational
   elliptic surfaces with trivial lattice of rank 10, hence of rank 0. So `E_c(ℚ(y)) ⊗ ℚ = E_c(ℚ(x)) ⊗ ℚ`.

## 3. Upper bounds from Frobenius (computed; `emix_rank.py` §3)

For a prime `p` at which the bad fibres stay distinct, the sums of the traces `a_v` over `P¹(F_{p^k})` (with
`a_v = ±1` at split/non-split multiplicative fibres and 0 at additive ones) are the traces of Frobenius on the
part `T` of `H²` orthogonal to the trivial lattice; `k ≤ dim(T)/2` and the functional equation give the
characteristic polynomial (the sign is forced when the middle coefficient is not 0; otherwise the Weil bound
selects it). The rank over ℚ(base) is at most the multiplicity of the eigenvalue `p`, the geometric rank at most
the number of eigenvalues `p·(root of unity)`. Rests on: the Lefschetz trace formula; injectivity of the
specialisation of the Néron–Severi group; the correctness of PARI's `ellap` over finite fields.

| surface | `dim T` | primes | result |
|---|---|---|---|
| `R` | 2 | 12 primes, 5 to 43 | Frobenius is `+1` on the Mordell–Weil part at 5 primes and `−1` at 7 (the pattern of ℚ(√6) at these 12 primes): **rank `R(ℚ(w)) = 0`** |
| `R′` | 6 | 5, 7, 11, 13, 17, 19, 23, 47, 71 | `(1−T)²(1+T)²·(quadratic)` at 7 primes, `(1−T)⁴·(quadratic)` at 11, `(1−T)⁴(1+T)²` at 47: rank over ℚ(w) `≤ 2`, geometric `≤ 4` |
| `E″` | 12 | 5, 7 | rank over ℚ(x) `≤ 2`, geometric `≤ 4` |
| `E_c1`, `E_c2` (x-line) | 4 | 9 primes, 5 to 31 | rank over ℚ(x) `≤ 2`, geometric `≤ 2` (the two curves have the same polynomials at all 9 primes) |

So `rank E_mix(ℚ(x)) ≤ 0 + 2` and `rank E_mix(ℚ(y)) ≤ 2 + 2 = 4`.

**Geometric rank of `R′` at most 3 (by hand from the printed polynomials; not in the script).** Over `F_{p²}`
all fibre components are rational and `ρ = 20` at `p = 5` and `p = 7`; by the Artin–Tate formula the discriminant
of the Néron–Severi lattice is `−(4p² − a²)` up to squares, where the quadratic factor is `pT² + aT + p`: `−6`
at `p = 5` (`a = 2`) and `−10` at `p = 7` (`a = 6`). They differ, so `ρ(R′ over ℚ̄) ≤ 19` (van Luijk's argument).
Hence `rank E_mix(ℚ̄(x)) ≤ 5` and `rank E_mix(ℚ̄(y)) ≤ 9`.

**Why the multiplicity 2 for `R′` cannot be lowered by counting.** The root-of-unity eigenvalues are
`{1, 1, −1, −1}` at 5, 7, 13, 17, 19, 23, 71 and `{1, 1, 1, 1}` at 11. This is what one section over ℚ(w) and
three quadratic characters `χ_{−2}, χ_3, χ_{−6}` give (exactly one of the three is `+1` at each of those seven
primes, all three at 11; checked by hand). It is consistent with: geometric rank 3, rank 1 over ℚ(w), two more
sections over two of ℚ(√−2), ℚ(√3), ℚ(√−6), the third character being the determinant of the transcendental
part. Not proved; the comparison of discriminants at `p = 23` and `71` (the primes of the list at which the
Galois orbits of fibre components are those over ℚ) gives the same class and no conclusion (`emix_rank.txt` §5).

**Centre curves: rank `≤ 1` (computed, with the orbit structure by hand).** For `p ≡ 3 (mod 4)` the Frobenius
orbits of fibre components are the Galois orbits over ℚ (the `I₀*` fibres at `x = ±i` are conjugate; the `I₄`
fibres are non-split because `−16` is not a square), and the swapped pairs contribute `2⁶`. If the rank over ℚ(x)
were 2, the classes `p·∏_{u≠1}(1 − u)` would agree up to squares for all such `p` with multiplicity 2; they are
7, 2, 2, 23, 31 at `p = 7, 11, 19, 23, 31`. So the rank is at most 1, for `E_c1` and for `E_c2`.

## 4. Lower bounds: explicit sections (computed; `emix_rank.py` §4)

- **Over ℚ(x).** Each quartic has a ℚ(x)-point on a dihedral graph: `t = x` on `F0·L`, `t = −x` on `F0·U`,
  `t = 1/x` on `F8·L`, `t = −1/x` on `F8·U` (`F0(x, x) = 2x²`, `L(x, x) = 2(x² − 1)²`). With that point `P0` as
  origin, `S_ij = [P0′ − P0]` (`P0′` the conjugate point) is a section. At 10 ratios that are not exceptional the
  four `S_ij` span a group of rank 1 (height pairing; pivots `≥ 1`, rejected pivots `≤ 10⁻³⁷` relative). So
  `rank E_mix(ℚ(x)) ≥ 1`, and the four sections agree up to sign and torsion on these 10 ratios (tested, not
  proved as an identity). By §3, `S` lies in the `R′` part.
- **Over ℚ(y).** The degenerate solutions `t = ±1` give `T_ij(±1) = [P(t = ±1) − P0]` on each quartic. At 10
  exceptional ratios: the `T` alone span rank 2, `S` and `T` together rank 3 (pivots `≥ 0.1`, rejected `≤ 10⁻¹⁸`),
  and the same rank 3 at all 331 exceptional ratios with `p ≤ 40` (`emix_exc_ranks.py`). So
  `rank E_mix(ℚ(y)) ≥ 3`: specialisation is a homomorphism, so independence at one ratio proves independence of
  the sections; the regulators are far from 0, but the computation is in floating point. Exact check (review z30): at 3:4, 5:12 and
  65:72 the 2-descent images of the twelve points with `E[2]` span dimension 5, so the span has rank ≥ 3 without
  floating point.
- **Centre curves.** `F0·F4` and `F8·F4` are squares at `t = ±1` over ℚ(x) (`F0 = C`, `F4 = 4C`), `L·F4` and
  `U·F4` at `t = 0`. The resulting sections span rank 1 at 10 ratios each.
- The sections from `t = 0, ∞` on the mixed quartics need `√(2(x² + 1))`: they live over ℚ(√2)(y), in the other
  twist. Not computed.

## 5. Exact ranks by an injective specialisation (computed; `specialise.py`)

Criterion (Gusić–Tadić, arXiv:1211.3851, Theorem 2.2, as read by review z30 through a summarising reader): for `E`
nonconstant over ℚ(t) with `e_j ∈ ℤ[t]` and `E(t₀)` non-singular, the specialisation at `t₀` is injective if `h(t₀)`
is not a square for every non-constant square-free divisor `h ∈ ℤ[t]` of `(e₁−e₂)(e₁−e₃)`, of `(e₂−e₁)(e₂−e₃)` or of
`(e₃−e₁)(e₃−e₂)`; the test below (on divisors of the full product) is stronger. The script tests more: the values at `t₀` of the irreducible
non-constant factors are independent modulo squares, `−1` and 2 (the content is a power of 2 in all four cases).

| curve | factors | five specialisations meeting the criterion with PARI's upper bound equal to the lower bound |
|---|---|---|
| `E_mix` over ℚ(x) | `x, x ± 1, H^±` | `x = 5/2, 6, 7/3, 7/5, 10/7`: rank `≤ 1` |
| `E_mix` over ℚ(y) | `y, y ± 1, y² ± 2y − 1`, two irreducible octics | `y = 7/6, 10/7, 12, 12/11, 13/10`: rank `≤ 3` |
| `E_c1` over ℚ(x) | `x, x ± 1, x² + 1` | `x = 5/2, 6/5, 7/3, 7/6, 10/7`: rank `≤ 1` |
| `E_c2` over ℚ(x) | `x, x ± 1, x² + 1` | `x = 5/2, 7/3, 7/6, 8/5, 10/3`: rank `≤ 1` |

Given the criterion: **rank `E_mix(ℚ(x)) = 1`, rank `E_mix(ℚ(y)) = 3`, rank `E_c1 = E_c2 = 1`.** The upper bounds
at the specialisations are PARI's (2-descent and Cassels pairing), not certified otherwise. Silverman's specialisation
theorem makes the rank at all but finitely many `y₀` an upper bound, but without an explicit bound on the exceptional
set the 94 ratios of rank 3 are consistent with, not a proof of, rank ≤ 3; the proof is the criterion above.

## 6. Ranks at exceptional ratios (computed; `emix_exc_ranks.py`, PARI `ellrank`)

All 331 ratios `m : n = p² − q² : 2pq` with `p ≤ 40` (`m² + n²` a square). The ratios with `m² + n²` twice a square
are their partners and give the same curve `E_mix` and the same pair `{E_c1, E_c2}` (§2.4), so the table covers
both types.

| `E_mix`: [lower, upper] | ratios |
|---|---|
| [3, 3] | 94 |
| [3, 5] | 52 |
| [4, 4] | 138 |
| [4, 6] | 8 |
| [5, 5] | 34 |
| [6, 6] | 5 |

- Minimum observed rank: **3**, at every ratio at least 3 (the generic points span rank 3 at 331 of 331).
- Rank `≤ 3` (so exactly 3): **94 of 331** by PARI's upper bounds (not certified by a second system); 52 more are 3 or 5 (root number −1 at all 52;
  the root number equals `(−1)^lower` at 331 of 331); rank `≥ 4`: 185 of 331. Root number −1 at 180, +1 at 151.
- `E_c1`: [1,1] 138, [1,3] 3, [2,2] 156, [3,3] 34. `E_c2`: [0,2] 33, [1,1] 142, [1,3] 3, [2,2] 122, [3,3] 30,
  [4,4] 1 (no points were supplied for the centre curves, so a lower bound 0 only means that PARI found none;
  the generic section gives 1).
- `E_c1` or `E_c2` of rank `≤ 1`: 217 of 331. `E_mix` of rank `≤ 3` while both centre curves have upper bound
  `≥ 2`: **31 of 331**. At least one of the three conditions, by PARI's upper bounds: 248 of 331; of the other 83, 40 undetermined and 43 surely not (by PARI's lower bounds; review z30).

## 7. What a Demjanenko–Manin statement on `E_mix⁴` can and cannot give

**Theorems (read; numbers as returned by the reader).**

- Demjanenko–Manin, as recalled in the introduction of Checcoli–Veneziano–Viada (arXiv:1602.04097): a curve
  over a number field `k` with `m` morphisms to an abelian variety `A`, independent modulo constants, and
  `m > rank A(k)`, has finitely many `k`-points, effectively; the method gives no explicit dependence of the
  heights on the curve.
- Checcoli–Veneziano–Viada, Theorem 1.2: `E` without complex multiplication, `C` irreducible of genus `≥ 2` in
  `E^N`; an explicit bound for the height of the points of `C` of **rank at most one**. This is the statement
  the repository uses as [CVV] in `LAST_PAIR.md` (Lemma 5) for curves of rank 1. It does not apply to rank 3.
- Viada, "An explicit Manin–Dem'janenko theorem in elliptic curves" (arXiv:1609.04615), Theorem 1.3 and
  Corollary 1.4: `C` of genus `≥ 2` in `E^N`, any `E`; for `C` transverse, an explicit height bound for the
  points of rank `r < N`; in particular for all `k`-rational points when the `End(E)`-rank of `E(k)` is `r < N`.
  The constant contains `c₁(N, r) = (2^{8N²}·3^{2N²}·N^{9N²})^{1/(N − r)}`.
- Veneziano–Viada (arXiv:2006.02538; Pacific J. Math. 315 (2021) by its DOI), Theorem 1.2 and Corollary 1.3:
  `C` transverse in `E^N`, with or without complex multiplication: `ĥ(P) ≤ D₄(N)·h₂(C)(deg C)^{N−1} +
  D₅(N, E)(deg C)^N + D₆(N, E)` for the points of rank `≤ N − 1`, hence for all `k`-points if `rank E(k) < N`.

**The theorem one would use** for `E_mix⁴`: Viada's Corollary 1.4 or Veneziano–Viada's Corollary 1.3 with
`N = 4`, `k = ℚ`, `rank E_mix(ℚ) ≤ 3`. Hypotheses to check: (a) transversality: the image of the fibre under the
four maps is in no translate of a proper algebraic subgroup; this holds because the four maps pull the invariant
differential back into four different character eigenspaces of the `(Z/2)^5`-cover, so no non-trivial integer
combination is constant (proved here, one line; for ratios where `E_mix` has no complex multiplication, i.e.
all but finitely many since `j` is not constant); (b) the rank, ratio by ratio.

**What it could give.**

1. At an exceptional ratio where `rank E_mix(ℚ) = 3` (94 of 331 by PARI's upper bounds, up to 146): effective finiteness of
   the rational points of the fibre, with an explicit height bound. Together with the centre curves (rank 1,
   `N = 2`, where [CVV] applies and the constants are small) this covers at least 248 of the 331 ratios (by PARI's
   upper bounds) and at most 288 (by its lower bounds); `E_mix` adds 31 ratios to the 217 of the centre curves.
2. This is what `FOUR_POINTS.md` already does by an elementary explicit form of the same argument
   (Proposition 3: rank at most 3 on `E0L = E_mix`, four points `Q₁, …, Q₄`); `dm4.py` has closed nine
   non-exceptional ratios with it. **Nothing here should duplicate it.** What this note adds is the reason why,
   at exceptional ratios, only its rank-3 case can ever apply: the generic rank is 3, so Proposition 2 (rank at
   most 2) is excluded for all but finitely many exceptional ratios (0 of 331 here), and Proposition 3 applies
   exactly when `E_mix(ℚ) ⊗ ℚ` is spanned by `S` and the `T(±1)`.

**What it cannot give.**

1. A uniform statement. The hypothesis fails at 185 of 331 ratios (rank `≥ 4`), and nothing bounds the rank of
   `E_mix` in the family; the proportion with rank exactly 3 is expected to tend to 1/2 (root number), not 1.
2. A statement at the ratios of rank `≥ 4`: the curve occurs only four times.
3. Small bounds from the published theorems: with `N = 4`, `r = 3`, Viada's `c₁ = 2^{416}·3^{32}` (about `10^{140}`)
   before the factors depending on the curve, against a height bound of about `6·10⁹` in Lemma 5 of `LAST_PAIR.md` (rank 1).
   A Mordell–Weil sieve on a lattice of rank 3 up to such a bound was not attempted; the elementary bound of
   `FOUR_POINTS.md` is the practical route.
4. Anything about extra points of `E_mix` itself: when the rank is 3 the argument uses the relation among the
   four images, not a list of points.

The same reading for the centre curves: generic rank 1 with `N = 2`, so the rank-1 method (already in the
repository for other curves of multiplicity 2) applies at 138 (`E_c1`) and 142 (`E_c2`) of 331 ratios by PARI's
upper bounds, and never with slack over ℚ (over ℚ(√−2), `E_c1` is 2-isogenous to the twist of `E_c2` by −2, so the
two curves form one class of multiplicity 4 with generic rank 2; the condition it gives,
`rank E_c1(ℚ) + rank E_c2(ℚ) ≤ 3`, covers no ratio that the separate conditions miss; review z30). Whether `E_c1`, `E_c2` are among the curves already used in Result 4 of
`G1_FULL_SYSTEM.md` (`E04`, `D1`) was not checked.

## 8. Not done

- A proof of `rank R′(ℚ(w)) = 1` that does not use the specialisation criterion (the decomposition of `R′` under
  `w ↦ −w`, `w ↦ 4/w` would do it by counting on four smaller pieces); the two expected sections of `R′` over
  quadratic fields; the sections over ℚ(√2)(y); the exact geometric ranks; height pairing matrices as exact
  rational numbers (only numerical ranks at specialisations); the Mordell–Weil lattices.
- Reading the Gusić–Tadić theorem itself; reading Viada's and Veneziano–Viada's hypotheses beyond the
  introduction (in particular the exact definition of transversality and the constants).
- Certification of PARI's rank bounds by a second system. Ranks at the 52 + 8 undetermined ratios.
- Cross-reference with the repository's state of the 306 exceptional ratios with `m ≤ 1000` (which of them are
  already closed by other curves); the sample here is `p ≤ 40`, a different range.
- `E_a` and the genus-2 factors.
