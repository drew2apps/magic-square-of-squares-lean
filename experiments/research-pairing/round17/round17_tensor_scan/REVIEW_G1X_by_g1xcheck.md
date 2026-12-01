Written by an AI model, not read by a person.

# REVIEW_G1X: hostile review of `tensor_scan_copy/` (TENSOR_SCAN.md, G1X-1 to G1X-4)

**Verdict: NOT BROKEN, with 5 corrections to the reviewed files (all of wording, status or dependency; none changes a
number) and 1 correction to the sibling note (G1-7, consequence 2), on which the reviewed note is right.**
Reviewer: sub-agent g1xcheck, 30 November 2026, about 75 minutes, tier D (AI only). The reviewer did not see how the
work was produced. Nothing below was read by a person. No novelty or priority claim; no literature search was made.

The headline claim survived every attack made here: `η₂₀` of `new20_exact.json` **is regular on `Ṽ`** by an exact
computation over `ℚ` that uses neither G1X-1 nor G1-7 nor any code of the reviewed folder; it is **not a multiple of
`ω₄⁵`**; the constant on the centre line is as stated. The upper bound "dimension exactly 2" in degree 20 was **not**
recomputed here (see "Not verified").

## Findings

1. **[major, for `/tmp/r17in/GENUS1_BOUND_g1.md`, G1-7 consequence 2; the reviewed note is right] The parity rule is
   wrong as written; the bound is `⌊(K + n_p)/2⌋`.** Derivation. In the chart `(z, h)` of the resolved node
   (below), `t := A = z²(1−h²)²`, `s := B/A = 4h²/(1−h²)²`; so over the general point of the exceptional line `t = 0`
   of the blown-up plane, `(z(1−h²), s)` are local coordinates on `Ṽ` and `t` is a square: index 2 (this re-derives
   the part of G1-7 that G1X-1 needs). A plane equation `ℓ` of a line through `p` is `t·(unit)`, so
   `√(∏_T ℓ) = t^(n_p/2)·(unit) = z'^(n_p)·(unit)` with `z'² = t`, and `c_K dt^K ds^(m−K)√(∏_T ℓ)` is
   `2^K c_K z'^(K+n_p)(unit) dz'^K ds^(m−K)`: regular iff `2·ord_t(c_K) + K + n_p ≥ 0`, i.e. pole order
   `≤ ⌊(K + n_p)/2⌋`. With `n_p mod 2` in place of `n_p` the rule is too strict by `⌊n_p/2⌋` for `n_p = 2, 3`.
   Decisive example (`check_2_independence.py`, part 4, exact): `ω₃` (character = the four corner lines) at the node
   over `(0:0:1)`, where `n_p = 2`: the blow-up coefficients have pole orders `−1, (zero), 1, 2` for `K = 0..3`; the
   parity rule allows `0, 0, 1, 1` and rejects `ω₃` there, although `ω₃` is regular there (`ω₃²` has orders
   `8, …, 2 ≥ 0` in the chart `(z, h)`; M3 §10.4 says the same). G1X-1 allows `1, 1, 2, 2` and passes; at the five
   affine nodes G1X-1 agrees with first principles 5 times of 5 (`n_p = 2, 1, 1, 0, 0`; pass, pass, pass, fail, fail).
   *Fix for G1-7 (2):* replace `S^m_T` by `S^m_T ⊗ O_Y(Σ_p ⌊n_p/2⌋ E_p)`, or keep the rule and replace `√(∏_T ℓ)` by
   the square root of the product of the strict transforms (times `E_p` for odd `n_p`). A spurious extra condition
   hides tensors: any zero obtained with the parity rule in a twisted character is unproved.

2. **[medium, status; TENSOR_SCAN.md §1 title, NOTES.md "Proved"] "G1X-1; proved" rests on the unreviewed G1-7.**
   What this review adds: the derivation in finding 1 (three lines, from the uniformisation of M3 §10.1 (4) /
   M3_PROOFS §2 (c)); and, for the trivial character, an independent computation that does not use G1X-1
   (`check_5_dimH.py`: the regular dimension from the expansions in `(z, h)`, `m = 4..12`: `1, 0, 0, 0, 1, 0, 0, 0, 1`,
   equal to the reviewed table). For twisted characters the reviewer tested one tensor (`ω₃`) at the five affine
   nodes only. **Not verified by anyone but the author:** the form of G1X-1 at `P1, P2, P3` for twisted characters
   (the terms with `−|T|`). *Fix:* status "proved given the ramification statement of G1-7 (re-derived in
   REVIEW_G1X.md, finding 1); for `T ≠ ∅` at the three nodes on `β = 0`: bookkeeping tested only through the
   orbit and square checks of §4".

