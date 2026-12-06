Written with Claude (an AI model) for this project.

# Glossary

The labels a reader meets most often, in one or two lines, with where they live. Labels are grouped by kind;
use your browser's search. For any other label (Theorem HC, 7G-B5, NR-1, LG-C, …) run
`python3 scripts/tools/find_result.py "<label>"`: RESULTS_INDEX lists every result under all its names. Nothing here states a result: for a result's exact statement and its tier, follow the link. Where this page and [LEDGER.md](../LEDGER.md) differ,
LEDGER.md is right (the order of authority: LEDGER.md, then [RESULTS_INDEX.md](RESULTS_INDEX.md), then the topic
documents, then run notes and reviews).

## 1. Tiers and status words

| Label | Meaning | Where |
|---|---|---|
| **tier A** | A theorem checked by the Lean kernel, standard axioms only, no `sorry`, no `native_decide`. | `LEDGER.md` "Tiers" |
| **tier B** | A closure of the census (`m ≤ 1000`) by a computation outside Lean (PARI, Sage, Magma). Used for census closures only. | `LEDGER.md` "Tiers" |
| **tier C** | A written proof in this repository, checked by separate AI reviews; not yet peer-reviewed. Its computational steps are exact programs; not counted in the census. | `LEDGER.md` "Tiers" |
| **tier D (computed / experimental)** | Computed or experimental: the output of a program of this repository, a computation, a search, a sample, evidence modulo primes. Not counted. | `LEDGER.md` "Tiers" |
| **tier D (AI-written proof resting on quoted theorems)** | An AI-written proof not yet reviewed into tier C, usually because a step rests on someone else's theorem that could not be checked (e.g. "given Miyaoka's Remark G"). | `LEDGER.md` "Tiers" |
| **tier E** | A statement quoted from someone else's paper or program, with what was and was not read. | `LEDGER.md` "Tier E" |
| **tier W** | Withdrawn: claimed in an earlier commit, not claimed any more. | `LEDGER.md` "Tier W" |
| **counted** | Part of the census count (425 listed, 425 closed, 0 open). Only tier A and tier B closures of the census are counted; nothing in tiers C–E is. | `docs/DECISIONS.md`, `docs/CENSUS_TABLE.md` |
| **counting rule** | A census ratio excluded by a kernel-checked theorem with no hypotheses, passed by a separate review, counts as closed (adopted by the owner on 29–30 November 2026). | `docs/DECISIONS.md` |
| **already in repo / extends / new / withdrawn** | The four labels every new result carries since release 0.8.5, after a search of the repository ("Rule 0"). "New" means "not found in the sources searched". | `docs/RESULTS_INDEX.md`, `NOVELTY.md` |
| **Rule 0** | Search the repository before deriving anything: `python3 scripts/tools/find_result.py "<terms>"`, with several names for the same object. | `docs/RESULTS_INDEX.md` header, `CONTRIBUTING.md` |
| **by hand** | Derived or checked in writing, without a program; in this repository by an AI model (the writer or a separate AI review), unless a person is named. | `LEDGER.md` |
| **class A / class B (outputs)** | In `docs/OUTPUTS.md`: whether a committed output is regenerated and compared by CI (A) or only recorded with its command (B). Not a tier. | `docs/OUTPUTS.md` |
| **owner's decision** | A choice made by the repository's owner (`drew2apps`), never by an agent: counting a closure, a tier move, a release. | `docs/DECISIONS.md` |

## 2. The problem and its notation

