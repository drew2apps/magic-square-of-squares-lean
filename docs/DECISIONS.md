Written with Claude (an AI model) for this project (agent i17a; §2 by i17f; §3 by i17i; release and tier wording updated by i21, 3 December 2026).

# The census's counting rule, and the owner's decisions that introduced it

**What these decisions are, and are not.** No ratio is closed here by decision. Each of the nine ratios that the
decisions concern is excluded by a theorem checked by the Lean kernel, with no hypotheses beyond the definition of a
3×3 magic square of nine distinct squares (`IsMSS` with `Nodup`), using the standard axioms only, and reviewed by a
separate AI agent. Until run 16 the census counted only its original methods (computer algebra, tier B); the decisions
record the owner's choice to count such a Lean theorem as a closure too, and what a reader must accept to follow that
choice (the trusted base below). The **counting rule** is therefore: a ratio is closed if a census method of tier B
closes it, or if a kernel-checked theorem with no hypotheses (tier A) excludes it and a separate review has passed that theorem. The nine closures counted by the second clause are tier A, not tier B (`LEDGER.md`, "Tiers"; i21, 3 December 2026).
A reader who counts only the tier-B methods gets 416 closed and 9 open, the count of release 0.7.0.

This file records the decisions of the repository owner (Drew, `drew2apps`) that change what the repository counts,
with their grounds and what a reader has to accept to follow them. It was written by AI models (agent I17a, run 17,
30 November 2026, UTC, §1; agent i17f, the same day, §2; agent i17i, the same day, §3) from the commits that applied
the decisions, from the decisions as the conductor (an AI agent) relayed them, and from the files they name; it does
not quote the owner. `LEDGER.md` says what every other claim rests on. Since the third decision the census is **425
listed, 425 closed, 0 open**: no ratio of the census is open. Without the third decision it would be 422 closed and 3
open (§2); without the second and the third, 418 closed and 7 open (§1); without any of the three, 416 closed and 9
open, the count of release 0.7.0.

## 1. (195,28) and (223,167) counted as closed (29 November 2026, run 16)