3. **[minor, wording; TENSOR_SCAN.md lines 8-9 and G1X-3] "has dimension exactly 2" in the lead paragraph is
   unqualified.** The lower bound is exact (and confirmed here); the upper bound is a computation modulo 7 primes
   with `ts_core.py`, which nobody has reproduced in degree 20 (the reviewer's independent solver reproduces
   `dim H_m` and the regular dimension for `m = 4..12` only). *Fix:* "dimension 2: at least 2 exactly over `ℚ`, at
   most 2 computed modulo 7 primes (given §1 and `ts_core.py`)" in the lead paragraph, as §5 already says.

4. **[minor, exposition; §5 "Not a product"] The argument is right and covers every splitting, but it should say
   why.** Every splitting `m₁ + m₂ = 20` has a factor of degree `≤ 10`; the factors need not be character
   eigenvectors, but `H⁰(Ṽ, S^mΩ)` is the direct sum of the 256 pieces, so by the scan of all characters it is 0 for
   `m ≤ 10`, `m ≠ 4, 8`, and `⟨ω₄⟩`, `⟨ω₄²⟩` for `m = 4, 8`; the cofactor `η/ω₄^k` is then a plane tensor, regular, of
   degree 16 or 12, where the dimension is 1. So a product of two twisted tensors (14 + 6, 10 + 10, …) is excluded
   because the factor of degree `≤ 10` does not exist. The same argument gives the stronger statement "not a
   polynomial in regular tensors of lower degree". *Dependency to name in the status:* the zeros of the twisted
   characters for `m ≤ 10` (computed modulo one prime, given G1X-1 for `T ≠ ∅`, see finding 2), and dimension 1 in
   degrees 12 and 16. The same remark applies to the degree-24 bullet of §5.1 (factor of degree `≤ 12`, scan to 13).

5. **[minor; §5 and the pencil paragraph] The constant `c = −70108146911061867127` is confirmed
   (`check_2_independence.py`, part 2: both numerators vanish to order 10 on `x + y = 0` in the tangent direction
   and the ratio of the leading coefficients is this constant, identically in `x`), but it is a property of the
   representative in the file,** since `η₂₀` is defined only modulo `ω₄⁵` and up to scale. *Fix:* state the
   normalised form: `η' := η₂₀ + 70108146911061867127·ω₄⁵` vanishes on the 16 known curves, and the statement is
   "the tangent lift of every curve of genus 1 lies in a level set of `η'/ω₄⁵`, the level being 0 for the known
   ones". Also (`check_6_symmetry.py`, exact, 8 tangent points): `τ^*η₂₀ = η₂₀` for `τ: α ↔ β` with coefficients
   `a = 1, b = 0`, i.e. the file's `η₂₀` is itself invariant at the tested points, not only the plane `⟨ω₄⁵, η₂₀⟩`;
   the write-up may say so (status: tested at 8 points).

6. **[minor, dependency; pencil paragraph of §5] The logic is right; its status line should name M3-14.**
   Restriction of a regular symmetric `m`-tensor to the normalisation of a curve of genus 1 is a section of a trivial
   bundle, so `η₂₀|_C = c₁ dz²⁰`, `ω₄|_C = c₂ dz⁴`; with `c₂ ≠ 0` the function `η₂₀/ω₄⁵` is the constant `c₁/c₂⁵` on
   the tangent lift of `C`; `c ∈ ℚ` if the plane image is defined over `ℚ` (the constant depends only on the image).
   "One web" means one member of the pencil per curve, `c = c(C)`: the text says this correctly. `c₂ ≠ 0` is M3-14
   (§11.2), whose key computation (genus 2305 of the preimage of a general leaf) was, per ERRATUM_M3 §4, recomputed
   by no second agent. *Fix:* "proved given G1X-3 and M3-14 (unreviewed in part)".

