Written with Claude (an AI model) for this project.

# Three distinct primes 1 mod 4 in the centre root: a second route with exact certificates

**Tier D** (an AI-written argument with exact programs, resting on quoted ranks of elliptic curves; separate AI
reviews, not peer review). **Label: extends** the tier-A row "Theorem T2 with Lemma R1 in Lean" and the tier-C row
"Nine squares, three primes (research round 9)" of `LEDGER.md`. **No novelty is claimed: the statement is in
U. Schwarz's public notes of August 2026** (github uwe-schwarz/magic-squares-of-squares, commit d35c18fd,
`research/prime-support/three-block-squarefree.md`; AI-generated, unrefereed), and C. D. Long's notes of December 2026
(github long-mathematics/magic-square-of-squares, commit 1699c2ee, `notes/rational-points.md`; unrefereed) propose a
stronger one. What this folder adds is a second route inside this repository's pattern language, in which every step after link 1 is an exact certificate, re-derived from the matrix `K` alone by one program
(`check_all.py`); each certificate rests on a written lemma of sections 4 to 6, which `check_all.py` does not check. (Three of those lemmas, I, H and R, are kernel-checked in Lean, `MagicSquareOfSquares/ThreePrimeRelations.lean`, as divisibilities between Gaussian integers, not in the monomial forms that the certificates use; the step from one form to the other, the size lemmas, the certificates and the dictionary are not in Lean: sections 4 to 6 and 9.)

The work was done on 23 and 24 December 2026 by separate AI agents (authors PATTERN, SQUEEZE, LAST26; the relation
of link 3 was found by the reviewer REV_SQ) and reviewed by four further agents (REV_PAT, REV_SQ, REV_HALF, REV_L26), and the packaged
folder by a fifth (REV3, which re-implemented its tests from this text alone); reports in `reviews/`. No person has
read any of it.

## 1. Statement