| Label | Meaning | Where |
|---|---|---|
| **MSS, `IsMSS`** | A 3×3 magic square of squares. In Lean, `IsMSS a b c d e f g h i T` says that the squares of the nine roots have all eight line sums equal to `T`. | `MagicSquareOfSquares/Defs.lean`; `isMSS_iff` in `lean_rank/LeanRank/Headline.lean` |
| **roots `a b c / d e f / g h i`** | The square roots of the nine entries, row by row; `e` is the centre, `b, d, f, h` the edge cells. | `README.md` |
| **`OpenStatement`** | The formal-conjectures statement `MagicSquares.exists_magic_square_squares`, transcribed into this repository. | `MagicSquareOfSquares/Statement.lean` |
| **edge ratio `m : n`** | `\|b + d\| : \|h + f\|` in lowest terms (the census form, either order). The **signed** ratio `(b + d) : (h + f)` in one order is the form some Lean theorems state; `HeadlineCensus` turns them into the census form. | `README.md`; `lean_rank/LeanRank/HeadlineCensus.lean` |
| **census** | The list of edge ratios `m : n` with coprime `n < m ≤ 1000` that pass the congruences: 425 pairs, all closed. One row per pair in `docs/CENSUS_TABLE.md`. | `docs/CENSUS_TABLE.md`, `LEDGER.md` "Tier B" |
| **closed** | A census ratio for which no magic square of nine distinct squares exists (by Lean, tier A, or by computation, tier B). | `docs/CENSUS_TABLE.md` |
| **the 233 / the 192** | Of the 425 closures, 233 have a Lean proof (119 by the cover descent, 114 in `lean_rank/`); 192 rest on computation only (`computationOnly192`). | `lean_rank/LeanRank/HeadlineCensus.lean`; `LEDGER.md` |
| **capstone** | `census_capstone`: in Lean, a magic square of nine distinct squares with edge ratio `m : n`, `n < m ≤ 1000`, has `(m, n)` among the 192. | `lean_rank/LeanRank/Headline.lean` |
| **type of `m² + n²`** | Square, twice a square, or neither ("no square"). The 119 pairs of type "no square" are closed by the cover descent; the other 306 are the **exceptions** (`CoverDescent.exceptions`). | `docs/CENSUS_TABLE.md`; `MagicSquareOfSquares/CoverDescentTable.lean` |
| **partner (ratio)** | `(m + n) : (m − n)` (divided by 2 when `m`, `n` are both odd): the same square up to a factor 4, with the forms `F0, F8` exchanged with `L, U`. | `docs/G1_FULL_SYSTEM.md` "The system"; `MagicSquareOfSquares/CensusPartners.lean` |
| **trivial / degenerate point** | A parameter `t ∈ {0, ±1, ∞}`: a degenerate square with repeated cells. A ratio "has a trivial point" when `m² + n²` or `(m² + n²)/2` is a square. | `docs/G1_FULL_SYSTEM.md` |
| **second ratio `u : v`** | The parameter `t = u/v` read as a second edge ratio (the exchange symmetry). | `docs/G1_FULL_SYSTEM.md`; `MagicSquareOfSquares/Exchange.lean` |
| **`V`, `Ṽ` (V~)** | `V ⊂ ℙ⁸` is the surface of 3×3 magic squares of squares (six quadrics, 256 nodes, degree 64); `Ṽ` is its minimal resolution (the nodes replaced by 256 exceptional curves). | `docs/G1_FULL_SYSTEM.md`; `experiments/curves_on_the_surface/genus1_classification/G1E.md` §1 |
| **the plane `(E : α : β)`; special lines** | `V` maps finitely onto a plane. The 13 special lines are the nine cell lines, `α = 0`, `β = 0`, `α = ±β`; the centre line is `E = 0`. In an affine chart they meet a general line in 12 points plus the point at infinity ("12 affine special points"). | `experiments/curves_on_the_surface/genus1_classification/G1E.md` §0–§1 |
| **exceptional curves, conics, the 16 curves** | On `Ṽ`: the 256 curves over the nodes; the 128 conics of the locus with three distinct entries; the 16 curves of genus 1 over the centre line (no real point). | `LEDGER.md` "Genus 1, the classification" |
| **`Z` (rank locus)** | In G1E, the set where the 3×9 matrix `(N; N_x + uN_y; N_u)` of the nine 24-differentials has rank ≤ 2. (In the genus-1 notes, `Z` is also the double cover of `Ṽ` branched at the 256 nodes, G1-Z.) | `experiments/curves_on_the_surface/genus1_classification/G1E.md` §0.1; `experiments/curves_on_the_surface/genus1_bound/G1B_NOTE.md` §2 |

## 3. Forms and curves