7. **[note on the brief, not on the reviewed files] The test "the pulled-back tensor has no pole along `ζ = 0`" on
   the blow-up of `ℂ²_ξ` is vacuous**: every tensor of `H_m` pulls back to a regular tensor on `ℂ²_ξ` (Hartogs),
   hence on its blow-up; `ω₃` passes it. This is the trap of ERRATUM_M3. The test made here is in the chart of the
   quotient, `z = ζ²`, `h = ξ₂/ξ₁` (coordinates on `Ṽ` itself): the coefficient of `dz^j dh^(m−j)` must have order
   `≥ 0` in `z`. In that chart the second chart of the blow-up (`ξ₂ = ζ'`, `ξ₁ = ζ'h'`) has the same formulas and
   adds one point of the exceptional curve, so "both charts" was replaced by two different choices of the pair of
   lines `(A, B)` at each node, which is a real second parametrisation.

8. **[no defect found] `ts_core.py` read for lost or spurious conditions.** Checked by reading: (a) `ts_rref.c`
   and `matmul_mod`: all products are below `2^52` (entries `< 2^26`; 13-bit split, 8192 columns per block), the
   floor correction is repaired by the two comparisons: exact; (b) int64 products in the builders are reduced
   before a third factor: no overflow; (c) lines `x + y = c`: the jet of order `j` of `B_K` restricted to the line
   has degree `≤ M − j` and `M − j + 1` distinct sample points `3, 4, …` are used; (d) infinity: layer `i` of the
   `K`-th sum has degree `≤ M + K − i` in `c` and `M + K − i + 1` points are used; (e) the line `x + y = −2` is
   dropped only when the unknowns are eigenvectors of a symmetry that maps `x + y = 2` to it (`nu`, `klein`,
   `signu`), not for `sig`: justified; (f) trivial character: the four Klein eigenspaces are all computed and
   added (`192 + 3·183 = 741`; `343 + 333 + 333 + 336 = 1345`); the labels `±` may differ from the true eigenvalue
   by a global sign, which affects names only; (g) the affine node condition of §1 was re-derived
   (`mult_p ≥ o_p + 2K − m − ⌊(K+n_p)/2⌋`: agrees). Independent confirmation of the whole chain for the trivial
   character, `m = 4..12`: `check_5_dimH.py` (other prime, coefficient extraction instead of sample points, other
   chart at infinity, own row reduction, node conditions in `(z, h)`): `dim H_m = 6, 0, 10, 10, 33, 29, 68, 81, 133`
   and regular dimension `1, 0, 0, 0, 1, 0, 0, 0, 1`: 9 of 9 equal to the reviewed table. The constant `P3 = 524287`
   in `ts_core.py` is not used by any delivered result (comment misleading; cosmetic).

9. **[medium, status unchanged; §5.1, G1X-4] Degree 24.** Six basis vectors modulo `67108763` (decoded with the
   reviewed `Setup.arrays`, decoding only) pass the reviewer's first-principles test modulo `p` (9 lines, 8 nodes
   with `h` an indeterminate, `β = 0`): vectors 0, 4, 8 of the eigenspace `(+,+)`, each outside
   `span(ω₄⁶, ω₄η₂₀)` (rank 3 at 6 tangent points), vector 0 of `(−,−)`, and vector 0 of each of `(−,+)`, `(+,−)`
   (`check_3_deg24.txt`, `# matches`, 1638 s).
   Negative controls fail as they should (one of them exactly at the two nodes over `(0:1:±1)`). `ω₄⁶` and `ω₄η₂₀`
   lie in the span of the nine at 16 tangent points, and all nine basis vectors are outside the span of the two
   products (`check_3b_span.py`). So "the saved vectors are regular modulo `p`" holds for the 6 tested of 14; the
   upper bound 14 and the existence over `ℚ` were not examined. The note's own status ("computed modulo `p`, not
   lifted; dimension over `ℚ`: heuristic") is the right one and must stay; nothing downstream (no bound on `H·C`)
   may be built on it before the lift.

10. **[minor; §7 "at `P1, P2, P3` one chart each"]** This is enough (the general point of the exceptional line,
    then Hartogs on the smooth surface), and the reviewer confirms these three nodes in charts centred at them
    (finding-independent, see below). The sentence should give the reason instead of reading as a caveat.

## What was verified independently (own code, `check_*.py`; exact over `ℚ` unless said)

Uniformisation used (M3 §10.1 (4); M3_PROOFS §2 (c)): the three lines through a triple point are scaled to
`A, B, A + B`; `A = z₁²`, `B = z₂²`, `A + B = z₃²` with `z₁ = ξ₁² − ξ₂²`, `z₂ = 2ξ₁ξ₂`, `z₃ = ξ₁² + ξ₂²` (the cone
`z₃² = z₁² + z₂²` is `ℂ²/±1`); chart of the minimal resolution `z = ξ₁²`, `h = ξ₂/ξ₁`: `A = z²(1−h²)²`, `B = 4z²h²`.
The script asserts for each use that the three lines pull back to `z²(1−h²)²`, `4z²h²`, `z²(1+h²)²` up to constants.