**Statement (tier D; not proved in the sense of this repository's tiers A to C).** There is no 3×3 magic square whose nine entries are distinct squares of integers and whose centre is
`M²` with `M = M0·p·q·r`, where `p, q, r` are distinct primes `≡ 1 (mod 4)` and `M0 ≥ 1` has no prime factor
`≡ 1 (mod 4)` (`M0` is a product of a power of 2 and of primes `≡ 3 (mod 4)`, any exponents).

Hypotheses, exactly: the eight lines of the square have the same sum; the nine entries are pairwise distinct;
each entry is the square of an integer. Primitivity is **not** assumed (section 2.6). Nothing is assumed about
the order of `p, q, r` or about their residues modulo 8.

Together with the tier-A row "Theorem T2 with Lemma R1 in Lean" (at least three distinct primes `≡ 1 (mod 4)` divide
the centre root, all exponents), this gives, at tier D: the centre root has at least four prime factors `≡ 1 (mod 4)` counted with
multiplicity (four or more distinct ones, or exactly three distinct ones of which one occurs to a power `≥ 2`). It
says nothing about four or more distinct primes, nor about `M0·p²·q·r` and similar shapes.

## 2. The dictionary: from a square to a matrix `K`

### 2.1 Steps

Every 3×3 magic square with centre `c` is
`[c−b, c+a+b, c−a / c−a+b, c, c+a−b / c+a, c−a−b, c+b]`. With `n1 = |a|`, `n2 = |b|`, `n3 = n1 + n2`,
`n4 = |n1 − n2|` (after the symmetries of the square, `a, b > 0`) the entries are `M²`, `M² ± n1`, `M² ± n2`
(corners), `M² ± n3`, `M² ± n4` (edges). Nine distinct entries ⇔ `n1, n2, n3, n4` positive and pairwise different
⇔ `n1 ≠ n2`, `n1 ≠ 2n2`, `n2 ≠ 2n1`. All nine are squares ⇔ the four steps lie in
`C(M) = {n > 0 : M² − n and M² + n are squares}`.

### 2.2 `C(M)` in Gaussian integers

`M² ± n = (x ± y)²` with `x² + y² = M²`, `n = 2xy = Im(α²)`, `α = x + iy`, `N(α) = M²`. Write
`p_j = π_j·conj(π_j)` (`π_j` a Gaussian prime), `u_j = (π_j/conj π_j)²`, a point of the unit circle of infinite
order. By unique factorisation in `ℤ[i]`, `α = unit·M0·∏_j π_j^(1+k_j)·conj(π_j)^(1−k_j)` with `k_j ∈ {−1, 0, 1}`, so

    n = M²·|Im Z_k|,    Z_k = ∏_j u_j^(k_j),    k ∈ {−1,0,1}³ ∖ {0}, up to sign.

`k ↦ n` is injective up to sign, so `|C(M)| = (3³ − 1)/2 = 13`. (The prime 2 enters as `(1+i)^(2f) = unit·2^f` and
primes `≡ 3 (mod 4)` are inert: `M0` only rescales, `C(M0·m) = M0²·C(m)`.) The positive control (a) of
`check_all.py` compares the 13 pattern values with `C(M)` by brute force for `M = 1105` and `M = 1885`.

### 2.3 The matrix `K` and the equations

A square gives four patterns, the columns of a 3×4 matrix `K` with entries in `{−1, 0, 1}` (row `j` = prime `p_j`,
column `a` = step `n_a`). Signs of the steps are absorbed into the columns (`−Im Z = Im(1/Z)`), so all column signs
are enumerated, and the hypothesis is

    E1:  Im Z1 + Im Z2 − Im Z3 = 0,      E2:  Im Z1 − Im Z2 − Im Z4 = 0,      Z_a = ∏_j u_j^(K[j][a]).

Columns are non-zero and pairwise different up to sign (else a step is 0 or two steps are equal).

**Row lemma** (PATTERN; REV_PAT section 2 re-derived it). At `π_j` the valuation of `Z − 1/Z` is `−2` if `k_j ≠ 0` and `≥ 0` if `k_j = 0`, and each
of the four three-term relations `n3 = n1 + n2`, `n4 = n1 − n2`, `2n1 = n3 + n4`, `2n2 = n3 − n4` has unit
coefficients at `π_j`, so the minimum valuation is attained twice. Hence in every row the maximum absolute value is
attained at least three times: **for entries in `{−1, 0, 1}`, a row that is not zero has at most one zero.** (A zero
row is allowed by this lemma; it is excluded by a different argument, which costs a dependency: section 2.6.)
The count 356 below uses the row lemma: without it there are 273,408 matrices and 1,480 orbits (REV_PAT section 4;
reproduced by REV3); the lemma removes 1,096 of them.

### 2.4 Symmetries

(i) A row sign (conjugating `π_j`); (ii) a permutation of the rows (relabelling the primes); (iii) the two moves of
the square, `s: (k1, k2, k3, k4) ↦ (k2, k1, k3, −k4)` (`n1 ↔ n2`) and `t: (k1, k2, k3, k4) ↦ (k1, −k2, k4, k3)`
(`n2 ↦ −n2`, which exchanges E1 and E2). Column sign changes are not in the group
(they change E1, E2); all column signs are enumerated instead. A solution for any matrix of an orbit gives one for every other matrix of the
orbit with the same three primes (REV_L26 section 5(b) states and checks the argument). The 45-degree map
`(n1, n2) ↦ (n3, n4)` is not a symmetry (it would need `n` and `2n` in `C(M)`).

### 2.5 Counts

With the row lemma, and zero rows left out (section 2.6), there are 48 admissible rows, **67,968 matrices, 384 orbits: 356 of rank 3 and 28 of rank 2.**
A rank-3 matrix carries one primitive relation `μ` with `Σ μ_a·column_a = 0`, i.e. `Z1^μ1 Z2^μ2 Z3^μ3 Z4^μ4 = 1`.
Classes are orbits of pairs `(μ, c)` (meaning `Z^μ = c`, `c = ±1`) under `s`, `t`, `μ ↦ −μ` and `Z_a ↦ −1/Z_a`
(which keeps `Im Z_a` and multiplies `c` by `(−1)^(μ_a)`); a class is written by the representative of `|μ|` with
non-negative entries and its coset `c` (`+1`, `−1`, or "either" when both occur). **The 356 orbits fall into 39
classes.** `check_all.py` part (i) enumerates all this from the definitions (rows, columns, group) and compares the
result with the committed list `data/orbits_356.json`.

**Relation to the 177 supports of `nine_three_primes/`.** The tier-C folder `experiments/centre_primes/nine_three_primes/`
counts *supports*: unordered sets of four vectors of `{−1,0,1}³` up to sign, at least three extreme in each
coordinate; for `k = (1,1,1)` there are 177, 6 of rank 2 (its `classify_3.txt`). Its "vectors" are our columns and its
condition is our row lemma. `check_all.py` part (i) recomputes: the 67,968 matrices give exactly **177 supports, 6 of
rank 2, and 67,968 = 177 × 4! × 2⁴** (every ordering of the four columns and every column sign). Its 33,984 cases
(support, roles, signs) are half of the 67,968; which factor of 2 its count divides out is **not established** here. Its 101
excluded supports (Theorems N3-P and N3-Q) are not mapped orbit by orbit onto the links below: **not established**.

### 2.6 Rank 2 and primitivity

**Rank 2 (28 orbits).** `check_all.py` writes each as `K = B·C`, `B` an integer 3×2 matrix and `C` a 2×4 matrix with
entries in `{−1,0,1}` whose columns are the four vectors `(1,1), (1,−1), (1,0), (0,1)` up to sign: 28 of 28. Then
`Z_a = v1^(C[0][a])·v2^(C[1][a])` with `v_k = ∏ u_j^(B[j][k])`, points of the circle, which is the system of a centre
root `p·q`. REV_PAT section 3 shows by hand that this system has no solution with four non-zero, pairwise different
steps **for any two points of the real circle** (three-term fact `sin(x+y) = ±sin x ± sin y` forces a zero; the
case of the corners `sin(t±f)` forces a zero step
as well, and two equal steps). PATTERN and REV_PAT also solved the 28 as two-block systems
by computer (88 norm-one points, all degenerate). Review REV3 checked all 144 signed arrangements that occur by an
exact elimination (Gröbner bases over ℚ): no pair of points of the circle, real or complex, gives four non-zero steps.

**Zero rows and primitivity.** A prime `p_j` of `M` absent from all four patterns is a zero row of `K`. The row lemma
does not exclude it, and the enumeration of section 2.5 leaves it out. In square language `p_j` then divides all nine
roots; dividing by it leaves a 3×3 magic square of nine distinct positive squares whose centre root `M/p_j` has two
primes `≡ 1 (mod 4)`, which the tier-A row "Theorem T2 with Lemma R1 in Lean" excludes (that theorem assumes no
primitivity and allows any cofactor). So the statement needs no primitivity hypothesis, at the price of that dependency
(item (e) of section 7).

## 3. Link 1: 202 orbits in 12 classes (PATTERN; review REV_PAT)

For a class with a zero exponent the relation `Z^μ = ±1` involves three steps; write `a` for the index of exponent 2
(if any) and `b, c` for the others, and use the linear relation among `Im Z_a, Im Z_b, Im Z_c` that avoids the fourth
index (`n3 = n1+n2`, `n4 = n1−n2`, `2n1 = n3+n4`, `2n2 = n3−n4`).

| class (exponents on n1..n4, coset) | orbits | why no solution | curve (Weierstrass, PARI `ellrank` bounds, torsion; Cremona label) |
|---|---|---|---|
| (1,1,0,1), either | 44 | `sin(x ± y) = ± sin x ± sin y` forces a degenerate point (addition formula, all sign cases) | none |
| (0,1,1,1), either | 44 | with `A² = Z3 Z4`, `B² = Z3/Z4`: for μ = (0,1,1,1), `2 Im A = ± Im B` or `2 Re B = ± Re A`; for its image (1,0,1,1), `2 Re A = ± Re B` or `2 Im B = ± Im A` (checked per orbit: 32 and 12 orbits), so `1 − s²` and `1 − 4s²` (or `4 − s²`) squares | `y² = t⁴ + t² + 1`, `y² = t⁴ − 14t² + 1`; both Jacobian `[0,1,0,−4,−4]`, conductor 48, rank 0..0, torsion 4; 48a1 |
| (1,2,0,1) −1; (1,1,0,2) −1 | 18 + 12 | discriminant `3s²`, never a non-zero rational square | none |
| (1,2,0,1) +1; (1,1,0,2) +1 | 18 + 9 | `1 − s²`, `4 − 5s²` squares | `y² = t⁴ − 3t² + 1`; `[0,0,0,−7,6]`, conductor 80, rank 0..0, torsion 4; 80a1 |
| (0,2,1,1) −1 | 12 | discriminant identically 0, forcing `Y3 = Y2` | none |
| (0,2,1,1) +1 | 9 | `1 − s²`, `1 − 2s²` squares | `y² = t⁴ − 6t² + 1`; `[0,0,0,−1,0]`, conductor 32, rank 0..0, torsion 4; 32a2 |
| (0,1,1,2) −1 | 18 | `1 − s²`, `1 + 7s²` squares | `y² = t⁴ + 30t² + 1`; `[0,0,0,−19,30]`, conductor 56, rank 0..0, torsion 4; Cremona label not determined here |
| (1,1,1,1), either | 2 | every row full; discriminant method orbit by orbit | `y² = k(1−k)(32k² − 8k + 1)`: `[0,0,0,13,34]`, 80a4; `y² = k(1−k)(−16k² + 16k + 1)`: `[0,0,0,−107,426]`, 80a3; conductor 80, rank 0..0, torsion 4 (also the class-level `t⁴ − 3t² + 1`) |
| (1,1,2,2), either | 8 | class-level discriminant `16k² − 15k + 3` (transfer argument) | `y² = (1−k)(16k² − 15k + 3)`; `[0,1,0,−32,−12]`, conductor 528, rank 0..0, torsion 2; 528j1 |
| (2,2,1,1), either | 8 | one branch has `Im Z2 = 0`; on the other the eliminated block is rational only if `P12(t)` is a square | `y² = (s+2)(s³ + 6s² − 52s + 136)`; `[0,−1,1,0,0]`, conductor 11, rank 0..0, torsion 5; 11a3 |

Total `44 + 44 + 30 + 27 + 12 + 9 + 18 + 2 + 8 + 8 = 202`. Cremona labels were read from the LMFDB API
(`ec_curvedata`, 24 December 2026) for conductors 11, 32, 48, 80, 528; the page for conductor 56 did not load (an
interstitial), so that label is left undetermined.

**Lemma T (three-term method).** Let `Z_c = ±Z_a^(±2) Z_b^(±1)` and `λ_a Y_a + λ_b Y_b + λ_c Y_c = 0` (`Y = Im Z`,
signs absorbed so that `Y_c = sin(2A + σB)`, `A, B` the angles of `Z_a, Z_b`, `σ = ±1` the coset). Then
`P cos B + Q sin B = R` with `P = λ_c sin 2A`, `Q = λ_b + σλ_c cos 2A`, `R = −λ_a sin A`, and

    P² + Q² − R² = (λ_b + σλ_c)² − (4σλ_bλ_c + λ_a²)·s²,    s = sin A.

A rational point `(cos B, sin B)` of the circle exists only if this is a rational square; and `1 − s²` is a square.
With `s = 2t/(1 + t²)`, `A0 + A2 s²` becomes `(A0(1+t²)² + 4A2 t²)/(1+t²)²`, a quartic `y² = t⁴ + c t² + 1` up to a
square factor. Each quartic in the table has exactly four rational points (`t = 0` and the two points at infinity,
= torsion order, rank 0), all with `s = 0`: degenerate. `check_all.py` part (iv) checks the displayed identity as a
polynomial identity in `s` (after `cos² A = 1 − s²`) for all `λ ∈ {−2..2}³` and `σ = ±1` (250 cases), the five
quartic substitutions and `1 − s² = ((1−t²)/(1+t²))²`, and assigns every link-1 orbit with a zero exponent its
condition `(A0, A2)` by PATTERN's rule (counts 30, 27, 12, 9, 18, as above). The closure of (0,1,1,1) uses that the blocks are squares in the circle group: `e^(iS)`, `e^(iD)` (half sum and half
difference of the angles) are rational points because every `Z_a` is the square of a rational point when the blocks
are `(π/conj π)²`. It is valid for squares, not for larger sets of points of the circle.