| Label | Meaning | Where |
|---|---|---|
| **the five forms `F0, F8, F4, L, U`** | At ratio `m : n` and parameter `t = a/b`, four cells are squares identically and the other five must be squares: `F0 = m²b² + n²a²`, `F8 = n²b² + m²a²`, `F4 = s(a² + b²)` with `s = (m² + n²)/2`, `L = F4 − 2mnab`, `U = F4 + 2mnab`. | `docs/G1_FULL_SYSTEM.md` "The system" |
| **`GL`, `GU`, `G4`, `S`** | Scaled forms of `L`, `U`, `F4` used in some files (`G4 = 2S(t² + 1)`, `GL = G4 − 8mnt`, `GU = G4 + 8mnt`, `S = m² + n²`). | `docs/FOUR_POINTS.md` |
| **G1, the G1 family** | The five-form system over all ratios: the whole problem cut into curves, one curve `C(m : n)` of genus 49 per ratio (a hyperplane section of `V`). | `docs/G1_FULL_SYSTEM.md` |
| **`E⁺`, `E⁻`** | The two elliptic quotients of the genus-2 curve `y² = F0·F8·GL`; rank ≥ 1 for all ratios (`theorem1_all`). | `docs/UNIFORM_RANK.md`; `lean_rank/LeanRank/UniformRankAll.lean` |
| **`E04`, `D1`, `E0L`** | The three curves of rank 1 on which Demjanenko–Manin closes 122 census ratios: `E04: y² = x(x + 2Sm²)(x + 2Sn²)`, `D1` its companion, `E0L` the Jacobian of `y² = F0·GL` (also `E_mix`, `E_0L`). | `docs/G1_FULL_SYSTEM.md` Result 4 |
| **`E_08`, `E_LU`** | The pair curves: `E_08` is the Jacobian of `y² = F0·F8`, `E_LU` that of `y² = L·U` (the image of `E_08` under the partner map). Generic rank 0. | `docs/RESULTS_INDEX.md` R-DES-12, R-DES-25 |
| **`E_a`, `E′`, `E″`** | `E_a` is the curve `f0·g4·f8` (twice in the Jacobian of `y² = F0·F8·F4`); Lemma F calls it `E′`. `E″` is its image under the partner map (the class `LU4`). | `docs/RESULTS_INDEX.md` R-CEN-12, R-DES-25; `experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/PARITY_NOTE.md` |
| **`E_τ1`, `E_τ2`, `E_L4`, `E_1`, `E_2`, …** | Other elliptic classes of Lemma F's splitting of the genus-49 curve's Jacobian. | `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/lemma_f/PROOF.md` |
| **`τ⁺ = (2,1,1,7)`, `τ⁻ = (2,1,14,2)`** | Two tuples of classes for the four corner forms, tested by the exact local test. | `docs/RESULTS_INDEX.md` R-LOC-04 |
| **`W`** | `m⁸ + 14m⁴n⁴ + n⁸`, the octic whose primes are bad primes of the family. | `docs/G1_FULL_SYSTEM.md` Result 1 |

## 4. Methods