- **`η₂₀` regular (`check_1_regularity.py`, `# matches`, 1142 s under load).** (a) Branch lines: all nine, `w² = f`,
  orders of the 21 coefficients of `dw^j ds^(20−j)` all `≥ 0`, in the original chart and again (8 lines each) in
  the three charts centred at `P1, P2, P3`: 33 line tests; 3 of the 9 repeated with a second transversal
  coordinate (identical orders). (b) Nodes: all 8 triple points, `h` an indeterminate, 46 node charts (each node
  in at least 2: two choices of `(A, B)`, and several plane charts), 21 orders each, all `≥ 0` (minimum exactly 0
  at every node); 14 more node charts through the chart `(α/E, β/E)` and charts centred at `(0:1:±1)`; a
  brute-force expansion with no use of the homogeneous structure at the 5 affine nodes for `h = 3/7, −5/2` agrees.
  The three nodes on `β = 0` were done in charts centred at them after an exact projective change of chart
  (`P1`: 2 + 3 node charts, `P2`: 4 + 3, `P3`: 6 + 2). (c) `β = 0`: after the exact change of chart its equation
  does not occur in the denominator (3 charts). The 12 double points, the points of `β = 0` on the lines (only
  `P1, P2, P3`) and the special points of the exceptional curves have codimension 2 on the smooth `Ṽ`: Hartogs.
  The order profile in `(z, h)` is not a chart invariant (it differs between parametrisations at 4 nodes); the
  sign of the minimum is.
- **Positive control:** `row1` equals `ω₄⁵` built from the closed form of M3 §10.4 (identity of the 21 numerators,
  constant 1); regular: 9 lines, 23 node charts, profile `20, 19, …, 0` at every node.
- **Negative controls:** `ω₃²`: poles of order 2 exactly over `(0:1:±1)` (62 node charts, 5 plane charts including
  a general projective one); `η₂₀ + ω₄²ω₃⁴` (an element of `H₂₀`): passes all 9 lines, poles of order 4 exactly over
  `(0:1:±1)`; the same tensor with these two nodes first sent to infinity and then treated by the procedure used
  for `P1, P2, P3`: the poles are found again (this is the control of the treatment at infinity); `η₂₀` with
  `x⁵y⁶` added to `A₁₀`: fails on 7 lines and at 5 nodes.
- **Independence (`check_2_independence.py`):** `η₂₀/ω₄⁵` takes 3 distinct values at 3 rational tangent points.
- **Centre line, line `x = y`:** as in finding 5; both numerators vanish identically on the tangent lift of `x = y`.
- **Symmetry (`check_6_symmetry.py`):** finding 5.
- **Dimensions `m = 4..12` (`check_5_dimH.py`, modulo 1048573; `check_4_dims.py`, modulo 67108763 with the
  reviewed `H_m` basis and the reviewer's exact polar conditions, `m = 4, 6, 8`):** finding 8.
- **Degree 24 modulo `p` (`check_3_deg24.py`, `check_3b_span.py`):** finding 9.
- **G1X-1 against the parity rule:** finding 1.

## Not verified

- The upper bound 2 in degree 20, and every row of the tables for `m ≥ 13`, were not recomputed (the reviewer's
  solver has no symmetry reduction; `m = 20` needs about 17000 unknowns). Only the mechanism was read (finding 8)
  and the rows `m = 4..12` reproduced.
- Twisted characters: nothing recomputed except `ω₃`; the sums over 256 characters, the orbit and square checks,
  and G1X-1 at the nodes on `β = 0` for `T ≠ ∅` rest on the author's runs.
- Degree 24: 8 of the 14 vectors not tested; no lift; the rank-of-differential statement and the upper bound 14
  not examined.
- `ts_new20_verify.py` (the lift), `ts_direct.py`, `ts_new20_exact.py`, `ts_checks.py`, `ts_summary.py` were not
  run and not read line by line; the reviewed `.txt` outputs were not regenerated.
- M3-14 / §11.2 (needed for finding 6), G1-8, G1-10 were not checked. No prior-art search.
- An identity-of-numerators version of the symmetry test was stopped after 500 s (the general projective change of
  chart of a degree-20 tensor is slow in the reviewer's engine); the test is at 8 points.
