Written with Claude (an AI model) for this project (integrator's note by PACKW, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_pi1: integrator's note

**Source.** `rev_pi1/rev_pi1.md` (sha256 `98fd8f65aea4ba5d9208615837fca36b8c6feb89a013c42bdf4059f374647c24`, 39927 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** Part 1: the finiteness claim of the cover tower (the orbifold group of order `2^15`). Part 2 and the extension: the two diagonal classes, their local test, laws at single primes, the census lists (E1), REV_CORE's exhibits (E2), seven squares (E4), the split for `k = 4097` (E5).

**Applied, and where.** The definition of `rho_1`, `rho_2` and the local test: `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §4. E1 (the rho test and the joint test exclude every fibre of the three lists): §1, step 3, as a second certificate. E5 (the mixed split of `k = 4097` not run): §3, "What it does not show".

**Not applied, and why.** Part 1 gets no row: the group of order `2^15` is already in this repository (release 0.8.5, row R-085-MS of `docs/RESULTS_INDEX.md`) and in C. D. Long's notes (commit 1699c2ee). E2 to E4 (no fixed finite set of primes is a law; seven squares) are not about these censuses and are not used here.

**Programs.** `reviews/checks/rev_pi1/`: `newtest.py` (the class test with the diagonal classes; sympy, numpy), `census2.py` (E1), `control_trivial.py` (its control at trivial points), `tc.c` (its Todd-Coxeter enumeration of Part 1). Paths replaced; `census2.py` and `control_trivial.py` import `newtest.py` from their own folder.

---

<!-- report: rev_pi1.md -->

Written with Claude (an AI model)

# REV_PI1: hostile review of the BRIDGE_SURF finiteness claim, and the class invariants the program has not used

Run 2026-12-24, 07:25 to 08:10 UTC; extension 08:15 to 08:45 UTC. One agent; nobody has reviewed this file. Every computed statement is tier D.
"Computed" = one implementation of mine unless a second is named. Nothing was pushed, published or sent.
I did not run or read the code of BRIDGE_SURF; I read its bottom line (the claim) and the definitions in the master file.

## BOTTOM LINE OF THE EXTENSION (conductor's request of 08:15 UTC; items filled in as they finish; tier D, one agent, unreviewed)
**E1 (item 1). No fibre on any of the three lists survives; the joint test needs smaller primes than either test alone.**
`e = 1`, primes 3, 5, 7, … in order (`census2.py`; A = the program's fine-class test, B = diagonal classes only, J = joint on `(d3, d4, rho_1, rho_2)`):

| list | fibres | A: excluded; last prime max / median; candidates | B | J |
|---|---|---|---|---|
| `r ≤ 3·10^6` | 784 | 784; 233 / 61; 145,414 | 784; 233 / 41; 9,873 | **784**; 103 / 41; 1,460,979 |
| `3·10^6 < r ≤ 10^7` | 8,150 | 8,150; 257 / 61; 2,120,846 | 8,150; 313 / 41; 116,627 | **8,150**; 109 / 41; 24,441,979 |
| batch A, `10^7 < r ≤ 1.52·10^7` | 11,583 | 11,583; 241 / 61; 3,276,537 | 11,583; 313 / 41; 172,200 | **11,583**; 137 / 41; 45,272,498 |

  My candidate count for A on the first two lists is 2,266,260, the number in the master file's B8 (exact agreement). J ends before A on
  626 / 6,550 / 9,283 fibres and before B on 357 / 3,581 / 5,150. J's last prime is 17 on 182 / 2,052 / 2,889 fibres.
**E2 (item 2). REV_CORE's exhibits do NOT pass with `(rho_1, rho_2) = (1, 1)`; a modified exhibit does, so "no fixed finite set of
primes gives a law" survives the two new characters.** `τ = 12 P1 + i` fails the six trivial classes `(1,1,1,1; 1,1)` first at `l = 67`,
`16 P1 + i` and `4P + i` at `l = 19`: primes `≡ 3 (mod 4)`, which those fibres were not built for (9, 12 and 20 such primes below
20,000 resp. 3,000), and at primes `≡ 1 (mod 8)` above 10^4 where the program's test passes. At the primes of the product they do
pass with trivial classes, as you expected. Other `rho` cannot be decided (they need prime factors of `N(τ)`, which has 400 to 4,270
digits). The modified fibre `τ = 4·(product of ALL odd primes below L) + i` passes the six trivial classes at every odd prime below
`L` (computed for `L = 10^3`: first failure 1009; `L = 10^4`: first failure 10273).
**E3 (item 3). "Forced by smallness", as expected; no pattern in `l`, no contradiction.** `(rho_1/l)` is forced with one value for all generic
`τ` only at `l = 17`. Below 200 the product `(rho_1 rho_2/l)` is forced on a large but falling share of the classes of `τ` at
`l ≡ 1 (mod 8)` and `l ≡ 15 (mod 16)`, and on none at `l ≡ 7 (mod 16)`; the sign depends on `τ`. A structural reason why nothing
exact can come from covers restricted to a fibre: the image of π_1 of a fibre in Γ′ is all of Γ′ (hand argument, section E3).
**E4 (item 4). The two seven-square fibres pass every odd prime below 20,000 (combined `l ≡ 3 mod 8` condition included). They lie on
the UNTWISTED Z_7** (all five classes trivial: `k_row = k_col = d1 = d2 = rho_1 = 1`), the twist that contains the all-equal square and
the mirror points `(1, ω²)`. So on these fibres A+ is not closable by class tests; it needs descent or search already at `r < 400`
(the 2-adic class condition on `rho_1 mod 8` is empty, checked). Count: 2 such fibres with `r < 400`, and 4 more with `400 ≤ r < 640` (`425 + 366i`, `494 + 205i`, `509 + 220i`, `604 + 155i`; primes below 8,000): 6 among the 82,846 fibres with `r < 640`.
**E5 (item 5). Fixing the split cannot kill a class `k` at the level of the surface, and does not:** the split only relabels the fine
classes (`d_j → k_row·d_j`, `rho_i → k_row·rho_i`); computed counts of points mod `l` with the split fixed equal 4 × the counts without
(all 12 listed `k`, both splits of 4097, `l ≡ 1 mod 4` below 200: 271 cases). For prime `k` there is one split up to the symmetries. Among the 12 listed `k` only
`4097 = 17·241` has a second, "mixed" split (`k_row ∈ {17, 241}`); a fibre test with classes for it was not run.

## BOTTOM LINE

**Part 2 first, because it is positive (tier D, one agent, unreviewed; the thing most worth a second implementation).**
The class program has used six of the eight node classes of W. **Two are unused: the classes at the two diagonal triple
points** `T_a = (F2, c0, F1)` and `T_b = (F4, c0, F3)`, the two 3-term progressions of squares through the centre and two
opposite corners. With `M = sqrt(c0) = N(τ)N(σ)` and `r_j = sqrt(F_j) > 0`:

    rho_1 = core( M + (r1 − r2)/2 ),   rho_2 = core( M + (r3 − r4)/2 )
    (if (r1 − r2)/2 is odd use (r1 + r2)/2; same for rho_2).  Equivalently rho_1 = core gcd(r1, r2), rho_2 = core gcd(r3, r4).

- They are positive squarefree integers, coprime to each other and to `e·f`; all their primes divide `M`. On a fibre `F_τ`:
  `rho_1` divides (primes `≡ 1 mod 8` of `N(τ)`) × (primes `≡ 1 mod 4` whose square divides `r s (r − s)(r + s)`);
  `rho_2` divides (primes of `N(τ)`) × (primes `≡ 1 mod 8` whose square divides `a` or `b`). So a fibre has few candidates:
  116,627 on the 8,150 census fibres, against 2,120,846 pairs `(d3, d4)`.
- **Explicit local test** (reduction of an exact integer identity; valid at every odd prime `l ∤ rho`; any choice of the square
  roots mod `l`; a vanishing argument means "no condition"):
  `l ≡ ±1 (mod 8)`:  `( M + (r1 − r2)/2 / l ) = (rho_1 / l)`  and  `( M + (r3 − r4)/2 / l ) = (rho_2 / l)`;
  `l ≡ 3 (mod 8)`:  `( (r1 + Im Z1)(r2 + Im Z2)(M + (r1 − r2)/2) / l ) = (d1 d2 rho_1 / l)·(−1)^[d1 ≢ d2 mod 4]`, same with (3, 4, rho_2);
  `l ≡ 5 (mod 8)`: nothing new. (The census and the joint fine-class test of the master file use only `l ≡ 1 mod 4`.)
- **Values are not forced into {1, 2}.** At the trivial point `(τ, 1)` the classes are `(d; rho) = (core|a|, core|b|, 1, 1; 1, core N(τ))`
  (315 fibres, 0 violations); at the mirror point `(1, σ)` they are `(1, 1, core|A|, core|B|; core N(σ), 1)` (315 points, 0 violations).
- **As a filter on its own it excludes `e = 1` on all 8,150 staged census survivors** (`3·10^6 < r ≤ 10^7`), using only `e = 1` and
  `(rho_1, rho_2)`, never `(d3, d4)`: last prime needed ≤ 313, median 41. On the same fibres my own implementation of the program's
  joint fine-class test also excludes all 8,150 (last prime ≤ 257, median 61; agrees with B8), and the test with no class at all
  excludes none. So the two class tests are independent certificates for closing statement E on this band, and a joint test on
  `(d3, d4, rho_1, rho_2)` is at least as strong as either.
- **New single-prime laws** (section 2.5). If `e = 1` and `17 ∤ N(τ)·a·b·s1·s2` then `(rho_1/17) = −1` and `(rho_2/17) = +1` (computed
  table, all 8 classes of `τ`). In particular `rho_1 ≠ 1`: `N(τ)` has a prime factor `≡ 1 (mod 8)`, or `r s (r² − s²)` is divisible by the
  square of a prime `≡ 1 (mod 4)`. This law alone excludes 1,106 of the 3,678 census fibres that are generic at 17.
  At every prime `q ≡ 1 (mod 8)` of `N(σ)` (hand derivation; 4,416 + 1,212 numerical cases, 0 violations):
  `(rho_1 rho_2 / q) = (−1)^((q−1)/8) · ( Im(τ⁸)/2 / q )_4`, together with `(s1 s2 / q) = (a b / q) = +1`.
- What this does **not** do: it proves nothing about `r(τ) > 10^7` (A5 stays an assumption). It is a second filter and a source of
  laws. No point with `e = 1` exists to test the filter on; its positive controls are the trivial points on both sides.

**Part 1: the claim HOLDS** (own derivation, own code, nothing reused).
- |Γ| = **1024 = 2^10 (SEVEN)** and **32768 = 2^15 (NINE)**: Zariski–van Kampen presentation written by me (`pres.py`), coset
  enumeration by a Todd–Coxeter written by me in C (`tc.c`), two generic real projections × two presentations each (8 runs).
- Γ^ab = (Z/2)^6 resp. (Z/2)^8. Γ′ = Z(Γ) = **(Z/2)^4 resp. (Z/2)^7**; Γ has class 2 and exponent 4. Γ′ is generated by the
  node loops `z_Q` (one central involution per triple point) with the single relation `∏_Q z_Q = 1`. So the node covers are
  exactly the subsets of even size of the triple points (5 for SEVEN, 8 for NINE): the conductor's guess is right.
- Local groups inject: order 16, non-abelian, centre of order 4 at every triple point; (Z/2)² at every double point; Z/2 on
  every line. So the universal cover is a smooth simply connected surface; Z_7 → X has degree 16 and Z_9 → W degree 128,
  ramified exactly at the nodes; there is no further cover. Chern numbers recomputed: Z_7 `K² = 256, e = 320, χ = 48`;
  Z_9 `K² = 73728, e = 49152, χ = 10240`; `q = 0`.
- Controls on my presentation code: 5 lines in general position give 2^4; the complete quadrilateral gives the classical
  answer (Γ does not close; the metabelian quotient has order 1024 = 2^5·2^5, as the Kummer surface predicts).
- Arithmetic check: eight explicit linear forms over ℚ with even divisor, independent modulo squares over F_97, F_193, F_241
  (2^7 classes on W, 2^4 on X, matching the group orders). This is a lower bound by functions; the upper bound is the group.

**Part 2, the rest.**
- (a) Seven functions over ℚ: `f_Q = h_Q · h_{T_row} / M²` for the seven triple points `Q ≠ T_row`, where for the progression
  `(l−, l0, l+)` at `Q`: `h_Q = 2 x_0 + x_+ − x_−`, and `h_Q · (2 x_0 − x_+ + x_−) = (x_+ + x_−)²` on W. `sqrt(f_Q)` is ramified exactly at the
  nodes over `Q` and over `T_row`. All classes are defined over ℚ. Over ℚ(i), `h_Q ~ x_+ + i x_−` up to constants (the conductor's
  forms); changing the signs of the roots twists `h_Q` by −1 and by 2, which is where ℚ(ζ_8) enters.
- (b) Dictionary: class at `Q_j` = `d_j` (j = 1..4); (class at `T_row`)·(class at `T_col`) = `k`; classes at `T_a`, `T_b` = `rho_1`, `rho_2`.
  In class 1 with `T = τ²`, `S = σ²` the classes at `T_row`, `T_col` are trivial. For `k > 1` the program's data fix the twist of
  Z_9 only up to the split `k = k_row·k_col` (which primes of `k` have `S` aligned with `T`, which conjugate): a third piece of
  unused class data, the "rational factor" in the master file's description of `W_k`. Hand reasoning only, not explored.
- (d) SEVEN (centre, four edges, `F1`, `F2`): triple points `T_row, T_col, Q1, Q2, T_a`; four characters `k`, `d1`, `d2`, `rho_1`.
  The program used `k`, `d1`, `d2`; **`rho_1` is unused** there too. On the 32,335 normalized `τ` with `r < 400`: `e = 1` passes
  every local test without `rho_1` on 63 fibres, and with `rho_1` on 2 (`296 + 215i`, `374 + 5i`, both with `rho_1 = 1`; section 2.7).
- The conductor's sketch (message received about 07:36 UTC): right in all four points; one correction in section 2.8.

## 1. Part 1 in detail

### 1.1 The presentation (my derivation; method: Zariski–van Kampen braid monodromy for a real arrangement)
Apply a random integer projective transformation so that the line at infinity is generic (not in the arrangement, through no
vertex), no line is vertical and no two vertices share an abscissa. Fibre `x = const`: punctures on the real `y`-axis,
base point far below, generator `e_p` = straight tail from below to the puncture at position `p` (positions by increasing `y`),
small counter-clockwise circle, back. Base path: along the real `x`-axis, passing each vertex abscissa on a small semicircle in
the lower half plane; then the `k` punctures of a vertex make a rigid counter-clockwise half turn. For one counter-clockwise
swap of adjacent positions `(i, i+1)` the pulled-back words change by `w′[i+1] = w[i]`, `w′[i] = w[i]⁻¹ w[i+1] w[i]` (derived by
pushing the two tails; the big loop `w[i+1]·w[i]` is preserved). At a vertex with words `a_1..a_k` the full twist is conjugation
by `d = a_k⋯a_1`, so the relations are `[d, a_j] = 1`; then the half twist is applied as a positive word in the swaps. The
projective relation is `w[n]⋯w[1] = 1` at the base fibre. For Γ add `g² = 1` for every generator.
Checks on the presentation of π_1(P² − A): relator exponent matrix of rank 1 with invariant factors 1, so the abelianisation
is Z^(n−1) (ranks 6 and 8); the local relations are by construction "product of the meridians central"; the vertex lists are
the stated 5 triple + 6 double (SEVEN) and 8 + 12 (NINE), with the stated triples. Two forms: "long words" on `n` generators
(relator length ≤ 32) and "Wirtinger" with one new generator per conjugated segment (23 resp. 37 generators, length ≤ 9).

### 1.2 Orders (`tc.c`: HLT Todd–Coxeter over the trivial subgroup, involutive generators; tested on S3, B3, S5, H4: 6, 48, 120, 14400)

| arrangement | projection | presentation | order | cosets defined |
|---|---|---|---|---|
| SEVEN | 1 | long / Wirtinger | 1024 / 1024 | 6,949 / 9,047 |
| SEVEN | 2 | long / Wirtinger | 1024 / 1024 | 7,821 / 9,260 |
| NINE | 1 | long / Wirtinger | 32768 / 32768 | 380,534 / 530,803 |
| NINE | 2 | long / Wirtinger | 32768 / 32768 | 385,048 / 517,359 |
| 5 general lines (control) | 1 / 2 | long / Wirtinger | 16 / 16 | 34 / 50 |
| complete quadrilateral (control) | 1, 2 | long | no closure at 3,000,000 cosets; with second commutators added: 1024, 1024 | |

Projection matrices: seeds 1, 2 of `pres.py` (`[[−5,9,−7],[−1,−6,6],[5,6,3]]`, `[[−8,−7,−7],[2,−4,0],[−1,−3,−8]]`).
After the enumeration `analyse.py` re-verifies every relator on every coset and that the action is free.
(The quadrilateral control adds the relators `[[g_i,g_j], [g_k,g_l]^u]`, `|u| ≤ 2`; the same relators on NINE overflow the table,
which is an artefact of the enumeration strategy and says nothing about NINE.)

### 1.3 Structure (`analyse.py`, from the coset table = regular representation; identical output for both projections)
- Γ′ = kernel of Γ → (Z/2)^(n−1): order 16 (SEVEN), 128 (NINE); abelian of exponent 2.
- Centre: order 16 resp. 128, equal to Γ′. Exponent of Γ: 4.
- Node loop at a triple point with local words `a_1, a_2, a_3`: `z = (a_3 a_2 a_1)²`. All are non-trivial, central, in Γ′; they span
  Γ′; the only product of distinct node loops equal to 1 is the product of all of them (5 resp. 8).
  Hence Hom(Γ′, Z/2) = {subsets of even size of the triple points}: a double cover of the Kummer surface ramified only at
  nodes is ramified over the nodes above an even number of triple points, and every such choice occurs exactly once.
- Local groups: order 16, non-abelian, centre of order 4 (the group ⟨a, b, c | a², b², c², abc central⟩) at all 5 resp. 8
  triple points; order 4 at all 6 resp. 12 double points; meridians of order exactly 2. The local orbifold groups have these
  same orders, so they inject and the universal cover is smooth. Γ′ meets a local group only in ⟨z⟩ at triple points, so
  Z → (Kummer surface) is étale off the nodes and is the smooth double cover of each node.

### 1.4 Chern numbers (`chern.py`, incidences recomputed from the equations)
SEVEN: `c1² = 1/4`, `e_orb = 5/16`; × 1024: `K² = 256`, `e = 320`, `χ = 48`. NINE: `c1² = 9/4`, `e_orb = 3/2`; × 32768: `K² = 73728`,
`e = 49152`, `χ = 10240`. (Side check: the resolution of W gets `K² = 576`, `e = 768`, `χ = 112`, the values quoted in bridge_surf.md.)

### 1.5 Arithmetic check (`forms.py`)
`h_Q h′_Q − (x_+ + x_−)² = 2(2x_0² − x_−² − x_+²)`, zero on W. The divisor of `h_Q` is twice the curve `{x_0 = x_− = −x_+}` over the
line where the progression at `Q` is constant; at a node over `Q` this curve is a ruling of the cone (not Cartier), at nodes over
the other triple points of that line `h_Q` is a unit times the square of a local function (hand computation). Sampling points
of the affine cone over F_p with random signs of the roots: the vectors `(χ(h_Q))_Q` have differences of full rank 8 (NINE)
and 5 (SEVEN) for p = 97, 193, 241, so no product of a non-empty set of the `h_Q` is a constant times a square.
Not done: an upper bound for the number of node covers that is independent of the group computation.

## 2. Part 2 in detail

### 2.1 The eight triple points in the master file's model (`model.py`)
With `c = c0 = N(T)N(S)`, `a = n1`, `b = n2`: `Q1..Q4` are the progressions (far edge, corner `F_j`, far edge);
`T_row`, `T_col` are the progressions through the centre and two opposite edges (`β = T·S` and `T·conj(S)`); `T_a = (F2, c0, F1)`,
`T_b = (F4, c0, F3)`. Checked on 20,000 random cases: the two edge roots at `Q_j` are `|Re Z_j ± Im Z_j|`, so the form
`x_+ + i x_−` at `Q_j` is `(1 + i) Z_j` up to a unit and conjugation, and `h_{Q_j} = 2(r_j + Im Z_j)` up to the sign choices. Since
`Z_j = ± d_j m² γ²`, `r_j + Im Z_j = d_j·(square)`: **the class at `Q_j` is `d_j`**.

### 2.2 Three squares in progression (the lemma behind every class)
If `x_−² + x_+² = 2 x_0²` in positive odd integers, put `p = (x_+ + x_−)/2`, `q = (x_+ − x_−)/2`, `g = gcd(x_−, x_0, x_+)`. Then
`p² + q² = x_0²`, exactly one of `p, q` is even, and `x_0 ± (even one) = g·(square)`, `x_0 ± (odd one) = 2g·(square)`,
`−x_0 + (…) = −g·(square)` resp. `−2g·(square)`. So the class at a triple point is `core(g)`: **the product of the primes (to odd
order) at which the point reduces to a node over that triple point.** This is why the classes are not confined to bad primes:
Z_9 → W is ramified at the nodes, and a rational point may pass through a node modulo any prime `≡ 1 (mod 4)`.

### 2.3 The two unused classes and their test (`newtest.py`)
`rho_1 = core gcd(r1, r2)`, `rho_2 = core gcd(r3, r4)`. Candidates on a fibre (prose, mine): a prime `l | gcd(r1, r2)` has
`l² | c0` and `l² | n1 = 2 s1 s2 A B`. If `l | N(τ)` then `l ∤ s1 s2` (T primitive), so `l² | A·B`; `A = (u + v)² − 2v²` forces
`l ≡ ±1 (8)`, and `l ≡ 1 (4)`, so `l ≡ 1 (8)`. If `l | N(σ)` then `l ∤ A B`, so `l² | s1 s2 = 2 r s (r − s)(r + s)`. Both at once is
impossible. For `rho_2` use `n2 = 2 t1 t2 a b`: `l | N(τ)` gives `l² | t1 t2` (no further restriction); `l | N(σ)` gives `l² | a b`, `l ≡ 1 (8)`.
Sign independence: changing the signs of both roots keeps the class of `M + (r1 − r2)/2`; changing one multiplies it by 2
(`2(M − p)(M + q) = (M − p + q)²`); changing the sign of `r_j` multiplies the class of `r_j + Im Z_j` by −1; `M` is known mod `l`.
Hence the table of the bottom line. The factor `(−1)^[d1 ≢ d2 mod 4]` comes from `r_j ≡ d_j (mod 4)` (normal form), which decides
which of `p, q` is even. For each choice of signs the argument is an exact integer of class `±d_j`, `rho` or `2·rho`, so any choice
with non-zero arguments may be used. The code asserts the sign independences on every call (no assertion failed in any run).

### 2.4 Controls
- Trivial points `(τ, 1)`, all 315 normalized `τ` with `r < 40`, all odd primes below 400: predicted class
  `(core|a|, core|b|, 1, 1; 1, core N(τ))` compatible everywhere, 0 failures (`control_trivial.py`).
- **The conductor's question (2).** On these fibres, with the true fine class fixed and `σ` free mod `l`: of the 1,436 candidates
  `(rho_1, rho_2)`, exactly 315 survive the primes below 400, one per fibre, the true one. So the program's degenerate class
  of a fibre is a union of several twists of Z_9 (4.6 on average here), **exactly one of which contains the trivial point; the
  others are locally empty** (on this sample). Extension, larger sample (`ext_logs/control_trivial_r70.log`): all 978 normalized `τ` with
  `r < 70`, 5,011 candidates, primes below 400: 0 failures of the predicted class, and on every fibre only the true `rho` survives.
- Mirror points `(1, σ)` (these have `e = 1`): class `(1, 1, core|A|, core|B|; core N(σ), 1)`, 315 points, 0 failures (`control_mirror.py`).
- The master file's table at `l = 29` on `τ3`: reproduced (two admissible `σ`, classes `(−,+)` and `(+,−)`, 27 pairs).
- Census consistency: all 8,150 fibres have an `e = 1`-admissible `σ` at every `l ≡ 1 (4)` reached, in my code, as the census says.

### 2.5 Laws at single primes
`laws.py`: for each generic class of `τ` mod `l` (`l ∤ N(τ) a b s1 s2`), the set of `(χ(rho_1), χ(rho_2))` realised by an `e = 1`-admissible `σ`.

| l | generic classes of τ | realised (χ rho_1, χ rho_2) |
|---|---|---|
| 17 | 8 | all 8: only (−, +) |
| 41 | 32 | 16: only (−, +); 16: only (+, +) |
| 73 | 64 | 24: (+,+); 24: (−,+); 8: (+,±); 8: (±,+) |
| 23 | 16 | 8: (+,±); 8: (±,+) |
| 31 | 24 | 16: (−,+) or (+,−); 8: only (+,+) |
| 47 | 40 | 16: (−,+) or (+,−); 16: only (+,+); 8: three patterns |
| 71 | 64 | 32: (±,+); 32: (+,±) |
| 11, 19, 43 (≡ 3 mod 8) | 8, 16, 40 | χ(rho_1) unrestricted |

On the census list: 3,678 of the 8,150 fibres are generic at 17, and on 1,106 of them every prime allowed in `rho_1` is a
residue mod 17, so the law at 17 excludes them with no other prime (`law17.py`).
At a prime of `N(σ)` the law is explicit (`iso_law.py`; hand derivation: `F1 ≡ 4 s1 s2 t1²`, `F3 ≡ 2 ε ι a b t1²` with `t2 ≡ ε ι t1`, `ι² = −1`):
for a prime `q ≡ 1 (8)`, `q | N(σ)`, `q ∤ N(τ) a b s1 s2 rho_1 rho_2`: `(s1 s2/q) = (a b/q) = 1` and
`(rho_1 rho_2/q) = (2 ε ι s1 s2 a b / q)_4 = (−1)^((q−1)/8)·(Im(τ⁸)/2 / q)_4`, where `(x/q)_4 = (sqrt(x)/q)`
(first equality: 4,416 cases with `q < 700`, 0 violations; second: 1,212 cases, 0 violations). By the swap the same holds at
the primes of `N(τ)` with `σ` in place of `τ`.
**The conductor's question (3).** The conditions are not only at the primes of `M`: they sit at every `l ≡ ±1, 3 (mod 8)`. At the
primes of `M` they become the quartic law above (primes `≡ 1 mod 8`), complementary to the known laws at primes `≡ 5 (mod 8)`,
where the diagonal classes carry no condition. For `e = 1` on a fibre with `s ≠ 0` they do add something: section 2.6.

### 2.6 The census experiment (`census.py`, one line per fibre in `census_logs/`)
Input: the staged list of 8,150 normalized `τ` with `3·10^6 < r ≤ 10^7` passing `Ge1_l` for the 80 primes `l ≡ 1 (4)` below 1000.
Per fibre, primes 3, 5, 7, … in order, stopping when both class tests have excluded it.

| test | uses | candidates | fibres excluded | last prime needed (max / median) |
|---|---|---|---|---|
| baseline: some `σ` mod `l` with `F1..F4` squares (and `Z1, Z2` squares if `l ≡ 1 (4)`) | no class | – | 0 of 8,150 up to the stop; 0 of 346 with all 167 odd primes < 1000 | – |
| A: the program's joint fine-class test, `l ≡ 1 (4)` | `(d3, d4)` | 2,120,846 | **8,150** | 257 / 61 |
| B: diagonal classes only, `l ≡ ±1, 3 (8)` | `(rho_1, rho_2)` | 116,627 | **8,150** | 313 / 41 |

B ended at a smaller prime than A on 5,183 fibres, A before B on 1,770. B's last prime is 17 on 1,849 fibres and 41 on 2,443.
The three fibres with the largest last prime for B: `9466080 + 5056843i` (313), `4604110 + 298597i` (281), `8309795 + 4974174i` (281).
The 784 census fibres with `r ≤ 3·10^6` are not staged here and were not run.

### 2.7 SEVEN, and unselected small fibres (`small.py`, `seven_two.py`)
All 32,335 normalized `τ` with `r < 400`, primes 3..600.
- NINE, `e = 1`: the baseline at `l ≡ 1 (4)` already excludes every fibre, so small fibres say nothing about the class tests.
- SEVEN (`F1`, `F2` squares, `F3`, `F4` not required), `e = 1`: the classes `k = 1`, `d1 = d2 = 1` leave no further class in the program's
  list, so its local test is the baseline; **63 fibres pass it** at every odd prime below 600. With `rho_1` (69,855 candidates):
  **2 fibres remain**, `τ = 296 + 215i` (`N = 17·7873`; candidates 1, 17, 7873, 133841) and `τ = 374 + 5i` (`N = 139901`, prime, `≡ 5 mod 8`;
  candidate 1), both with `rho_1 = 1` only. Both still pass at every prime below 6000, and a direct search `|u|, |v| < 3000` finds no
  `σ` with `F1`, `F2` squares other than the trivial `σ = 1` (which is in another class). So these two twists look locally
  soluble and need a global argument.

### 2.8 The conductor's sketch, point by point
(1) Right. The forms `λ = x_+ + i x_−` (norm `2 x_0²`) and `sqrt2·x_0 + x_+` are, up to constants in ℚ(ζ_8) and squares, my `h_Q`:
`2(x_+ + i x_−)(sqrt2 x_0 + x_+) = (x_+ + i x_− + sqrt2 x_0)²`, and `(1 + i)(x_+ + i x_−)` has norm `4 x_0²` and descends to `h_Q` (hand algebra).
The count 2^7 is the group computation of 1.3 (node loops with one relation). `k` = classes at `{T_row, T_col}`, `d_j` at `Q_j`, and the
two remaining characters are the classes of the corner elements `β_1 = ((r1 + r2) + i(r1 − r2))/2`, `β_2` likewise, of norm `M²`:
`β_i = unit·rho_i·ξ²`. In class 1 nothing "relative to rho(TS)" is needed (`TS = (τσ)²`). Trivial point: `(1, core N(τ))`, confirmed.
(2) Yes: section 2.4. (3) Sections 2.5, 2.6. (4) Bottom line (d) and 2.7.
Correction: the conditions that fixing `(rho_1, rho_2)` adds are not concentrated at the primes of `M`.

## Extension (08:15 to 08:45 UTC)

### E1. The three lists (`census2.py`, logs `ext_logs/joint_*.log`, one line per fibre)  [saved 08:35 UTC]
Table in the extension bottom line. Conventions: as in section 2.6; the joint test asks for ONE `σ` mod `l` meeting all conditions:
`l ≡ 1 (8)`: `D3 ~ χ(d3)`, `D4 ~ χ(d4)`, `R1 ~ χ(rho_1)`, `R2 ~ χ(rho_2)`; `l ≡ 5 (8)`: `D3`, `D4`; `l ≡ 7 (8)`: `R1`, `R2`; `l ≡ 3 (8)`: `C1 ~ χ(rho_1)`,
`C2 ~ χ(d3 d4 rho_2)·(−1)^[d3 ≢ d4 mod 4]`; a prime dividing a class is skipped for that candidate. The in-code assertions were switched
off for speed in this run (they had passed on the 8,150 fibres before); the A and B columns for the 8,150 list reproduce
section 2.6 exactly (same maxima, medians and candidate counts). No fibre survives A, B or J on any list, so there is nothing to push.

### E2. REV_CORE's exhibits (`exhibits.py`, `log_exhibits.txt`)  [saved 08:35 UTC]
`P` = product of the 80 primes `≡ 1 (4)` below 1000; `P1` = product of the 609 primes `≡ 1 (4)` below 10^4. For each fibre and each odd
prime: "program" = some `σ` with `D1..D4` all `+` (`l ≡ 1 mod 4`); "six trivial classes" = in addition `R1 = R2 = +` (`l ≡ ±1 mod 8`), `C1 = C2 = +`
(`l ≡ 3 mod 8`), on one `σ`.

| fibre | primes | program test fails | six trivial classes fail | of these `l ≡ 3 (4)` | first failures |
|---|---|---|---|---|---|
| `4P + i` | < 3,000 | 23 primes, first 1021 | 68 | 20 | 19, 31, 43, 47, 83, 127 |
| `12 P1 + i` | < 20,000 | none | 39 | 9 | 67, 79, 83, 191, 211, 223 |
| `16 P1 + i` | < 20,000 | none | 46 | 12 | 19, 31, 67, 83, 127, 139 |
| `4·(all odd primes < 10^3) + i` | < 3,000 | 28, first 1021 | 46 | 0 | 1009, 1021, 1033 |
| `4·(all odd primes < 10^4) + i` | < 20,000 | none | 34 | 0 | 10273, 10289, 10513 |

- At the failing primes the realisable `(χ rho_1, χ rho_2)` with `d = (1,1,1,1)` are listed in the log, e.g. `{(−,+), (+,−)}` at `l = 67` for
  `12 P1 + i`: a non-trivial `rho` with those characters would pass there. Its primes would have to divide `N(τ) = 144 P1² + 1`
  (`rho_1`: those `≡ 1 mod 8`), which cannot be factored, so "for which candidates" has the answer: not `(1, 1)`; unknown otherwise.
- Why the modified exhibit passes: if `τ ≡ i (mod l)` then `T ≡ −1`, and at `σ ≡ 1` all `Z_j ≡ −1`, `F_j ≡ 1`, `M ≡ 1`, so every argument of
  every character is a non-zero square: the reduction is the doubly trivial point. This works at every odd prime, including
  `l ≡ 3 (mod 4)`. So for any finite set of odd primes there is a normalized fibre on which the class with all six classes trivial
  passes at all of them.
- Re-check without my test module (`exhibit_check.py`, plain Python, all sign choices of all four roots): `16 P1 + i` at `l = 19` and
  `12 P1 + i` at `l = 67` each have exactly 4 `σ` with `F1..F4` squares, the products are independent of the signs, and the realised
  `(C1, C2)` are `{(−,+), (+,−)}`; for `τ ≡ i` at `l = 19` all four patterns occur. Same verdicts as the table.
- Not done: an exhibit that passes the six classes far above `L` (REV_CORE's 3·10^6); the failures just above `L` are the same
  small-prime effect as for the program's test (the curve of admissible `σ` has large genus), with two more characters.

### E3. Single-prime laws for every odd prime below 200 (`laws2.py`, `log_laws2.txt`)  [saved 08:22 UTC]
For `e = 1` and `τ` generic at `l` (`l ∤ N(τ) a b s1 s2`); "forced" = every `e = 1`-admissible `σ` mod `l` gives the same value.
- `(rho_1/l)` and `(rho_2/l)` are forced **for all generic `τ` with one value only at `l = 17`**: `(−, +)`. There the admissible `σ` are
  the same four for every `τ` (`σ ≡ ±5, ±7`), none isotropic, and they also force `(d3 d4/17) = −1`.
- `l = 41`: `(rho_2/41) = +` for all 32 classes; `(rho_1/41)` is forced on all 32, `+` on 16 and `−` on 16.
- `l ≡ 1 (mod 8)`, `l = 73, 89, 97, 113, 137, 193`: `(rho_1/l)` forced on 56/64, 72/80, 80/88, 88/104, 104/128, 128/184 classes, about half
  `+` and half `−`; `(rho_2/l)` forced `+` on 56/64, 72/80, 80/88, 72/104, 96/128, 112/184 classes and **never forced `−`**.
- `l ≡ 7 (mod 8)` (23, 31, 47, 71, 79, 103, 127, 151, 167, 191, 199): each of `(rho_1/l)`, `(rho_2/l)` is forced `+` on a minority of
  classes (8/16, 8/24, 16/40, 32/64, 16/72, 32/96, 48/120, 32/144, 56/160, 40/184, 56/192) and **never forced `−`**.
- `l ≡ 3 (mod 8)` (11, 19, 43, 59, 67, 83, 107, 131, 139, 163, 179): the combined conditions force nothing on any class.
- Pattern in `l`: none to read off. One prime (17) has a uniform forced value of `(rho_1/l)`; the share of forced classes falls as
  `l` grows; the forced sign at `l ≡ 1 (8)` depends on `τ`. **This is "forced by smallness", the expected answer.** No contradiction
  with a squarefree `rho_1` follows. `rho_2 = 1` alone is never excluded by a single prime below 200, but the pair `(1, 1)` is (below).
- What does hold at every prime, as a law for an actual solution (hand derivation; 112 cases below 200, 0 violations): at a prime
  `q ≡ 1 (8)` of `N(σ)` (`σ` isotropic mod `q`), `e = 1` gives
  `(rho_1/q) = (2 s1/q)·(s1 s2/q)_4·(2/q)_4·(−1)^((q−1)/8)`, and then `(rho_2/q)` by the product law of section 2.5.
  The factor `(2/q)_4 (−1)^((q−1)/8) = χ_q(1 + ι)` is the quadratic symbol of `1 + i` at the Gaussian prime of `q` dividing `σ`, so
  the law depends on that Gaussian prime, not on `q` through a Dirichlet character.

- **The product.** `laws3.py`: number of generic classes of `τ` on which `(rho_1, rho_2) = (1, 1)` is excluded by the prime alone, and on
  which the product `(rho_1 rho_2/l)` is forced (`+` / `−`):
  `l ≡ 1 (8)`: 17: 8 of 8 excluded (product −); 41: 16 of 32 (16+ / 16−); 73: 24 of 64 (24 / 24); 89: 32 of 80 (32 / 32); 97: 48 of 88
  (40 / 48); 113: 56 of 104 (32 / 56); 137: 48 of 128 (40 / 48); 193: 96 of 184 (56 / 80).
  `l ≡ 15 (16)`: 31: 16 of 24 (8 / 16); 47: 16 of 40 (16 / 16); 79: 40 of 72 (32 / 40); 127: 64 of 120 (40 / 32); 191: 64 of 184 (56 / 48).
  `l ≡ 7 (16)` (23, 71, 103, 151, 167, 199): excluded on 0 classes, product forced on 0.
  So a single prime `≡ 1 (8)` or `≡ 15 (16)` below 200 excludes trivial `rho` on roughly half of the classes of `τ`, with no visible
  rule in `l` beyond the residue mod 16; the dependence on `l mod 16` and the falling share fit small point counts on a curve
  whose Jacobian has many CM factors, not a law.
- **Why no exact law in `τ` alone can come from a node cover restricted to a fibre (hand argument, unreviewed).** The image of a
  fibre `F_τ` in the plane is a conic meeting each of the nine lines in two points and passing through no triple point. Its
  orbifold group maps to a subgroup Δ of Γ generated by conjugates of all nine meridians, so Δ maps onto Γ^ab; Γ has class 2, so
  `[Δ, Δ] = [Γ, Γ] = Γ′`. Hence the (Z/2)^7 cover of `F_τ` induced by Z_9 is connected: no product of the seven characters is
  constant on a fibre, and over F_l all sign patterns occur with equal frequency once `l` is large against the genus.

### E4. Seven squares: the two fibres (`seven_push.py`, `log_seven_push.txt`, `ext_logs/seven_scan_*.log`)  [saved 08:35 UTC]
- `τ = 296 + 215i` and `τ = 374 + 5i`, all 2,261 odd primes below 20,000: some `σ` mod `l` with `F1, F2` squares, `D1 = D2 = +` (`l ≡ 1 mod 4`),
  `R1 = +` (`l ≡ ±1 mod 8`), `C1 = +` (`l ≡ 3 mod 8`) exists at every prime. For `296 + 215i` the other three candidates (`rho_1` = 17,
  7873, 133841) had died below 600.
- Which twist: `(k_row, k_col, d1, d2, rho_1) = (1, 1, 1, 1, 1)`, all five node classes trivial, i.e. Z_7 itself in the normalisation
  "`x_0 + (even one of p, q)` is a square at every triple point, roots positive". This twist has rational points: the square with all
  entries equal, and the mirror points `(1, σ)` with `N(σ)` a square (class `(1, 1; core N(σ)) = (1, 1; 1)`, section 2.4). So it is
  everywhere locally soluble as a surface, and the question on these two fibres is global.
- Consequence: on these fibres the statement A+ (for `e = 1`) cannot be closed by class tests at odd primes; with your
  Mordell–Weil search finding nothing, they need a descent that decides the fibre. The 2-adic place gives nothing at the level of
  `rho_1 mod 8` (`twoadic.py`): for `e = 1`, `rho_1 ≡ N(τ)N(σ) + (r1 − r2)/2 (mod 8)` with `r_j ≡ 1 (mod 4)`, and on each of the six fibres
  (and on all 1,282 normalized `τ` with `r < 80`, and 400 fibres of batch A) both residues 1 and 5 occur. The real place is empty
  (`M > |q|`).
- How many: the scan of all 50,511 normalized `τ` with `400 ≤ r < 640` (primes below 600, then the survivors to 8,000) finds 4 more
  fibres, `425 + 366i`, `494 + 205i`, `509 + 220i`, `604 + 155i`, again only with `rho_1 = 1`. With the 2 below 400: 6 among 82,846 fibres, about one in
  14,000. A normalized `τ` with a given `r` occurs about `0.4·r` times per unit of `r`, so near `r = 500` this is about one such fibre per
  70 units of `r`, and if the proportion stayed constant about `3·10^−5·r` per unit of `r` (so thousands below `r = 10^4`). Six cases
  do not fix the trend; the proportion may fall slowly with `r`. Either way these fibres are not rare.

### E5. Class `k > 1`: the split (`ksplit.py`, `log_ksplit.txt`)  [saved 08:35 UTC]
- The characters. Primitive `T, S` in normal form with `N(T), N(S) ∈ k·ℚ*²` are `T = ±κ_T U²`, `S = ±κ_S V²` with `N(κ_T) = N(κ_S) = k`
  (one Gaussian prime over each `p | k`). The classes at `T_row`, `T_col` are `k_row = core content(T S)` (the primes of `k` at which
  `κ_S` is conjugate to `κ_T`) and `k_col = core content(T conj S)`, `k_row k_col = k`. As characters of points of `W_k` only products of
  two node classes are defined: `k = k_row k_col`, `k_row·d_j`, `k_row·rho_i`. Local forms: `χ_l(M + Im(TS)) = χ_l(k_row)` and
  `χ_l(M + Im(T conj S)) = χ_l(k_col)` up to the factors −1 and 2 of section 2.3, with the sign of `M = sqrt(N(T)N(S))` unknown mod `l`,
  so in practice one uses the products `(M + Im(TS))·(r_j + Im Z_j) ~ k_row d_j` and `(M + Im(TS))·(M + (r1 − r2)/2) ~ k_row rho_1`.
- Up to `T ↦ conj T`, `S ↦ conj S` there are `2^(ω(k)−1)` splits. For prime `k`: one. The master file's "`T = π τ0²`, `S = π σ0²` up to
  rational factors" is the split `k_row = 1`; the rational factor is `k_row`. For composite `k` a fine-class test written with the same
  `π` for `T` and `S` and no rational factor covers only the aligned split. I did not check how the program's `W_k` tests treat this.
- Computed: for each of the 12 listed `k` and each split, the number of `(U, V) ∈ P¹(F_l)²` with `F1..F4` squares and `l ∤ N(T)N(S)`, for
  the 22 primes `l ≡ 1 (4)` below 200 (`ksplit_check.py`: in all 271 cases the count with the split is exactly 4 × the count without). It is never 0 except at `l = 17` for `k` = 617, 3089, 3257, 4001, 4937, 5233, where the count
  without the split is 0 as well (those `k` are non-residues mod 17; every point of such a class has `17 | M`). At `l` = 5, 13, 41
  the counts are 16, 80, 128 = 4 × the counts without split. Reason: `T` and `S` are projective separately, so the split puts no
  condition on the point; it shifts the classes.
- So fixing the split kills none of the listed `k`, and at surface level cannot. Not done: a fibre test with fine classes and `rho` for
  `k = 4097` in its mixed split (`κ_S = π_17·conj(π_241)`), the only listed `k` where the split is a real choice.

## 3. What is established, and what is not
- Computed here (tier D): the orders and structure of Γ for both arrangements; the eight forms and their independence; the
  dictionary on trivial points; the exclusion of `e = 1` on the 8,150 staged fibres by the diagonal classes alone.
- Prose only, mine, read by nobody: the Zariski–van Kampen conventions (supported by two projections and two controls); the
  candidate sets for `rho_1, rho_2`; the sign-independence table (supported by in-code assertions); the quartic law (supported
  by enumeration).
- A weakness I cannot remove: every positive control of the new test is a trivial point. No point with `e = 1` and `s ≠ 0`
  exists to test on. An error that makes the test too strong only on non-trivial points would not be caught by the controls.
  The protection is that each condition is the reduction of an exact integer identity (2.2) and that the candidate sets are
  supersets by a valuation argument (2.3). A second, separately written implementation of test B is the natural next review.
- Not shown: anything about `r(τ) > 10^7`, about class `k > 1`, or about the mixed classes.

## Not done
- No second implementation of test B; no review of section 2.3 by anyone.
- (Done in the extension: the 784 fibres with `r ≤ 3·10^6`, batch A, and the joint test on all three lists.)
- The mixed classes with `rho` added (fc3-type census); the degenerate class with `rho` beyond `r < 70`.
- An exhibit fibre passing the six classes far above its construction bound (E2); the candidates `rho ≠ (1,1)` on REV_CORE's fibres.
- A fibre test with classes for `k = 4097` in its mixed split (E5); how the program's `W_k` tests treat the rational factor.
- The split `k = k_row·k_col` for `k > 1` and the conditions it carries (it could bear on leaf K.4).
- A law for `e = 1` in `τ` alone from `rho`, beyond the single-prime tables; at `l ≡ 3 (mod 8)` the tables show no restriction on `χ(rho_1)`.
- The two SEVEN fibres of 2.7 (global methods); the SEVEN classes with `(d1, d2) ≠ (1, 1)`.
- An upper bound for the node covers independent of Γ; a p-quotient computation (not needed, the enumeration closed).
- I did not audit the pattern program; "unused" means: not among the class invariants `k, e, f, d1..d4` of MASTER_PROOF.md.

## Files (all in <workspace>/rev_pi1/)
`pres.py` (presentation), `tc.c` (Todd–Coxeter), `analyse.py`, `quad_control.py`, `chern.py`, `forms.py`, `model.py`, `newtest.py`
(the local test), `control_trivial.py`, `control_mirror.py`, `laws.py`, `iso_law.py`, `law17.py`, `census.py`, `small.py`, `seven_two.py`;
extension: `census2.py` (joint test), `exhibits.py`, `laws2.py`, `laws3.py`, `seven_push.py`, `seven_push2.py`, `twoadic.py`, `ksplit.py`, `ksplit_check.py`, `exhibit_check.py`,
`ext_logs/` (joint logs, one line per fibre; seven-square scan); logs `log_*.txt`; `census_logs/census_early_*.log` (one line per fibre); `census_logs/partial_full_baseline/` (346 fibres, all odd
primes < 1000). The coset tables were built in <workspace>/rp and are not kept (the file `tc` here is a compiled copy of `tc.c`;
this folder does not allow execution, so rebuild elsewhere):
`gcc -O2 -o tc tc.c`; inputs are written by `python3 -I pres.py NINE 1` (add `w` for the Wirtinger form).