**Lemma D (discriminant method, full rows).** If a row of `K` has no zero, E1, E2 read `Im(u V1) = Im(u V2) = 0` for
that block `u`, hence `G = Im(V1 conj V2) = 0` in the other two blocks. When one of them, of angle `x`, enters `G`
through one frequency `f`, `G = A cos fx + B sin fx + c0` and `D = A² + B² − c0²` must be a rational square. For
(1,1,1,1) orbit by orbit, and for (1,1,2,2) at class level, `D` is the quadratic in `κ = cos²` of the remaining
block's angle shown in the table; `κ`, `1 − κ` are squares too, which gives the curves listed; their rational points
are among `κ = 0, 1` (a block `±1` or `±i`), points at infinity, and `κ = 1/6` (not a square). (Review REV3 obtained
`D = 16k² − 15k + 3` for each of the 8 orbits of (1,1,2,2) directly, after a unimodular change of the two remaining
blocks, so that class does not depend on Lemma X; its program is `reviews/checks/rev3/t5f.py`.)

**Lemma X (class-level transfer; PATTERN, re-derived by REV_PAT section 4.1).** For a primitive `μ` take an integer
basis `K~` of the lattice orthogonal to `μ`. Every rational point of the class curve `S' ∩ {Z^μ = 1}` comes from
rational "virtual blocks" `v_j = Z^(m_j)` solving the `K~` system; for an actual `K` of the class, `Z^m` is a root of
unity only if `m ∈ ℤμ`. So if every rational solution of the `K~` system has a virtual block `±1` or `±i`, no `K` of
the class has a solution. This closes (1,1,2,2) (`K~ = [[1,1,1,1],[1,1,0,0],[1,−1,1,0]]`, `μ = (1,−1,−2,2)`) and
(2,2,1,1) (`K~ = [[1,1,1,−1],[1,1,0,0],[−1,0,0,2]]`, `μ = (−2,2,−1,−1)`). For (2,2,1,1):
`P12(t) = t¹² + 6t¹⁰ − 49t⁸ + 148t⁶ − 49t⁴ + 6t² + 1 = t⁶ h(s)`, `s = t² + 1/t²`, `h = s³ + 6s² − 52s + 136`, and
`s + 2 = (t + 1/t)²`; the curve of conductor 11 has exactly 5 rational points (`s = −2`, `s = 2` twice, infinity
twice): `t = ±1` (block `±i`) or `t ∈ {0, ∞}` (block `±1`). Both identities are checked in part (iv).