**The decision.** On 29 November 2026 the owner decided that the census of edge ratios `m ≤ 1000` counts (195,28)
and (223,167) as closed, in a tier of their own, "Lean, end to end" (`LEDGER.md`, the census table of section "Tier B", the row "2 closed in
tier A since run 16"; tier A, not B). With it, until run 17 (§2), the census was 425 listed, 418 closed and 7 open; the
seven were (440,279), (609,200), (627,364), (719,161), (809,409), (861,620), (991,263). The decision was applied in
commit `9426f34` (run 16) and published on `main` in `1389045`; first released in 0.8.0 (30 November 2026; when this
was written it was not in a release). Until run 17 it was the only
change of a census count after release 0.7.0; the other is §2.

**What is counted.** Two theorems of `lean_rank/LeanRank/NoMSS195Final.lean`:

```lean
theorem no_mss_195_28 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 28 ≠ (h + f) * 195

theorem no_mss_223_167 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    (b + d) * 167 ≠ (h + f) * 223
```

`IsMSS` is the main library's (`MagicSquareOfSquares/Defs.lean`): the three rows, the three columns and the two
diagonals of `a², …, i²` have the same sum `T`. The roots are integers of any sign, so every choice of signs is
covered. In words: no 3×3 magic square of nine distinct squares has `(b + d) : (h + f) = 195 : 28`, resp.
`223 : 167`, whatever the signs of the roots. This is the *signed* ratio of the labelled square. The census's ratio is
`|b + d| : |h + f|` in lowest terms, in either order (`history/docs/OVERVIEW.md`, the README until run 17, "Conditions on the
edge roots"). Applied to the square with `h, f` negated, and to the square turned through 180°, the two theorems
exclude `|b + d| : |h + f|` equal to `195 : 28` or `28 : 195`, resp. `223 : 167` or `167 : 223`. When the decision was
published this step was stated in words only; since run 17 it is in Lean, in
`lean_rank/LeanRank/NoMSS195Census.lean` (the proofs of the separate review R17L's controls, below), with the same
hypotheses `hs`, `hd`:

```lean
theorem no_mss_195_28_census … : |b + d| * 28 ≠ |h + f| * 195 ∧ |h + f| * 28 ≠ |b + d| * 195
theorem no_mss_223_167_census … : |b + d| * 167 ≠ |h + f| * 223 ∧ |h + f| * 167 ≠ |b + d| * 223
```

(each order also alone: `no_mss_195_28_abs`, `no_mss_195_28_abs_rev`, `no_mss_223_167_abs`, `no_mss_223_167_abs_rev`),
standard axioms only (GitHub runs 46338391144 and 46339132870, the second a full run of both jobs). They are proved
by the same chain and not counted separately: the decision counts the two theorems above, and these say that those
mean what the census means. Of the distinctness the proofs use only `b² ≠ d²` and `b² ≠ f²` (at `223 : 167` only
`b² ≠ d²`): `no_mss_195_28_weak`, `no_mss_223_167_weak` and their census forms, in the same file; its controls
`need_*` show that neither inequality can be dropped.

**The grounds.**

- *Kernel-checked end to end.* The whole argument, from the magic-square equations to the conclusion, is checked by
  the Lean kernel in one environment (`lean_rank/`, which since run 16 also compiles the 17 main-tree modules of the
  chain): the second-descent chain of `SECOND_DESCENT_CHAIN.md` at these two ratios (`LEDGER.md`, tier A, the row
  "No 3×3 magic square of nine distinct squares has edge ratio 195:28 or 223:167").
- *No hypotheses.* The two theorems assume nothing beyond the square and the distinctness of its nine entries. The
  rank-0 step uses M. Stoll's Mordell–Weil theorem from the library `EllipticCurves`, which is proved there (with the
  standard axioms); it is a library dependency, not a hypothesis of these theorems.
- *Standard axioms only.* `#print axioms` of each of the two theorems answers `propext`, `Classical.choice`,
  `Quot.sound`; the CI job `rank` checks that every `#print axioms` line of `lean_rank/` (and of the main-tree modules
  it compiles) is answered with these three only, and that no `sorry` occurs. No `native_decide`.

**What must be trusted.** The Lean kernel of Lean v4.36.0; Mathlib v4.36.0 (`lean_rank/lake-manifest.json`, commit
`fc4f59e`); M. Stoll's `EllipticCurves` at `2164fb5`, including its Mordell–Weil theorem and
`[G : 2G] = 2^rank·#G[2]`, used for rank 0; and that the statement as written above says what the census means by "no
magic square of squares with this ratio" (since run 17 the step from the signed ratio to the census's `|b + d| : |h + f|`
is in Lean, above; what is left to the reader is that `IsMSS` and `Nodup` are the census's square). The statements
have been read by no person.

**What the route does not need.** The Lean proof follows a narrowed form of the chain. At (195,28) the local step
(step 3) is the four-class step for the quartic `Q_b = L1L3L5L6`, with class 1 (`CensusLocalStep.class_195_28`, from
review z43's certificate, decided by the kernel), and (223,167) goes through its partner (195,28)
(`CensusPartners.fullSquares_223_167`). It needs neither the five-class form of step 3 (the local step with `γ4` as a
fifth form, which the NR-1 routes of (719,161), (809,409), (991,263) need: `experiments/census/nine_ratios_routes/NR_LEMMA.md`, finding F1, and `NINE_RATIOS.md`) nor any local
law over `ℤ_p` (`LocalLaw*.lean`, `ClassPadic.lean`): none of those modules is in the import closure of
`NoMSS195Final.lean`. The certificates were found by programs, but the kernel checks them; no output of PARI, Sage,
Magma or of a script of this repository is an input of the proof.

**The count without this decision.** 416 closed and 9 open is the count of release 0.7.0. It is the count for a reader
who counted a closure only once it was in a release (until 0.8.0, 30 November 2026, when the two closures of run 16
were first released), or who counts it only once a person has read it: the two closures of run 16 are not read by a
person (nor is any closure of the census read by a person; `LEDGER.md` says what each
of the 416 rests on). To get it from `LEDGER.md`: in the table of tier B, add the rows 268, 122, 18, 6 and 2 (416), and
leave out the rows "2 closed in tier A since run 16", "4 closed in tier A since run 17" and "3 closed in tier A since run
17"; the open ratios are the nine ratios of those three rows.

**Reviews.** When the decision was published, the Lean of run 16 had not been reviewed as Lean by a separate agent:
it was built and audited by the Lean integrator I16b (an AI model), and the builders' forged-claim files and controls
run in CI (`LEDGER.md`, tier A).

**Separate Lean review (run 17).** R17L, an AI agent that had taken no part in the build and wrote its verdicts before
reading the builders' reports, reviewed the Lean of run 16 on 30 November 2026 (`reviews/review_r17l.md`). Verdicts:
every counted theorem holds (`no_mss_195_28`, `no_mss_223_167`, and the steps they rest on: `fullSquares_195_28`,
`fullSquares_223_167`, `points_195`, `RankZero195.finrank_195_28`), K2's forged claims fail for their stated reasons,
and K1's rank-0 results, K4's
LL-2, LL-5, LL-S and K3's `seven_hg5` hold too. The gaps it found are wording, applied in run 17: the signed against
the census's ratio (above); what tier A must trust (`LEDGER.md`: `lean_rank/`, Lean v4.36.0 and Stoll's
`EllipticCurves` were missing from the tier's definition); the LL row's "matched to the repository's `Local` test";
stale docstrings and sentences. It wrote its own forged claims (nine, each refused by Lean at its own line) and
controls, and had the import closure of `NoMSS195Final.lean` compiled from source on a clean GitHub runner: run
46334811944 (all 28 modules compiled, none replayed from a cache, standard axioms only); its controls and forged claims
ran in the full `rank` job in run 46336414605, and the unchanged main tree, both jobs, with strict audit diffs, in run
46332937179. It did not read the proofs of K1's certificate checkers (`RankZeroTwist`, `RankZeroTwist2`,
`RankZeroCert3`, `RankZeroIsog`, `RankZero991Rows`) or K4's `5⁵` witness table line by line: for those it checked
the statements, the build and the forged claims. No person has read the statements or the proofs.

**CI.** All 12 jobs green on run 46316544746 of the branch `lean-ci/run16c`, whose tree is that of `main` `1389045`;
`main`'s own run: run 46326885316 (all 12 jobs green).

## 2. (991,263), (627,364), (719,161) and (440,279) counted as closed (30 November 2026, run 17)

**The decision.** On 30 November 2026 the owner decided, in answer to the conductor, to count (627,364) and (991,263)
as closed by the rule used for (195,28) and (223,167) in §1 (kernel-checked end to end, no hypotheses, after a separate
hostile Lean review), and (440,279) and (719,161) under the same rule if that review passed them. The review R17M
passed both pairs (below). With the decision the census was **425 listed, 422 closed, 3 open** until the third
decision (§3); the three were (609,200), (809,409), (861,620). The four are counted in the tier of §1, "Lean, end to
end" (`LEDGER.md`, the census table of section "Tier B", the row "4 closed in tier A since run 17"; tier A, not B). The
decision was applied in run 17 by agent i17f on the branch `run17`; when this was written it was neither on `main` nor
in a release; it is first released in 0.8.0 (30 November 2026). When it was applied, (609,200),
(809,409) and (861,620) were left open, because their Lean proofs of run 17, then on branches not merged here, still
had one hypothesis each, the rank 0 of one elliptic curve; §3 counts them, since that hypothesis is discharged.

**What is counted.** The census's form of the four exclusions, in `lean_rank/LeanRank/NoMSS991Census.lean` and
`lean_rank/LeanRank/NoMSS719Census.lean` (R17M recommended counting these forms, its gap W1), each with the hypotheses
`hs : IsMSS a b c d e f g h i T` and `hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup` of §1:

```lean
theorem no_mss_991_263_abs … : |b + d| * 263 ≠ |h + f| * 991
theorem no_mss_991_263_abs_rev … : |h + f| * 263 ≠ |b + d| * 991
theorem no_mss_627_364_abs … : |b + d| * 364 ≠ |h + f| * 627
theorem no_mss_627_364_abs_rev … : |h + f| * 364 ≠ |b + d| * 627
theorem no_mss_719_161_abs … : |b + d| * 161 ≠ |h + f| * 719
theorem no_mss_719_161_abs_rev … : |h + f| * 161 ≠ |b + d| * 719
theorem no_mss_440_279_abs … : |b + d| * 279 ≠ |h + f| * 440
theorem no_mss_440_279_abs_rev … : |h + f| * 279 ≠ |b + d| * 440
```

In words: no 3×3 magic square of nine distinct squares has `|b + d| : |h + f|` equal to `991 : 263`, `627 : 364`,
`719 : 161` or `440 : 279`, or to the inverse of one of them, whatever the signs of the roots: the census's statement
for these four pairs. They follow from the signed forms `NoMSS991Final.no_mss_991_263`, `no_mss_627_364` and
`NoMSS719.no_mss_719_161`, `no_mss_440_279` (`(b + d) * n ≠ (h + f) * m`, the same hypotheses), applied to the square
with `h, f` negated and to the square turned through 180°. Of the distinctness the proofs use only `b² ≠ d²` (at
`991 : 263` and `719 : 161`), resp. `b² ≠ d²` and `b² ≠ f²` (at `627 : 364` and `440 : 279`): the `…_weak` forms in the
same files; their controls `need_*` show that neither inequality can be dropped.

**The grounds.** The rule of §1, point by point.

- *Kernel-checked end to end.* The whole argument, from the magic-square equations to the conclusion, is checked by
  the Lean kernel in one environment (`lean_rank/`, which also compiles the main-tree modules of the chain): the
  second-descent chain of `SECOND_DESCENT_CHAIN.md` with X9's case split `t = 0` / `t = ∞` (its step 4′; round 14's
  NR-1) at `991 : 263` and `719 : 161`, and the partner map (step 10) for `627 : 364` and `440 : 279` (`LEDGER.md`,
  tier A, the row of run 17 "No 3×3 magic square of nine distinct squares has edge ratio 991:263, 627:364, 719:161 or
  440:279").
- *No hypotheses.* The eight theorems assume nothing beyond the square and the distinctness of its nine entries. The
  rank-0 step uses M. Stoll's Mordell–Weil theorem and his reduction lemma for torsion from the library
  `EllipticCurves`, proved there with the standard axioms: library dependencies, not hypotheses.
- *Standard axioms only.* Every `#print axioms` line of the files of the chain answers a subset of `propext`,
  `Classical.choice`, `Quot.sound`; the CI job `rank` checks every such line of `lean_rank/` and of the main-tree
  modules it compiles, and that no `sorry` occurs. No `native_decide`.
- *A separate hostile Lean review.* R17M (below): every counted theorem holds.

**What must be trusted.** As in §1: the Lean kernel of Lean v4.36.0; Mathlib v4.36.0 (`lean_rank/lake-manifest.json`);
M. Stoll's `EllipticCurves` at `2164fb5` (its Mordell–Weil theorem `fg_point_of_numberField` and its lemma that
reduction at a prime `p` with `p ∉ 𝔭^(p−1)` is injective on torsion); and that the statements above say what the census
means (the step from the signed ratio to the census's `|b + d| : |h + f|` is in Lean; what is left to the reader is
that `IsMSS` and `Nodup` are the census's square). The kernel checks every step; three parts carry most of the
weight and are named here because they were read by fewer eyes than the rest:

- *K1's rank-0 certificates* (run 16): `RankZero991.finrank_C991` (a full 2-descent certificate, checked by
  `RankZeroCert3`) for the curve `C991 : y² = x(x − 42978642333)(x + 43697445792)` of `991 : 263`, and
  `RankZero719.Einv719_finite`, `Einf719_finite` (2-isogeny descents, `RankZeroIsog`) for the two curves of
  `719 : 161`. R17L (run 17) reviewed their statements, recomputed the curves and their ranks with PARI, and checked the
  builds and the forged certificates; no separate review has read the proofs of the checkers (`RankZeroTwist`,
  `RankZeroTwist2`, `RankZeroCert3`, `RankZeroIsog`, `RankZero991Rows`) line by line. R17M recomputed `C991`'s model,
  discriminant, reductions at 17 and 59 and rank (PARI `ellrank` [0,0]), and the two curves of `719 : 161`.
- *K5's five-class checker* (`MagicSquareOfSquares/CensusLocalStep5.lean`, run 17): `entryCls5` and its soundness
  `cls_of_entryCls5`, the local step 3 with the class of `γ4 = u + iv` as a fifth component, and the certificates
  `e991five_ok`, `e719five_ok` it accepts (lines modulo 8, 5, 41, resp. 8, 5, 13, 17, 41). R17M read the soundness
  proof line by line, wrote its own Python twin of `entryCls5` (which leaves exactly the two degenerate tuples at each
  ratio, and needs every line), and showed that the test that every prime of `2mn(m − n)(m + n)` is listed is
  load-bearing and works.
- *The swap reduction* at `991 : 263`: the five-class step gives the class of `α8` only for even `u`; for odd `u`, `V`
  is even (`not_both_odd`, modulo 16) and `(V, u)` satisfies the same five forms (`five_swap`), so the even case gives
  `V = 0`, which `V > 0` excludes. R17M checked that both branches of the split are present and that the parity is
  load-bearing (at `(u, V) = (1, 0)` the five norms are squares and `263·α8` is not a Gaussian square:
  `R17m.class5_needs_even`, in its own controls). At `719 : 161` the split is by the class of `γ4` instead, and both
  alternatives are needed (`R17m719.class5_719_needs_both`).

**What the route does not need.** No local law over `ℤ_p` (`LocalLaw*.lean`, `ClassPadic.lean`) and no output of PARI,
Sage, Magma or of a script of this repository is an input of the proof: the certificates were found by programs
(`scripts/census/census_local_step5/gen_cert5.py`, K1's generators), and the kernel checks them. Theorem A of
`docs/LAST_PAIR.md` (tier C, (627,364) and (991,263)) is not used and stays uncounted.

**The count without this decision.** 418 closed and 7 open, the count of §1 (run 16): in the table of tier B of
`LEDGER.md` leave out the rows "4 closed in tier A since run 17" and "3 closed in tier A since run 17" (§3, which
came after this decision); the open ratios are the seven of those two rows. Without this decision and that of §1:
416 closed and 9 open, release 0.7.0 (§1, "The count without this decision"). These were the counts for a reader who
counted a closure only once it was in a release, until 0.8.0 (30 November 2026), which first released the nine closures
of runs 16 and 17; they are the counts for a reader who counts a closure only once a person has read it: none of the
nine is read by a person.

**Separate Lean review (run 17).** R17M, an AI agent that took no part in the build and wrote its verdicts before
reading the builders' reports, reviewed K5's and K6's Lean on 30 November 2026 (`reviews/review_r17m.md`, as it stood
at 03:31 UTC; R17M may add to it later the same day). Verdicts: `no_mss_991_263`, `no_mss_627_364`, `no_mss_719_161`,
`no_mss_440_279` and their census forms hold, with no hypothesis; so do the steps they rest on (`fullSquares_991_263`,
`fullSquares_627_364`, `fullSquares_719_161`, `fullSquares_440_279`, `points_991`, `core_991`, `class5_991_263`,
`class5_719_161`, `zero_of_VQ0`, `zero_of_VQinf`, the five-class checker) and the builders' forged claims fail for
their stated reasons. The gaps it found are wording, applied in run 17: the signed against the census's ratio (closed
by the census forms, which are what is counted); "not counted" docstrings; pointers to scripts outside the repository;
R17L's wording of tier A's trusted base. It had each import closure compiled from source on a clean GitHub runner:
run 46338423851 (`NoMSS991Final`, 51 modules, all compiled, none replayed from a cache; 268 of 268 `#print axioms`
lines standard) and run 46340632848 (`NoMSS719Census`, 48 modules; 294 of 294); its own 34 controls and 21 forged
claims (each refused by Lean at its own line) ran in the full `rank` job in runs 46339123607, 46340588356 and
46340588061, and K5 and K6 merged, both jobs, in run 46342837522 (30 November 2026, the tree of run 17 at that point: main AUDIT OK, 2827 theorems; rank 510 of
510 lines standard). No person has read the statements or the proofs.

