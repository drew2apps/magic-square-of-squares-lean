Written with Claude (an AI model) for this project (agent I25, the integrator of release 0.8.5). 4 December 2026 (UTC).

# Moonshot arithmetic (agent ms, 2–4 December 2026): labelled tier-D experiments

Agent ms (an AI agent) tried "moonshots" toward the whole problem: covers and Faltings, a fibration by `ω₄`'s first
integral, uniformisation, a construction search, Brauer–Manin classes, a density bound for the edge ratios, the
multiplicities of the elliptic quotients of the edge-ratio curves and Demjanenko–Manin on rows of the extended census.
**Tier D throughout except Lemma F and Δ = 1/2 (tier C since 0.9.0, below), not counted, reviewed only in part (by the hostile review REV25-C, `reviews/review_rev25c.md`: §8.3, §17.1, Lemma F's j-invariants); nothing here changes a census count, a tier or a closure of the census
table** (425 listed, 425 closed, 0 open; 233 Lean, 192 computation only). Nothing has been read by a person.

Start with [MS.md](MS.md) §0 (the bottom line of round 1) and the verdict of each later round (§8.5, §9.4, §10.5,
§12.5, §16.5, §17); [LEMMA_F_NOTE.md](LEMMA_F_NOTE.md) is the standalone note on the decomposition of the edge-ratio
curves.

**Since 0.9.0, Lemma F and `Δ = 1/2` are tier C** (written proofs and second exact programs by a separate AI writer,
w1, a separate AI review, r1, and a pass confirming the fixes; put in tier C by the owner on 5 December 2026,
passed by 0.9.0's hostile review REV09-T, a separate AI review; `LEDGER.md`, section "Tier promotions of 0.9.0"; review trail
`reviews/tier_promotions_0.9.0/`): [tier_c/lemma_f/](tier_c/lemma_f/README.md) and
[tier_c/delta_half/](tier_c/delta_half/README.md). `LEMMA_F_NOTE.md` §4 (exceptional parameters), the "Pythagorean
family" clause of `MS.md` §12.3 and everything else here stay tier D. `MS.md` §8.3 carries the two corrections of
`tier_c/delta_half/` since 0.9.0.

## Corrected before placing (by I25, after the repository check; marked `[I25…]` in the text)

- MS's density "Theorem D" is renamed **the density bound (a special case of Loughran–Smeets 2016, Thm 1.2, given
  Δ = 1/2)**; density zero of the possible edge ratios is already argued in the repository (`docs/G1_FULL_SYSTEM.md`,
  Result 1b, "the excluded ratios have density 1", not in Lean); what §8.2 adds is the rate `(log X)^{−1/2}`, which is
  Loughran–Smeets's given MS's computation `Δ = 1/2` (§8.3).
- MS's **"L5" is Result 1b's law**, the Lean theorem `IsMSS.edge_norm` (`MagicSquareOfSquares/G1Norm.lean`; in the
  repository since release 0.3.2): said wherever L5 appears in `MS.md` and in `item8/law_check.py`'s comment.
- **Lemma F's multiplicities and two-map closures extend Result 4** of `docs/G1_FULL_SYSTEM.md` (the table of
  multiplicities of the elliptic quotients in the Jacobian of the genus-49 curve, `E0L` four times, `E04` and `D1`
  twice; the Demjanenko–Manin closures of the census): said in `MS.md` §11, §12.5, §16.2 and in `LEMMA_F_NOTE.md`.
- **The mirror lemma** (Lemma P, §12.4) **is the partner map** of `MagicSquareOfSquares/CensusPartners.lean` (and the
  identities of `G1Relations.lean`): said in §12.4 and §12.5.
- **MS's work on the six hard rows** of the extended census ((11165, 7548), (12201, 7360), (12204, 9853),
  (13348, 3795), (13899, 1180), (12703, 2767); "open" in MS's words, §10.4) **gives second routes for three rows that
  already have tier-D closures** ((12201, 7360) and (13348, 3795) on `E″`, and (12204, 9853) on `E_τ1`, the last
  conditional on a rank bound from one Magma command, §14–§17; the mirror lemma gives (12703, 2767) only its partner
  closure; (11165, 7548) and (13899, 1180) are not closed by MS) (`experiments/census_extended/extended_table/build_table.py`, `OTHER_CLOSURES`: H7 for three of them, X9's
  case-split second descent at the twice-square partner for the other three); **nothing in the census table
  changes**: said in §10.4, §14 and §17.2.

## Item by item: tier and label

