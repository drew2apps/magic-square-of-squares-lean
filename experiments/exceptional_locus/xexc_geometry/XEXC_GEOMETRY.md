# The geometry of X_exc (and of the five-form surface X5)

Written by an AI model, not read by a person. Sub-agent `geo`, 27 November 2026. Tier D (unreviewed). Nothing here
changes a count of the census. Status words: **proved here** = an argument written out below, resting on the
computations and textbook facts it names; **computed** = output of a script in this folder; **expected** = not
established. Scripts: `branch.py`, `fibres.py`, `qcheck.py` (outputs `.txt` beside them); see `NOTES.md`.

## 0. Answer to the main question (item 6)

**q(X_exc) = 0, proved here in two independent ways; no dominant map from X_exc, from X5, from any quotient of
either, or from any (Z/2)^k-cover of P^1 x P^1 branched on the same twelve curves (this includes every Gaussian
descent cover and the pull-backs of multiplication by 2 on the pair curves) to a curve of genus >= 1.** The
analogy with the perfect-cuboid surface (node-branched double cover with q = 4, quotient of a product of genus-5
curves) does **not** carry over: X_exc -> X5 is branched at only 64 of the 256 nodes, and no Jacobian factor of the
fibres becomes constant. Details in sections 2, 3, 6.

## 1. Explicit models (item 1)

Coordinates x = m/n, t = u/v on B = P^1 x P^1. Gaussian forms (bilinear), `F_j = gamma_j * conj(gamma_j)`:

| divisor | components (bidegree (1,1), over Q(i), conjugate) | as graphs t = g(x) |
|---|---|---|
| D0 | m v ± i n u | g = ±i x |
| D8 | n v ± i m u | g = ±i / x |
| DL | (m+n)(u−v) ± i (m−n)(u+v) | g = c⁻¹(±i c(x)), c(x) = (x−1)/(x+1) |
| DU | (m−n)(u−v) ± i (m+n)(u+v) | g = c⁻¹(±i / c(x)) |
| Dx | the fibres x = i, x = −i (bidegree (1,0) each) | |
| Dt | the fibres t = i, t = −i (bidegree (0,1) each) | |

Each D_j (j = 0, 8, L, U) is irreducible over Q of bidegree (2,2); Dx, Dt are irreducible over Q.

- **X5** = normalisation of B in Q(x,t)(√F0, √F8, √L, √U, √F4), F4 = 2(x²+1)(t²+1): a (Z/2)^5-cover branched on
  D0, D8, DL, DU and D4 = Dx + Dt.
- **X_exc** = normalisation of B in Q(x,t)(√F0, √F8, √L, √U, √(x²+1), √(2(t²+1))): a (Z/2)^6-cover branched on the six
  divisors D0, D8, DL, DU, Dx, Dt with independent inertia elements. X_exc -> X5 is the double cover adjoining
  √(x²+1); it is unramified in codimension one and branched exactly at the 64 nodes of X5 over (±i, ±i).
- Equivalent model of the brief (checked, `fibres.py` §1): with x = (y²−1)/(2y), t = (z+1)/(z−1), z = (w²−1)/(2w),
  x²+1 and 2(t²+1) are squares, and X_exc is the (Z/2)^4-cover of P^1_y x P^1_w branched on four divisors of
  bidegree (4,4), each irreducible over Q and the sum of two conjugate smooth (2,2)-curves of genus 1.
- **X_max** (auxiliary, over Q(i)): the (Z/2)^10-cover of B branched on the twelve curves separately (all square
  roots of ratios of the twelve forms). X_max -> X_exc -> X5.

**Points where the branch locus is not a normal crossing** (computed exactly in Q(ζ24), `branch.py` §1; complete
because two graphs meet in 2 points and all 2·C(8,2) = 56 intersections are found, etc.). All twelve curves are
smooth and pairwise transversal; 60 points lie on two or more of them:

| type | number | where | effect on X5 / X_exc |
|---|---|---|---|
| ordinary triple point: one component of D0, one of D8, one fibre | 8 | (±i, ±1), (±1, ±i) | A1 |
| ordinary triple point: one of DL, one of DU, one fibre | 8 | (±i, 0), (±i, ∞), (0, ±i), (∞, ±i) | A1 |
| node of D0 (its two components) | 2 | (0,0), (∞,∞) | A1 |
| node of D8 | 2 | (0,∞), (∞,0) | A1 |
| node of DL | 2 | (1,1), (−1,−1) | A1 |
| node of DU | 2 | (1,−1), (−1,1) | A1 |
| node x-fibre ∩ t-fibre | 4 | (±i, ±i) | A1 on X5; smooth on X_exc |
| node between components of two different D_j ({0,8} with {L,U}) | 32 | x, t roots of T⁸ + 14T⁴ + 1 (the octic of `G1_FULL_SYSTEM.md`) | smooth |

No point of multiplicity ≥ 4; D0 and D8 (resp. DL and DU) meet only at triple points on the fibres. On the
(y,w)-base of the brief: at most two of the eight genus-1 curves pass through any point, so the branch curve has
only double points there: 32 nodes of a D_j with itself, 32 tacnodes (16 between D0 and D8, 16 between DL and DU,
over the triple points; derived by hand from the local form x − i = y'², not computed), and normal crossings.

**Correction to the brief (item 1 of its hand derivation).** Correct. (Its item 2: the "upper bound" 207 is the
exact value, see below; K² = 1152 is exact.)

## 2. Invariants (item 2)

**Proved here** (depends on: the list of 60 points above; Pardini's structure theorem for normal abelian covers,
π_*O = ⊕_T L_T⁻¹ with 2L_T = sum of the branch divisors on which the character T is −1; Künneth on P^1 x P^1).

1. Singularities. Over a normal crossing of two curves with different inertia elements the cover is smooth. Over
   a node of one D_j it is locally w² = ab: A1. Over a triple point (three transversal branches, independent
   elements) it is locally z₁² = a, z₂² = b, z₃² = αa + βb + …, i.e. z₃² = αz₁² + βz₂² + …: A1. So X5, X_exc and
   X_max have only A1 points: **256** on X5 (128 + 64 + 64), **384** on X_exc (256 + 128), 2048 on X_max.
2. K = π*(K_B + ½·(all twelve curves)) = π*O(3,3), ample; rational double points do not change K², χ. So the
   minimal resolutions are minimal surfaces of general type with K nef:
   K²(X5) = 32·18 = **576**, K²(X_exc) = 64·18 = **1152**.
3. h^i(O_X) = Σ_T h^i(B, O(−a_T, −b_T)), (2a_T, 2b_T) the bidegree of the curves in T. Every T has a_T, b_T ≥ 1 or
   (a_T, b_T) ∈ {(1,0), (0,1)}, so h¹ = 0 for each T: **q = 0** for the normal cover, and for the resolution because
   the singularities are rational. p_g = Σ_T (a_T − 1)(b_T − 1).

| | q | p_g | χ(O) | K² | c₂ | nodes | Kodaira dim. |
|---|---|---|---|---|---|---|---|
| X5 | 0 | 111 | 112 | 576 | 768 | 256 | 2 |
| X_exc | 0 | 207 | 208 | 1152 | 1344 | 384 | 2 |
| X_max (over Q(i)) | 0 | 2815 | 2816 | 18432 | 15360 | 2048 | 2 |

Cross-checks: (i) the numbers for X5 are those published for the surface V of 3×3 magic squares of squares
(Auel–Singer, as reported in the prior-art agent's note `xexc_prior_art/PRIOR_ART.md`: q = 0, p_g = 111, K² = 576,
c₂ = 768, 256 nodes; I did not open the paper). (ii) X_exc is a double cover of X5 branched at 64 nodes:
χ = 2·112 − 64/4 = 208, K² = 2·576. (iii) On the (y,w)-base the brief's sum 4·1 + 6·9 + 4·25 + 49 = 207 is exact,
because a branch curve with only double points gives rational singularities on every double cover (no adjoint
condition). (iv) `qcheck.py`, section 3 below. Nothing here is an upper bound or an assumption.

**The quotient double covers Y_T** (`branch.txt` §2 lists all 31 and all 63; all have q = 0 and only rational
double points D4/A1 over triple points and nodes). Type by half-bidegree (a,b), K_Y = π*O(a−2, b−2):

- X5 (T = S ⊂ {0,8,L,U} with or without F4): 5 rational ((1,1): the four F_j alone and F4 alone); **10 K3**
  ((2,2): the six pairs F_iF_j and the four F_jF4: the ten pair-curve elliptic K3 surfaces); 10 of general type
  with p_g = 4 ((3,3): four triples, six pairs with F4); 5 with p_g = 9 ((4,4)); 1 with p_g = 16 ((5,5)).
- X_exc (T = S with any of Dx, Dt): 15 rational; **10 K3** (six pairs F_iF_j; four F_j·(x²+1)·2(t²+1));
  **12 properly elliptic** with p_g = 2 (F_iF_j times one of x²+1, 2(t²+1): the pair curves twisted by x²+1 over the
  x-line, resp. by 2(t²+1) over the t-line); 26 of general type (p_g = 4 ×10, 6 ×8, 9 ×5, 12 ×2, 16 ×1).

## 3. Fibrations (item 3)

**Genus** (`branch.py` §4, §5; formula 2g − 2 = |G|·(M·C)/ncomp, M = O(3,3) corrected at base points).

| pencil | X5 | X_exc |
|---|---|---|
| x = const, t = const (the two rulings) | 49 | 49 (base: the conic y, resp. w) |
| (1,1)-curves through the two nodes of one D_j: s = x/t (D0), p = xt (D8), and their conjugates by c (DL, DU) | 49 | **97** |
| (1,1)-curves through (i,i), (−i,−i); through (i,−i), (−i,i) | 49 | 113 |
| any other (1,1)-pencil with two base points among the 60 points (1560 pencils) | 97 to 113 | 193 to 225 |

So X5 has eight fibrations of genus 49 of this kind (as in the Kepler71 notes quoted by the prior-art agent), X_exc
only two. **Correction to the brief, item 4:** the pencils s, p and their conjugates do not have lower genus than the
rulings: equal on X5 (49), higher on X_exc (97). No line of the P³ of (1,1)-forms contains three of the eight
graphs (computed: 28 distinct lines). No pencil of this family has a multiple fibre after Stein factorisation (the
only members that are branch curves are x = ±i, resp. the two graphs of the pencil, and they are absorbed by the
constant √(x²+1), resp. √(1+s²)). [0.8.5, REV25-C: on X5, which has no √(x²+1), the members x = ±i are not absorbed: the
fibre there is non-reduced, a double component plus multiplicity-one exceptional curves over the nodes (±i, ±i), hence
still not multiple; `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/MS.md` §8.3 uses it.]

**Jacobian of the fibre over x** (genus 49 = 10 + 20 + 15 + 4, 31 characters; the same curve for X5 and for X_exc
over an exceptional ratio). Computed in `fibres.py`:

- §3: the ten pair curves are Q(x)-isomorphic (same j and same twist, by PARI's `ellfromeqn`) to the brief's models:
  E_08 (F0F8), E_LU (FLFU; it is the twist of E_08 by −1), E_mix ×4, E_c1 ×2 (F0F4, F8F4), E_c2 ×2 (FLF4, FUF4). All
  five j-invariants are non-constant. Fibres and Shioda–Tate bounds (rule for y² = X(X−a)(X−b) in the script; it
  reproduces six I4 for E_08 and twelve I2 for E_mix):

  | curve | over the x-line | rank over C(x) | over the y-line (X_exc) | rank over C(y) |
  |---|---|---|---|---|
  | E_08, E_LU | 6 I4, K3 | **0** | 8 I4 + 2 I8, χ = 4 | **0** |
  | E_mix | 12 I2, K3 | ≤ 6 | 24 I2, χ = 4 | ≤ 14 |
  | E_c1, E_c2 | 2 I2 + 2 I4 + 2 I0*, K3 | ≤ 2 | 4 I2 + 4 I4, K3 | ≤ 2 |

- §5: genus 2. Six of the ten curves y² = F_iF_jF_k have an extra involution and split: {0,8,L}, {0,8,U} (t → 1/t),
  {0,L,U}, {8,L,U} (t → −t) (the curves E± of `UNIFORM_RANK.md` and their partners), and {0,8,4}, {L,U,4} (all of
  ±t^±1). **Jac(y² = F0F8F4) is isogenous to E_a × E_a**, E_a: y² = 2S(T+1)(n²T+m²)(m²T+n²), T = t², because the
  cubic is reciprocal and (T,y) → (1/T, y/T²) maps y² = T·h(T) to y² = h(T) (identity checked; Frobenius polynomial
  equal to that of E_a squared in 46 of 46 (ratio, prime) cases). E_a has non-constant j, different from the five
  pair curves. I did not find E_a in the table of Result 4 of `G1_FULL_SYSTEM.md` (which lists E04, D1, E0L); a
  factor of multiplicity 2 is what Demjanenko–Manin needs. **To be checked against the repository before use.**
  The other four, {0,L,4}, {0,U,4}, {8,L,4}, {8,U,4}, have no Möbius symmetry of their six branch points and a
  Q-simple Jacobian at each of 4 sample ratios (irreducible Frobenius polynomial at 5 to 8 primes each).
- Genus 3: {0,8,L,U} splits as E1 × E2 × E3 (`experiments/fibre_arithmetic_and_selmer/genus3_fibre_jacobian`); the four with F4 and the genus-4 curve were not
  decomposed here.
- §2: among all 210 four-point subsets of the ten branch points, exactly four have constant cross-ratio, all
  harmonic (j = 1728): {γ_0^±, γ_8^±, i, −i} and {γ_L^±, γ_U^±, i, −i} (the two graph points are exchanged by t → −1/t,
  which fixes ±i). None is a union of conjugate pairs, so **no hyperelliptic quotient of the fibre of X5 or X_exc
  is an isotrivial curve**; the fibre of X_max has four isotrivial elliptic quotients (j = 1728, twists of
  y² = s³ − s by κ(x²−1), κ in Q(i); by hand).
- **No constant factor (second proof of q = 0), `qcheck.py`:** for each of the 26 characters of positive genus, on
  X_exc over the y-line and on X5 over the x-line, the gcd of the Frobenius polynomials of the fibres over F_43 is
  1. A constant isogeny factor (the K/k-trace, defined over Q) would divide all of them. This is the coordinator's
  test: no factor of the Jacobian of the fibre of X5 is a constant abelian variety twisted by x²+1 or 2(x²+1).
  (Warning recorded in the script: at p = 29, 37, 53 the test is blind for F0F8LU because 2-power torsion forces the
  trace; that is not a constant factor.)

**The pencil s = x/t** (`fibres.py` §4): F0 = (1+s²)t², F8 = 1 + s²t⁴, F4 = 2(t²+1)(s²t²+1), L, U quartics in t. The
factor y² = F8 is isotrivial, j = 1728: Y² = X³ − 4s²X, the congruent-number curve of 2s. Over the Stein base
(1 + s² a square, s = 2a/(a²−1)) the twisting function is a(a²−1), and t = ±1 is a section of infinite order (by
hand). It becomes constant only after the cover w² = a(a²−1), which is ramified along the degenerate fibres
x = 0, ∞, t = 0, ∞ (not multiple fibres), so it gives no unramified cover and no map of X_exc to a curve.

## 4. Automorphisms (item 4)

Computed (`branch.py` §3): the pairs (α, β) of octahedral Möbius maps preserving {±i} and the eight graphs, with or
without the swap of x and t, form a group **H of order 64** = (D4 ×_{Z/2} D4) ⋊ ⟨exchange⟩ (α, β in the dihedral
group ⟨c, x → −x⟩ of order 8, α ≡ β modulo {x, −x, 1/x, −1/x}); it contains the signs, m ↔ n, u ↔ v, the exchange and
the partner (c⁻¹-type on both factors), and acts on {D0, D8, DL, DU} through a group of order 8 (the dihedral group
preserving {{0,8},{L,U}}). Every element lifts, so the named symmetries generate

- on X5: (Z/2)^5 . H of order **2048** (the order of the full automorphism group reported from Auel–Singer);
- on X_exc: (Z/2)^6 . H of order **4096** over Q(√2); over Q the subgroup of order **2048** in which x²+1 and
  2(t²+1) are preserved up to squares: (α, β) both in {±x^±1} without swap, or both in the other coset with swap
  (so the exchange and the partner each need √2, their composite does not). By hand, not computed. Whether
  Aut(X_exc) is larger is not known. The extension class was not determined.

Quotients: every quotient has q = 0 (q does not increase). By subgroups of the deck group they are the intermediate
covers; their types follow from K = π*(K_B + ½ branch), e.g. X5 itself, the 4-nodal quartic del Pezzo surface
(√F4 alone), P^1_y x P^1_w, the surfaces Y_T of section 2. Quotients by lifts of the exchange, of
partner∘exchange and of the diagonal subgroup of H: **not computed** (p_g needs the trace on H⁰(K); only q = 0 is
known). The quotient of B by H is rational.

## 5. Degenerate curves (item 5), `fibres.py` §7

On the eight fibres x ∈ {0, ∞, 1, −1}, t ∈ {0, ∞, 1, −1} each of the six functions is a constant or a constant times
x²+1 or t²+1:

- **t = 1, t = −1** (u = ±v): F0 ≡ F8 ≡ x²+1, L, U squares, 2(t²+1) = 4. On X_exc: 32 conics k² = x²+1 each,
  **genus 0, defined over Q, infinitely many rational points** (the degenerate squares of `BARRIER.md`, type 1).
- **x = 0, x = ∞**: F0, F8 squares, L ≡ U ≡ 2(t²+1). On X_exc: 32 conics k² = 2(t²+1) each, genus 0, over Q,
  infinitely many rational points. (Images of t = ±1 under partner∘exchange.)
- **t = 0, t = ∞** and **x = 1, x = −1**: one of the six functions is 2 times a square, so the 32 components over
  each are conics defined over Q(√2), conjugate in pairs; rational points only where conjugate components meet
  (finitely many).
- On X5 all eight fibres consist of 16 conics over Q with rational points (128 conics, as in Auel–Singer's
  non-distinct locus according to the prior-art note).
- Also genus 0: the 384 exceptional (−2)-curves over the nodes; those over the rational base points (0,0), (∞,∞),
  (0,∞), (∞,0), (±1, ±1) lie on the degenerate fibres.

Other curves (the graphs t = d(x), d in the dihedral group, e.g. t = ±x^±1, the partner graphs): not examined.

## 6. Maps to curves; unramified covers; rank-0 factors (item 6)

1. **q = 0** for X_exc, X5, every quotient, and every (Z/2)^k-cover of B branched in the twelve curves
   (X_max and all intermediate covers): proved in section 2, confirmed in section 3. So none of these maps onto a
   curve of genus ≥ 1, and Faltings does not apply through the Albanese map.
2. **The double covers of the fibres by multiplication by 2 on the pair curves do glue**: [2]*E for y² = F_iF_j is
   generated by √(γ_i^±/γ_j^±), so the glued covers are the intermediate covers of X_max -> X_exc (Gaussian descent
   covers), defined over Q(i), group (Z/2)^4. They have q = 0. They are unramified in codimension one on the nodal
   model but ramified at the 256 nodes over the self-nodes of the D_j (base points m = u = 0 etc.), i.e. along
   (−2)-curves of the smooth model; so the set of twists needed for rational points is not finite a priori on the
   surface (it is at a fixed ratio).
3. X_exc is **not** isogenous to a product of curves (that would need K² = 8χ; here 1152 ≠ 1664, and 576 ≠ 896 for
   X5), and the two rulings are not isotrivial. Whether it is dominated by a product in some other way is not
   decided. The fundamental group of the smooth model of X_exc was not computed (X5 is simply connected by
   Auel–Singer; X_exc is a double cover of it branched at 64 nodes).
4. **Rank-0 factor.** E_08 and E_LU have rank 0 over C(y) (and over C(x)): every section is torsion, so the
   degenerate points are torsion on them. At the 18 exceptional ratios with p ≤ 9 (PARI `ellrank`): E_08 or E_LU has
   rank 0 at 14 of 18 (E_08: 8, E_LU: 12); E_mix, E_c1, E_c2, E_a always have rank ≥ 1 there. No explicit infinite
   family of ratios with rank 0 was found or sought; rank 0 on a positive proportion is expected (not proved).
5. **Chabauty-type.** Generic ranks of the genus-2 Jacobians over Q(x) were not computed. What is known: E± have
   rank ≥ 1 for every ratio (`UNIFORM_RANK.md`); E_a had rank ≥ 1 at all 18 sample ratios, rank exactly 1 at 11; the
   four simple genus-2 Jacobians: nothing computed (PARI has no descent for them).
6. **Where the difficulty is.** General type with ample K, q = 0 on the whole tower of 2-covers, no fibration of
   genus < 49, no multiple fibres, no constant factor, isotrivial factors only of genus 1 with j = 1728 whose
   trivialising covers are ramified along the degenerate curves. What remains is fibre-by-fibre arithmetic (rank 0
   on E_08/E_LU, Demjanenko–Manin on the factors of multiplicity ≥ 2: E_c1, E_c2, E_a, D1, E_mix), with no uniform
   statement.

## 7. Bombieri–Lang (item 7)

X_exc is of general type, so the conjecture predicts that X_exc(Q) is not Zariski dense: contained in finitely
many curves of genus ≤ 1 plus finitely many points. Known curves of genus 0 with infinitely many rational points:
the 128 conics over t = ±1, x = 0, ∞ (section 5): exactly the degenerate solutions. Since K = π*O(3,3) is ample on
the nodal model, a curve of geometric genus ≤ 1 other than the (−2)-curves has K·C ≥ 3 and must pass through nodes
or be singular. A curve of genus ≤ 1 on X_exc maps to one on X5 = V, and Bruin–Thomas–Várilly-Alvarado (cited in
`G1_FULL_SYSTEM.md`) show V has finitely many; so X_exc has finitely many too (X_exc -> V is finite). No numerical
search for further low-degree curves was made.

## 8. Not done

Types of the quotients by the exchange / partner∘exchange / diagonal symmetries; the extension class of the
automorphism group; π₁ of X_exc; decomposition of the genus-3 quotients containing F4 and of the genus-4 quotient;
generic Mordell–Weil ranks of the genus-2 Jacobians; identification of all 21 line pencils of the Kepler71 notes
(only (1,1)-pencils based at two of the 60 special points and the two rulings were scanned); curves over the
dihedral graphs; a numerical search for curves of genus ≤ 1; tacnode count on the (y,w)-base by computer.