**CI.** The merged tree of run 17 (K5 and K6 in `run17`), both jobs, with strict audit diffs: run 46341721127 (30
November 2026; main AUDIT OK, 2827 theorems; rank 501 of 501 `#print axioms` lines standard, the counts of that tree;
the current build: `LEDGER.md`, "The current build"; the forged-claim files `NoMSS719Forge` and
`NoMSS991Forge` refused at exactly their lines). The run-17 edits after it are comments in Lean files and documents.

## 3. (861,620), (609,200) and (809,409) counted as closed (30 November 2026, run 17)

**The decision.** On 30 November 2026 the owner decided to count (861,620) as closed once the separate review R17N
passed build agent K8's full 2-descent for the curve of its chain, and (609,200), (809,409) once K8's version over
`ℚ(√2)` passed that review and build agent K9's chain had no hypothesis left, by the rule of §1 and §2 (kernel-checked
end to end, no hypotheses, after a separate hostile Lean review). Both conditions were met the same day: R17N passed
both descents (below), and K9's chain was closed with K8's theorem in its commit `6fe75ba` (GitHub run 46351529430).
With the decision the census is **425 listed, 425 closed, 0 open**. The three are counted in the tier of §1, "Lean, end
to end" (`LEDGER.md`, the census table of section "Tier B", the row "3 closed in tier A since run 17"; tier A, not
B). The decision was applied in run 17 by agent i17i on the branch `run17`; when this was written it was neither on
`main` nor in a release; it is first released in 0.8.0 (30 November 2026).

