Written by an AI model, not read by a person.

# NOTES: round17_genus1_bound (sub-agent g1, 30 November 2026)

Lane: Goal 1, "Route B" of round 17: does the constancy of `ω₄` on a curve of genus 1 of `Ṽ` bound the plane degree
of its image? Tier D, unreviewed. No existing file edited; nothing sent or published; the census is untouched.

**Kill-test verdict: failed (a negative result).** `ω₄|_C = c·dz⁴`, `c ≠ 0`, gives no degree bound; reasons and
proofs in `GENUS1_BOUND.md`, G1-1 to G1-5. Parts (b), (c), (d) of the brief are answered in G1-6 to G1-10.

## Files

| file | what it is |
|---|---|
| `GENUS1_BOUND.md` | the report: statements G1-1 … G1-10 with status words, prior art, not done |
| `g1_local_orders.py`, `.txt` | sympy; the divisor of `ω₄` on 17 explicit curves, type by type; the homogeneous form of `ω₄`; the first integral on 6 curves; an arithmetic check of the degree identity for `4 ≤ d ≤ 40`. 74 checks, `# matches` |
| `g1_node_criterion.py`, `.txt` | sympy; the exact criterion at a node for the 20 pairs `(m, ν)`, `m ≤ 9`; `c(m)`; comparison with the `χ¹` of Bruin–Thomas–Várilly-Alvarado for `3 ≤ m ≤ 300`; the thresholds `m = 47`, `m = 79`; the numbers in Miyaoka's inequality. `# matches` |

Run from the repository root: `python3 -I experiments/research-pairing/round17_genus1_bound/g1_local_orders.py`
(2 to 4 minutes on the shared machine; 3 min 12 s measured once) and `… /g1_node_criterion.py` (19 seconds). Both
need sympy only, use no random numbers, no absolute paths, and end with `# matches`.

## What is proved (arguments written out in `GENUS1_BOUND.md`)

- G1-1: the global count for `ω₄|_C` is Riemann–Hurwitz; the numerator of `ω₄` is a section of `Sym⁴Ω(10)`, the
  centre line counted twice in the denominator but with effective pole order 1 at a crossing.
- G1-2: for a curve that is not a leaf, "`div(φ^*ω₄) = −2·(branch points)`" ⟺ "`C` has genus 1" (given the
  regularity of `ω₄` on `Ṽ`, which m3v and REVIEW_M3 confirmed). The single-line rows of the local table.
- G1-3: the counter-model `E₀ × E₀ → ℙ¹ × ℙ¹` (same structure, curves of genus 1 with non-zero constant restriction
  in unbounded degree): no bound from regularity + divisor identity + local conditions.
- G1-4: the first integral gives the same identity (the general formula for `dF`; the degree formula).
- G1-6: the exact node criterion for every `m`: regular ⟺ divisible by `θ^((m−ν)/2)`, `θ = ξ₁dξ₂ − ξ₂dξ₁`; dimension
  `(m−k+1)(ν−k+1)`; nothing regular in weight `ν < m/3`; the closed form of `c(m)`.
- G1-7: `Ṽ` is the `(ℤ/2)⁸`-cover of the blow-up `Y` of the plane at the eight triple points, branched with index
  2 on 17 curves with normal crossings; the node criterion is the weight-2 rule along the exceptional lines;
  `H⁰(Ṽ, S^mΩ) = ⊕_T H⁰(Y, S^m_T)` with `S^m_T` locally free, generators written out.
- G1-10 (i), (ii): the two conditional bounds `H·C ≤ 128m(3m − 4)` and `H·C ≤ 384(4m − 2)(4m + 2)`.

## Proved given a quoted theorem (as read through a page reader)

- G1-8: `h⁰(Ṽ, S^mΩ) ≥ L₀(m)`, positive exactly from `m = 47` (`L₀(47) = 8448`, the published numbers);
  `h⁰(Ṽ, S^mΩ(−H)) ≥ L₁(m)`, positive exactly from `m = 79` (`L₁(79) = 35328`); the twist also uses the
  semistability of `Ω` (from memory).
