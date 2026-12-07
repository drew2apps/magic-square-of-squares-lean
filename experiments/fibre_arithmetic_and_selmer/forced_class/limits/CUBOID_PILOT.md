Written with Claude (an AI model), 6 December 2026 (UTC), research round r32 (the "wall" session); source file `r32/CUBOID_PILOT.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# CUBOID_PILOT: does the method transfer? Perfect cuboid, rational distance, perfect triangle

AI-written (round 32, 6 December 2026) and **unreviewed**. The cuboid census repository was not opened (it is read only
and not attached here); this file uses only the problem's equations and the magic-square repository's
docs/RATIONAL_DISTANCE.md and docs/PERFECT_TRIANGLE.md (opened). Literature named but not opened this round:
Stoll–Testa (the surface parametrising cuboids), van Luijk (thesis, *On perfect cuboids*), BTVA §7. No novelty claim.

## 0. Answers in one table

| question | answer | status |
|---|---|---|
| Does the cuboid admit a forced non-trivial class in the natural fibrations? | **No.** Degenerate cuboids (one edge 0) lie on every fibre and realise the would-be forced class | proved for the two fibrations below (§2–§3); outlined for every fibration by a ratio of two of the seven lengths (§4) |
| An infinite family of parameters with no perfect cuboid, by this method | not obtained | — |
| What could still work for the cuboid | Gaussian classes (as the repository does for the other two problems), or a level-4 "relative" class | plan (§5) |
| Rational distance | the forced-class step exists (Si's forced classes and rank ≥ 2 on E_n). Here the family *is* a twist family (congruent number curves), so Smith's theorem is the natural density tool | conjectural route (§6) |
| Perfect triangle | four of the five Gaussian classes force a point on a twist of one fixed curve of conductor 24, so it is also a twist family | conjectural route (§7) |

The plain answer for the cuboid: **the cuboid's quotients, in the fibrations tried, do not admit a forced class.**

## 1. The principle that decides it

The method needs a family of fibres C_λ and a genus-1 quotient D_λ of each fibre, such that every solution on C_λ maps
to D_λ with a fixed class c(λ) ∈ Sel²(Jac D_λ), and such that c(λ) is not realised by a known point.

**Proposition D.** If a degenerate solution (a point of C_λ(ℚ) that is not a solution of the problem, such as a
cuboid with a zero edge) maps to a point of D_λ(ℚ), then c(λ) is the class of that rational point. The level-2 test
then excludes nothing: c(λ) lies in the image of Jac(D_λ)(ℚ), it pairs trivially with Sel², and no sign law can be
−1.

*Proof.* The class attached to a point of a 2-covering is the covering's class (r30 PROOF.md §2), and a class of a
rational point pairs trivially with Sel² (Cassels–Tate). ∎

For the magic square this never happens: D_c(ℚ) = ∅ whenever ⟨c, s0⟩ = −1, and Lemma F1 (O4.md §3) shows c is never
even a torsion class. That is what made the method work there.

**Sanity check.** Euler bricks (a cuboid without the body diagonal) exist. So any obstruction for the perfect cuboid
must use the body diagonal condition a² + b² + c² = □. Both fibrations below do.

## 2. Fibration by an edge ratio a : b

A perfect cuboid has a² + b² = h², so a : b comes from a Pythagorean triple. On the fibre, with A = a², B = b²,
the conditions are c² + A = y1², c² + B = y2², c² + h² = g².

- Any two of them give a genus-1 curve, for example {X = c², X + A = y1², X + B = y2²}, a 2-covering of
  E: Y² = X(X + A)(X + B) whose class is (1, 1, 1): every coefficient is a square. So the class is trivial.
- c = 0 (the degenerate cuboid) gives a rational point on every such curve.
- The palindromic quartic quotients of the τ-parametrisation c = a(1 − τ²)/(2τ) (τ ↦ −τ, 1/τ, −1/τ, the same
  involutions as the magic square's ff) each have a rational point at τ ∈ {0, ±1, ∞}, again from degenerate cuboids.

So no forced non-trivial class. *Status:* proved (each statement is a one-line substitution).

## 3. Fibration by an edge and the space diagonal, a : g

This fibration avoids points at infinity: with b, c free, b² + c² = g² − a² =: K has no point with z = 0 (b = ±ic).
For a perfect cuboid K = k² with k = d_bc a face diagonal, so (a, k, g) is a Pythagorean triple.

The quotient forgetting the condition a² + c² = □ is

    b² + c² = k² z²,   b² + a² z² = y1²     (a genus-1 curve in ℙ³).

With X = −b²/z²: X + k² = c²/z², X − a² = −y1²/z². So it is a 2-covering of

    E_{a,g}:  Y² = X (X + k²)(X − a²),

with class (−1, 1, −1) in the coordinates (X, X + k², X − a²). The 2-descent image of T0 = (0, 0) is
((k²)(−a²), k², −a²) ≡ (−1, 1, −1). **So the forced class is δ(T0)**: it is the class of a torsion point, realised
by the degenerate cuboid b = 0 (X = 0). By Proposition D the level-2 test excludes nothing. *Status:* proved.

(E_{a,g} also has a point of order 4. By the halving criterion, T = (a², 0) lies in 2E because T − e_i gives a² − 0 = a²,
a² + k² = g² and 0, all squares. So E_{a,g}(ℚ) ⊇ ℤ/2 × ℤ/4, as for the curves of Pythagorean triples. This does not
change the conclusion.)

## 4. Every "ratio of two lengths" fibration (outlined)

The seven lengths are a, b, c, the face diagonals d_ab, d_ac, d_bc and g. Fixing a ratio of two of them leaves at
least one edge free that appears in neither fixed length, or appears only through a Pythagorean relation that stays
valid when that edge is 0. Setting it to 0 gives a degenerate cuboid on the fibre, and its image is a rational point of
each genus-1 quotient through which it does not pass a pole. The three cases checked (§2, §3, and d_ab : c, where
a = 0 gives b = d_ab and every condition holds) behave this way. A complete check of all 21 ratios and all quotients
was not done. *Status:* outlined.

## 5. What could still work for the cuboid

1. **Gaussian classes.** The repository's treatment of the other two problems uses classes in ℚ(i)^×/□: each face
   gives a Gaussian integer of square norm (a + ib, a + ic, b + ic) and the body gives d_ab + ic. A degenerate cuboid
   has a zero edge, so a + ib is real, and the "z ∉ ℚ" step that both repository notes use excludes it. The natural
   question is whether the four Gaussian classes force a point on a fixed twist family, as they do for the other two
   problems (§6–§7). Not attempted.
2. **A relative class at level 4.** On E_{a,g}, a cuboid point R satisfies R − T0 ∈ 2E(ℚ). Writing R − T0 = 2Q, the
   halving formula gives the first coordinate of δ(Q) as k·a·τ1τ2 modulo squares, where τ1, τ2 parametrise the
   conics a² + b² = y1² and b² + c² = k². It is not forced by the fibre alone. Whether the remaining condition
   a² + c² = □ forces it was not determined.

No infinite family of parameters without a perfect cuboid was obtained by this method.

## 6. Rational distance (feasibility paragraph)

Si's preprint (as read in docs/RATIONAL_DISTANCE.md: sections 1 and 12 only) gives the method's first two steps
already: a point at rational distance from the four corners has corner classes L·m_j, with m_0, …, m_3 pairwise
coprime and supported on primes ≡ ±1 (mod 8). It forces two independent points on the congruent number curve
E_n: Y² = X³ − n²X, n = m_0m_1m_2m_3, so rank E_n(ℚ) ≥ 2. That is the analogue of Lemma F1. Unlike the magic square,
this family **is** a quadratic twist family, so the natural density tool is Smith's theorem on 2^∞-Selmer groups of
congruent number curves: 100% of n ≡ 1, 2, 3 (mod 8) have rank 0, and 100% of n ≡ 5, 6, 7 have 2^∞-Selmer corank 1.
Here n ≡ ±1 (mod 8), so if Smith's results hold on the frobenian subfamily of n built from primes ≡ ±1 (mod 8) (with
Si's coprimality), then **the kernels n that carry a four-distance point have density 0 among admissible n**.
*Status:* conjectural route. The extension of Smith's theorem to this subfamily is the open input, and Si's
unread sections may already contain this. No positive-proportion sign law is needed here. If the extension holds,
it gives more than the magic square's 52%, for the reason r31 STRUCTURE.md gave: twist families have Smith's
machinery and the magic square's family does not.

## 7. Perfect triangle (feasibility paragraph)

docs/PERFECT_TRIANGLE.md writes a perfect triangle as a point z ∈ ℚ(i) \ ℚ at rational distance from −1, 0, ½, 1, 2,
with five Gaussian classes. If the four classes of z, z − 1, z + 1, z − 2 are D_1, …, D_4, the same computation as
Proposition T (which handles D_1 = … = D_4) gives a point over ℚ(i) on a twist of the fixed curve
E24: W² = (X − 1)(X − 2)(X + 2) by δ = D_1D_2D_3D_4. Its rank over ℚ(i) is rank E24^{(δ)}(ℚ) + rank E24^{(−δ)}(ℚ),
and the point is non-torsion once δ is not a square (a torsion check as in Proposition T). This is the forced-point
step, inside a twist family of one curve with full 2-torsion. Selmer-distribution results for such families
(Heath-Brown, Swinnerton-Dyer, Kane, and Smith's later work for curves with full 2-torsion; conditions on rational
cyclic 4-isogenies to be checked for E24) would then exclude a positive proportion of class tuples, and perhaps 100%.
The fifth class (2z − 1) is a further condition, as in the repository's line census. *Status:* conjectural route.
The twist identification for unequal classes was not written out.

## 8. What a referee must check

1. Proposition D, and its use in §2–§3 (the class computations are one line each).
2. §3: the class (−1, 1, −1) and δ(T0); the 4-torsion remark.
3. §4 is an outline over 21 ratios.
4. §6: what exactly Smith proves, and whether it restricts to n supported on primes ≡ ±1 (mod 8); Si's unread sections.
5. §7: the twist identification for unequal classes, and the hypotheses of the twist-family theorems for E24.
