Written with Claude (an AI model)

# FRONTIER: the public notes of Long and Schwarz (and Tiber, through lit2) against our program

Agent FRONTIER, 24 December 2026, 16:29 to about 17:20 UTC (workspace clock). Reading and comparison only. Nothing
was pushed, published or sent; no issue, comment or contact with any author; none of their code, Makefiles or
installers was run (one small script of mine, `<workspace>/frontier_scripts/k.py`, run with `python3 -I`, computes
our class `k`, sign and admissibility for eight of Long's edge ratios). No novelty is claimed for either side.
"Not found by text search for X" is used instead of "absent". Dates are UTC.

## BOTTOM LINE (what the owner should know, ten lines)

1. **Long builds directly on the owner's own published work.** His notes cite and audit Drew Carlson's aiXiv papers 2612.00004, 2612.02329, 2612.02330 and the public Lean repository `drew2apps/magic-square-of-squares-lean` (docs `G1_FULL_SYSTEM.md`: "484 classes at 34 primes", `GAUSS_DESCENT.md`, the census in the README). His audits find no fatal gap in the curve papers and a rounding correction in the edge-ratio paper: the stated lower bounds 0.52097 and 0.45331 should read 0.5209669 and 0.4533081. Read `audits/carlson-edge-ratios.md` and `audits/carlson-curves.md` before anything else.
2. **Duplicated last night (independent agreement, no new content for us):** the étale covers of the smooth locus `(Z/2)^7` and **the orbifold group of order 2^15 = 32,768, which Long also obtains by coset enumeration** (his own verifier plus GAP, `notes/progression-covers.md`). This contradicts REPORT 15.4, which calls the coset enumeration our addition. Also duplicated: the eight progression classes, including the diagonal labels `ρ_1, ρ_2` (Long's `A, B`); the sign −1 law (Long's `diagonal-sign.md` and `eight-progressions.md`, our K.2/B2); the reformulation of A+ as "no three-term progression in `C(M)`" (Schwarz's `S_e` scan, relation `x+z=2y`); "no finite Brauer list obstructs" and "Gaussian descent fails".
3. **Dictionary, now checked against the source text:** Long's grid offsets `a, b` are our corner steps `n1, n2`. So **Long's A, B (opposite-corner gcds) = our `ρ_1, ρ_2`; Long's C, D (opposite-edge gcds) carry our class `k` (CD ≡ k mod squares); Long's R±, S± = our fine class `d1..d4`**. Long's edge ratio `x:y` is our `T` (`L = N(T)`), his `(a:b)` is our `S`, and his `e` is our centre root `M`. His "diagonal curve" is our A+ curve `D_τ`, but he works with non-square `L`, i.e. on our K branch. His "full curve" is our fibre over `T`.
4. **Where they are ahead.** (a) Prime support: Schwarz (August 2026) excludes two-prime support and `pqr`; Long has valuation rank four for every squarefree centre and at least six prime factors in rank three. Together these supersede our section 7 (prior3.md has the details). (b) Lower bounds by gcd pattern: 10^36, 10^26, 10^22. (c) A density-one exclusion of locally soluble edge ratios. (d) Finiteness, given an announced effective Vojta. (e) A whole second fibration programme (fixed slope, fixed step) that we never used.
5. **Where we are ahead:** the class-1 censuses (`e = 1` to `r ≤ 10^7` with joint class tests; mixed classes to 118,000); the sign +1 class censuses (617, 2857, ...); the counterexamples to "tables + 2-Selmer close every fibre" (`τ3`); the Chern data of `Z_9` and the seven-square cover `Z_7`; REV_CORE's graded statement; the Lean kernel statements. None of these was found by text search in their notes.
6. **The three most useful things to take.** (i) Long's 10^26 bound with "exceptions only among A, B" is exactly our class (1,1) (`ρ` free). It beats our reviewed `M > 10^24` (G11); cite it as (Q) in section 8 row 11. (ii) Long's diagonal F₂ tests and quartic sign (`edge-local-global.md`, `diagonal-tangent.md`, `diagonal-sign.md`) work fibre by fibre on our A9 surfaces: his five survivors in the box `x, y ≤ 1000` have `k` = 53617, 185921, 984041, 1163369, 913921, all admissible and of sign +1 by our definition (my computation). Run them on fibres of `W_617`. (iii) Schwarz's `pqr` proof closes our 14 classes / 80 orbits (prior3).
7. **Numbers that agree:** Long's two sign −1 removals (409:112, 827:336) are sign −1 in our sense, and his survivors are sign +1 (my computation). His unrestricted search gives `e > 2·10^15`, the same figure as our class-1 search (we also have `10^17`, with gaps). Schwarz's `S_e` is our `C(M)`: no relations for `e ≤ 5·10^8` (his) and none for `M ≤ 10^9` (ours). The fibre genera 5, 17, 49 fit Long's formula `1 + 2^{k−1}(k−2)`.
8. **What bears on A5, A8, A9.** None of their results closes or moves an assumption, because our boundaries are stated in `r(τ)` and theirs in `M`. They do give subclass bounds. A5: `M > 10^36` for the class with all eight labels trivial; `M > 10^26` for class (1,1) and for a single non-trivial `d_j`. A8: `M > 10^22` for mixed points whose four opposite pairs are coprime (ours: `M > 1.9·10^20` for every mixed point). A9: `M > 10^26` when `d = ρ = 1`, plus density-one exclusion of fibres. Every mixed point has at least two non-trivial outer labels. Their only bound covering that case is the 10^22 bound, which needs `A = B = C = D = 1`. With `ρ ≠ 1`, no bound was found by text search in their notes.
9. **Check independently against theirs (most worth it):** (i) our B2 sign −1 proof against Long's `diagonal-sign.md` (same statement, different proof; agreement would be a strong check of B2); (ii) our 8,934-fibre census and B8 against Long's local classification and 484-class table (the 484 table is the owner's, and Long reconstructed it independently); (iii) our `C(M)` search (WILD_B) against Schwarz's center-relation scan on the overlap `M ≤ 5·10^8`, including his forms `2x+y=z`, `x+2y=z`.
10. **Process point.** lit2.md had most of item 2 at 02:30 UTC and was not carried into Part II. This file should be read before any new derivation. Rows marked "from RESEARCH.md summary only" or "from lit2 only" were not verified in the note itself.

## Sources and marks

- **Long** = `long-mathematics/magic-square-of-squares`, local clone `<workspace>/untrusted/long`, commit `1699c2ee33f3d4cfab87fe2940159e6d672b9a83` (2026-12-13 01:20 UTC). Read in full: `README.md`, `RESEARCH.md`. Read at their statements: `notes/square-gcd-sieve.md`, `partial-square-gcd.md`, `coprime-projection.md`, `diagonal-sign.md`, `edge-local-global.md` (head), `audits/carlson-edge-ratios.md` and `carlson-curves.md` (heads). Text-searched: `eight-progressions.md`, `progression-covers.md`, `orbifold-and-bounded-degree.md`, `diagonal-tangent.md`, `audits/auel-singer.md`, `audits/verification.md`, and the whole `notes/` tree for the terms listed in Table B.
- **Schwarz** = `uwe-schwarz/magic-squares-of-squares`, local clone `<workspace>/untrusted/schwarz`, commit `d35c18fd28ed6606e3d0c26c833c2fc2f8c73491` (2026-08-27 11:03 UTC). Read: `README.md`, `research/prime-support/README.md`, `research/prime-support/center-relation-scan.md` (head), and the heads of `research/coupled-p2qr-scan/README.md`, `research/prime-power-rigidity/README.md` and `research/independent-2026-audit/README.md`.
- **Tiber**: only through `outputs/lit2/lit2.md`.
- **Ours**: `outputs/master/MASTER_PROOF.md` v0.5 (status box, B1–B10, §§2.5, 3.1, 4.1, 4.3, 7, 8, section 3.3's corroboration paragraph), `outputs/wall_r3/REPORT.md` (§§ bottom lines, 15.4, 15.5, the E4 paragraph), `outputs/lit2/lit2.md`, `outputs/prior3/prior3.md`. The agent reports are cited as MASTER cites them; I did not reread them.
- **Status marks in the tables.** **V** = verified in their note itself. **R** = from RESEARCH.md or README summary only. **L** = from lit2 only. Their status words are kept: "prove" (Long README), "proposed proof", "computed / computer-assisted", "conditional", "announced", "evidence only" (Schwarz). Both authors describe all their work as AI-assisted and unrefereed. Our tags are MASTER's: (P) prose, (C) computed, (Q) quoted, (A) assumption; all tier D except the Lean lines.

### Dictionary (verified in source text, V)

- Long: `x_ij² = E + i·a + j·b`, `i, j ∈ {−1, 0, 1}`, `E = e²` (`eight-progressions.md` l.17). The lines through the centre are at offsets `a, b, a+b, a−b`. The outer lines `i = ±1`, `j = ±1` have middle cells `E ± a`, `E ± b`, so `a, b` are the corner offsets, i.e. our `n1, n2`. Each central gcd equals the gcd of the two opposite roots (l.27).
- So Long `A, B` (opposite corners) = our `ρ_1, ρ_2` (`ρ = core gcd(r_1, r_2)`, MASTER §2.5). Long `C, D` (offsets `a ± b`, opposite edges) = our edge progressions `T_row, T_col`, whose class product is `k`. Long `R±, S±` (outer lines: edge, corner, edge) = our corner progressions `Q_1..Q_4`, i.e. the fine class `d1..d4`. "A gcd is a perfect square" corresponds to "our label is 1", up to the sign convention `d_G = ±G`. This settles the open dictionary question of REPORT §15.4: REV_PI1's reading is right, and lit2's "class `c` from the diagonal progressions" means Long's grid diagonals `C, D`, which are the middle row and column of the square. The two readings agree.
- Long's edge ratio `x:y` (x odd, y even, `L = x²+y²`) with `(a:b)` on the line: the edge roots `xa ± yb`, `ya ± xb` (`edge-local-global.md`) match ours, `s1·A ± s2·B` and the like from `TS`, `TS̄`, with `(x, y) = (s1, s2)`, `(a, b) = (A, B)`. Hence `L = N(T)`, his `d = core L` = our `k`, and his `H = L(a²+b²)/2 = N(T)N(S)` is our centre (my algebra, checked against MASTER §1.1). His `e` is our `M`.

## Table A. Their headline results, one row each

Relation codes: SAME, THEIRS STRONGER, OURS STRONGER, DIFFERENT OBJECT, CONFLICT, and "none" when we have no counterpart.

### A.1 Long (README and RESEARCH.md, in order)

| # | short name | their statement (paraphrase) | file | their status | ours (file, status) | relation | to settle / to use |
|---|---|---|---|---|---|---|---|
| L1 | finiteness | only finitely many primitive distinct squares, via OpenAI's announced effective Vojta and Carlson's curve classification | README | "we prove" (rests on an announced preprint) | MASTER §6: finiteness only under Bombieri–Lang, conditional; not used | THEIRS STRONGER | uses the owner's paper 2612.02329; irrelevant to non-existence; R |
| L2 | degree criterion | a non-zero polynomial of degree ≤ 7 vanishing on all rational root points exists iff no distinct square exists | README, paper | theorem in their paper | none | none | R |
| L3 | effective enumeration | a procedure that terminates and lists all primitive solutions; no certified output equation | README; `effective-enumeration.md` | proposed / not run | none | none | R |
| L4 | unrestricted search | `e > 2·10^15`; 1,574,860,884,387,649 pairs; count cross-checked | `edge-sieve.md` | computed | §8 row 5: class 1 `M > 2·10^15` (C, reproduced), `> 10^17` (gaps); `k ≤ 10^6`: `> 2·10^15`; `k > 10^6`: only `10^9` | THEIRS STRONGER for `k > 10^6`; OURS STRONGER in class 1 (10^17) | cite as (Q) for `k > 10^6` in §8; R |
| L5 | coprime opposite pairs | if all four opposite root pairs are coprime then `e > 10^22` | `coprime-projection.md` | computer-assisted proof (proposed) | our class `k = 1`, `ρ = (1,1)`, any `d` (includes mixed); mixed: `M > 1.9·10^20` (B9) | THEIRS STRONGER on that subclass (needs gcd = 1, not only label 1) | V |
| L6 | determinant search | listing in `O(B^{37/100})` bit operations | `determinant-search.md` | proposed | none | none | R |
| L7 | two-factor search | `B^{9/10}` (`B^{3/4}` if opposite pairs coprime), reference code | `two-factor-search.md` | proposed | none | none | R |
| L8 | tower bound | `M < T_10(10^17)`, or six levels under a further announced statement | `tower-bound.md` | proposed, conditional | MASTER §5.5: Long's `log M ≤ Ack(21,14)`, not used | SAME source; not used by us | R |
| L9 | genus–degree | `n ≤ 4968(2g−2)` for curves with distinct entries (Carlson's differentials) | `genus-degree.md` | proposed | none | none | uses the owner's tensor data (pinned link to the drew2apps repo, V by text search) |
| L10 | 256-point slopes, infinitely many | `≫ B²/(log B)^4` slopes have exactly 256 points (Green–Tao) | `prime-slope-families.md` | proposed, "unconditionally" | none (we use the `τ`-fibration, not slopes) | DIFFERENT OBJECT | R |
| L11 | 768 points | a square forces ≥ 768 points on its genus 321 slope curve; Chabauty–Kim would finish if ≤ 767 | `nonabelian-slope-descent.md` | proposed / conditional on an announcement | none | DIFFERENT OBJECT | R |
| L12 | one-scale Chabauty | under the rank condition the count is 256 or 768 | `one-scale-chabauty.md` | proposed | none | DIFFERENT OBJECT | R |
| L13 | 112 slopes (3-adic) | exactly 256 points on 112 slopes of a conic family | `ternary-scale.md` | proposed + certificates | none | DIFFERENT OBJECT | R |
| L14 | two slopes (2-adic) | 299:489 and 1499:2289 excluded at every height | `two-adic-scale.md` | proposed | none | DIFFERENT OBJECT | R |
| L15 | nine-line orbifold | primitive squares are Darmon points; finiteness over Q; Zariski-dense over totally real fields of degree ≤ 8 | `orbifold-and-bounded-degree.md` | proposed | MASTER §2.5: orbifold group of the nine lines with weight 2 has order 2^15 | SAME orbifold; their bounded-degree density: none on our side | V (text search) |
| L16 | BSD two steps | simultaneous non-vanishing target for the elliptic and genus 2 quotients at a slope | `bsd-and-the-two-steps.md` | target | §5.5 Heard rank ≥ 2; Lemma R2 | related, not compared | R |
| L17 | short curves | no geometrically integral curve over Q of degree ≤ 10 through a distinct square | `short-curves.md` | proposed | `special.md` (MASTER §0.1 e): over lines and conics only trivial genus 0/1 curves | DIFFERENT measure: theirs is degree ≥ 12 in `P^8` of the roots for any genus; ours classifies curves over plane lines and conics (genus 0 and 1 only). Likely THEIRS STRONGER for curves carrying a distinct square | translate a plane line or conic into its degree in `P^8`; V (theorem statement) |
| L18 | edge-ratio density | a diagonal F₂ test removes a proportion → 1 of locally soluble edge ratios (`≤ B²(log B)^{−3+√6+o(1)}` survive) | `edge-density.md` | proposed | A9 fibres (fixed `T`, `k > 1`); our class censuses on `W_617..W_5233` | THEIRS STRONGER (uniform density statement); ours: finite censuses with all four corners | apply their test to `W_617` fibres; V (statement) |
| L19 | Hasse failures | at 557:472 the full five-form system is locally soluble everywhere but the diagonal has no rational point; infinite family `4^j:1` | `edge-local-global.md` | proposed proof | `k = 533033` (prime): sign +1 and admissible in our sense (my computation), so a fibre of an A9 surface closed by them | THEIRS (we have nothing on that `k`) | V |
| L20 | second descent | of 84 locally soluble ratios (non-square norm, `x, y ≤ 1000`) 45 survive the first test and 7 both | `diagonal-tangent.md` | proposed | none in this form | none | V (numbers, l.5, l.140) |
| L21 | quartic sign (diagonal) | `∏_{p|d} Q_p(2) = (−1)^{y/4+s(L)} = 1` if `F, G, H` (centre, two opposite corners) are squares; extends Carlson Thm 6.2 without (E2) | `diagonal-sign.md` | proposed proof | K.2 sign −1 theorem: no `T, S` with `F1, F2` (or `F3, F4`) squares when `∏(2/p)₄ = −1` (B2) | **SAME** (independent proofs; same hypotheses). Check: their two removed ratios have our sign −1, their five survivors our sign +1 | best external check of B2: compare the proofs; theirs adds the `p ≡ 5 mod 8` clause; V |
| L22 | average over classes | completions per squarefree step class → 0 on average (Smith, uniform Mordell–Lang; announced Goldfeld) | `heuristic-and-rank-statistics.md` | proposed (partly announced) | §4.6 heuristic only | THEIRS STRONGER | R |
| L23 | counting | `O(√B)` by the determinant method, `O(B^{3/8+ε})` with degree ten | `center-height-determinant.md` | proposed | none | none | R |
| L24 | local sieve | four corner tests pass with probability `1/16 + O(p^{−1/2})` | `local-independence-sieve.md` | proposed | mix2.md random-pattern rate (heuristic) | related | R |
| L25 | step family 2310·square | the degree 8 cover has exactly 64 points for every admissible `a` in the square class of 2310; infinite iteration from 9240/48841 | `rank-one-step-families.md` | proposed (Heard) | none (fixed step not used) | DIFFERENT OBJECT | R |
| L26 | step 240/289 | exclusion and positive ranks unconditional; 8 points on genus 7 | `cover-step-examples.md` | proposed | none | DIFFERENT OBJECT | R |
| L27 | single quadratic | irreducibility of one quadratic at every admissible specialization ⇔ non-existence | `polynomial-obstruction.md` | target | none | none | R |
| L28 | corner-product fibres | finitely many partners per step (genus 7); rank conditions; 2,807,360,843 pairs checked | `corner-product-fibers.md` | proposed + computed | Lemma R2, Heard (§5.5, A8 "to prove") | related; DIFFERENT OBJECT | R |
| L29 | step 9240/48841 | excluded at every height (descent at 3, 5, 7; rank 0 quotient) | `cover-9240.md` | "unconditional" | none | DIFFERENT OBJECT | R |
| L30 | steps 24/25, 840/1369 | excluded | `polynomial-specialization.md`, `corner-product-genus-two.md` | proposed | none | DIFFERENT OBJECT | R |
| L31 | slopes ≤ 330 | all 33,104 reduced slopes with `v ≤ 330` have exactly 256 points | `slope-bound-330.md`, `uniform-rank.md` | verified | our analogue: every `τ` with `r ≤ 10^7` closed for `e = 1` (B7, B8) | DIFFERENT OBJECT (other fibration) | R |
| L32 | no constant factor | the generic slope Jacobian has no constant abelian factor (Frobenius certificate) | `no-constant-slope-factor.md` | proposed | octa.md: no map to a fixed curve of genus ≥ 1 (numerical) | similar conclusion, different object | R |
| L33 | 126 families | only 22 can give rank 0 for `v > 16`; four rank-one genus 2 Jacobians jump together infinitely often | `generic-slope-ranks.md` etc. | proposed | none | none | R |
| L34 | 312 classes | a square on a slope gives 312 independent divisor classes on the 321-dimensional Jacobian | `slope-jacobian.md` | proposed | none | none | R |
| L35 | conditional height | finite bound via Alpöge's announced special set + Carlson | `conditional-height.md` | conditional | §5.5, not used | SAME source | R |
| L36 | all eight gcds square | `e > 10^36` | `square-gcd-sieve.md` | computer-assisted (proposed) | our trivial twist of `Z_9` (`k = 1`, `d = 1`, `ρ = 1`), inside W.1; ours for class (1,1): `M > 10^24` (G11, reviewed), `> 10^28` (gen.md, controls only) | THEIRS STRONGER for `ρ = 1` | §3.3 already cites it, "classes not matched": now matched; V |
| L37 | seven square gcds | `e > 10^26` if ≥ 7 gcds are squares, or the exceptions lie only among `A, B`, or only among `C, D` | `partial-square-gcd.md` | computer-assisted (proposed) | "only A, B" = **our class (1,1)** (`ρ` free, `k = 1`): ours `> 10^24` reviewed. "Only C, D" = `W_k` with `d = ρ = 1` (inside A9). One `d_j ≠ 1` = W.1/W.2 (inside A5) | THEIRS STRONGER than our reviewed bound; our unreviewed 10^28 would be stronger | take into §8 row 11 as (Q); V |
| L38 | rank pair without gcd hypothesis | `E_{r²}` and `E_{−s²/r²}` both have positive rank | `partial-square-gcd.md` | proved there | Lemma R2 (`rank E_{f·ab} ≥ 2`), Heard | related | compare `(r, s)` with our `T²/L` (lit2 Q3); V |
| L39 | eight progressions | quartic product over `CD` is +1; a centre prime ≡ 5 mod 8 forces a non-residue in an outer gcd; if the outer gcds are squares, every prime of `e` is 1 mod 8 | `eight-progressions.md` | proposed | K.2 (B2) = the product law (SAME); Law N (`e = 1` ⇒ primes of `N(τ)` ≡ 1 mod 8) is related to the last clause | SAME / related | does their clause need all four outer gcds while Law N needs only `d1 = d2 = 1`? check; V (text search) |
| L40 | sign directions | at least three directions of the same parity | `balanced-directions.md` | proposed | none | none | R |
| L41 | angular progression | a relation forces two primes to exponent ≥ 97 | `angular-progression.md` | proposed | none | none | R |
| L42 | rank three ≥ 6 factors | excludes `p³qr`, `p²q²r`, `p⁴qr`; `p²qrs` forces rank four | `rank-three-five-factors.md` etc. | proposed | §7: `Ω1 ≥ 3`; `Ω1 = 3` ⇒ `M0·pqr`, 14 classes open | THEIRS STRONGER | prior3.md; R |
| L43 | `p²qr` | excluded (Schwarz's 134 → 16, then all 16) | `rank-three-intermediate.md`, `audits/schwarz-p2qr.md` | proposed | none | THEIRS | prior3; R |
| L44 | `p^k qr` | intermediate exponent `m > k/3` | `three-prime-small-intermediate.md` | proposed | none | none | R |
| L45 | paired Wronskian | one exceptional direction: gcd `< 2^300`, double-exponential centre bound | `paired-wronskian.md` | proposed | none | none | R |
| L46 | exceptional primes | exponent ≥ 51; `101g ≤ N`, `g² < 4N` | `rank-three-one-direction.md` | proposed | none | none | R |
| L47 | rank four for squarefree centres | valuation rank four if every exponent is `0` or `±k`; so every squarefree centre | `rational-points.md`, `rank-three-*.md` | proposed proof | §7.3 (four primes: 1,752 orbits open, unreviewed) | THEIRS STRONGER | prior3; R |
| L48 | the two curves | genus 3: exactly four points; genus 2: 14 points, any other has height `> 2·10^15` | `rational-points.md`, `genus-two-height.md` | proposed | none | none | R |
| L49 | covers of the smooth locus | `π₁ = (Z/2)^7`; seven double covers from the eight gcds; group order ≤ 32,768 by their own coset enumerator, 32,768 by GAP twice; irregularity 0 | `progression-covers.md` | proposed proof + finite computation | §2.5: order 2^15 by coset enumeration (two agents), `(Z/2)^7`, `Z_9` with 128 sheets, `q = 0`, no further covers | **SAME** (incl. the method). Ours adds the Chern numbers of `Z_9` and the seven-square analogue (Table B) | correct REPORT 15.4 ("what Part II adds is ... coset enumeration"); V |
| L50 | mixed-prime descent | removing `P` with ≤ 2 primes gives `m ≤ 4P^5`; 15 moves excluded | `mixed-prime-descent.md` | proposed | descent.md: "NO for all five sources" | SAME direction (no descent), different mechanisms | R |
| L51 | valuation rank ≥ 3; counting | the exponent matrix has rank ≥ 3; `≫ Y/(log Y)^{3/4}` centres excluded | `valuation-rank.md`, `quartic-reciprocity.md` | proposed | §7.1 `Ω1(M) ≥ 3` | THEIRS STRONGER (≥ 3 distinct primes) | R |
| L52 | Brauer–Manin | proper Br mod constants finite; no finite list obstructs; infinite dyadic family equivalent to the problem | `brauer-manin.md`, `dyadic-reconstruction.md` | proposed | §0.1 (REV_CORE, ARGUED), A5 (viii), bm_r3 | SAME (one row only; prior3 F) | L, R |
| L53 | Gaussian descent | removing a common prime layer breaks the relation; ≤ 2 rotation classes impossible | `gaussian-descent.md` | proposed | descent.md | SAME conclusion | L |
| L54 | prime-valuation bound | `p^{k+2r} < 2√2·e` | `prime-bounds.md` | proposed | squeeze Lemmas Z, Z′, Prop. G (`p² ≤ √2·N(σ)`) | related (size bounds at centre primes dividing a step) | compare; R |
| L55 | multiplication | simultaneous multiplication on Robertson's three points fails | `multiplication-obstruction.pdf` | proposed | none | none | R |
| L56 | audits | BTVA inequality needs a hypothesis (repaired); Auel–Singer 518 fails (63 positive directions; repair 424); Carlson curve papers: no fatal gap; Carlson edge ratios: rounding correction | `audits/*.md` | audits | bridge_surf §5: 518 inconsistent with the K3 table, ≤ 456 (estimate 426); `verification.md` attributes "426" to a separate preprint | SAME verdict on 518, different reasons | owner: read the Carlson audits; V (heads) |
| L57 | lines through a square | every line through a valid square lifts to curves of genus 49, 129 or 321 | `lines-through-solutions.md` | proposed | fibre genera 5, 17, 49 (A5 evidence) | partly SAME (49 = full fixed-`T` curve; formula `1 + 2^{k−1}(k−2)`, lit2) | R |

### A.2 Schwarz (README and research index)

| # | short name | their statement | file | their status | ours | relation | to settle / use |
|---|---|---|---|---|---|---|---|
| S1 | two-prime support | no primitive centre root on exactly two primes, any exponents | `prime-support/two-block-exponent-one.md` | proof (unrefereed) | §7.1: `p^a q^b` excluded for small `(a, b)` only (computed); others open | THEIRS STRONGER | prior3; R |
| S2 | semiprime | `e = pq` impossible | `squarefree-semiprime.md` | proof | §7.1 `M0·pq` (prose) | SAME | R |
| S3 | three blocks | three prime-power blocks impossible when every local index is balanced or extreme; so `pqr` impossible | `three-block-squarefree.md` (20 August 2026) | proof | §7.2: 14 classes / 80 orbits open | THEIRS STRONGER | prior3 reproduces the class map; R |
| S4 | `p²qr` | 134 weighted classes → 16 survivors | `three-block-p2qr.md` | proof (filters) | none | THEIRS | R |
| S5 | centre-relation scan | for every `e ≤ 5·10^8`, no 111 (`x+y=z`) or 211 (`2x+y=z`, `x+2y=z`, `x+z=2y`) relation in `S_e` | `center-relation-scan.md` | "evidence only" | WILD_B: no 3-term AP and no Schur triple in `C(M)` for `M ≤ 10^9` (two programs). `S_e = C(M)` | SAME objects; OURS STRONGER in range, THEIRS more relation shapes | rerun the two extra shapes to `10^9` (cheap); V |
| S6 | rational-parameter scan | 383,106,118,780 pairs through hypotenuse 5,500,000; no 111/211 | README | evidence only | none | none | R |
| S7 | coupled scan | all 134 classes, `p, q, r ≤ 2·10^4` (`e ≤ 8·10^16`); 16 survivors to `1.4·10^5` (`e ≤ 1.2·10^19`) | `coupled-p2qr-scan/README.md` | complete scans | none | none | V (table l.86–89) |
| S8 | modular rigidity | 10 of 16 survivors force small auxiliary primes to divide all four offsets (16 divides them for six) | `coupled-p2qr-scan/rigidity.md` | proved + verified | none | none | R |
| S9 | 2-adic lifting | regular branches never die; witnesses lifted to `2^60` | `prime-power-rigidity/README.md` | computed | none | none | V (head) |
| S10 | literature audit | Müller 2026 covers only the Euler condition; Hill's claimed proof has a coefficient gap | `independent-2026-audit/README.md`, `literature-audit.md` | audit | Hill gap via Tiber (lit2 Q5 item 26); Müller not found by text search in MASTER | SAME on Hill | V (head) |
| S11 | incomparable heights | a third-party B6 root-box search to `R = 10^6` is not a centre-root bound | same | audit | §3.3 cites MagicNumbers `10^15` | caution applies to our citations too | V |
| S12 | S-unit normal form | every 111/211 relation is orientation-frustrated | `hourglass-sunit.md` | proof | none | none | prior3 read §4; R |

### A.3 Tiber (from lit2 only)

| # | item | statement | ours | relation |
|---|---|---|---|---|
| T1 | Brauer NO-GO | three Brauer routes ruled out (September 2026) | §0.1, bm_r3 | SAME; L |
| T2 | explicit torsor | `(μ₂)^88` torsor has infinitely many locally soluble twists; one family killed by `x⁴ + y⁴ = 2` | none | L |
| T3 | search | `10^15` | §8 row 5 | weaker than ours; L |
| T4 | Hill audit | gap | as S10 | SAME; L |

## Table B. Our items with no counterpart found in their notes

Search scope: all `*.md` in both clones; `grep -E -i`, file counts recorded at 16:35 UTC.

| our item | where (status) | search terms used | finding | how sure |
|---|---|---|---|---|
| Lean kernel statements `IsMSS.primitive_factorization`, `edge_norm`, `G1.isSquare_norm_mod` | B5 | `Lean`, `drew2apps`, `mathlib` | Long **links the owner's Lean repository docs** (`G1_FULL_SYSTEM.md`, `GAUSS_DESCENT.md`, README census) as sources and reconstructs the 484 classes himself; no Lean re-check of ours. His own Lean is the Vojta input file | high |
| `e = 1` census to `r ≤ 10^7`, joint class tests (8,934 fibres, 2,266,260 pairs) | B7, B8 | `10^7`, `8,934`, `fine class`, `Cassels`, `Selmer` | not found; "Cassels" appears only for the step-9240 curve (`step-9240-rank.md`, `cover-9240.md`); "Carlson's census" is cited for edge ratios | high |
| `τ3` counterexample to "tables + 2-Selmer close every fibre" | §4.4 | `5630393`, `tau3` | not found | high |
| mixed census to 118,000 | B9 | `118,000`, `79,000`, `mixed` | not found ("mixed" occurs in other senses) | high |
| sign +1 censuses | A9 evidence | `617`, `2857`, `3089`, `5233` | not found (5233 occurs in Schwarz only as a number in `three-block-p2qr.md` l.818, another context) | high |
| A+ (seven squares) on class 1 and the six fibres on the untwisted `Z_7` | §4.3; REPORT E4 | `seven square`, `seven entries`, `square norm` | **partly present**: Long's `diagonal-sign.md` ("seven square entries") and the diagonal curve are A+ for non-square `L`; the class-1 case (`L` a square) and the six fibres were not found | medium |
| orbifold group 2^15 by coset enumeration | §2.5 | `32,768`, `coset` | **found**: Long, `progression-covers.md` | high (not ours alone) |
| `Z_9` invariants (`K² = 73728`, `e = 49152`, `χ = 10240`), `Z_7` (order 2^10, `(Z/2)^4`) | §2.5 | those numbers; `seven lines`; `simply connected` | not found ("simply connected" appears only for the resolution, citing Auel–Singer) | high |
| REV_CORE graded statement on the trivial class (no fixed finite prime set, CRT fibres `4P+i`, heuristic `10^−37`) | §0.1 | `Chinese remainder`, `trivial class`, `finite set of primes` | the CRT hits are in other contexts (sieves, genus 2 height). The analogue at surface level (every finite dyadic depth passable) is Long's `dyadic-reconstruction.md` | medium-high |
| `ρ` test on census fibres (B10) | B10 | gcd `A, B` usage | Long defines `A, B` and uses them in laws and bounds; no fibre census with them found | medium |
| modular bridge negative (66 curves) | bridge_mod | `Mazur`, `Rouse`, `Kenku`, `Najman`, `isogeny` | Mazur etc. occur in three slope notes (torsion of slope curves), not as a bridge test | medium |
| case tree, swap lemma, conditional theorem A5/A8/A9 | §§2–4 | `swap`, `case` | no comparable packaging | high |

## Table C. Numbers to compare directly

Translation: Long's `e` = our `M` (centre root). In class 1, `M = N(τ)N(σ) > r(τ)²·r(σ)²`. A fibre bound `r(τ) > R` gives only `N(τ) > R²`; the smallest normalized `σ` (`2 + i`) has `N(σ) = 5`.

| quantity | theirs | ours | implication |
|---|---|---|---|
| unrestricted centre | `e > 2·10^15` (Long, computed) | class 1: `> 2·10^15` reproduced, `> 10^17` with gaps; `k ≤ 10^6`: `> 2·10^15`; `k > 10^6`: `> 10^9` only | theirs gives ours for `k > 10^6`; ours is stronger in class 1. Neither implies a fibre closure |
| `e = 1` (W.1) | none specific; subclasses below | `r(τ) > 10^7`, so `M > 5·10^14` | Long's `2·10^15` is stronger as an `M` bound; our fibre bound is not implied by any `M` bound |
| mixed (W.3) | `e > 10^22` if the four opposite pairs are coprime (Long) | both `r > 118,000`, so `M > 1.9·10^20` (all mixed points) | theirs is stronger on its subclass; ours covers every `ρ` |
| class (1,1) = all four `Z_j` squares | `e > 10^26` ("exceptions only among A, B") | `M > 10^24` (G11, reviewed); `> 10^28` (gen.md, controls only) | theirs beats our reviewed number |
| trivial twist of `Z_9` (all eight labels 1) | `e > 10^36` | contained in class (1,1) | theirs only |
| one `d_j ≠ 1`, all else 1 | `e > 10^26` | inside W.1/W.2 (`r > 10^7`) | subclass bound for A5 |
| `W_k` with `d = ρ = 1` | `e > 10^26` | `k ≤ 10^6`: `> 2·10^15`; 617, 2857, 5233: `> k·10^16` | subclass bound for A9 |
| `C(M)` / `S_e` relations | none for `e ≤ 5·10^8` (111 and four 211 shapes) | no AP, no Schur triple for `M ≤ 10^9` | consistent; ours larger range, fewer shapes |
| local classes | 484 forbidden classes at 34 primes (owner's table, reconstructed by Long); diagonal: forbidden classes at 7, 23, 47 (lit2) | admissibility `(k/7) = (k/31) = (k/47) = +1` (Lean); fibre tables at the 80 primes `l ≡ 1 mod 4`, `l ≤ 1000` | same source for the 484. The prime 23 (diagonal) versus 31 (ours, full system): different curves; not reconciled (L) |
| admissible sign +1 `k` | not found by text search for 617, 2857, 3089; his survivors' `k`: 53617, 185921, 984041, 1163369, 913921, and 533033 for 557:472 | 617, 2857, 3089, 3257, 3761, 4001, 4097, 4201, 4657, 4937, 5233, 5737, ... | his `k` are admissible of sign +1 in our sense (my script), i.e. A9 surfaces |
| sign −1 | 409:112 (`k` = 7193), 827:336 (`k` = 31873) removed by the sign law | sign −1 by our definition (my script) | SAME law |
| genus | 5 (diagonal), 49 (full), 7 / 49 (step), 321 (slope); lines lift to 49, 129, 321 | fibre curves 5, 17, 49 | 5 and 49 agree (`1 + 2^{k−1}(k−2)`) |
| rational points | 256 on slope curves; genus 3 curve 4, genus 2 curve 14 | `D_τ`: 16 degenerate points; genus 2 `D_t`: 6 known plus extras (wild_a) | different curves; no comparison possible |
| covers | `(Z/2)^7`, 128 sheets, order 32,768 | the same | SAME |
| Picard (Auel–Singer) | 518 fails; repair 424; "426" in another preprint | ≤ 456, estimate 426 | consistent: 518 rejected by both |

## Table D. Their open questions and routes, beside A5, A8, A9

| their open question / route (as stated) | source | A5 (`e = 1`, `r > 10^7`) | A8 (mixed, both `r > 118,000`) | A9 (sign +1 `W_k`) |
|---|---|---|---|---|
| is the finite list empty? | Long README | special case | special case | special case |
| a certified low-degree exceptional equation | RESEARCH, effective enumeration | would settle it | would settle it | would settle it |
| can a finite Gaussian exponent matrix of rank 3 or 4 satisfy the two offset relations with distinct entries? ("shared open question") | RESEARCH, three further routes | not a special case; their results give necessary conditions (rank ≥ 3, ≥ 6 factors in rank 3) on any counterexample | same | same |
| uniform irreducibility of the quadratic | `polynomial-obstruction.md` | would settle it | would settle it | would settle it |
| do suitable quotients cover every rational slope? | RESEARCH, elliptic curves | other fibration; would settle all three | same | same |
| the density-zero remainder of locally soluble edge ratios "could still contain exceptions" | `edge-density.md` | their statement is for edge ratios in general; class-1 coverage not checked | as A5 | **A9's fibres are inside this remainder**: their density-one result bears on A9 and does not close it |
| two or more non-square outer gcds (no bound on record; lit2) | lit2 Q3 | — | **every mixed point has at least two non-trivial `d_j`, so A8 lies in this case**. The one exception on record is Long's 10^22 for coprime opposite pairs (`A = B = C = D = 1`, outer gcds free); A8 with `ρ ≠ 1` has no bound of theirs | — |
| Schwarz: general intermediate index; the 16 `p²qr` signatures | Schwarz README | necessary conditions only | same | same |
| Brauer–Manin: finite lists fail; fixed twists and integrality not decided | `brauer-manin.md` (L) | MASTER §2.5 (a): Brauer–Manin on twists of `Z_9` is the remaining formal route; Long leaves fixed twists open, so it is not done there | same | wildE / bm_r3 found nothing; Long has not computed one either |

**Does any of their results move a boundary?** No. A5 and A8 are stated in `r(τ)`, `r(σ)`, and every bound of theirs is a bound on `M` for a subclass. Their bounds add rows to MASTER §8: class (1,1) `M > 10^26`; trivial twist `M > 10^36`; mixed with `A = B = C = D = 1` `M > 10^22`; `W_k` with `d = ρ = 1` `M > 10^26`; all `k` `M > 2·10^15`. All are (Q), unrefereed, computer-assisted.

## Not done in this pass

- Long's rank-three, Chabauty, step and slope notes were not opened beyond RESEARCH.md (rows marked R). The prime-support comparison, the seven characters and Brauer–Manin are left to prior3.md as instructed.
- Whether Long's diagonal F₂ tests and quartic sign still say something at `d = 1` (our class 1, A+ fibres such as `296 + 215i`, `374 + 5i` and the six E4 fibres) was not checked.
- The agent reports `bridge_surf/`, `rev_pi1/`, `rev_core/`, `special/`, `descent/`, `bridge_mod/`, `pattern/`, `squeeze/`, `rev_sq/`, `rev_half/` were used through MASTER and REPORT only.