**What is counted.** The census's form of the three exclusions, in `lean_rank/LeanRank/NoMSS861Final.lean` and
`lean_rank/LeanRank/NoMSS809Closed.lean`, each with the hypotheses `hs : IsMSS a b c d e f g h i T` and
`hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup` of §1 and no other:

```lean
theorem NoMSS861Final.no_mss_861_620_abs … : |b + d| * 620 ≠ |h + f| * 861
theorem NoMSS861Final.no_mss_861_620_abs_rev … : |h + f| * 620 ≠ |b + d| * 861
theorem NoMSS809Closed.no_mss_809_409_abs … : |b + d| * 409 ≠ |h + f| * 809
theorem NoMSS809Closed.no_mss_809_409_abs_rev … : |h + f| * 409 ≠ |b + d| * 809
theorem NoMSS809Closed.no_mss_609_200_abs … : |b + d| * 200 ≠ |h + f| * 609
theorem NoMSS809Closed.no_mss_609_200_abs_rev … : |h + f| * 200 ≠ |b + d| * 609
```

In words: no 3×3 magic square of nine distinct squares has `|b + d| : |h + f|` equal to `861 : 620`, `809 : 409` or
`609 : 200`, or to the inverse of one of them, whatever the signs of the roots: the census's statement for these
three pairs. The signed forms `no_mss_861_620`, `no_mss_809_409`, `no_mss_609_200` (`(b + d) * n ≠ (h + f) * m`) are in
the same files. Of the distinctness the proofs use only `b² ≠ d²` and `b² ≠ f²` at `861 : 620` and `609 : 200`, and
only `b² ≠ d²` at `809 : 409` (the `…_weak` forms); review R17M's controls show that none of these can be dropped.
These files take the theorems of `NoMSS861.lean`, `NoMSS861Census.lean` (K10) and `NoMSS809Final.lean` (K9), which
assume one hypothesis `hrank`, the rank 0 of one elliptic curve, and discharge it with K8's theorems:

```lean
theorem Descent861.finrank_E861 :
    Module.finrank ℤ (Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point = 0
theorem Descent809.finrank_E809 :
    Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549764).Point = 0
```

where `Wc a b` is the curve `y² = x³ + ax² + bx` over `ℚ` (`E1RankGlue.lean`) and `Point` Mathlib's group of its
rational points. The kernel accepts each as the `hrank` of its chain (`NoMSS861Final.lean`, `NoMSS809Closed.hrank_809`); R17M also compared the two statements for 861 token for token.

**The grounds.** The rule of §1, point by point.

- *Kernel-checked end to end.* The whole argument, from the magic-square equations to the conclusion, is checked by
  the Lean kernel in one environment (`lean_rank/`, which also compiles the main-tree modules of the chain): at
  `861 : 620` the second-descent chain of `SECOND_DESCENT_CHAIN.md` with the four-class local step of run 16
  (`CensusCertificates.class_861_620`); at `809 : 409` the chain with X9's case split and the five-class local step
  (K9's certificate `CensusLocalStep5At809.class5_809_409`), and the partner map for `609 : 200`; rank 0 of the
  chains' curves by K8's full 2-descents (`LEDGER.md`, tier A, the rows of run 17 "Rank 0 by a full 2-descent in Lean
  for the curves of 861:620 and 809:409", "… edge ratio 861:620 …" and "… 809:409 or 609:200 …").
- *No hypotheses.* The six theorems assume nothing beyond the square and the distinctness of its nine entries. The
  rank-0 step uses M. Stoll's Mordell–Weil theorem (`fg_point_of_numberField`) and his results on the `x − T` map
  (`card_range_μ`, `card_ker_nsmul_two`) from the library `EllipticCurves`, proved there with the standard axioms:
  library dependencies, not hypotheses.
- *Standard axioms only.* Every `#print axioms` line of the files of the chains and of the descents answers a subset
  of `propext`, `Classical.choice`, `Quot.sound`; the CI job `rank` checks every such line of `lean_rank/`, and that
  no `sorry` occurs. No `native_decide`.
- *Separate hostile Lean reviews.* R17M (the chains given `hrank`) and R17N (the two descents), below: every counted
  theorem holds.

**What must be trusted.** As in §1 and §2: the Lean kernel of Lean v4.36.0; Mathlib v4.36.0 (`lean_rank/lake-manifest.json`,
commit `fc4f59e`); M. Stoll's `EllipticCurves` at `2164fb5` (its Mordell–Weil theorem `fg_point_of_numberField`, and
`card_range_μ`, `card_ker_nsmul_two`: the image of the `x − T` map has `2^rank·#E(ℚ)[2]` elements; and, in the torsion
steps, its reduction lemma); and that the statements above say what the census means (the step from the signed ratio
to the census's `|b + d| : |h + f|` is in Lean; what is left to the reader is that `IsMSS` and `Nodup` are the
census's square). The kernel checks every step; the parts that carry most of the weight, read by fewer eyes than the
rest:

- *K8's full 2-descents* (`GaussDescent.lean`, `Descent861.lean` over `ℚ × ℚ(i)`; `Sqrt2Descent.lean`,
  `Descent809.lean` over `ℚ × ℚ(√2)`): the image of the `x − T` map, sent injectively into `ℚˣ/□ × Kˣ/□`, is shown to
  lie in a set of at most three classes by local tests the kernel decides (the real places, Euler tests, residue
  tests at the primes of the discriminant, squares modulo 32, 16 and 64, and factorisations in `ℤ[i]`, `ℤ[√2]` proved
  without unique factorisation), so `2^rank·2 ≤ 3`. R17N read both files line by line, recomputed the two 2-Selmer
  groups with its own exact program (no PARI): `{1, 241·1481·i}` and `{1, 809}`, exactly the builder's surviving
  classes and the images of the 2-torsion (the class of `(0, 0)` is the second class, so the image has two elements,
  not three), and identified the two curves: `E0` with the recorded rank-0 curve of 861:620 (`second_123.jsonl`, curve
  `+23`), `W` with K1's minimal ℤ/2 curve of 809:409, 2-isogenous to the twist by −1 of the Jacobian of
  `Y² = 809·L1L3L4L5` (not the recorded curve `+14`).
- *K9's five-class certificate at 809:409* (`e809five_ok`, accepted by K5's checker of §2): R17M's Python twin leaves
  exactly the two degenerate tuples (`t = 0`, `t = ∞`), needs every line, and the parity split is load-bearing
  (`class5_809_409_needs_even`).