- G1-9 (1): Miyaoka's Theorem 1.3 gives no bound on `Ṽ` or `X_exc` (`3c₂ − K² ≥ 2K²`), `K·C ≤ 165888` on `X_max`.

## Tested / computed (counts per distinct case)

- 17 curves for the local table (1 centre line, 1 line `α = β`, 3 general curves of degree 2, 3, 4, 1 cubic and 1
  conic through a triple point, 1 conic through a double point, 2 tangent conics, 6 cubics with a prescribed
  branch, 1 cubic with a cusp off the lines): every order as in the table of G1-2; sum of orders −8 in each.
- First integral: the identity for `dF` and `deg F` on 6 curves.
- Node criterion: 20 of 20 pairs `(m, ν)`; `c(m) + χ¹ =` the Riemann–Roch difference for 298 of 298 values of `m`.

## What failed or was corrected on the way

- My first expectation "order +1 at a contact of order 3" was wrong: the order on `Γ̃` is 0 (the zero is
  upstairs, order 4). The table has the right value.
- Three test curves chosen by hand had accidents (a tangency, a passage through a triple point, `τ = ∞` on a
  cell line); the coefficients were changed, and the accidental cubic through a triple point was kept as a test.
- The sign of the cross term of `N₄` (`db = −w₁/E²`).
- The class of the Jacobian divisor in G1-10 (ii) was first computed wrongly (`4m + 6`); it is `4m + 2`.

## Heuristic / obstacle / not done

- G1-5 (the parameter count `≤ 1 + g₀ − 3d/2`) is heuristic.
- G1-9 (2): the orbifold form of Miyaoka's inequality with node passages is an expected form, not a theorem
  quoted or proved (obstacle); G1-9 (3) shows the passages cannot be bounded by `ω₄`, Bézout, Plücker or the
  Hodge index theorem.
- Not done: the split of `χ_orb` and `c(m)` by character; any upper bound for `h⁰(Y, S^m_T)`; any scan beyond
  p18's (`m ≤ 9`, trivial character `m ≤ 11`); the computations at `m = 47` or `79` (about `10⁶–10⁷` unknowns per
  character: out of reach of dense elimination); quartics and higher (G1C); a check of M3-14's second
  statement; the rows of the local table at special points rest on M3-15 plus one tested curve each.
- Literature not opened: Lu–Miyaoka (1995), Langer math/0012180, Roulleau–Rousseau 1303.3377, Jouanolou,
  the Poincaré-problem papers (quoted from memory, marked). Zenodo, GitHub, MathPages, multimagie.com were
  not searched for this lane.

## Coordinator's note: ERRATUM to G1-7, consequence 2 (30 November 2026; written by an AI model, not read by a person)

Found by sub-agent g1x (`round17_tensor_scan/TENSOR_SCAN.md`, G1X-1 and its §4: 12 of 235 comparisons disagree)
and derived and confirmed by the reviewer g1xcheck (`round17_reviews/g1xcheck_tensor_scan/REVIEW_G1X.md`,
finding 1). The text of `GENUS1_BOUND.md` was NOT changed; read G1-7 (2) with this correction:

> For a twisted character `T`, with plane equations of the lines, the coefficient of `dt^K ds^(m−K)` along an
> exceptional line `E_p` may have a pole of order at most `⌊(K + n_p)/2⌋`, where `n_p` is the NUMBER of lines of `T`
> through `p` (0, 1, 2 or 3), not its parity. Equivalently replace `S^m_T` by `S^m_T ⊗ O_Y(Σ_p ⌊n_p/2⌋ E_p)`.

Decisive example (exact, reviewer): `ω₃` (character of the four corner lines) at the node over `(0:0:1)`, where
`n_p = 2`, is regular, and the parity rule rejects it. For the trivial character (`n_p = 0`) G1-7 (2) is correct
as written, and that is the only case used elsewhere in this folder. A spurious extra condition hides tensors:
any zero obtained with the parity rule in a twisted character would be unproved; no such zero is claimed in this
folder (its zeros are quoted from p18's retest, which used a first-principles chart).

Re-runs by the coordinator: `g1_local_orders.py`, `g1_node_criterion.py` from the repository root with
`python3 -I`: equal to the saved outputs, last line `# matches`. This folder was not reviewed as a whole.
