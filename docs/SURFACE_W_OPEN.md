Written with Claude (an AI model) for this project (integration INT095, 24 December 2026 UTC; sections 1 and 2 drafted by the agent DOCS, the rest by the integrator). Not read by a person.

# What is open on the surface W, and what the theorems claimed in December 2026 would change

**Read this first.** This page adds no result and is not progress toward a proof. It says two things.

1. **Existence (sections 2 to 4; tier D as an implication).** Three statements about the surface W, called A5, A8 and
   A9 here, would exclude every 3×3 magic square of nine distinct squares, given rows of `LEDGER.md` at tiers A and D
   and the candidate rules of two censuses (section 4). **No method is known, in this repository or in the public
   notes of C. D. Long and U. Schwarz, that proves any of the three.** Each says that the surface W, or each of the
   twisted surfaces `W_k`, has no rational point of a certain kind; the censuses quoted below are evidence in finite
   ranges and nothing more.
2. **Finiteness (section 5; tier E, quoted).** A manuscript of December 2026 claims the strong Bombieri–Lang conjecture.
   If that holds, there are only finitely many such squares, by an implication this repository has had since release
   0.8.5 (published 5 December 2026 UTC); C. D. Long stated this consequence in his repository (13 December 2026 UTC). It says nothing on whether a square
   exists, it is unrefereed, and nothing in this repository rests on it.

No census count changes (425 listed, 425 closed, 0 open; 293 with Lean, 132 on computations only), and no tier.

## 1. Notation (as in `LEDGER.md`, section "The surface W")

- A fibre is a Gaussian integer `τ = r + is`, normalised: `0 < s < r`, `gcd(r, s) = 1`, `r − s` odd; `r(τ) = r`. The
  other coordinate `σ = u + iv` is normalised in the same way, `r(σ) = u`. `τ² = s1 + i·s2`, `a = s1 + s2`,
  `b = s1 − s2`; `σ² = t1 + i·t2`, `A = t1 + t2`, `B = t1 − t2`.
- `Z1 = a·t1 + i·b·t2`, `Z2 = b·t1 + i·a·t2`, `Z3 = A·s1 + i·B·s2`, `Z4 = B·s1 + i·A·s2`. A point of **W** is a pair
  `(τ, σ)` with the four norms `N(Z1), …, N(Z4)` squares; a 3×3 magic square of squares one of whose edge ratios obeys
  the corner law gives one (row "The surface W and its fibres (surface W)").
- **Fine class** `(d1, d2, d3, d4)`: `Zj` is `dj` times a square of `ℚ(i)` (up to the unit conventions of `history/surface_w_2026-12-08/`); `e = d1·d2`, `f = d3·d4`. A class is
  **mixed** if `e ≠ 1` and `f ≠ 1`. The swap `τ ↔ σ` exchanges `(Z1, Z2)` with `(Z3, Z4)`, so `(e, f)` with `(f, e)`.