- *The torsion steps*: `E0(ℚ) = {O, (0, 0)}` by reduction at 11 and 17 (`points_861`), and the rational points of
  `C809 : y² = x(x − 4800683664)(x − 2659221832)`, 2-isogenous to `W`, are `O` and its three points of order 2, by
  reduction at 5 (`points_809`); R17M recomputed these reductions with PARI and by brute force.

**What the route does not need.** No output of PARI, Sage, Magma or of a script of this repository is an input of the
proof: the certificates and the descent tables were found by programs (K8's, K9's), and the kernel checks them. The
second route of run 13 for (609,200), (809,409) (Demjanenko–Manin on `E_a`, tier D) is not used and stays uncounted.

**The count without this decision.** 422 closed and 3 open, the count of §2: in the table of tier B of `LEDGER.md`
leave out the row "3 closed in tier A since run 17"; the open ratios are its three, (609,200), (809,409), (861,620).
Without this decision and that of §2: 418 closed and 7 open (§1); without any of the three decisions: 416 closed and 9
open, release 0.7.0. These were the counts for a reader who counted a closure only once it was in a release, until
0.8.0 (30 November 2026), which first released the nine closures of runs 16 and 17; they are the counts for a reader
who counts a closure only once a person has read it: none of the nine is read by a person.