| Label | Meaning | Where |
|---|---|---|
| **congruence census** | Excluding ratios by residue classes: 484 classes at 34 primes leave 425 pairs with `m ≤ 1000` (`IsMSS.ratio_ne_of_le_1000`). | `MagicSquareOfSquares/G1Census1000.lean`; `docs/G1_FULL_SYSTEM.md` Results 1–2 |
| **class (of a solution)** | At a solution on the four forms `F0, F8, GL, GU` (norms of four Gaussian integers), the square-free `d > 0` such that `d` times each of eight products of those Gaussian integers is a Gaussian square (`CLASS.md` Theorem 1; `class_iff`). | `docs/CLASS.md`; `MagicSquareOfSquares/ClassLocal.lean` |
| **cover descent (four-class descent)** | Excluding a ratio by showing that no class passes the local tests at every prime; it closes the 119 pairs of type "no square". | `docs/CLASS.md`; `MagicSquareOfSquares/CoverDescent.lean` |
| **exact local test, "passes"** | Whether a tuple of classes has local points modulo every power of `p`; `Passes p …` in Lean. | `MagicSquareOfSquares/LocalLaw.lean`; `docs/COMPLETE.md` |
| **second descent; the chain** | A descent one level further, on the curves that the first descent leaves; the **second-descent chain** is the eleven-step argument that excludes nine ratios, in Lean end to end. | `docs/SECOND_DESCENT.md`, `docs/SECOND_DESCENT_CHAIN.md` |
| **five-class step** | The local step of that chain with a fifth class (that of `u + iv`). | `MagicSquareOfSquares/CensusLocalStep5.lean`; `docs/reading/FIVE_CLASS_STEP.md` |
| **rank 0** | An elliptic curve with finitely many rational points; a curve of rank 0 through which every solution passes closes the ratio (268 census closures). | `docs/G1_FULL_SYSTEM.md` Result 3 |
| **Demjanenko–Manin (DM)** | Bounding the heights of points on a curve that maps to an elliptic curve of rank 1 in two ways; it closes 122 + 18 census ratios. | `docs/G1_FULL_SYSTEM.md` Result 4 |
| **four points, four-point argument** | An explicit Demjanenko–Manin on `E0L` with four points, for curves of rank 2 or 3 (6 census closures). | `docs/FOUR_POINTS.md` |
| **two-cover descent** | Magma's descent on genus-2 curves; closes (820,799) and (889,320). | `docs/GAUSS_DESCENT.md` |
| **2-descent; full 2-descent; `QuadCert`** | Computing the 2-Selmer group to bound the rank; "full" over a field extension such as `ℚ × ℚ(i)`. `QuadCert` is the Lean checker for rank 0 by a full 2-descent over `ℚ × ℚ(√D)`. | `lean_rank/LeanRank/QuadCert.lean`; `docs/reading/FULL_DESCENTS_861_809.md` |
| **Fisher's `Θ₄`** | The descent pairing `Θ₄` of T. Fisher's "Higher descents on an elliptic curve with a rational 2-torsion point" (arXiv:1509.03234), computed exactly to prove rank exactly 1 without Magma on five curves (tier C). | `scripts/census/g1_full/rank_fisher_theta4.py`; `LEDGER.md` tier C |
| **Mordell–Weil sieve** | Excluding the remaining points on a curve of known rank by reductions modulo primes (Theorem A). | `docs/LAST_PAIR.md` |
| **Stoll's library** | M. Stoll's `EllipticCurves` (Lean), whose Mordell–Weil theorem `lean_rank/` uses for every rank statement. | `lean_rank/lakefile.toml`; `LEDGER.md` tier A |
| **symmetric differentials, `ω₄`** | Sections of `S^m Ω` on `Ṽ`; `ω₄` is the 4-differential of M3-12's proof, the nine 24-differentials (`pp_1 … pp_9`) are G1E's. | `experiments/curves_on_the_surface/genus1_classification/G1E.md`; `experiments/curves_on_the_surface/round17/` |
| **certificate** | A finite record that a program or the Lean kernel can check (rank-0 certificates in Lean; G1E's per-line and generic-line certificates). | `lean_rank/LeanRank/RankZero*.lean`; `experiments/curves_on_the_surface/genus1_classification/G1E.md` §4–§5 |
| **forge, forged claim** | A Lean file of deliberately false statements that must fail to compile at stated lines; CI checks that they fail. | `lean_rank/scripts/*Forge.lean`; `scripts/checks/LocalLawForge.lean` |
| **negative control, kill test** | A run on planted wrong input that a check must refuse. | every check's `--negative` or `--selftest` |

## 5. Named results

Each is one row of [RESULTS_INDEX.md](RESULTS_INDEX.md) (search its name); the tier given here is LEDGER.md's.

| Label | Meaning | Tier | Where |
|---|---|---|---|
| **Result 1, 1b, 2, 3, 4** | The sections of `G1_FULL_SYSTEM.md`: the bad primes, the edge norm `≡ 5 (mod 8)` law (`IsMSS.edge_norm`), the census congruences, the rank-0 quotients, Demjanenko–Manin and the quotient multiplicities. | A/B | `docs/G1_FULL_SYSTEM.md` |
| **Theorem A** | For (627,364) and (991,263), with `d = 521266`, only the degenerate solutions (Mordell–Weil sieve). Not what the census rests on (it counts the Lean proofs). A second "Theorem A" (round 6: law (b) and the local shape laws, R-DES-17, tier C) is a different result. | C | `docs/LAST_PAIR.md` |
| **Theorem C** | Two different results: in `COMPLETE.md`, the classes of `p`-adic points at every bad prime; in `LAST_PAIR.md` §9, the degenerate section has infinite order. | C (partly A) | `docs/COMPLETE.md`; `docs/LAST_PAIR.md` §9 |
| **Theorems 1, 2 (UNIFORM_RANK); Lemmas B, D** | Rank `E⁺`, `E⁻` ≥ 1 for all ratios, ≥ 2 when `m² + n²` is twice a square. | A | `docs/UNIFORM_RANK.md`; `lean_rank/LeanRank/UniformRankAll.lean` |
| **LL-2, LL-5, LL-S** | The local laws: `τ⁺` passes over `ℤ_2` iff `4 ∣ m`, over `ℤ_5` iff `25 ∣ m² + n²`; `τ⁺`, `τ⁻` pass together at every prime. | A | `MagicSquareOfSquares/LocalLaw*.lean`; `docs/reading/LOCAL_LAWS.md` |
| **S1, S2, S3** | Usually the Selmer statements of `SELMER_SQUARE.md` (the forced Selmer class 2 at square-type ratios); "Theorem S1" of research round 8 is a different result (the centre's split primes, `experiments/centre_primes/sunit_r1/SUNIT_R1.md`). "Theorem S2" of research round 8 is another one again (no seven-square configuration has centre root `pq`; R-SEV-01, `experiments/seven_squares/sunit_r2/`). | C | `docs/SELMER_SQUARE.md` |
| **R1; the three centre primes** | The centre root has two (R1) and, for nine squares, three (`centre_three_split`) distinct prime factors `≡ 1 (mod 4)`. | A | `MagicSquareOfSquares/FewSplitPrimes.lean`, `MagicSquareOfSquares/NineTwoPrimesFinal.lean` |
| **Hg5 (and HgA, HgB, Hg21, Hg41, …)** | Seven squares ("the hourglass"): the centre root is not `m·p^k·q^l` with `k + l ≤ 5`. | A (Hg5) | `MagicSquareOfSquares/SevenTwoPrimesP3Q2.lean` (`seven_hg5`) |
| **(HC1), (HC2)** | Two hypotheses of the seven-square work, checked by sweeps to `10⁸` and `10¹¹`. | D | `experiments/seven_squares/` |
| **Theorem 124** | No primitive magic square of nine distinct squares has centre root `p^k q^l` with `k, l ≤ 124`. | C | `docs/reading/THEOREM_124.md` |
| **M3-12** | The curves of geometric genus 0 on `Ṽ` are exactly the 256 exceptional curves and the 128 conics (research round 16). Some of its algebra is in Lean; the geometry is not. | C | `LEDGER.md` "Round 16"; `docs/reading/M3_12_referee_packet.md` |
| **G1Z-1, G1Z-5; T1, T2 (round 17)** | Round 17's steps: G1Z-1 (= T1) puts the tangent lift of a curve of genus ≤ 1 in the rank locus; T2 (= G1Z-5) found, modulo primes on 8 lines, that the rank locus lies over 12 special points. "Theorem T2" of research round 9 is a different result (nine squares, centre `(p^k q^l)²`, all exponents; R-NSQ-05, `experiments/centre_primes/`). | D | `experiments/curves_on_the_surface/round17/` |
| **G1-B, G1-B0** | Given Miyaoka's Remark G, a curve of genus 1 on `Ṽ` lies over a plane curve of degree ≤ 152. **Not needed by G1E.** | D (AI-written proof resting on quoted theorems) | `experiments/curves_on_the_surface/genus1_bound/` |
| **G1-Z** | The 256 nodes of `V` form an even set; the explicit double cover `Z` branched at them. | D (AI-written proof resting on quoted theorems) | `experiments/curves_on_the_surface/genus1_bound/G1B_NOTE.md` §2 |
| **Remark G** | A remark in Y. Miyaoka's paper in Publ. RIMS 44 (2008), used for G1-B's degree bound; read only through page readers. | — (quoted; no tier-E row) | `LEDGER.md` "Genus 1 (run 20)", row G1-B |
| **H16** | The hypothesis "the 16 are the only curves of genus 1"; since 0.8.5 it is Theorem G1E. | — | `LEDGER.md` "Genus 1 (run 20)" |
| **G1E** | Every curve of geometric genus ≤ 1 on `Ṽ` maps to a point or one of the 13 special lines; so the 16 curves are the only curves of genus 1, the exceptional curves and the conics the only curves of genus 0. No degree bound used. | C | `experiments/curves_on_the_surface/genus1_classification/G1E.md`; the reader packet `docs/reading/G1E_READER.md` |
| **P1 … P6 (of G1E)** | The steps of G1E's proof: P1 the regularity of the nine 24-differentials, P2 = G1Z-1, P5 the curves over the special lines, P6 a second implementation. | C | `G1E.md` §0.1, §8 |
| **Lemmas R, E, S, D; GL; LC; G1E-V** | G1E's lemmas: R (resultant orders), E (Newton-polygon lower bound), S (gcd modulo a prime as an upper bound), D (degree in `c` of the local data); GL the certificate over the generic line; LC the per-line certificate; G1E-V the step from lines to curves. | C | `G1E.md` §3–§5 |
| **G1E-12** | G1E's by-product for genus 0: a second proof of M3-12's classification by another route (with a space of tensors that contains `ω₄⁶`). | C | `G1E.md` §0 |
| **the 1977-line run** | G1E's per-line certificate on 1977 lines of a pencil; with G1-B a second passage from lines to curves. A cross-check, not a step of G1E. | D | `experiments/curves_on_the_surface/genus1_classification/run_1977/` |
| **27184** | Both sides of G1E's generic-line certificate: the sum of the lower bounds at the special points, and the gcd degree modulo a prime. | C | `G1E.md` §5 |
| **C1** | The conditional statement: given that the rational points of `Ṽ` are not Zariski dense (which the Bombieri–Lang conjecture predicts, `Ṽ` being of general type by Auel–Singer, tier E), there are only finitely many magic squares of nine distinct squares up to scaling. Its 0.8.5 form (no other hypothesis) is tier C; its 0.8.3 form (with H16) was tier D. | C (0.8.5 form) | `LEDGER.md` "Genus 1, the classification" |
| **the corollary (of G1E)** | No curve on `Ṽ` carries infinitely many 3×3 magic squares of nine distinct rational squares, given Faltings' theorem. | C | `LEDGER.md` "Genus 1, the classification" |
| **Lemma F** | Over `ℚ(m/n)` the Jacobian of the genus-49 curve is isogenous to a product of 39 atoms in 20 classes (16 elliptic). | C since 0.9.0 (passed by REV09-T, a separate AI review) | `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/lemma_f/` |
| **Δ = 1/2** | A local invariant of the edge-ratio fibration, the input of the density bound (a special case of Loughran–Smeets). | C since 0.9.0 (passed by REV09-T, a separate AI review) | `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/delta_half/` |
| **the parity barrier** | About 1 ratio in 16 has root number −1 on all four rank-0 quotients (`E_08`, `E_LU`, `E′`, `E″`); there 2-descent cannot prove rank 0 for any of them. | D (closed forms for three of the four: promoted to C in 0.9.0, tier D (second kind) since the deep review DR26, their prime-2 factors `w₂` included) | `experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/` |
| **Theorem 9.6** | `H⁰(Ṽ, S²Ω) = 0` (and the same on the double cover `Z`). | C since 0.9.0 (passed by REV09-T, a separate AI review) | `experiments/curves_on_the_surface/genus2/tierC/thm96/` |
| **the extended census** | Every ratio `1000 < m ≤ 11000` (degenerate types to 14000) with a computed closure. Not counted. | D | `experiments/census_extended/extended_table/` |
| **Theorem HC (old name Theorem FC)** | Seven squares with a fixed cofactor: for `M ≥ 1` with all prime factors `≡ 1 (mod 4)`, the configurations with centre root `M·q^l` are finitely many and are the output of an exact procedure; nothing uniform in `M` (R-SEV-05). | C | `experiments/seven_squares/hourglass_fixed_cofactor/FIXED_COFACTOR.md` |
| **7G-…, 7H-… (rounds 13, 14)** | Labels of the seven-square work: 7G (rounds 13/13b; e.g. 7G-E-1 a modular certificate, 7G-M-1 a mod-8 law on the side supports) and 7H (round 14, the cone supports; e.g. 7H-D, 7H-S, and 7H-G-2, the reduction of the 28 open supports to 12 curves `C_Λ`) (R-SEV-16 … R-SEV-23). | C or D, row by row | `experiments/seven_squares/` |
| **NR-1, NR-2, …** | The numbered routes of round 14 for the nine ratios open in 0.7.0; e.g. NR-1 for (223,167), a second rank input on the quartic `L1L3L4L6` (R-CEN-35). | D | `experiments/census/nine_ratios_routes/NINE_RATIOS.md` |
| **Θ′₃** | The pairing of `theta3_18313_120/` (a variant of Fisher's `Θ₃` as agent t11 implements it): `Θ′₃(2, 4300728497) = −1` gives rank ≤ 1 on `E⁺` of (18313,120), which then closes (R-CEN-28). | C | `experiments/census_extended/theta3_18313_120/NOTES.md` |
| **Theorem S** | Seven squares: for a finite set `S` of primes with `r` primes `≡ 1 (mod 4)`, at most `2·exp(30^15(3r + 1))` configurations up to scaling have the primitive centre root composed of primes of `S` (ineffective) (R-NSQ-08). Not the Selmer statements S1–S3. | C | `experiments/centre_primes/sunit_theorem/` |
| **X8's Theorems B, P, U (U′)** | Agent X8 (run 16), square type: B, `dim Sel₂` of `E(a, b)` and `E(b, a)` is `2 + dim ker M` for an alternating Legendre-symbol matrix (R-DES-31); P, in the prime case the Cassels–Tate pairing on `Sel₂/E[2]` is a mod-16 law (R-DES-32); U, U′, with `Cand(m, n) = {sqf(2mn)}` and an invertible Rédei matrix (or a P-law) no magic square of squares has ratio `m : n` (R-DES-33). Not `LAST_PAIR.md`'s Theorem B or round 6's. | C | `experiments/exceptional_locus/exceptional_rank/X8_REPORT.md` |
| **E(a, b)** | X8's curves `y² = x(x + a²)(x − b²)` with `a = r² + 2rs − s²`, `b = \|r² − 2rs − s²\|`, for a square-type ratio `(r, s)` (R-DES-31). | — | `experiments/exceptional_locus/exceptional_rank/` |
| **X5, X_exc** | The five-form surface `X5` (= `Ṽ`) and the exceptional surface `X_exc`: their models, fibrations, automorphisms and covers (R-DES-24, R-XG-FIB). | C/D | `experiments/exceptional_locus/xexc_geometry/XEXC_GEOMETRY.md` |
| **law (b)** | `(1, 2mn, 2mn) ∈ Sel²(E_08)` exactly when `m, n` have opposite parity and no prime `≡ 5 (mod 8)` divides `m² − n²` (round 6; with the local shape laws, that round's "Theorem A") (R-DES-17). | C | `experiments/local_laws_and_pairings/family_theorem/LAW_B_AND_FAMILY.md` |
| **Theorem F** | If `4 ∣ mn` or `m ≡ ±n (mod 8)`, and the radical of `Θ` on `S′(E_08)` is `{±1}` with an odd prime `≡ ±3 (mod 8)` dividing `mn` to an odd power (or the same on `E_LU`), no magic square of squares has ratio `m : n` (R-DES-18). Not `COMPLETE.md`'s Theorem F′. | C | `experiments/local_laws_and_pairings/family_theorem/` |
| **Theorem E** | The pair class `δ08 = sqf(mn·d0·d8)` of a four-form solution lies in an explicit set `Cand(m, n)`; Corollary E3: for every prime `p ≡ 11, 19, 21, 29 (mod 40)` the ratio `p : 4` has no four-form solution (R-DES-19; over ℤ, R-DES-21). `LAST_PAIR.md`'s Theorems E, F, G, O are other results (R-DES-02). | C | `experiments/local_laws_and_pairings/pairing_conjecture/PAIRING_CONJECTURE.md` |
| **Proposition N** | For coprime `m > n > 0` with `(m, n) ≡ (4, 3)` modulo `M_P`, the tuples `τ⁺ = (2,1,1,7)`, `τ⁻ = (2,1,14,2)` are locally soluble at every prime `p ≤ P`: no bounded set of primes kills them (R-LOC-04). | C | `experiments/local_laws_and_pairings/good_prime_mechanism/GOOD_PRIME.md` §3 |
| **LG-C** | Closed forms for the exact local test of `τ±` at every odd prime (e.g. at `q ∣ mn`, `q ≡ 1 (mod 4)`: pass iff `(7/q) = 1`) (R-LOC-25). | C + D | `experiments/local_laws_and_pairings/weak_form_tau/LG.md` |
| **the pairing conjecture** | Open: (S) at every ratio with `m² + n²` neither a square nor twice a square, every residual five-form tuple is killed by the pairings; (W) no such ratio has a five-form solution (R-PC). | conjecture | `experiments/local_laws_and_pairings/pairing_conjecture/PAIRING_CONJECTURE.md` |

## 6. Runs, releases and ids

| Label | Meaning | Where |
|---|---|---|
| **run N** | An integration cycle: agents' work merged into the repository by an integrator. The runs up to run 5 are in release 0.6.0 or earlier, runs 6–12 in 0.7.0, 13–17 in 0.8.0, 18 in 0.8.1, 18–19 in 0.8.2, 20 in 0.8.3, 21 in 0.8.4, 22–25 in 0.8.5, 26 in 0.9.0. | `CHANGES.md`; the runs of 0.8.5 as `LEDGER.md`'s opening paragraph counts them ("Runs 13, 14, 15 and 18 to 25") |
| **research round N** | A round of a long-running AI research session, outside the runs; its notes enter the repository in a later run (e.g. round 16 in run 17). | `experiments/curves_on_the_surface/round16_moonshot/`, `round17/` |
| **CI run id** | A GitHub Actions run number (e.g. 47025229518); `lean-ci/<name>` is a branch on which `lean-ci.yml` compiled a candidate Lean tree. | `docs/VERIFIED_BUILD.md`; `REPRODUCE.md` |
| **build agent, integrator, conductor** | AI agents: a build agent writes the work; an integrator (ids `i17a`, `I25`, `PROMO`, …) merges it; the conductor plans the run and writes the briefs. | `CHANGES.md` |
| **brief, task, prompt** | The task statement an agent was given by the conductor (not in the repository). | `CHANGES.md` |
| **checkpoint, hard stop, resume** | Words of an agent's working log: a saved stage, the time its session had to end, a restart after the session stopped. | the run logs (`X7_REPORT.md`, …) |
| **separate review, referee, hostile review** | A separate AI agent that did not see the work being made, given the diff and asked to break it; a referee reviews a whole release candidate. These are AI reviews, not peer review. | `reviews/README.md` |
| **review ids** | `s…`, `t…`, `v…`, `w…`, `x…`, `y…` (runs up to 6), `z7`–`z52` (runs 7–17; e.g. **z15**: exploration 4 of the pairing notes, run 11), `R17L`–`R17O` (the Lean of run 17), `R18H`, `REF*` (e.g. `REFG1E`, `REFK14`, `REF21H`), `REV25-A`/`-B`/`-C` (the hostile reviews of 0.8.5; **REV25-A** reviewed G1E), `REV09-*` (0.9.0), `panel_p1`–`p3`, `referee_run*`. | `reviews/README.md` |
| **agent ids** | Build agents `K1`–`K14` (Lean, runs 16–20), `L1`–`L12`, `X7`–`X9` (e.g. **X9**: the plain 2-descent routes of run 16), `N9`, `B2`; `H1`–`H8` are the tasks of roadmap H (run 7; e.g. **H7**'s `g4·K` step) and `I1`–`I8` those of roadmap I (run 11; e.g. **I5**: the nine curves of the rows whose closure needs a rank of exactly 1), while **H1** in 0.8.5 is the agent that hardened G1E; `h18` (the closing curves and second programs of the 192 computation-only closures, run 18), `x9k` (the extended census table, run 18), `g1e`, `g2`, `ms`, `INDEX`, `PRIOR` (run 25); `w1`–`w3` and `r1`–`r3` (the tier promotions of 0.9.0). | `CHANGES.md`; `reviews/README.md` |
| **RS, LAYOUT** | 0.9.0's restructure: LAYOUT, the planning agent whose layout of `experiments/` and `scripts/` by topic the owner approved on 4 December 2026; RS, the agent that carried it out (paths and text only). | `CHANGES.md` (0.9.0); `docs/MOVED_IN_0.9.0.md` |
| **PROMO** | The integrator of the 0.9.0 tier promotions (5 December 2026), from the bundle of the writers `w1`–`w3` and the reviews `r1`–`r3`. | `LEDGER.md`, section "Tier promotions of 0.9.0" |
| **CONFIRM** | The separate pass that checked the writers' fixes after the reviews `r1`–`r3` of the tier promotions. | `reviews/tier_promotions_0.9.0/CONFIRM.md` |
| **DOCS** | The agent that wrote 0.9.0's front page and documents, and applied the fixes of its reviews. | `CHANGES.md` (0.9.0) |
| **REV09-A, REV09-B, REV09-N, REV09-T** | The four separate AI reviews of the 0.9.0 candidate `0a7734b` (5 December 2026): REV09-A of the restructure; REV09-B as claims editor; REV09-N as a mathematician new to the repository; REV09-T, the hostile review of the seven tier promotions (17:40–18:19 UTC, about 40 minutes, with its own programs: all seven hold). | `reviews/review_rev09a.md`, `review_rev09b.md`, `review_rev09n.md`, `review_rev09t.md` |
| **REF09** | The separate pre-publication referee of the 0.9.0 candidate `f0ec4f4`, after the fixes of the four reviews. | `reviews/review_ref09.md` |
| **DR26** | The deep review of the 0.9.0 working tree (commit `5ac49ae`) by an AI referee, 5 December 2026: 17 findings with replacement text; applied in 0.9.0 except finding 2 (left as written by the owner's decision) and the parts left for 0.9.1. | `reviews/review_dr26.md`; `CHANGES.md` (0.9.0) |
| **INT27** | The integrator that applied DR26's fixes to the 0.9.0 tree (5 December 2026). | `CHANGES.md` (0.9.0) |
| **REV25-A, REV25-B, REV25-C** | The three separate hostile reviews of release 0.8.5 (4 December 2026): REV25-A of the genus-1 package (G1E's tier-C verdict), REV25-B of the whole diff as claims editor, REV25-C of the data (moonshot, Selmer sessions, parity barrier, genus 2). | `reviews/review_rev25a.md`, `review_rev25b.md`, `review_rev25c.md` |
| **REF25** | The separate pre-publication referee of the 0.8.5 candidate `be9f177`. | `reviews/review_ref25.md` |
| **long-running session** | An AI session that ran for days beside the runs (its checkpoints and rounds, e.g. the 1977-line run of round 23). | `CHANGES.md` |
| **K71, Kepler71** | An outside repository whose notes of September 2026 are cited for prior art. | `NOVELTY.md`; `docs/archive/KEPLER71_G1_AUDIT.md` |
| **RC-N, G1-25-N, R-…** | Row ids of the reconciliation of 0.8.5 (`RC-`), of `NOVELTY.md` (`G1-25-1`, `DES-07`, `CEN-04`, …) and of `RESULTS_INDEX.md` (`R-…`). | `docs/archive/RECONCILE_0.8.5.md`; `NOVELTY.md`; `docs/RESULTS_INDEX.md` |
| **the theorem count** | 5148 Lean theorems (`theorem` and `lemma` declarations: 1549 in `MagicSquareOfSquares/`, 3599 in `lean_rank/LeanRank/`), from `python3 scripts/tools/lean_theorems.py --count`. Other numbers in older records (1543, 2835, 2827, …) count other things or are of their date (`REPRODUCE.md`, "Lean"). | `scripts/tools/lean_theorems.py` |
| **pinned file** | A file whose bytes are recorded in a `SHA256SUMS` (or a certificate); it is never edited, only moved. `MANIFEST.sha256` lists every file. | `scripts/checks/verify_manifest.py`; `CONTRIBUTING.md` |
| **`<workspace>/`** | A placeholder for an AI agent's scratch folder outside the repository, in old records. | `reviews/README.md` |