Labels: **already in repo** (with the place), **extends** (with what is added), **new** (not found in the repository;
for the literature only "not found in the sources searched"), **withdrawn**. These are the integrator's labels from the
repository check of 4 December 2026 (searched: `docs/NOVELTY.md`, `LEDGER.md`, `docs/MAP.md`, `docs/*.md`, the Lean theorem
names, the experiment READMEs, for the terms of each row); they follow agent INDEX's reconciliation (`history/docs/RECONCILE_0.8.5.md`, rows RC-29 to
RC-55, RC-78, RC-86) where the two differed; `docs/RESULTS_INDEX.md` (section "Release 0.8.5") lists the results.

| § of MS.md / folder | what | tier | label |
|---|---|---|---|
| §1, `item1/` | covers and Faltings: the orbifold fundamental group of `(ℙ², ½A)` is finite of order 2¹⁵ (Todd–Coxeter, Magma `ms_1`–`ms_3`); every cover of `V` étale in codimension one sits under one simply connected surface with `q = 0`: no-go for that route | D (computed, two programs) | **extends**: `experiments/curves_on_the_surface/genus1_bound/` (G1-Z and `h_group.py`: a quotient of order 2⁹ of the same orbifold group, the double cover branched at the 256 nodes); Auel–Singer prove `π₁(Ṽ) = 1` (`history/docs/PRIOR_ART_2026-12.md` A1) |
| §2, `item2/` | the fibration by `κ`, the first integral of `ω₄`'s web: 4-valued on `V`, monodromy `S₄`; no uniform obstruction | D (written, exact checks) | **extends** M3-12 (`κ` and its web: `MOONSHOT_M3.md` §10; Lean `kappa_first_integral`) |
| §3, `item3/` | no ball or bidisc uniformisation compatible with the nodes; no Hirzebruch–Kummer cover of the arrangement with `c₁² = 3c₂` | D | **extends** M3-4 (the orbifold Chern numbers of the base pair, `MOONSHOT_M3.md` §4) |
| §4, `item4/` | a bounded search on the rational `κ`-leaves: 107104 points, at most 4 square cells, no 7- or 8-square near miss; controls (planted, random) | D (computed) | **new** (a null search) |
| §5 | other routes (Lawrence–Venkatesh, Campana points, counting) assessed | D (reasons) | **new** (an assessment; no claim) |
| §7, `item7/` | the natural algebraic Brauer classes vanish on every local point (proved at ∞ and odd `p`, sampled at 2); the lattice of 400 known curves | D | **extends** the repository's barrier results (no local test, hence no Brauer–Manin obstruction from these covers, on the degenerate types: `docs/BARRIER.md`; M1); new: the vanishing of these classes everywhere locally |
| §8.1 | the law "L5" | D | **already in repo**: Result 1b, `IsMSS.edge_norm` (tier A) |
| §8.2, `item8/` | the density bound `O(X²/(log X)^{1/2})` for the edge ratios, and its numerics | D | **extends** Result 1b (the rate); the bound is a special case of Loughran–Smeets 2016, Thm 1.2, given `Δ = 1/2` |
| §8.3 | `Δ = 1/2` for the ratio fibration (the fibre over `x² + 1 = 0`: non-reduced, a double component plus 32 multiplicity-one exceptional curves defined over ℚ(ζ₈), none over ℚ(i)) | D (written; the fibre's field data recomputed by REV25-C); C since 0.9.0 (`tier_c/delta_half/`) | **new** (the computation; the frame is Loughran–Smeets'); **consistent with** `XEXC_GEOMETRY.md:119-121` (no *multiple* fibre: this fibre has multiplicity-one components, so the gcd of its multiplicities is 1; the absorption by √(x²+1) there holds on X_exc, not on X5 = Ṽ) (`history/docs/RECONCILE_0.8.5.md`, RC-37) |
| §9 | the pairing conjecture as "`δ ∈ {1, 2}` iff `m² + n²` is a square or twice a square" | D | **already in repo**: the dichotomy is a Lean theorem (`G1Centre.lean`, as §10's corrections say); the pairing conjecture stays open (NOVELTY's "pairing conjecture" rows) |
| §10, `item10/` | Lemma G (the Gaussian form of square and twice-square ratios); the "Pythagorean bridge" (ranks of the quotients on `(s² − 1, 2s)`); §10.2 | D | the Gaussian form: **already in repo** (`docs/G1_FULL_SYSTEM.md`, Result 1b; Lean `IsMSS.edge_params`, `G1Centre.lean`); the bridge: **already in repo** for all five (`XEXC_GEOMETRY.md`, `EMIX_RANK.md`: over the base `y` of X_exc, `x = (y² − 1)/(2y)`, `E_0L` = `E_mix` has rank 3 and `E_04` ≅ `E_c1`, `E_L4` ≅ `E_c2` rank 1; the identification `XEXC_GEOMETRY.md:126-127`, recomputed by REV25-C); §10.2 (the partner map does not preserve squares over ℚ): **withdrawn** by MS itself (§12.4) |
| §11, `item11/` | the multiplicities of the elliptic quotients and where Demjanenko–Manin applies on 18 rows | D (computed) | **extends** Result 4 of `docs/G1_FULL_SYSTEM.md` |
| §12, `item12/` | margins; a Chabauty attempt on the genus-2 pieces (an obstruction, `#Sel² = 2⁹`); Lemma F (multiplicities over the family); Lemma P (partner = mirror) | D | margins and Lemma F: **extends** Result 4 (its genus-1 multiplicities are **already in repo**); the Chabauty obstruction: **extends** (the repository found no Demjanenko–Manin or Chabauty route on the genus-2 pieces at (627,364), (991,263), `phantoms_and_survivor_hunt/h6`); Lemma P: **extends** the partner map (`CensusPartners.lean`, `G1Relations.lean`; new: that it is the left–right mirror of the square, a ℚ-automorphism of `V`), its consequence for (12703, 2767) **already in repo** (`build_table.py`, `OTHER_CLOSURES`) |
| §13–§15, `item12/`, `item14/`, `item15/` | rank-0 certificates on split factors; (12201, 7360) and (13348, 3795) closed by Demjanenko–Manin on a new curve `E″`; Magma as a second program | D (computed; Magma's transcripts are the record) | **extends**: second routes for rows already closed in the extended census (H7) |
| §16, `item16/`, `LEMMA_F_NOTE.md` | Lemma F (39 atoms, 20 isotypic classes, conjugation signs), the Demjanenko–Manin statement used and a decision procedure; general-rank Demjanenko–Manin and its obstruction | D (written; computations by one program, PARI, with a Sage/eclib second program for the closures); Lemma F itself C since 0.9.0 (`tier_c/lemma_f/`; `LEMMA_F_NOTE.md` §4 stays D) | Lemma F's exact table: **extends** Result 4 (and `EMIX_RANK.md`); the Demjanenko–Manin statement DM₁: **already in repo** (`docs/G1_FULL_SYSTEM.md`, "The argument"); the decision procedure: **extends**; four-map Demjanenko–Manin: **already in repo** (`docs/FOUR_POINTS.md`), the equal-heights lemma **new** |
| §17, `item17/` | rigorous (interval) height bounds for the closures; (12204, 9853) via `E_τ1` (rank 1 by Magma's `TwoPowerIsogenyDescentRankBound` only) | D | **extends**: a second route for a row already closed in the extended census (X9, at its partner (22057, 2351)) |
| `item18/` | Magma `ms_15` (with its answer: `E_08` of (11165, 7548), isogeny-descent bound 2) and `ms_16` (no answer); not cited in `MS.md` | D (record) | record only |
| `item19/` | Magma templates for elliptic Chabauty at (13899, 1180), **never run** (Magma unreachable) | — | record only; the cubic models they use are unsound for Chabauty (they drop the class of the denominator; `experiments/fibre_arithmetic_and_selmer/selmer_e08/row3_chabauty/ROW3_CHABAUTY_NOTE.md`, finding 1; `row3_ellchab_template.m` is byte-identical to `selmer_e08/row3_qi/row3_ellchab.m`); the row stays as `experiments/census_extended/extended_table/` records it (closed through its partner, tier D) |

## Files and paths

As delivered by agent ms (its `.git` and Python caches left out), with the edits above (`MS.md`, `LEMMA_F_NOTE.md`,
the comment line of `item8/law_check.py`). Outputs (`.out`, `.json`, `.jsonl`, `.txt`) and Magma transcripts
(`ms_*_answer.txt`, `magma_ms_*_answer.txt`, verbatim answers of the public Magma calculator) cannot carry the
AI-written line; they were written by ms's programs or are Magma's answers (the record: they cannot be regenerated
without Magma). The scripts name the paths of the machine they ran on: `<workspace>/ref082/` is a clone of
this repository at release 0.8.2 (the census programs and `experiments/census_extended/extended_table/CENSUS_EXTENDED.tsv` they read),
`<workspace>/ms/` is this folder, `<workspace>/flintenv/` a Python with python-flint. To run one
here, copy it and replace those paths (as for `item8/law_check.py` below).

Rerun by I25 (4 December 2026): `item8/law_check.py 3000` with the path to this repository's `CENSUS_EXTENDED.tsv`
(8 s): 21,598 rows, none violating the law; proportions 0.2343, 0.2227, 0.2125, 0.2034 at `X` = 375, 750, 1500, 3000
(times `√log X`: 0.5704, 0.5731, 0.5748, 0.5756), as `MS.md` §8.2 states. Nothing else was rerun.