**Separate Lean reviews (run 17).** Two AI agents that took no part in the build and wrote their verdicts before
reading the builders' reports.
- R17M (`reviews/review_r17m.md`) reviewed K10's chain at 861:620 and K9's at 809:409, 609:200, each given its
  hypothesis `hrank`: they hold (verdicts K10-0 to K10-6, K9-0 to K9-6), and each `hrank` is the right statement (for
  809 it showed it equivalent to the finiteness of the 2-isogenous curve `C809(ℚ)`). It had each import closure
  compiled from source on a clean GitHub runner (861: run 46345543111, 43 modules, 253 of 253 `#print axioms` lines
  standard; 809: run 46344523777, 45 modules, 274 of 274; none replayed from a cache), and its own 20 forged claims
  (P1–P11, Q1–Q9) were refused at their own lines in full `rank` jobs (runs 46344898670, 46345508743). It checked
  that K8's `finrank_E861` is token for token K10's `hrank`.
- R17N (`reviews/review_r17n.md`) reviewed K8's two descents: `finrank_E861`, `finite_E861`, `finrank_E809`,
  `finite_E809` and the generic lemmas of `GaussDescent.lean` and `Sqrt2Descent.lean` hold, with no hypothesis. Every
  module of the import closures (21 for `Descent861`, 22 for `Descent809`) was compiled from source on a clean GitHub
  runner (runs 46347003465, 46351684098; none replayed; standard axioms only); its controls and 29 forged claims
  (H1–H15, J1–J14) ran in full `rank` jobs (runs 46349024898: 370 of 370 lines standard; 46351667692: 395 of 395),
  each forged claim refused at its own line. Its gaps are wording ("Experiment, not counted"; "at most three" where
  the image has exactly two classes; the trusted base not named in the files; which curve `W` is), applied in run 17
  in comments only.