`check_all.py` part (iv) also checks that the Jacobian of each of the nine models in the table is the stated
Weierstrass curve (`c4`, `c6` equal up to `u⁴`, `u⁶` with `u` rational; Cremona's invariants `I`, `J` for quartics).
It recomputes the discriminants of Lemma D from the matrices, in exact Gaussian-rational Laurent arithmetic
(`G = Im(V1 conj V2)` at a full row, `D = 4c_f c_(−f) − c0²` written in `k`): for `K~` of (1,1,2,2),
`D = 16k² − 15k + 3`; for `K~` of (2,2,1,1), `D = 4k²` (a square identically); for each of the two orbits of
(1,1,1,1), a full row and a block with `D = 32k² − 8k + 1` (or its mirror `32k² − 56k + 25` under `k ↦ 1 − k`) or
`D = −16k² + 16k + 1`. It checks that each `K~` of Lemma X lies in its class and has index 1. What it does **not** do:
it does not redo the branch analysis of (2,2,1,1) (the formula for `|V1|²`, by sympy in PATTERN and REV_PAT), the
per-orbit form of the three-term monomial (it checks the general identity of Lemma T and PATTERN's rule), or the
automorphisms that carry each orbit of a class onto `K~` (REV_PAT `rp_transfer.py`: 8 of 8 and 8 of 8); and it does
not compute ranks: it reads them from `data/ranks_transcript.txt`, which `--pari` recomputes.

**Link 1 rests on:** (a) the ranks: PARI/GP 2.19.1 `ellrank` (a 2-descent over ℚ; lower and upper bound 0 for all
nine models), with `elltors` for the point counts; REV_PAT confirmed the eight conductors, and agent PRIOR3 checked
Schwarz's six curves separately (rank 0). (b) The hand arguments above (addition formula; Lemma T; Lemma D; Lemma X),
written by PATTERN and re-derived by REV_PAT, one review only.

## 4. Link 2: 74 orbits by Proposition Q (SQUEEZE; review REV_SQ)

Fix a row `j` with its zero in column `c`, `R_x = ∏_(i≠j) u_i^(K[i][x])` (a unit at `π_j`).

**Lemma I (leading-order cancellation).** For each relation `(columns; λ) = ((1,2,3); (1,1,−1))` (E1) or
`((1,2,4); (1,−1,−1))` (E2) that contains `c`, with `a, b` its other two columns and `ε = K[j][·]`:

    ∏_(i≠j) u_i^(m_i) = s   modulo π_j² (and modulo conj(π_j)²),    m_i = −ε_a K[i][a] + ε_b K[i][b],    s = −(λ_a ε_a)(λ_b ε_b).

*Steps.* `u_j (Z_x − 1/Z_x)` is `−1/R_x` (mod `π_j⁴`) for `ε_x = +1`, `R_x` for `ε_x = −1`, and `0` (mod `π_j²`) for
`ε_x = 0`; multiply the relation by `u_j` and by the unit `λ_a ε_a R_b^(ε_b)`. The congruence holds modulo `π_j²`, hence also modulo `π_j`; the certificates use both levels. In
integers: `p_j² | n_c`, `p_j ∤ n_a n_b`, and `p_j^l | λ_a n_a + λ_b n_b` ⇔ the binomial holds modulo `π_j^l`
(`l = 1, 2`). A corner zero gives two binomials, an edge zero one.

**Lemma C (combinations).** Binomials of one row and one level form a lattice with a sign character; congruences
modulo different primes are never combined.

**Lemmas Z, Z′ (size).** Let `(m_i) ≠ 0`, `B = ∏_i β_i^|m_i|` with `β_i = π_i` (`m_i > 0`) or `conj π_i` (`m_i < 0`),
so the monomial is `B²/conj(B)²`. If it is `s` modulo `π_j^l`: (i) `s = +1`: `p_j^l` divides `Re B` or `Im B`, so
`p_j^l < ∏ p_i^(|m_i|/2)`; (ii) `s = −1`: `p_j^l` divides `Re B ∓ Im B`, so `p_j^l < √2·∏ p_i^(|m_i|/2)`;
(iii) `s = +1`, all `m_i` even, `C = ∏ β_i^(|m_i|/2)`: `p_j^l` divides one of `Re C, Im C, Re C ± Im C`, so
`p_j^l < √2·∏ p_i^(|m_i|/4)`. The integers are pairwise coprime and non-zero because `B` is primitive of odd norm
`> 1` (its Gaussian primes are the `β_i`, never a prime with its conjugate). Z′ needs, beyond Z, only the
coprimality of the factors. The strict inequalities hold; the certificates use the weak form.

**Certificate (Proposition Q).** With `L_i = log p_i ≥ log 5`, each binomial gives one inequality

    s = +1, some m_i odd:  l·L_j <  Σ |m_i|/2 · L_i
    s = +1, all m_i even:  l·L_j ≤ (1/2) log 2 + Σ |m_i|/4 · L_i
    s = −1:                l·L_j ≤ (1/2) log 2 + Σ |m_i|/2 · L_i

A certificate is a list of binomials (row, exponents, sign) with non-negative rational weights `y_k` such that
`w = Σ y_k·(coefficient vector)` has no negative entry and `5^(Σ w_i) > 2^(Σ y_k a_k)` (`a_k = 0` or `1/2`).
**Test, as implemented in `check_all.py`:** derive the base binomials of the row from `K` by the formula of Lemma I;
check that each binomial of the chain is an integer combination of them (exponents add, signs multiply; coefficients
searched in `[−8, 8]`); build its inequality at the certificate's level (`Z`: `l = 1`; `Z′`: `l = 2`); check `w ≥ 0`
in rational arithmetic and the last comparison in integers after clearing denominators. File:
`data/link2_certificates_74.json` (REV_SQ's own certificates; 64 at level 1, 10 needing level 2).
On the 154 orbits of links 2 to 4 no combination of binomials of one row reads `1 = −1`. The bound `L_i ≥ log 5` is the
only input on the size of the primes; that the primes are distinct is used only for the primitivity of `B`. (Review
REV3: the 74 certificates still pass with `log 4` in place of `log 5`.)

**Link 2 rests on:** Lemmas I, C, Z, Z′ (SQUEEZE, re-derived by REV_SQ). Computed: the certificates, checked here.
In Lean (`MagicSquareOfSquares/ThreePrimeRelations.lean`), Lemma I is `zero_col_dvd` (`p_j² | n_c`), `lemmaI_int`
(`p_j² | λ_a n_a + λ_b n_b`) and `lemmaR_b` (`π_j²` divides the two-term sum `Φ` of section 6), for Gaussian integers and not in the monomial form above: at `π_j` and level 2 only, and only from the relation to the divisibility (the step to the binomial divides by `Q²` and by a unit, which needs `π_j ∤ Q`; the level 1, the congruence at `conj(π_j)` and the equivalence `p_j^l ∣ λ_a n_a + λ_b n_b ⇔` binomial are not stated); `p_j ∤ n_a n_b`, Lemmas C, Z, Z′ and the certificates are not in Lean.

## 5. Link 3: 54 orbits by the half relation (REV_SQ; review REV_HALF)

**Lemma H.** Let row `j` have its zero in an edge column `c ∈ {3, 4}`, `d` the other edge column, `ε_1 = K[j][1]`,
`ε_d = K[j][d]`. Then

    ∏_(i≠j) u_i^(m'_i) = t/2   modulo π_j²,     m'_i = −ε_1 K[i][1] + ε_d K[i][d],     t = ε_1 ε_d.

*Steps (REV_HALF section 1).* E1 and E2 give `n_d = 2n_1 − n_c`; `p_j² | n_c`, so `n_d ≡ 2n_1 (mod p_j²)`; with
`2i·n_x ≡ a_x (mod π_j⁴)` for the non-zero columns (`a_x = A_x` if `ε_x = −1`, `−conj A_x` if `ε_x = +1`,
`A_x = M0² ∏ π_i^(2+2K[i][x]) conj(π_i)^(2−2K[i][x])`) this is `a_1/a_d ≡ 1/2`. At the conjugate prime the constant is
`2t`, not `t/2`. In integers: `n_4 ≡ 2n_1 (mod p_j²)` when `p_j² | n_3` (resp. `n_3 ≡ 2n_1` when `p_j² | n_4`). It
holds modulo `π_j²` and in general not modulo `π_j³`. Consequence: `p_j ≡ 1 (mod 8)` (`n_1` and `n_d` are non-zero
squares modulo `p_j` and `n_d = 2n_1`).

**Bound.** With the binomial `(b, s_b)` of the row and an integer `k`, `m'' = m' + k·b`, `t'' = t·s_b^k`, `B` built
from `m''`: `π_j²` divides `G = 2B² − t''·conj(B)²`, and `p_j²` divides `N(G) = 5N(B)² − 4t''·Re(B⁴)`, which lies
strictly between `N(B)²` and `9N(B)²`; hence **`p_j < 3·∏ p_i^|m''_i|`**. If `m'' = 0` the relation reads `1 = ±1/2`
modulo `p_j`, impossible (does not occur). As an inequality: `2L_j − 2Σ|m''_i| L_i ≤ 2 log 3`.

**Certificate and test.** Each of the 54 certificates (`data/link3_certificates_54.json`) is one level-2 binomial of
Lemma I and one half relation, with rational weights. `check_all.py` derives `m'`, `t` and the binomial from `K`,
checks that the stated half relation equals `±(m' + k b)` (the sign − is the
same relation at `conj(π_j)`, with constant `2t''`; the bound depends only on `|m''|`) with sign `t s_b^k` for some
`k ∈ [−8, 8]`, and checks the
Farkas combination as in section 4 with constants `log 2` and `log 3` (`5^W > 2^(A2) 3^(A3)` in integers).

**Link 3 rests on:** Lemma H and the bound (found by REV_SQ, re-derived by REV_HALF without denominators). REV_HALF's
Lemma N* (a further exact inequality closing 10 of the 26) is **not** part of the chain.
In Lean (the same file), Lemma H is `half_int`, `half_int_dvd`, `half_int_dvd'` (integers) and `acol_cong`, `half_gauss`,
`half_gauss'` (`π_j² | a_d − 2a_1`, without the quotient `t/2`), at `π_j` only (the form at `conj(π_j)`, with constant `2t`, is not stated); the consequence modulo 8 is `two_sq_of_steps`, an arithmetic statement about integers `e, a, b` (not tied in Lean to the steps) which takes `p ∤ a` (here `p_j ∤ n_1`, from Lemma I, not in Lean) as a hypothesis and gives `p ≡ ±1 (mod 8)` without assuming `p ≡ 1 (mod 4)`; the bound and the certificates are not in Lean.

## 6. Link 4: the last 26 orbits (LAST26; review REV_L26)

Notation: `c_j = conj(π_j)`, `b_j(κ) = (π_j^(1+κ) c_j^(1−κ))²` (so `b_j(−1) = c_j⁴`, `b_j(0) = p_j²`,
`b_j(1) = π_j⁴`), `w_a = ∏_j b_j(K[j][a])`, `n_a = Im w_a`. Fix a row `j`, a relation `r`, `i1 < i2` the other rows,
`Q = p_(i1) p_(i2)`.

**Lemma R.** `V_a = b_(i1)(−ε_a K[i1][a])·b_(i2)(−ε_a K[i2][a])`, `Φ_r = Σ_(a ∈ r, ε_a ≠ 0) (−λ_a ε_a) V_a`. The exact
identity `2i·E_r = c_j⁴ Φ_r − π_j⁴ conj(Φ_r)` (plus `λ_c p_j² (W_c − conj W_c)` if column `c` of `r` has its zero in row
`j`) holds for all Gaussian integers. (a) If no column of `r` has a zero in row `j` and `E_r = 0`, then
`Φ_r = t·π_j⁴` with `t` a rational integer: `R = c_j⁴ Φ_r` equals its conjugate, `π_j⁴ | R` and `c_j⁴ | R`, so
`p_j⁴ | R`. (b) With one zero, `π_j² | Φ_r`. Local form: with `X = u_(i1)`, `Y = u_(i2)`,

    F_r(X, Y) = Σ_(a ∈ r, ε_a ≠ 0) (−λ_a ε_a)·(X^(K[i1][a]) Y^(K[i2][a]))^(−ε_a) ≡ 0   modulo π_j^e,   e = 4 (no zero) or 2 (one zero).

**Lemma E (elimination).** If `X^a Y^b g = A·F_1 + B·F_2` with `a, b ≥ 0`, `A, B ∈ ℤ[X, Y]` and `g` in one variable,
then `g(u_i) ≡ 0` modulo `π_j^(min(e_1, e_2))`. (The identities were found by Gröbner bases; the proof uses only the
identity, which is checked by expansion.)

**Lemma V (size).** `g = Σ γ_k X^k`, `γ_0 γ_d ≠ 0`, `S = Σ |γ_k|`, `G = c_i^(2d) g(u_i) = Σ γ_k π_i^(2k) c_i^(2(d−k))`:
`π_j^e | G`, `|G| ≤ S p_i^d`, and `G ≠ 0` if `|γ_0| < 25` or
`|γ_d| < 25` (`G = 0` would give `p_i² | γ_0` and `p_i² | γ_d`); hence
`p_j^(e/2) ≤ S·p_i^d`.

**Lemma B (level 2).** `u_i² ≡ 1 (mod π_j²)` ⇒ `p_j⁴ ≤ 2p_i`; `u_i² ≡ −1 (mod π_j²)` ⇒ `p_j⁴ ≤ 2p_i²`.

**Lemma Y (two-prime cycle).** `p^a ≤ C1 q^b` and `q^c ≤ C2 p^d` with `ac > bd` give `p^(ac−bd) ≤ C1^c C2^b`; the
pairs left are enumerated in integers. In all 24 cycle certificates the list is empty.

**Lemma S (substitution; orbits 1 and 5).** If (A) `π_j² | π_i⁴ + c_i⁴` and (B) `π_i² | α π_j⁴ + β c_j⁴` with
`{|α|, |β|} = {1, 2}`, then `p_j ≤ 2(α² + β²)(|α| + |β|)² = 90` and `p_i ≤ 3p_j²`. *Proof.* Put
`H = απ_j⁴ + βc_j⁴ ≠ 0` (`|α| ≠ |β|`); by (B) `H = π_i²γ`, and `p_i² ≤ N(H) ≤ (|α|+|β|)²p_j⁴` gives `p_i ≤ 3p_j²`. By (A)
and Lemma B, `p_j⁴ ≤ 2p_i²`, so `N(γ) = N(H)/p_i² ≤ 2(|α|+|β|)² = 18`. Substituting `π_i⁴ = H²/γ²` in (A) and reducing
`H ≡ βc_j⁴`, `conj H ≡ αc_j⁴` modulo `π_j²` gives `π_j² | α²γ² + β²conj(γ)²`, which is non-zero (`|α| ≠ |β|`) and of
absolute value at most `(α² + β²)N(γ) ≤ 90`; hence `p_j ≤ 90`. (This is the authors' proof, steps (1) to (6) of
section 2.6 of their report, in the reviewer's wording.) The finite check over all Gaussian
primes in that range (17,292 pairs for each of `(α, β) = (2, 1), (1, 2)`) finds no pair satisfying (A) and (B).

**Certificate and test.** `data/link4_certificates_26.json`: per orbit, the two rows, `F_1`, `F_2`, `g`, the level,
the identity `(a, b, A, B)`, the inequality and the bound (or the data of Lemma S). `check_all.py` re-derives `F_1`,
`F_2` and the level from `K`, expands each identity, checks the non-vanishing criterion, recomputes each inequality
and the bound of Lemma Y, enumerates the candidate pairs, and redoes both finite checks of Lemma S. This part follows
the authors' standalone checker (`last26/l26_check_standalone.py`), re-written.

**Link 4 rests on:** Lemmas R, E, V, B, Y, S (LAST26, re-derived by REV_L26: Lemma R as a polynomial identity in all
156 cases).
In Lean (the same file), Lemma R is `relation_identity3` (the identity, at a row without a zero), `lemmaR_a`,
`lemmaR_a_E1`, `lemmaR_a_E2` (part (a); `lemmaR_a_bound` adds `|t| ≤ 3Q²/p_j²` in squared form, which the chain does not
use) and `lemmaR_b` (part (b)); the local form `F_r`, Lemmas E, V, B, Y, S and the certificates are not in Lean.

## 7. This rests on

- (a) **Six conductors, nine models, eight curves up to isomorphism:** rank 0 by PARI/GP 2.19.1 `ellrank` (2-descent,
  bounds 0..0): 11a3 `[0,−1,1,0,0]`; 32a2 `[0,0,0,−1,0]`; 48a1 `[0,1,0,−4,−4]`; conductor 56 `[0,0,0,−19,30]`;
  80a1 `[0,0,0,−7,6]`, 80a4 `[0,0,0,13,34]`, 80a3 `[0,0,0,−107,426]`; 528j1 `[0,1,0,−32,−12]`; and the torsion orders
  from `elltors` (points found = torsion order). Transcript: `data/ranks_transcript.txt`.
- (b) The hand arguments of link 1 (addition formula, Lemmas T, D, X): PATTERN, one review (REV_PAT).
- (c) The dictionary and the row lemma (section 2): PATTERN, REV_PAT; the symmetry reduction (section 2.4): REV_L26.
- (d) The rank-2 case: REV_PAT's hand argument for two points of the circle, with the factorisation `K = B·C` checked
  by `check_all.py`.
- (e) For a zero row of `K` (a prime of `M` dividing all nine roots; squares that are not primitive): the tier-A row
  "Theorem T2 with Lemma R1 in Lean" (two primes are excluded).
- (f) Lemmas I, C, Z, Z′ (link 2), Lemma H and its bound (link 3), Lemmas R, E, V, B, Y, S (link 4): prose, each
  written by one agent and re-derived by one other.
- (g) What `check_all.py` computes: the enumeration, the partition, every certificate, the identities of link 1, the
  controls. Its correctness: one implementation (the reviewers' programs are separate and are in
  `reviews/checks/rev_*/`).

## 8. Agreement with Schwarz's proof, and what is his

Schwarz's `three-block-squarefree.md` (20 August 2026, sections 3 to 16) reduces `e = pqr` to 28 switching classes
and excludes all of them by Gaussian quotient comparisons, descents, unit-circle elimination and a height argument,
with descents on curves of rank 0; **the statement and a written argument
for it are his** (AI-generated, unrefereed). His note states more: the same exclusion for a centre root `p^k q^l r^m`
whenever every local index is 0 or extreme (his §17), so that for a centre root `p²qr` only a non-extreme `p`-index
`±1` is left (his (137)). Agent PRIOR3 (reading only, own tests) mapped our 356
orbits onto his sign classes (exact) and followed his proof on our 80 orbits of links 3 and 4: his sections 10, 11,
13, 14.2 and 16 reproduced; his coherent-triple lemma (`hourglass-sunit.md` section 4) followed but not testable on
data. His section 13 is the same comparison as our link 2 (Lemma I with Z′), his skew comparison is our half relation
(link 3), and his aligned quotient is REV_HALF's Lemma N*. Link 4 (elimination at a row without a zero) was not found, in this form, in the
files of Schwarz's archive read by PRIOR3 (`three-block-squarefree.md` and `hourglass-sunit.md`; `docs/NOVELTY.md`,
row TRI-03); his sections 12, 14.2 and 16 close the same orbits by a phase argument and a descent. Both routes exclude every orbit; PRIOR3 followed his argument on the 80
orbits of links 3 and 4 only. Long's `rational-points.md` (December 2026) proposes that a squarefree centre root
needs four primes, by Chabauty methods; not reproduced here. Search record: `docs/NOVELTY.md`.

## 9. What this does not establish, and its weak points

- It is not a statement about four or more blocks, nor about a centre root `p²qr` (or any exponent above 1).
- Every link is tier D. No person has read any of it. The reviews are by AI agents; they share the description of
  the problem they were handed.
- The reduction to 356 orbits and link 1 were reviewed once (REV_PAT). Link 1 depends on PARI's `ellrank` for the
  curves of section 7 (a); Schwarz's six curves were checked separately by PRIOR3 (rank 0).
- REV_HALF's Lemma N* and LAST26's consistency run on all 356 orbits are not part of the chain.
- Lean: the algebraic lemmas of links 2 to 4 (Lemma I, the half relation, Lemma R) are in
  `MagicSquareOfSquares/ThreePrimeRelations.lean` (30 theorems, tier A subject to the CI build and axiom audit of the release; `LEDGER.md`, row "The algebra of three primes, squarefree, in Lean"), as statements about Gaussian integers satisfying E1, E2, not about squares; no non-degenerate instance of E1 and E2 with split primes is known (four non-zero steps of distinct absolute values), so the forms with E1, E2 hypotheses are conditional (their hypotheses are shown satisfiable only for the general forms, on explicit primes with a relation that is an identity in the steps). Not in Lean: the dictionary of section 2, link 1, the size and elimination
  lemmas (C, Z, Z′, E, V, B, Y, S and the bound of section 5) and the certificates; so every link stays tier D.
- `check_all.py` does not redo the branch analysis of (2,2,1,1), the per-orbit three-term monomials or the transfer
  automorphisms of link 1 (section 3 says what it does recompute), does not compute ranks (it reads them; `--pari`
  recomputes), and searches lattice combinations only in a box `[−8, 8]` (enough for the certificates given; a
  certificate outside the box would be refused, not wrongly accepted).
- Real data contain no exact three-term relation among the steps of any `M = pqr ≤ 600,000` and no level-4 instance at
  a row without a zero, so Lemma R(a) and Lemma H are tested on real data only through their integer forms and planted
  instances (REV_L26, REV_HALF).
- The Cremona label of the conductor-56 curve was not determined here.
- The independent review REV3 re-derived 194 of the 202 orbits of link 1 orbit by orbit; for the 8 orbits of (2,2,1,1) it
  did not redo the non-degenerate branch (the one leading to `P12`) or the transfer of Lemma X. The ranks are those of
  one system (PARI `ellrank`, a 2-descent); a second system was not used.
- The finite check of Lemma S has no teeth against an error in condition (A): in its range, condition (B) alone already
  fails on every pair (REV3's mutation test).

## 10. Review findings and where they went

REV_PAT asked seven things of the authors' report ("Notes for PATTERN"); items 1, 2, 3, 6, 7 concern two-prime boxes, the
open-class genera, the search counts, alternative proofs and a header time, none of which is restated here; item 4
(say that (0,1,1,1) uses "blocks are squares in the circle group" and that the count 356 uses the row lemma) is in
sections 2.3 and 3, in this note's words; item 5 (prior art: MathPages kmath417 and Weisenberg 2023) is recorded in
`docs/NOVELTY.md`, not here. REV_SQ's remarks 1, 4, 5, 6 and its remark on the strict inequality are in section 4, in
this note's words; remarks 2, 3, 7, 8 concern counts or sections of the authors' report not restated here. REV_HALF and
REV_L26 asked for no change to the statements used here.

REV3 reviewed this folder as packaged (24 December 2026; no finding graded fatal; `reviews/review_rev3.md`). Its
replacement texts are applied word for word: F1, F2, F3, F5, F6, F7 (the proof of Lemma S; one sentence added saying
that it is the authors' proof), F8, F9, F10, F11, F12; F4 (the cycle lemma is now Lemma Y). Applied with a change:
F13 (the two files are named instead of "listed in `docs/NOVELTY.md`"); F14 (the bracketed quotations of earlier
reviews are replaced by the note's own words, as it asked); F15 (its per-orbit result for (1,1,2,2) is reported in
section 3 as the reviewer's, since `check_all.py` does not redo it); F17 ("among"). F16 is in the README.