- **`W_k`**: W twisted by `π` with `N(π) = k` (`τ² ↦ πτ²`, `σ² ↦ πσ²`); `k` is **admissible** if it is squarefree,
  every prime factor is `≡ 1 (mod 8)` and `(k/7) = (k/31) = (k/47) = 1`. The corner law holds for every magic square of
  squares if and only if `W_k` has no rational point for every admissible `k > 1` (row "The corner law, the twisted surfaces
  `W_k` and Lemma P (surface W)"). Its **sign** is `∏_{p | k} (2/p)₄`.

## 2. The statements A5, A8 and A9, which are open

The names A5, A8, A9 are the working names of the research rounds of 23–24 December 2026
(`history/wall_2026-12-24/`); they are kept so that the record can be read.

**A5 (the class `e = 1`, large fibres).** For every normalised `τ` with `r(τ) > 10^7` there is no `σ` such that `(τ, σ)`
is a point of W with `e = 1`, i.e. with `Z1` and `Z2` both squares in `ℚ(i)`.
*Below the threshold:* for `r(τ) ≤ 10^7` this is census 1 of the row "The class censuses of W (surface W)": 8,934 fibres
pass the single-prime test at the 80 primes `l ≡ 1 (mod 4)`, `l ≤ 997`, and on them the joint class test leaves 0 of
2,266,260 candidate pairs. By the swap, A5 also covers `f = 1` with `r(σ) > 10^7`.

**A8 (the mixed classes, both coordinates large).** There is no point `(τ, σ)` of W with `e ≠ 1`, `f ≠ 1`,
`r(τ) > 118,000` and `r(σ) > 118,000`.
*Below the threshold:* census 2 of the same row: no mixed class survives the 80 primes on the 34,247,993 fibres with
`r ≤ 13,000` and the 2,787,361,285 fibres with `13,001 ≤ r ≤ 118,000` (one program, `fc3`); with the swap this covers
`min(r(τ), r(σ)) ≤ 118,000`.

**A9 (the twisted surfaces of sign +1).** For every admissible `k > 1` of sign `+1` (the first are 617, 2857, 3089,
3257, 3761, 4001, 4097, 4201, 4657, 4937, 5233) the surface `W_k` has no rational point, for every `π` of norm `k`.
*Evidence:* census 3 of the same row: no class survives on the twelve chains of these eleven `k` (two for 4097), from
`r = 1` to `r = 65,000` (617), 46,000 (2857), 39,000 (5233) and 40,000 (the others); the mixed split of 4097 was not
run. Unlike A5 and A8, A9 has no threshold: the census is evidence on eleven surfaces of an infinite family.

## 3. The implication

**If A5, A8 and A9 hold and the rows of section 4 are sound, there is no 3×3 magic square of nine distinct squares.**
The case analysis:

1. A 3×3 magic square of nine distinct squares has a corner class `c`, an admissible integer, and gives a rational
   point of `W_c` (of W when `c = 1`): rows "The surface W and its fibres (surface W)" and "The corner law, the twisted
   surfaces `W_k` and Lemma P (surface W)"; the reduction is written out in
   `experiments/exceptional_locus/surface_w/twists_sign/SIGN_LAW.md` §1.
2. `c > 1` of sign −1: excluded by the row "The sign law for the twisted surfaces `W_k` (surface W)" (tier D).
3. `c > 1` of sign +1: this is A9.
4. `c = 1`: the point `(τ, σ)` of W is non-degenerate, `s1s2t1t2 ≠ 0`: `s1 = 0` or `s2 = 0` gives `N(Z1) = N(Z2)`, and
   `t1 = 0` or `t2 = 0` gives `N(Z3) = N(Z4)`, two equal corners; and no corner is 0, since an entry 0 would make the
   opposite entry twice the centre, which is not a square. (W itself has degenerate points, for instance `(1, σ)` with
   `e = 1` for every `σ`; the censuses and A5, A8 do not concern them.) After the normalisation of `τ` and `σ`, which
   keeps `e` and `f` (`CLASS_CENSUS.md`, notation), the point lies over a fibre that the censuses enumerate and has a
   fine class. If `e = 1`: census 1 when `r(τ) ≤ 10^7`, A5 beyond. If `f = 1`: the same after the swap. Otherwise the
   class is mixed: census 2 when `min(r(τ), r(σ)) ≤ 118,000`, A8 beyond.

Tier D as an implication: an AI-written case analysis over AI-reviewed parts, two of which are computations run in
full by one program each. It was first written in the working documents of the research rounds (not in this
repository); this form was written by the integrator and read by one separate AI review (section 6).

## 4. What the implication rests on

| What | `LEDGER.md` row | Tier | Reviewed by | Weak point |
|---|---|---|---|---|
| the reduction of a square to a point `(τ, σ)` of `W_c`, in Gaussian form | "The surface W and its fibres (surface W)"; "The corner law, the twisted surfaces `W_k` and Lemma P (surface W)"; `SIGN_LAW.md` §1 | D | review_closure; rev2_wk; revq (§1: holds with gaps of wording) | prose; checked by computation on finitely many arrays |
| the Lean statements the reduction uses: `IsMSS.primitive_factorization`, `IsMSS.edge_norm`, `IsMSS.isSquare_ratio_norm` (with `G1.isSquare_norm_mod`) | tier A (`docs/RESULTS_INDEX.md`, R-G1-1b-g, R-G1-1b-a, R-G1-1b-b) | A | the Lean kernel | that they are the statements the prose needs was read by AI reviews only |
| the sign −1 theorem: `W_k(ℚ) = ∅` when the sign of `k` is −1 | "The sign law for the twisted surfaces `W_k` (surface W)" | D | rev_lawq, rev2_wk, rev_trace, rev_pg, revq | one proof of Theorem R, shared by both proofs of the rest; proof A quotes a formula of Cassels (1998) that nobody here has opened; proof B takes the constancy of `β_d` from an unreviewed sketch, and its hand case analyses were read by one review only |
| the candidate sets of censuses 1 and 2: the descent lemma (at a point with `e = 1`, `Z1` and `Z2` are squares in `ℤ[i]`; the research record calls it Theorem S, which is not the tier-C row of that name), the rule J1, and the laws of the earlier census `mix`; the single-prime tables `Ge1_l` | "Theorem 1(d) and 1(d)^k (surface W)" (the descent lemma); `CLASS_CENSUS.md` §§1–2 | D | rev010_B; rev_fc (J1); rev_mix2 (the logic of `fc3`); rev_census (the tables) | prose; the laws of `mix` are in the research session's working files only, in no row and not in this repository |
| the swap `τ ↔ σ` | "The swap τ ↔ σ and the Fermat closure (surface W)" | D | rev_wildC | prose |
| census 1, step 1: the 8,934 fibres | "The class censuses of W (surface W)", (1) | D | rev_census | for `r ≤ 3·10^6` the comparison of the two programs is recorded only in a message |
| census 1, step 2: 0 of 2,266,260 pairs | the same, (1) | D | rev_fc | two programs, one prose derivation (J1, J2) |
| census 2: no mixed class when `min(r(τ), r(σ)) ≤ 118,000` | the same, (2) | D | rev_b9 (0.13 per cent of the fibres rerun), rev_mix2 (the logic) | 99.87 per cent of the fibres rest on one program; `1 ≤ r ≤ 13,000` was run once, by that program, during the integration |

Not needed by the implication: the `ρ` test with the two diagonal classes (the same row, "used alone"), and the notes
of Long and Schwarz (`docs/NOVELTY.md`, rows TRI-03, SW-07, SW-SIGN), which are prior art and comparison.

## 5. Finiteness is a different question: the theorems claimed in December 2026 (tier E: quoted, unrefereed)

**What is claimed.** "Vojta's conjecture and strong Bombieri–Lang", a manuscript dated 11 December 2026 in the
repository github.com/openai/math (credited to OpenAI; written by an AI model, by that repository's account), with Lean
files. Its Theorem C is the strong Bombieri–Lang conjecture: on a projective variety of general type over a number
field, only finitely many rational points lie outside the union of the positive-dimensional subvarieties that are not
of general type. Its Theorem A is a truncated Vojta inequality for points of bounded degree in which an exceptional
closed subset and the constant can be computed, and in positive dimension the constant can be prescribed. Separately,
L. Alpöge announced 41 Lean statements of related results on 7 December 2026, some with explicit bounds of Ackermann
type; a page of A. Sutherland (math.mit.edu/~drew/alpoge-anon-claude/, last updated 16 December 2026, whose title credits
Alpöge, an anonymous collaborator and Claude) reports that Lean proofs of all 41, received on 12 December 2026, are
accepted, with the same caveat on what the statements say as below. One of them, `BombieriLangHeights`, is the input
of Long's earlier conditional bound (below).

**What would follow for this problem.** The surface `Ṽ` of 3×3 magic squares of squares is of general type
(Auel–Singer, tier E), and by Theorem G1E (tier C; section "Genus 1, the classification") its curves of geometric genus
at most 1 are the 256 exceptional curves, the 128 conics and the 16 curves over the centre line; no square with nine
distinct entries and a non-zero centre lies on one of them. So Theorem C would give: **only finitely many 3×3 magic
squares of nine distinct rational squares up to scaling.** (Faltings' theorem is not needed for this: a curve of genus
at least 2 is of general type, so its points outside the exceptional set are among the finitely many; the exceptional
set of the manuscript is defined over the algebraic closure, as G1E is.) This is the row "C1, release 0.8.5 form" of
`LEDGER.md` (release 0.8.5, published 5 December 2026 UTC) with its hypothesis supplied. C. D. Long stated the
consequence in the README and the paper of his repository (commit `1699c2ee`, 13 December 2026 UTC; Hexagon
2612.01455v1), citing the classification as published in the owner's paper (aiXiv:2612.02329v2, Theorem 1.1); his
README says that finiteness is proved, his paper calls the result conditional on the two cited preprints. He added a
conditional procedure that would list the squares, built on the prescribed-constant form of Theorem A. One AI agent of
this project followed his deduction step by step and found no gap in it as an implication (its report is not in this
repository).

**What it does not give.** Whether a square exists. By the manuscript's own account, as read here, the computation of
Theorem A is a search through formal proofs with no stated bound on its running time; Long's paper says the search has
not been run. The explicit bounds in his notes, all conditional and proposed, are `M < T_10(10^17)` for the largest
root `M` (`T_{i+1}(x) = 2^{T_i(x)}`: ten iterated exponentials), `M < T_6(10^17)` with a further announced statement
whose Lean file had a proof placeholder in the archive he checked, and `log M ≤ Ack(21, 14)` from one of Alpöge's
statements; against these stand his proposed lower bounds `10^22` to `10^36` on the centre root for particular gcd
patterns (`docs/NOVELTY.md`, row SW-07). The route works on `Ṽ` and never uses W: it neither proves
A5, A8, A9 nor replaces them for the question of existence.

**Status, as read on 24 December 2026.** Not refereed. A page of A. Sutherland (math.mit.edu/~drew/vojta/, last
updated 15 December 2026) reports that the Lean proofs of seven theorems in three challenge files of OpenAI's
repository, among them one named `strong_bombieri_lang`, are accepted by several kernels and by the Comparator, with
the three standard axioms, and says that whether the statements say what the papers claim is a separate question, not
settled by those checks. In particular nobody, as far as was found, has checked that the Lean definitions behind
`strong_bombieri_lang` (general type, the canonical bundle, the exceptional set) are the usual ones, on which the
consequence above depends. Theorem G1E, on which it also rests, is tier C here: an AI-written proof with AI reviews,
not refereed.

**How this was read.** Long's files: in a local clone, by AI models. OpenAI's manuscript (its introduction, §2, parts
of §3 and §4, and its end) and its Lean statement files: only through a fetch tool that returns a summary with quoted
fragments, by one AI agent, on 24 December 2026. Sutherland's two pages: through the same tool, by that agent, by the
review REVOPEN and by the integrator (stored copies of 22 and 23 December 2026). Alpöge's files themselves: not read.
No proof was read; nothing was built or run here. The tier-E row "Strong Bombieri–Lang and an effective Vojta inequality, as claimed in
December 2026" of `LEDGER.md` records this.

**Nothing in this repository rests on these claims.**

## 6. What this page does not say, and who read it

It does not say that A5, A8 or A9 is likely, or that the censuses are evidence for them beyond their ranges. It does
not say that there are finitely many magic squares of squares: that is a consequence of claims this project has not
checked. It does not say that the squares can be listed by a computation. This page was read by one separate AI review
(REVOPEN, `reviews/review_revopen.md`); no person has read it.