No person has read the statements or the proofs.

**CI.** The merged tree of run 17 (K7–K10 and K8 in `run17`, by the Lean integrator I17g), both jobs, with strict
audit diffs: run 46353241848 (30 November 2026; main AUDIT OK, 2835 theorems; rank 1558 of 1558 `#print axioms` lines
standard, the counts of that tree; the current build: `LEDGER.md`, "The current build"; the
forged-claim files `SecondDescent861Forge`, `Descent861Forge`, `NoMSS809Forge`, `Descent809Forge` refused at exactly
their lines). The edits of the third decision are documents and comments in Lean files.

## 4. 60 rank-0 closures counted on their Lean proofs: 293 / 132 (6 and 7 December 2026, release 0.9.1)

Written with Claude (an AI model), INT33, 7 December 2026. **No ratio is closed or opened by this decision**: the census
stays 425 listed, 425 closed, 0 open. What changes is what 60 of the closures rest on, so the split of `LEDGER.md`
("What the 425 closures rest on") changes from 233 with a Lean proof and 192 on computations only (release 0.9.0) to
**293 and 132**.

**The decision.** On 6 December 2026 the owner decided that the census rows of LR78's 4-descent batches move from
"computation only" to "Lean" in the census split once they pass their own hostile Lean review and CI; on 7 December 2026
(01:53 UTC) that they go into release 0.9.1 with the counts 293 / 132, published only after the CI workflow `qf78` is
green on the release commit (the conductor checks).

**What is counted.** `LeanRank.QF78.Census.no_mss_qf78_census` (`lean_rank/LeanRank/QF78/Census.lean`): no magic square of
nine distinct squares has census ratio `|b + d| : |h + f|`, in either order, equal to one of the 72 ratios of the batches
`Rows1`–`Rows11`; 60 of them are census pairs, exactly the 60 that the census closes by rank 0 with PARI's `ellrank`
(`scripts/checks/check_counts.py` checks this against `scripts/census/g1_full/closing_curves_192.tsv`). Their tier-B
method stays rank 0; the Lean proof is a second proof. `census_capstone_qf78` sharpens the capstone to the 132 pairs of
`computationOnly132`.

**What must be trusted.** As in §1–§3: the Lean v4.36.0 kernel, the definitions of Mathlib v4.36.0 and of M. Stoll's
`EllipticCurves` 2164fb5 (here also its 2-descent map `μ` with `card_range_μ` and `fg_point_of_numberField`), the
statements as written (`LEDGER.md`, row "60 more census ratios excluded end to end in Lean, by 4-descents").

**Separate Lean review.** REV-LR78, an AI agent that took no part in the build ([reviews/review_revlr78.md](../reviews/review_revlr78.md)):
statements and the 4-descent hold; its forged witnesses and forged Selmer lists were refused; must-fix items M1–M5
(wording, the CI's time limit and hand-off, the files whose counts change) applied in 0.9.1.

**CI.** The workflow `.github/workflows/qf78.yml` (two build parts and a job `census`), on the release commit. The Lean
files pinned since 0.9.0 (`Headline.lean`, `HeadlineCensus.lean`, `lean_rank/scripts/VerifiedTargets.lean`) are not
changed; their docstrings say 233 / 192 and record the state at release 0.9.0.

**The count without this decision.** 233 with a Lean proof and 192 on computations only, the split of release 0.9.0
(the 60 rows are then computation-only rank-0 closures, as in `HeadlineCensus.computationOnly192`).
