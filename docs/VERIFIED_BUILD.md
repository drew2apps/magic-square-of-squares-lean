Written with Claude (an AI model) for this project (agent vb, run 21, 3 December 2026; corrected by i21 after the reviews REF21 and REF21H).

# A verified build of the census closures and the capstone

**Since release 0.9.1** (INT33, written with Claude (an AI model)): 60 of the 192 pairs that this record calls
"without a Lean exclusion" have one, by the 4-descents of `lean_rank/LeanRank/QF78/` (`LEDGER.md`, row "60 more census
ratios excluded end to end in Lean, by 4-descents"; built by the CI workflow `qf78`, not by `verify_targets.sh`), and
`LeanRank.QF78.Census.census_capstone_qf78` reduces the census to 132 pairs. The pinned files quoted below
(`Headline.lean`, `HeadlineCensus.lean`, `VerifiedTargets.lean`, `axioms_targets.txt`) are unchanged, so their
docstrings still say 233 / 192: they, and this record, describe release 0.9.0 and earlier.

**What this is.** One record, for an outside reader, of how the Lean theorems that close the census pairs of the
second-descent chains and the census capstone were compiled and checked by the Lean kernel on the source files of
release 0.8.3 (main `0f3cc52`), with the axioms each depends on; how those files compare, byte for byte, with the trees
the separate Lean reviews built; what happened to CI run #98; and how anyone can repeat the check on their own machine
with one script, [`scripts/checks/verify_targets.sh`](../scripts/checks/verify_targets.sh).

**Bottom line.** On a clean GitHub runner with no build cache, the 88 repository files that the targets import, and
M. Stoll's `EllipticCurves`, were compiled from source (Mathlib v4.36.0 from Mathlib's own cache), and
[`lean_rank/scripts/VerifiedTargets.lean`](../lean_rank/scripts/VerifiedTargets.lean) printed exactly the 34 lines that
[`lean_rank/scripts/axioms_targets.txt`](../lean_rank/scripts/axioms_targets.txt) then held (37 since the review REF21H, §1): every target depends on the standard
axioms `propext`, `Classical.choice`, `Quot.sound` only (`isMSS_iff` on `propext` alone, the length of the list on
none). Every one of the 88 files lies in the import closure that at least one separate review compiled from
source (each review read the statements and the files of the chain it reviewed, as its report lists them, not every
file of its closure). Against the tree of the last review, R18H (the whole closure, run 18), 86 files are byte-identical; the other
two, `Headline.lean` and `HeadlineCensus.lean`, were changed after it by the integrator along the review's own findings
(no later review in `reviews/` reads the changed version). Against the trees of the run-16/17 reviews (R17L, R17M,
R17N, R17O) the files differ in comments and docstrings only, except two proofs that the builder changed after R17N's
first build and that R17N built again (§4). These are AI-written proofs and AI reviews; no person has read them.

*Integrator's note (i21, release 0.8.4; an AI model, not read by a person).* This record is of the Lean files of 0.8.3
(main `0f3cc52`). In 0.8.4 eight of the 88 files differ from them in docstrings and comments only: six in one line of the
module docstring (i21's relabelling of tiers: "`LEDGER.md`, tier B" became "`LEDGER.md`: tier A, counted in the census")
and `Headline.lean`, `HeadlineCensus.lean` in docstrings, after the review REF21H (its SHOULD-4 and nits). Their sha256 in
0.8.4: `NoMSS195.lean` `85b070151e1f6708c0efc9268b81c7f055c2b37f10f19e352a87ba7624eea3c7` (10998 bytes); `NoMSS195Final.lean` `4dc4baeb1237aebe1fcf60a8f04947dfe26db1d3b5c0cf2bfbc79ef29cbc530a` (2700 bytes); `NoMSS719.lean` `0b7dd59a0cf2a293d210bceee640385b6b6c6d209d64981b500cdcd8d679fd05` (7360 bytes); `NoMSS719Census.lean` `8c4287e813001eff6d032aa8ee412d5d30b8b7e1c8e0bd00a9270897fdeac9ec` (9535 bytes); `NoMSS991Final.lean` `003f67db4380fca6e2958175e9e82ad3dc0e841f652ff4d1aa09a0590ff554b6` (3487 bytes); `NoMSS991Census.lean` `614d4a271e544644e5df0736e493dab8be05053ac5bc7e953cedc6159d9e4a92` (10780 bytes); `Headline.lean` `fe8a0ec0098f3f5aedc1e15eb737c05672681e227da195ff03f608155a8d1b3c` (13565 bytes); `HeadlineCensus.lean` `0129e8e73013c17850bc80b330a69b9813a5536db821ce008af7553f7a0e5909` (24010 bytes). Against R18H's tree the six are now "C" (comments only) instead of "=" (§4). The other 80 files have
the sha256 of §3 (checked by i21). `VerifiedTargets.lean` pins two more targets since REF21H (§1). The Lean files of 0.8.4,
with `VerifiedTargets.lean` and the CI step of §7, were built and audited on GitHub in lean-ci run 47025229518 (strict, both
jobs; main's cache restored, so the changed modules and every module that imports them were compiled again, the others
replayed): `VerifiedTargets.lean` printed exactly `axioms_targets.txt` (whose 37 lines were taken from the output of that
build's predecessor, lean-ci run 47023388550, whose only failure was that diff), `VerifiedTargetsForge` and `Ref21hForge` were refused at exactly their lines. The
cache-free build of §2 (job `verify-fresh`) was run on the files of 0.8.3 only.

## 1. The targets

`VerifiedTargets.lean` restates each target's statement as an `example` proved by the library theorem (so a change of
a statement makes the file fail) and prints its axioms. The targets (names exact; namespaces `LeanRank.…`):

| pair (census form `\|b + d\| : \|h + f\|`) | theorems (both orientations) | file | closed since |
|---|---|---|---|
| 195 : 28, 223 : 167 | `NoMSS195Census.no_mss_195_28_abs`, `…_abs_rev`, `no_mss_223_167_abs`, `…_abs_rev` | `NoMSS195Census.lean` | run 16 |
| 991 : 263, 627 : 364 | `NoMSS991Census.no_mss_991_263_abs`, `…_abs_rev`, `no_mss_627_364_abs`, `…_abs_rev` | `NoMSS991Census.lean` | run 17 |
| 719 : 161, 440 : 279 | `NoMSS719Census.no_mss_719_161_abs`, `…_abs_rev`, `no_mss_440_279_abs`, `…_abs_rev` | `NoMSS719Census.lean` | run 17 |
| 809 : 409, 609 : 200 | `NoMSS809Closed.no_mss_809_409_abs`, `…_abs_rev`, `no_mss_609_200_abs`, `…_abs_rev` | `NoMSS809Closed.lean` | run 17 |
| 861 : 620 | `NoMSS861Final.no_mss_861_620_abs`, `…_abs_rev` | `NoMSS861Final.lean` | run 17 |

Each says: for integers `a, …, i, T` with `IsMSS a b c d e f g h i T` (the eight line sums equal `T`) and
`[a ^ 2, b ^ 2, …, i ^ 2].Nodup` (nine distinct squares), `|b + d| * n ≠ |h + f| * m`
(resp. `|h + f| * n ≠ |b + d| * m`) for the pair `m : n`; no other hypothesis. (The theorems of the same names in
`NoMSS861Census.lean` carry a hypothesis `hrank`; `NoMSS861Final` discharges it. Those in `NoMSS809Closed` discharge
`NoMSS809Final`'s.)

Also: the capstone `HeadlineCensus.census_capstone` (a magic square of nine distinct squares whose ratio is `m : n` or
`n : m`, coprime, `n < m ≤ 1000`, has `(m, n)` in the list `computationOnly192` of the 192 pairs closed by computation
only), its ratio-level form `census_capstone_ratio` (the ratio computed from the square), `census_capstone_of_cover`,
`computationOnly192_length`, their restatements `Headline.census_capstone`, `Headline.census_capstone_ratio`, the nine
one-name theorems `Headline.no_mss_ratio_*` and `Headline.isMSS_iff` (the definition written out); and, since 0.8.4
(the review REF21H, SHOULD-1), `HeadlineCensus.edge_sums_ne` and `Headline.edge_sums_ne` (the ratio `1 : 1` does not
occur, which makes `census_capstone_ratio` need no hypothesis on the ratio) and `Headline.computationOnly192_facts`
(what the list is: 192 distinct census pairs outside the cover descent and `leanClosed`, which with `leanClosed` cover
the 306 pairs of `CoverDescent.exceptions`), with their `#print axioms` lines: 37 lines in all (34 in vb's runs below).
[`VerifiedTargetsForge.lean`](../lean_rank/scripts/VerifiedTargetsForge.lean) holds six forged pins (another ratio, the
other orientation, another list, the bound 2000, distinctness weakened to `b² ≠ d²`, the length 191); each must be
refused at its own line (20 22 26 31 36 39), and was (runs below).

## 2. What was built, and how

Source: the Lean files of main `0f3cc52` (release 0.8.3). Its tree on GitHub (`bd22142e`) and the integrator's tree
`a2cdc25` (`be8e2e1f`) hold the same 5004 blobs; they differ only in the file mode of one shell script under
`experiments/`. The build tarballs were made with `git archive a2cdc25` plus the new files.

| build | GitHub run | commit (parent: main `0f3cc52`) | what | result |
|---|---|---|---|---|
| vb-1 | [47009317484](https://github.com/drew2apps/magic-square-of-squares-lean/actions/runs/47009317484) | `b971b5e` = main + `VerifiedTargets.lean`, `VerifiedTargetsForge.lean`, `.lean-ci/run`, `.lean-ci/strict` | main's own `lean-ci.yml`, both jobs, full mode, strict | success: `main` 497 s (AUDIT OK, 2835 theorems; the committed audit files match), `rank` 428 s (1952 of 1952 `#print axioms` lines of the sources answered, 0 non-standard; every check and forge of `ci.yml` passed); `VerifiedTargets.lean` exit 0, its 34 lines = `axioms_targets.txt`; the forge refused at 20 22 26 31 36 39 |
| vb-2 | [47010938105](https://github.com/drew2apps/magic-square-of-squares-lean/actions/runs/47010938105) | `7670f0e` = main + `VerifiedTargets.lean`, `VerifiedTargetsForge.lean`, `axioms_targets.txt`, `scripts/checks/verify_targets.sh`, `.lean-ci/strict`, with the `lean-ci.yml` of §7 plus a test-only job | (a) the proposed CI step in the `rank` job; (b) job `verify-fresh`: `scripts/checks/verify_targets.sh` on a clean runner, no cache | success: `main` 428 s and `rank` 461 s as in vb-1, and in `rank` the proposed step: the output of `VerifiedTargets.lean` equal to `axioms_targets.txt` (empty diff), the forge refused at its six lines; `verify-fresh` 1500 s: `VERIFY OK`, and its negative control (a forged expected file) refused with exit 1 |

**Why two builds.** `lean-ci.yml` (like `ci.yml`) restores the lake cache of `main`; when the sources equal `main`'s,
lake *replays* the cached `.olean` files and their stored messages instead of compiling (vb-1: 0 modules `Built`, 115
`Replayed`; #110 of `ci.yml` on `0f3cc52` likewise; #109 compiled only K14's six M3K14 modules, none in the targets'
closure). vb-1 shows that main's sources, its cache and every
check of CI agree; it is not a fresh kernel check. In vb-2's job `verify-fresh` there was no cache: lake compiled
`EllipticCurves` and the 88 repository modules from source (lake's log: 166 modules `Built`, none `Replayed`: exactly
the 88 repository modules of the closure, 39 of `EllipticCurves`, and the 39 modules of Mathlib's cache tool; no Mathlib
module), and only Mathlib's `.olean` files came from Mathlib's cache.

**Versions** (pinned in `lean_rank/`): Lean v4.36.0 (`lean_rank/lean-toolchain`; `lake --version`:
Lake 5.0.0-src+611c117, Lean 4.36.0); Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag v4.36.0); `EllipticCurves`
`2164fb57f067b75cd515029cddb2be50fd059983`; and, through Mathlib, plausible `054b228c`, LeanSearchClient `4fb58e74`,
importGraph `8370c640`, ProofWidgets `2f0f3520`, aesop `66ff77cf`, Qq `ff055a2f`, batteries `b4b25a38`, Cli `50810f72`
(`lean_rank/lake-manifest.json`). The main library (Lean v4.33.1) is not used by the targets: `lean_rank/` compiles the
25 main-library modules the targets import from the same source files with its own toolchain (`srcDir = ".."`).

**The axioms output**, verbatim (`lake env lean scripts/VerifiedTargets.lean` from `lean_rank/`; the committed file
[`lean_rank/scripts/axioms_targets.txt`](../lean_rank/scripts/axioms_targets.txt), sha256
`6f8056a3c501a4b4fd5721a5075638f71d820e71c87d69ced2dfc94a3ec6a79a`):

```
'LeanRank.Headline.isMSS_iff' depends on axioms: [propext]
'LeanRank.NoMSS195Census.no_mss_195_28_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS195Census.no_mss_195_28_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS195Census.no_mss_223_167_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS195Census.no_mss_223_167_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS991Census.no_mss_991_263_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS991Census.no_mss_991_263_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS991Census.no_mss_627_364_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS991Census.no_mss_627_364_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS719Census.no_mss_719_161_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS719Census.no_mss_719_161_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS719Census.no_mss_440_279_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS719Census.no_mss_440_279_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS809Closed.no_mss_809_409_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS809Closed.no_mss_809_409_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS809Closed.no_mss_609_200_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS809Closed.no_mss_609_200_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS861Final.no_mss_861_620_abs' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.NoMSS861Final.no_mss_861_620_abs_rev' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.HeadlineCensus.census_capstone_of_cover' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.HeadlineCensus.census_capstone' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.HeadlineCensus.census_capstone_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.HeadlineCensus.computationOnly192_length' does not depend on any axioms
'LeanRank.Headline.census_capstone' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.census_capstone_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_195_28' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_223_167' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_991_263' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_627_364' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_719_161' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_440_279' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_861_620' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_609_200' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.no_mss_ratio_809_409' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[0.9.0 note (DOCS, after the review REV09-A; nothing above is changed): this sha256 and the block are of the
34-line output before REF21H; the committed `axioms_targets.txt` has 37 lines (also `Headline.edge_sums_ne`,
`HeadlineCensus.edge_sums_ne`, `Headline.computationOnly192_facts`), sha256
`b5141477fe3b79f20c977f3bdf5c9830b3e530e53fe455425d7f34ee1429e05a`, unchanged since 0.8.4. In §3,
`lean_rank/lakefile.toml` differs from its row in five comment lines since 0.8.5 (`105bafc`); now sha256
`ab48bd8aec83f5bcf743cc59e81acf5c3180586b98224884f6107db9cad31633`, 2033 bytes.]

## 3. The import closure (sha256)

The repository files that `VerifiedTargets.lean` imports, directly or not: 88 (63 in `lean_rank/LeanRank/`, 25 in
`MagicSquareOfSquares/`), with `lean_rank/`'s lakefile, manifest and toolchain. External imports (Mathlib,
`EllipticCurves`, Lean's core) are pinned by the manifest above. The last column says which targets' closure holds the
file (`195`, `991`, `719`, `809`, `861`: the census forms of that file; `cap`: `HeadlineCensus`; `head`: `Headline`).

| sha256 | bytes | file | in the closure of |
|---|---:|---|---|
| `c26a02d6dd7e4185269ccd7cebe29ece7c5afa512c90e3bce760c799d45513e1` | 12400 | `MagicSquareOfSquares/CensusCertificates.lean` | 195 991 719 809 861 cap head |
| `61b271a789c32bff05bfa1c103b2ef50d5124629bbb97d38e94b4c700760f726` | 9612 | `MagicSquareOfSquares/CensusLink.lean` | 195 991 719 809 861 cap head |
| `b2ce3f5a11eea84b384c04b64137018752fce23d321d889ac7bfeff9a818e6c5` | 22854 | `MagicSquareOfSquares/CensusLocalStep.lean` | 195 991 719 809 861 cap head |
| `8ac1c9c58059470b72a898978b578faa636de62a54512730ba176b0eddafcbad` | 29603 | `MagicSquareOfSquares/CensusLocalStep5.lean` | 991 719 809 cap head |
| `db8e86d359a407d74f8708667bcafdcd017353104f918c89082d579254ccb9ca` | 10740 | `MagicSquareOfSquares/CensusLocalStep5At719.lean` | 719 cap head |
| `0f924cf4da5e1a7f30d2dcc8a46b61fe6684d7ec8fcb9d5c0b0e65129d365516` | 8439 | `MagicSquareOfSquares/CensusLocalStep5At809.lean` | 809 cap head |
| `2e8bf5eee4e46b1d42e853e2bfae9c325eb190d8385fda18048062b08e086c94` | 6841 | `MagicSquareOfSquares/CensusLocalStep5At991.lean` | 991 cap head |
| `7e4b6f8004a34e5c0c46b2b1a8ab49a46635d5f6dcfb45214c900dbd86d748e6` | 9018 | `MagicSquareOfSquares/CensusPartners.lean` | 195 991 719 809 861 cap head |
| `5da0684d651bb7a4587d17706e43220bdf960d9a99d42defb5e81668b9b1fd20` | 36052 | `MagicSquareOfSquares/ClassLocal.lean` | 195 991 719 809 861 cap head |
| `a8bdf35f2cf11b8a52354a2ce6a1e360fc22255c6b8f7f62aac26a9df46d16df` | 139633 | `MagicSquareOfSquares/CoverDescent.lean` | 195 991 719 809 861 cap head |
| `9f4ab41d74beaa4548e4f5a4483ca4db833aa67b030fdd748b38f8593a6c5f0c` | 71768 | `MagicSquareOfSquares/CoverDescentTable.lean` | 195 991 719 809 861 cap head |
| `7b052243d0eec43259d187e601428efd6bb9a51235ff52e90e535c366124c97e` | 4030 | `MagicSquareOfSquares/Defs.lean` | 195 991 719 809 861 cap head |
| `9ab3e2870fa5030cfb9d1fec0fc3e387f00cd6953d1d730b1e27e06ae12ff021` | 15793 | `MagicSquareOfSquares/G1.lean` | 195 991 719 809 861 cap head |
| `25e00d859f1f61199c93d82fdb7d05c90240c6bdb0430177975378931b3dd27c` | 6334 | `MagicSquareOfSquares/G1Bridge.lean` | 195 991 719 809 861 cap head |
| `ef8a4cfd1b1272b4b207ba6de572ef27ffcc1b1a3e831521e65032169cce8307` | 19589 | `MagicSquareOfSquares/G1Census1000.lean` | 195 991 719 809 861 cap head |
| `a5cd5017a12737c758e2eab51541e74b8553e061d0959de070aaaaa08cebb43f` | 6505 | `MagicSquareOfSquares/G1Classes.lean` | 195 991 719 809 861 cap head |
| `97e3ea638f5801781ca9051210e516b3ad59b3009ef84c3ff58d4438ca673c85` | 16595 | `MagicSquareOfSquares/G1Full.lean` | 195 991 719 809 861 cap head |
| `bdd1a0b1409f45ebe87c5d4f805fcd56e0c7cf14f0eb2d03808fa48bec08dedc` | 11429 | `MagicSquareOfSquares/G1FullCertificates.lean` | 195 991 719 809 861 cap head |
| `f9645986e9402a20831637c9c8e7847463c11c422d981b8d92cfcdd056ac53ab` | 7435 | `MagicSquareOfSquares/G1Primes.lean` | 195 991 719 809 861 cap head |
| `091a1f01be5da9e2b0e605210d350822e4eb2eae22fbc73a17902e2b026204ba` | 14563 | `MagicSquareOfSquares/G1Relations.lean` | 195 991 719 809 861 cap head |
| `ef67367d7e5caa85c624d34a3ad0b16492bef7450830e6aee4fc747719ced350` | 5869 | `MagicSquareOfSquares/G1Sigma.lean` | 991 719 809 861 cap head |
| `1a5aad402054defb8cc64af1572bb91dbb8630bfffea360d6e310c4a0e1086b3` | 6691 | `MagicSquareOfSquares/G1SigmaGeneric.lean` | 991 719 809 861 cap head |
| `be5b5c6ae6680d295d4531573935e30a17ec3b67544a773c89666ffd7eeda119` | 20438 | `MagicSquareOfSquares/SecondDescentIdentities.lean` | 195 991 719 809 861 cap head |
| `88857bcf4d9cc36d7578d4b658d6468fd943300d4159bd002d5f48f4dcebee97` | 139973 | `MagicSquareOfSquares/TwoDescentCertificates.lean` | 991 719 809 861 cap head |
| `6272fae8783b850e1b01f5585550dab63bdb2003eeaec64bea9c41325d751cd5` | 52956 | `MagicSquareOfSquares/TwoDescentMap.lean` | 991 719 809 861 cap head |
| `d4cbc218fd54c3e35dd1bf5d70dedf91faef72485babe30ca0053f892d5c2f1f` | 45870 | `lean_rank/LeanRank/CensusClosure.lean` | 195 991 719 809 861 cap head |
| `b5aa44d4c5be5202daa5df93c0a426807ec05511d02817e7790c1492079baa22` | 7500 | `lean_rank/LeanRank/CensusClosureMSS.lean` | 195 991 719 809 861 cap head |
| `2cf3a09bdc9d4b41952f0adac14ad27b0778ad9fd92e0bf8c491e2ec7c11b445` | 2971 | `lean_rank/LeanRank/CensusRows.lean` | cap head |
| `3e9b927c1964e6fe7fcce5188ac1acef1bbaf45f7f8943f651015acdbabe223d` | 123911 | `lean_rank/LeanRank/CensusRowsB1.lean` | cap head |
| `79df9ba8e3f8e516c1ee0a8645bb2b21251c11eb8c9a11f886c5d03fcf4c069c` | 244997 | `lean_rank/LeanRank/CensusRowsB2.lean` | cap head |
| `4e9fc59de1aef139d9903e4a736fd8a97247887f875238b70162069de049c113` | 233099 | `lean_rank/LeanRank/CensusRowsB3.lean` | cap head |
| `ef25903655098c8194020aeff77c0b0eb1311026efa884c1284f8065943fcb9c` | 163434 | `lean_rank/LeanRank/CensusRowsB4.lean` | cap head |
| `da64f1c123d0af835289beb617c3d6f1ad9232bbf3285a421cbc451d504abe4f` | 32585 | `lean_rank/LeanRank/CensusRowsB6.lean` | cap head |
| `21e3d33f958955b5d25f97a897aac02744e92d8087e021e06acfbe828cc2059e` | 17626 | `lean_rank/LeanRank/CensusRowsB7.lean` | cap head |
| `2b07fe6b6d78e53df0ee2e7a3cf421e39ef1d9a08b336cc9fad91b9f8eb3a20a` | 32178 | `lean_rank/LeanRank/CensusRowsB8.lean` | cap head |
| `541e249472cc6bc6ea4380290378b556701034e4a8672910af8ff8e15a66de49` | 84857 | `lean_rank/LeanRank/CensusRowsB9.lean` | cap head |
| `c09889f6d6296d94c6f953d655978d071a67a76787f29724e18a787119e49d28` | 10524 | `lean_rank/LeanRank/CensusRowsCensus.lean` | cap head |
| `7d0ae9b989b0eeb35272b01257665d7745244bf1022db8cd5976f57aa514d0d6` | 15877 | `lean_rank/LeanRank/CensusTorsion.lean` | cap head |
| `d8e61b38bda55d8588975b140dcf36e479c0a18029f113ac1593fa3d04786731` | 27904 | `lean_rank/LeanRank/Descent809.lean` | 809 cap head |
| `edc2085eacc9a93f0424963de51048141ba36669da4cc77b34f778e746cf258d` | 32997 | `lean_rank/LeanRank/Descent861.lean` | 861 cap head |
| `bd3e87a72bf97c4ff45b3a8fedfe3ba274c0c1e8e1f1e9d9cb9837c995e85e5e` | 19225 | `lean_rank/LeanRank/E1RankGlue.lean` | 991 719 809 861 cap head |
| `030123ed97acd380e46e2c2924f745ffb40e9d385a93cc3ae82881e40d317253` | 3286 | `lean_rank/LeanRank/EulerCrit.lean` | 991 719 809 861 cap head |
| `d80d0685b02cb000bcc208e5f3d20a0bca070b39e6187401c7223d19b94fa323` | 39058 | `lean_rank/LeanRank/GaussDescent.lean` | 809 861 cap head |
| `2a33afd277265e1e42bfc7722bc928e1a6acea928390ff85e43ad4487f96bdbf` | 13515 | `lean_rank/LeanRank/Headline.lean` | head |
| `aeb687fb56cf14664c9d4e07439b659f024b273188a8bda0f4fc19d1855a4f22` | 23621 | `lean_rank/LeanRank/HeadlineCensus.lean` | cap head |
| `1c179b6f557b4fdfbd8e48149be259d24bef70987924482543f5e6cc068356b2` | 17736 | `lean_rank/LeanRank/LemmaB.lean` | 991 719 809 861 cap head |
| `4c2bde4c49c531372becb5a98febad6ba7669571382709d611fb6e70f0b97279` | 6775 | `lean_rank/LeanRank/LemmaDBridge.lean` | 991 719 809 861 cap head |
| `08b3c73b936341138dbec02d7112271d346d60722bf00f52f9c0521d571e0025` | 12873 | `lean_rank/LeanRank/LemmaDEquiv.lean` | 991 719 809 861 cap head |
| `c6b63a40077463375f978b931c5794dd55fc995f4a72116f375ef7aad931f960` | 14631 | `lean_rank/LeanRank/LemmaDReduction.lean` | 991 719 809 861 cap head |
| `1632d010229617e075d8fcc51fa70846c3c7f4d81d4717b3c8af1a2b8f86451b` | 10975 | `lean_rank/LeanRank/NoMSS195.lean` | 195 991 719 809 861 cap head |
| `bb18902bf14d432d54b0ef30a28ed433ac67b47499b5b35da0e380f392a5f672` | 14628 | `lean_rank/LeanRank/NoMSS195Census.lean` | 195 cap head |
| `b4a2aa7db8cb7cf25bf755d7327a2d9399ebd4e49050bccc97cd82ca8bb862b5` | 2677 | `lean_rank/LeanRank/NoMSS195Final.lean` | 195 cap head |
| `ed7026017c791bd3766fa29d5a15ebb99e254fdc6a8859949c9d1f4ba90542b6` | 7337 | `lean_rank/LeanRank/NoMSS719.lean` | 719 cap head |
| `9d208998fe897547cc42f7025622cbaf11c509e07d12bba39a3dfd8666551d41` | 9512 | `lean_rank/LeanRank/NoMSS719Census.lean` | 719 cap head |
| `061970be6bb1daf2b2cbbed2436298fae8b4bae7ffe737406953a552272cb702` | 14341 | `lean_rank/LeanRank/NoMSS809.lean` | 809 cap head |
| `b110ebd58f9dd85e299526e618a916ffd1cffb961e93848685521cace8e90eb8` | 4787 | `lean_rank/LeanRank/NoMSS809Closed.lean` | 809 cap head |
| `6c0f85f5c5d5f0df769ebc9ee76591b3388cd34a3fcf8f901deb7c57d1ad2527` | 13906 | `lean_rank/LeanRank/NoMSS809Final.lean` | 809 cap head |
| `5af0a34788a26b0b5efbe2b5ef654d7277dbe914516d24115db4f06a13be4cc2` | 7509 | `lean_rank/LeanRank/NoMSS861.lean` | 861 cap head |
| `92968019da122301f1b3ab2b48100c9b6adaf0b353e7b606ac1876bb9209a3e4` | 7505 | `lean_rank/LeanRank/NoMSS861Census.lean` | 861 cap head |
| `fd02b0589f0e851e4fbf2d60a5c58b2dfa2ccd135f6695f9d5b80e1dc2a510b9` | 3756 | `lean_rank/LeanRank/NoMSS861Final.lean` | 861 cap head |
| `eb5dd37c204b0dec2f10f5c56919fdd67d0eaae0cd085c40fbc30ec17934dc1d` | 14047 | `lean_rank/LeanRank/NoMSS991.lean` | 991 cap head |
| `a4059813f65c32b19c26fe268ff0b53076e26c4aac93069322c7393568d220c0` | 10757 | `lean_rank/LeanRank/NoMSS991Census.lean` | 991 cap head |
| `04660bdb83e4646c2ea9588bd50c14f7b264cae0dd51584f8ab674ac87893a09` | 3464 | `lean_rank/LeanRank/NoMSS991Final.lean` | 991 cap head |
| `63baab41880acdc6caf7cd359f61e7aa4ff46e596f247a6de60e6268a90597a8` | 8971 | `lean_rank/LeanRank/Rank.lean` | 991 719 809 861 cap head |
| `28d2b8878d2150e9808c69e61dcf5b95fe0ead49ea92e5b8be442bae70597d70` | 30726 | `lean_rank/LeanRank/RankZero.lean` | 195 991 719 809 861 cap head |
| `59d92cabd88fea54b6b29c09aee60b6fc18d3ff69bc3c2f5cd06e99d01a5727e` | 15758 | `lean_rank/LeanRank/RankZero195.lean` | 195 cap head |
| `46e0bac1afe70caa635bf650a82142b7130b02fa50bf0fb5ab2d2955c6c6f885` | 12491 | `lean_rank/LeanRank/RankZero719.lean` | 719 cap head |
| `3a118b9f151973233e9e03f9aefde12dd3b93d13e88f51a3b2dcf152edbbb205` | 10086 | `lean_rank/LeanRank/RankZero991.lean` | 991 cap head |
| `496b1a4916f4b5d15252139dad930b64e8ef1e316f3753473ba3feb72be075c3` | 57214 | `lean_rank/LeanRank/RankZero991Rows.lean` | 991 cap head |
| `2ad1787e53cb99618739e6a6334e2f33bc4a9f67ac3b88349cb2bc7f519c7b54` | 11186 | `lean_rank/LeanRank/RankZeroCensus.lean` | 195 991 719 809 861 cap head |
| `bb98fb74acbeeceefcfa8820ba9fea37d9d51243e0da226a761c876e45bdaa86` | 4301 | `lean_rank/LeanRank/RankZeroCert3.lean` | 991 cap head |
| `2bdc9e6f8041ba4ab31734ab97aa1733e3cdc6e623f696e0fb2044df36e5ce9d` | 22445 | `lean_rank/LeanRank/RankZeroGen.lean` | 195 991 719 809 861 cap head |
| `49b7117ea8437761d1acfc3172f862a9fe12762bc25ba43e2c3d07f7598d9aa6` | 16634 | `lean_rank/LeanRank/RankZeroGenCurve.lean` | 195 991 719 809 861 cap head |
| `1bb7168ed3e17363962111259170629cd380239336e6ece56c507a5ab64bc682` | 20489 | `lean_rank/LeanRank/RankZeroIsog.lean` | 719 809 861 cap head |
| `a6f9f1f2650525b382cab9609a838479f57049c9072d97268005015f8ad6b0fc` | 7826 | `lean_rank/LeanRank/RankZeroMaps.lean` | 991 719 809 861 cap head |
| `dba3c95f5cd1fd3869d7dd3e7a568a4062357a0fe5d28aaf955c08873117d4cf` | 39149 | `lean_rank/LeanRank/RankZeroNode.lean` | cap head |
| `b855ee6c2546fbfacf033e1e8e54f60ac1509544e2059dfb03e0188a1e28e47b` | 15240 | `lean_rank/LeanRank/RankZeroPoints.lean` | 195 991 719 809 861 cap head |
| `52ae722d5fe5d0bf78a954b64f67061d78f187fcfea4c51a21444045444cf2f1` | 11242 | `lean_rank/LeanRank/RankZeroRows.lean` | cap head |
| `8f5028e56e5c1532d7e86704c9514a869a318b38ac7b8c38f4e9e73916c73ae5` | 37328 | `lean_rank/LeanRank/RankZeroTwist.lean` | 991 719 809 861 cap head |
| `e039aac4ff211aa1f5ad9e5ad44c465c75664c5ee0c5f886ba7298824e1ff9b8` | 37564 | `lean_rank/LeanRank/RankZeroTwist2.lean` | 991 cap head |
| `2e1a062e808ed11ccee3d8971b043dc5bd59a5d5db5a8a44cce7378da2a17e38` | 25480 | `lean_rank/LeanRank/SecondDescent195.lean` | 195 991 719 809 861 cap head |
| `1cad1f962d0ae94095bffb7798dea45e2d35ab682f9633fecaac995f30b28b1f` | 35021 | `lean_rank/LeanRank/SecondDescent719.lean` | 719 cap head |
| `02f4e029de3aad478860cdf6c366de6b23f82a464b10ffe02fcc70b50b5b1072` | 27352 | `lean_rank/LeanRank/SecondDescent809.lean` | 809 cap head |
| `a9d8b657ba38fd0d1856b85fe22f29d7b2ac0869fd7c1e12b77e331e0f87da08` | 29507 | `lean_rank/LeanRank/SecondDescent861.lean` | 861 cap head |
| `abeeb706bf76b65de737f02e812f5f2ede6215c7ce674079aa538b4f269be108` | 26918 | `lean_rank/LeanRank/SecondDescent991.lean` | 991 cap head |
| `1c7a4143027d1c470d47c02153ad6e7d3cc7e5fb60e3cc735fb0022f7e24084a` | 43934 | `lean_rank/LeanRank/Sqrt2Descent.lean` | 809 cap head |
| `5bdb39c781b196a1e3a69fe1a705312b97e2f338ca43fcbe05c8e7b059a81d15` | 13834 | `lean_rank/LeanRank/Theorem2Family.lean` | 991 719 809 861 cap head |
| `393cfdd5ddd92ade2d1d21e00bf1661592e08d1551d6d97c163f603139572305` | 3337 | `lean_rank/LeanRank/TwoIsogenyMaps.lean` | 991 719 809 861 cap head |
| `3b683adc153855e0242a1348008cf254ddec63cfa218804ac1d5ddc1ec348f39` | 1932 | `lean_rank/lakefile.toml` | config |
| `c014b321c6bef259b864986fcb279d3393239f794aae0520527fd7c4fcb12561` | 3489 | `lean_rank/lake-manifest.json` | config |
| `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` | 25 | `lean_rank/lean-toolchain` | config |

## 4. Byte-compare with the trees the reviews built

Each separate review (an AI agent that took no part in the build) compiled the import closure of the theorems it
reviewed from source on GitHub (it read the statements and the files its report names, not every file of the closure) with a marker comment appended to every file, so that nothing was replayed
(`Built` for every module, none `Replayed`). The reviewed trees are git commits of the builders' branches, kept in the
conductor's object store; the tarballs the reviewers pushed are kept too (the copies on the owner's computer, which the
build helper pushed, and the conductor's copies have the same sha256, and those the reviews quote match), and their
files agree with the commits. None of these commits is in this repository's history (`b6af3bb` has the tree of the
published `1389045`), so this comparison cannot be repeated from a clone; the sha256 of §3 can.

| review | tree it reviewed | closure built (fresh build: GitHub run, modules built) | files of our closure in it: byte-identical / comments only / code differs |
|---|---|---|---|
| R17L ([review](../reviews/review_r17l.md)) | `b6af3bb` (the tree of run 16's main `1389045`) | `NoMSS195Final`: run 46334811944, 28 built | 18 / 10 / 0 (of 28) |
| R17M ([review](../reviews/review_r17m.md)) | K6 `ea77771` | `NoMSS991Final` + `SecondDescent991Link` at `b6d0483` (the same closure): run 46338423851, 51 built; `NoMSS991Census` in the full build of `ea77771`, run 46340588356 | 21 / 30 / 0 (of 51) |
| R17M | K5 `5cd814c` | `NoMSS719Census`: run 46340632848, 48 built | 21 / 27 / 0 (of 48) |
| R17M | K9 `7256e83` | `NoMSS809Final` + `SecondDescent809Link`: run 46344523777, 45 built | 29 / 15 / 0 (of 44) |
| R17M | K10 `09c810f` | `NoMSS861Census` + `SecondDescent861Link`: run 46345543111, 43 built | 29 / 13 / 0 (of 42) |
| R17N ([review](../reviews/review_r17n.md)) | K8 `a10ab35` | `Descent861`: run 46347003465, 21 built | 6 / 13 / **2** (of 21) |
| R17N | K8 `4895436` | `Descent861` + R17N's controls: run 46350045142 | 6 / 15 / 0 (of 21) |
| R17N | K8 `cf1081f` | `Descent809`: run 46351684098, 22 built | 6 / 16 / 0 (of 22) |
| R17O ([review](../reviews/review_r17o.md)) | K7 `abbaaad` | `CensusRows`: run 46349502925, 38 built | 11 / 27 / 0 (of 38) |
| R18H ([review](../reviews/review_r18h.md)) | K11 `aa7ddb1` | `Headline` + R18H's controls: run 46494062901, 89 built | 86 / 0 / **2** (of 88) |

"Comments only": equal after removing Lean comments and docstrings, with the indentation of every code line kept (a
script of the run-20 agent vb, kept with its files; its eleven controls — a docstring, a line comment, a nested comment,
an appended marker, a changed indentation, a changed statement, a changed proof, an added command, `--` inside a string
— each give the expected class). These are the docstring updates the integrators made when the closures were counted
("Reviewed by …", "Since run 17 the census counts …"). Every file of the closure lies in at least one review's closure;
each lies in R18H's.

**The four code differences.**
1. `lean_rank/LeanRank/Descent861.lean`, `GaussDescent.lean` against `a10ab35`: K8's later commit `4895436` replaced
   deprecated lemma names in proofs (`dif_neg` → `dite_eq_right` twice, `if_neg` → `ite_eq_right` twice,
   `if_pos` → `ite_eq_left` once) and `<;> ring` by `; ring` twice; statements unchanged.
   Main's files equal `4895436`'s up to comments, and R17N built `4895436` too (run 46350045142; its forged claims
   refused at the same 15 lines).
2. `lean_rank/LeanRank/Headline.lean`, `HeadlineCensus.lean` against `aa7ddb1`: the integrator i18 applied R18H's
   findings after the review: R18H's theorems `bh_df` and `edge_sums_ne` (with a wrapper `Headline.edge_sums_ne`) and
   its control `capstone_needs_more_than_bd` brought in; the hypothesis `hne : (b + d).natAbs ≠ (h + f).natAbs` dropped
   from `census_capstone_ratio` in both files (proved inside from `edge_sums_ne`), so the statement is stronger, and
   `capstone_ratio_needs_distinct` adjusted; `Headline.computationOnly192_facts` strengthened by `Nodup` and the cover of
   `CoverDescent.exceptions` (R18H's G4); docstrings (G1–G3, G6, G8; CHANGES.md, 0.8.1). This version was compiled in
   every CI run since 0.8.1 and in vb-2 from source; the separate review REF21H (run 21,
   [review_ref21h.md](../reviews/review_ref21h.md)) read it: it holds, with gaps in wording and controls, applied in
   0.8.4 (docstrings of both files; REF21H's forged claims `Ref21hForge.lean` and seven controls `Ref21hChecks.lean`
   in CI; the two more targets of §1).

The four diffs, verbatim (unified diff, 2 lines of context):

<details><summary>`Descent861.lean`: R17N's first tree `a10ab35` → main</summary>

```diff
--- R17N:K8:a10ab35/lean_rank/LeanRank/Descent861.lean
+++ main/lean_rank/LeanRank/Descent861.lean
@@ -4,5 +4,8 @@
 # `rank E0(ℚ) = 0` for the curve of (861,620), by a full 2-descent over `ℚ × ℚ(i)`
 
-Written by an AI model (k8, run 17); not read by a person.  Experiment, not counted.
+Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds).
+Used by `NoMSS861Final.lean` (K10), on which the census counts `(861,620)` as closed since the third decision of
+run 17 (`docs/DECISIONS.md` §3). Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5
+(Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).
 
 `E0 : y² = x(x² + Ax + B)`, `A = 2289517201409088004`, `B = k²`, `k = 2·13·37·193·241·1481·17755657`
@@ -20,5 +23,7 @@
   (`typeI`) and `241, 1481` (`typeIV`) leave only `d = 1` and `δ ∈ {1, 241·1481·i}` (`check2_ok`, by the
   kernel);
-* hence `Ψ(im μ)` has at most three elements (the two classes and that of `(0, 0)`), and
+* hence `Ψ(im μ)` has at most three elements (the two classes and that of `(0, 0)`; in fact the class of `(0, 0)`
+  is the second class, since `A' − c'i = 241·1481·i·(1125721 − 1424561i)²`, so the image has exactly two
+  elements, review r17n), and
   `2^rank · #E0(ℚ)[2] = 2^rank · 2 ≤ 3` (Stoll's `card_range_μ`): **`finrank_E861`**.
 -/
@@ -453,5 +458,5 @@
 theorem clsK_eq {u : Kˣ} {d w : K} (hd : d ≠ 0) (hw : w ≠ 0) (h : (u : K) = d * w ^ 2) :
     (QuotientGroup.mk u : Units.modPow K 2) = clsK d := by
-  rw [clsK, dif_neg hd, Units.modPow.mk_eq_mk_iff]
+  rw [clsK, dite_eq_right hd, Units.modPow.mk_eq_mk_iff]
   refine ⟨(Units.mk0 w hw)⁻¹, Units.ext ?_⟩
   simp only [Units.val_mk0, Units.val_mul, Units.val_pow_eq_pow_val, Units.val_inv_eq_inv_val, h]
@@ -459,5 +464,5 @@
 
 theorem clsK_one : clsK 1 = 1 := by
-  rw [clsK, dif_neg one_ne_zero]
+  rw [clsK, dite_eq_right one_ne_zero]
   exact (Units.modPow.mk_eq_one_iff_isSquare).mpr ⟨1, by simp⟩
 
```

</details>

<details><summary>`GaussDescent.lean`: R17N's first tree `a10ab35` → main</summary>

```diff
--- R17N:K8:a10ab35/lean_rank/LeanRank/GaussDescent.lean
+++ main/lean_rank/LeanRank/GaussDescent.lean
@@ -7,5 +7,9 @@
 # Gaussian-integer pieces of a full 2-descent over `ℚ × ℚ(i)`
 
-Written by an AI model (k8, run 17); not read by a person.  Experiment, not counted.
+Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds).
+Used by `Descent861.lean` and, through `Sqrt2Descent.lean`, by `Descent809.lean`, on which the census counts
+`(861,620)`, `(609,200)`, `(809,409)` as closed since the third decision of run 17 (`docs/DECISIONS.md` §3).
+Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5
+(Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).
 
 For `E : y² = x(x² + Ax + B)` with `A = 2A'`, `B = A'² + c'²` (so `x² + Ax + B` splits over `ℚ(i)`,
@@ -85,13 +89,13 @@
       have ih := pmA_modEq m fuel (b * b % m) (k / 2)
         (if k % 2 = 1 then acc * b % m else acc) hk2
-      simp only [pmA, if_neg hk0]
+      simp only [pmA, ite_eq_right hk0]
       refine ih.trans ?_
       have hb : b * b % m ≡ b ^ 2 [ZMOD m] := by rw [sq]; exact Int.mod_modEq _ _
       rcases Nat.mod_two_eq_zero_or_one k with h0 | h1
-      · rw [if_neg (show ¬ (k % 2 = 1) by omega)]
+      · rw [ite_eq_right (show ¬ (k % 2 = 1) by omega)]
         calc acc * (b * b % m) ^ (k / 2) ≡ acc * (b ^ 2) ^ (k / 2) [ZMOD m] :=
               (hb.pow _).mul_left _
           _ = acc * b ^ k := by rw [← pow_mul]; congr 2; omega
-      · rw [if_pos h1]
+      · rw [ite_eq_left h1]
         calc acc * b % m * (b * b % m) ^ (k / 2) ≡ acc * b * (b ^ 2) ^ (k / 2) [ZMOD m] :=
               (Int.mod_modEq _ _).mul (hb.pow _)
@@ -149,5 +153,5 @@
     dl 0 (2 * k) * β ^ 2 = dl 1 k * (Zsqrtd.sqrtd * (1 + Zsqrtd.sqrtd) * β) ^ 2 := by
   have : dl 1 k * (Zsqrtd.sqrtd * (1 + Zsqrtd.sqrtd)) ^ 2 = dl 0 (2 * k) := by
-    ext <;> simp [dl1, dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul] <;> ring
+    ext <;> simp [dl1, dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
   rw [mul_pow, ← mul_assoc, this]
 
@@ -156,5 +160,5 @@
     dl 1 (2 * k) * β ^ 2 = dl 0 k * ((1 + Zsqrtd.sqrtd) * β) ^ 2 := by
   have : dl 0 k * (1 + Zsqrtd.sqrtd) ^ 2 = dl 1 (2 * k) := by
-    ext <;> simp [dl1, dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul] <;> ring
+    ext <;> simp [dl1, dl0, sq, Zsqrtd.re_mul, Zsqrtd.im_mul]; ring
   rw [mul_pow, ← mul_assoc, this]
 
```

</details>

<details><summary>`HeadlineCensus.lean`: R18H's tree `aa7ddb1` → main</summary>

```diff
--- R18H:K11:aa7ddb1/lean_rank/LeanRank/HeadlineCensus.lean
+++ main/lean_rank/LeanRank/HeadlineCensus.lean
@@ -10,6 +10,7 @@
 # The census capstone: the list `computationOnly192`, its checks, and the proof
 
-Written by an AI model (k11, run 18), not read by a person. Read `Headline.lean` first: it states the capstone and
-the exclusions with uniform names; this file holds the list, the checks on it, and the proofs.
+Written by an AI model (k11, run 18; `bh_df`, `edge_sums_ne` and `capstone_needs_more_than_bd` by the review R18H,
+brought in by i18), not read by a person. Read `Headline.lean` first: it states the capstone and the exclusions with
+uniform names; this file holds the list, the checks on it, and the proofs.
 
 The census lists 425 coprime pairs `1 ≤ n < m ≤ 1000` (`G1.exceptions1000`); every other coprime pair in that range
@@ -21,5 +22,5 @@
   second-descent chains (`nineRatios`, `no_mss_nine`), the six of `CensusClosureMSS.no_mss_census`, and the 99 census
   pairs among the 144 of `CensusRows.ratiosAll` (`CensusRowsCensus.no_mss_rows_census`);
-* the other 192 are `computationOnly192`: closed in the census by computations outside Lean.
+* the other 192 are `computationOnly192`: no Lean exclusion; the census closes them by computations outside Lean.
 
 The checks, each by `decide +kernel` on the lists: `computationOnly192` has 192 pairs without repetition, all in the
@@ -36,8 +37,10 @@
   `lean_rank/scripts/HeadlineForge.lean` checks that the cover fails, and so this proof, for the list with a pair
   removed. `census_capstone_ratio`: the same with the census ratio of the square computed (`|b + d|`, `|h + f|`
-  divided by their gcd, the larger first).
+  divided by their gcd, the larger first); it needs no hypothesis `|b + d| ≠ |h + f|`, since `edge_sums_ne` proves it
+  for nine distinct squares (the ratio `1 : 1` cannot occur).
 * Control: `capstone_needs_distinct`, without distinctness the capstone is false (a square with repeated entries and
   edge ratio `45 : 28`, a pair closed in Lean and so not in the list); `capstone_ratio_needs_distinct`, the same for
-  `census_capstone_ratio`.
+  `census_capstone_ratio`; `capstone_needs_more_than_bd`, the capstone is false with `Nodup` weakened to `b² ≠ d²`,
+  `h² ≠ f²` (the hypotheses of the main library's census theorems give no more than these).
 -/
 
@@ -57,4 +60,31 @@
   · linear_combination (b - d) * h0
   · linear_combination (h - f) * h0
+
+/-- In a magic square of squares, `b² + h² = d² + f²` (the middle column and the middle row). (Review R18H.) -/
+theorem bh_df {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
+    b ^ 2 + h ^ 2 = d ^ 2 + f ^ 2 := by
+  obtain ⟨-, r₂, -, -, c₂, -, -, -⟩ := CensusClosureMSS.lines hs
+  linarith
+
+/-- **The ratio `1 : 1` is impossible**: with nine distinct squares, `|b + d| ≠ |h + f|` (if `b + d = ±(h + f)`, then
+`b² + h² = d² + f²` forces `b = ±f`). (Review R18H.) -/
+theorem edge_sums_ne {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
+    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
+    |b + d| ≠ |h + f| := by
+  have key := bh_df hs
+  have hbf2 := (CensusClosureMSS.bd_bf_of_nodup hd).2
+  have hbd0 := (facts_of_nodup hd).2.1
+  intro habs
+  rcases abs_eq_abs.mp habs with h1 | h1
+  · have h2 : (b + d) * ((b - f) * 2) = 0 := by linear_combination key + (b + d - f + h) * h1
+    rcases mul_eq_zero.mp h2 with h3 | h3
+    · exact hbd0 h3
+    · have h4 : b = f := by omega
+      exact hbf2 (by rw [h4])
+  · have h2 : (b + d) * ((b + f) * 2) = 0 := by linear_combination key + (b + d + f - h) * h1
+    rcases mul_eq_zero.mp h2 with h3 | h3
+    · exact hbd0 h3
+    · have h4 : b = -f := by omega
+      exact hbf2 (by rw [h4, neg_sq])
 
 /-- **A signed exclusion for every square of distinct squares gives the census form, in both orders.** -/
@@ -131,6 +161,7 @@
 /-! ### The 192 census pairs closed by computation only, and the checks -/
 
-/-- **The 192 census pairs that no Lean theorem excludes**: `CoverDescent.exceptions` without `leanClosed`. They are
-closed in the census by computations outside Lean (`LEDGER.md`, tier B). -/
+/-- **The 192 census pairs without a Lean exclusion**: `CoverDescent.exceptions` without `leanClosed` (no other Lean
+theorem of the repository names one of them: a search of the declarations, run 18, R18H). They are closed in the census
+by computations outside Lean (`LEDGER.md`, tier B; one row each in `docs/CENSUS_TABLE.md`). -/
 def computationOnly192 : List (ℕ × ℕ) := [
   (15, 8), (21, 20), (23, 7), (40, 9), (41, 1), (49, 31), (55, 48), (72, 65), (80, 39), (91, 60), (99, 20), (103, 7),
@@ -237,12 +268,16 @@
 
 /-- **The capstone with the ratio computed from the square.** Let `u = |b + d|` and `v = |h + f|` (natural numbers)
-and `k = gcd(u, v)`. If `u ≠ v` and `max(u, v) / k ≤ 1000`, then `(max(u, v) / k, min(u, v) / k)`, the census ratio of
-the square, is in `computationOnly192`. -/
+and `k = gcd(u, v)`. If `max(u, v) / k ≤ 1000`, then `(max(u, v) / k, min(u, v) / k)`, the census ratio of the square,
+is in `computationOnly192`. (`u ≠ v` always holds here: `edge_sums_ne`; run 18, i18, after the review R18H, dropped
+the hypothesis `u ≠ v` that K11's first version had.) -/
 theorem census_capstone_ratio {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
     (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup)
-    (hne : (b + d).natAbs ≠ (h + f).natAbs)
     (hm : max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000) :
     (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
       min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈ computationOnly192 := by
+  have hne : (b + d).natAbs ≠ (h + f).natAbs := fun h0 => edge_sums_ne hs hd (by
+    have e1 : (((b + d).natAbs : ℕ) : ℤ) = |b + d| := by simp
+    have e2 : (((h + f).natAbs : ℕ) : ℤ) = |h + f| := by simp
+    rw [← e1, ← e2, h0])
   obtain ⟨-, hbd0, -⟩ := facts_of_nodup hd
   have habs : ∀ x : ℤ, ((x.natAbs : ℕ) : ℤ) = |x| := fun x => by simp
@@ -291,15 +326,31 @@
 /-- … and so is `census_capstone_ratio` (the same square: `u = 90`, `v = 56`, `gcd = 2`). -/
 theorem capstone_ratio_needs_distinct :
-    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → (b + d).natAbs ≠ (h + f).natAbs →
+    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T →
       max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000 →
       (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
         min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈ computationOnly192 := by
   intro H
-  exact absurd (H 53 73 17 17 53 73 73 (-17) 53 8427 CensusRowsCensus.degenerate_45_28 (by decide +kernel)
-    (by decide +kernel)) (by decide +kernel)
+  exact absurd (H 53 73 17 17 53 73 73 (-17) 53 8427 CensusRowsCensus.degenerate_45_28 (by decide +kernel))
+    (by decide +kernel)
+
+/-- **Weaker distinctness is not enough**: with `b² ≠ d²` and `h² ≠ f²` in place of `Nodup` (they give `b ≠ d`,
+`b + d ≠ 0`, `h ≠ f`, `h + f ≠ 0`, more than the main library's census theorems assume) the capstone is false: the
+same square `53 73 17 / 17 53 73 / 73 −17 53` (`b + d = 90`, `h + f = 56`, ratio `45 : 28`, closed in Lean). (Review
+R18H.) -/
+theorem capstone_needs_more_than_bd :
+    ¬ ∀ a b c d e f g h i T : ℤ, IsMSS a b c d e f g h i T → b ^ 2 ≠ d ^ 2 → h ^ 2 ≠ f ^ 2 →
+      ∀ m n : ℕ, n < m → m ≤ 1000 → Nat.Coprime m n →
+      (|b + d| * n = |h + f| * m ∨ |h + f| * n = |b + d| * m) → (m, n) ∈ computationOnly192 := by
+  intro H
+  have h1 := H 53 73 17 17 53 73 73 (-17) 53 8427 CensusRowsCensus.degenerate_45_28 (by norm_num) (by norm_num)
+    45 28 (by norm_num) (by norm_num) (show Nat.gcd 45 28 = 1 by decide +kernel)
+    (Or.inl (NoMSS195Census.abs_of_ratio (by norm_num) (by norm_num) (by norm_num)))
+  exact absurd h1 (by decide +kernel)
 
 end LeanRank.HeadlineCensus
 
 #print axioms LeanRank.HeadlineCensus.facts_of_nodup
+#print axioms LeanRank.HeadlineCensus.bh_df
+#print axioms LeanRank.HeadlineCensus.edge_sums_ne
 #print axioms LeanRank.HeadlineCensus.census_form_of_signed
 #print axioms LeanRank.HeadlineCensus.no_mss_coverDescent
@@ -319,2 +370,3 @@
 #print axioms LeanRank.HeadlineCensus.capstone_needs_distinct
 #print axioms LeanRank.HeadlineCensus.capstone_ratio_needs_distinct
+#print axioms LeanRank.HeadlineCensus.capstone_needs_more_than_bd
```

</details>

<details><summary>`Headline.lean`: R18H's tree `aa7ddb1` → main</summary>

```diff
--- R18H:K11:aa7ddb1/lean_rank/LeanRank/Headline.lean
+++ main/lean_rank/LeanRank/Headline.lean
@@ -4,5 +4,6 @@
 # Headline: what the Lean code of this repository proves (start reading here)
 
-Written by an AI model (k11, run 18), not read by a person.
+Written by an AI model (k11, run 18; revised by i18 after the separate review R18H,
+`reviews/review_r18h.md`), not read by a person.
 
 **The problem.** Is there a 3 × 3 magic square whose nine entries are distinct perfect squares? It is open, and
@@ -21,6 +22,8 @@
 all sum to `T`; `isMSS_iff` states exactly that, line by line. The nine entries are distinct when
 `[a ^ 2, b ^ 2, …, i ^ 2].Nodup` (`Distinct` below). `lean_rank/` compiles `Defs.lean` and the other main-library
-modules it uses from the same source files (`srcDir = ".."` in `lean_rank/lakefile.toml`), so every theorem below
-is about the main library's `IsMSS`, not a copy of it; no script or other program links the two libraries.
+modules it uses from the same source files (`srcDir = ".."` in `lean_rank/lakefile.toml`) with its own toolchain
+(Lean v4.36.0, Mathlib v4.36.0; the main library is built with Lean v4.33.1), so every theorem below is about the
+same definition `IsMSS`, compiled a second time, not a copy of it; no script or other program links the two
+libraries.
 
 **The edge ratio.** The census studies `|b + d| : |h + f|`, the two sums of the edge roots next to the corners `a`
@@ -30,6 +33,7 @@
 Of the other 306, Lean theorems of `lean_rank/` exclude 114: the nine pairs of the second-descent chains (one name
 each below), six by `CensusClosureMSS.no_mss_census` and 99 by `CensusRowsCensus.no_mss_rows_census`. The
-remaining 192 (`HeadlineCensus.computationOnly192`) are closed in the census by computations outside Lean (PARI/GP,
-Sage, Magma; `LEDGER.md`, tier B).
+remaining 192 (`HeadlineCensus.computationOnly192`) have no Lean exclusion; the census closes them by computations
+outside Lean (PARI/GP, Sage with eclib, Magma, and derivations read by no person; `LEDGER.md`, tier B;
+`docs/CENSUS_TABLE.md`, one row each).
 
 **The capstone** (`census_capstone`): in a magic square of nine distinct squares whose edge ratio is `m : n` in
@@ -37,10 +41,15 @@
 ratio computed from the square). So, in Lean, the ratios up to 1000 are reduced to the 192 pairs that only
 computation closes; the census closes those by computations outside Lean (tier B), not here. Nothing is claimed for
-ratios with `m > 1000`, nor for `|b + d| = |h + f|` (the ratio `1 : 1`, which the census does not list).
+ratios with `m > 1000`. The ratio `1 : 1` (`|b + d| = |h + f|`, not a census pair) cannot occur with nine distinct
+squares (`edge_sums_ne`: since `b² + h² = d² + f²`, it forces `b = ±f`), so every magic square of nine distinct squares
+whose census ratio has `m ≤ 1000` is covered (`census_capstone_ratio`).
 
 All the theorems of this file and of `HeadlineCensus.lean` use the standard axioms only (`propext`,
-`Classical.choice`, `Quot.sound`; the `#print axioms` lines at the end). M. Stoll's Mordell–Weil theorem (the
+`Classical.choice`, `Quot.sound`; the `#print axioms` lines at the end). What must be trusted: the Lean v4.36.0
+kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` at 2164fb5 (pinned in `lean_rank/lakefile.toml`). The kernel
+checks proofs, not that a statement says what is meant: read `isMSS_iff`, `Distinct` and the statement of
+`census_capstone` against the problem. M. Stoll's Mordell–Weil theorem (the
 `EllipticCurves` library) is used in some proofs as a library theorem, not assumed. Forged variants that must fail:
-`lean_rank/scripts/HeadlineForge.lean`.
+`lean_rank/scripts/HeadlineForge.lean` (K11) and `lean_rank/scripts/R18hForge.lean` (the review R18H).
 -/
 
@@ -108,5 +117,8 @@
 /-! ### The three families, in the census form -/
 
-/-- The main library's descent: every coprime `1 ≤ n < m ≤ 1000` outside the 306 pairs of `CoverDescent.exceptions`. -/
+/-- **The main library's census, in the census form**: no ratio `m : n` (coprime, `1 ≤ n < m ≤ 1000`) outside the 306
+pairs of `CoverDescent.exceptions`; by congruences (`IsMSS.ratio_ne_of_le_1000`) outside the 425 census pairs and by
+the cover descent (`IsMSS.ratio_ne_of_coverDescent`) for 119 of them. Those main-library theorems assume only `b ≠ d`
+and `h + f ≠ 0` and state the signed `(b + d)·n ≠ (h + f)·m`; this form assumes nine distinct squares. -/
 theorem no_mss_coverDescent {m n : ℕ} (hn0 : 0 < n) (hnm : n < m) (hm : m ≤ 1000) (hcop : Nat.Coprime m n)
     (hex : (m, n) ∉ CoverDescent.exceptions) {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
@@ -128,5 +140,10 @@
 /-! ### The capstone -/
 
-/-- **The census in Lean.** A magic square of nine distinct squares whose edge ratio `|b + d| : |h + f|` is `m : n` or
+/-- **The ratio `1 : 1` does not occur**: with nine distinct squares, `|b + d| ≠ |h + f|` (review R18H). -/
+theorem edge_sums_ne {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
+    (hd : Distinct a b c d e f g h i) : |b + d| ≠ |h + f| :=
+  HeadlineCensus.edge_sums_ne hs hd
+
+/-- **The census, reduced in Lean to 192 pairs.** A magic square of nine distinct squares whose edge ratio `|b + d| : |h + f|` is `m : n` or
 `n : m`, with `m, n` coprime and `n < m ≤ 1000`, has `(m, n)` among the 192 pairs of `computationOnly192`. -/
 theorem census_capstone {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
@@ -137,20 +154,25 @@
 
 /-- **The same, with the ratio computed from the square**: `u = |b + d|`, `v = |h + f|`, `k = gcd(u, v)`; if
-`u ≠ v` and `max(u, v) / k ≤ 1000`, the pair `(max(u, v) / k, min(u, v) / k)` is among the 192. -/
+`max(u, v) / k ≤ 1000`, the pair `(max(u, v) / k, min(u, v) / k)` is among the 192 (`u ≠ v` always: `edge_sums_ne`). -/
 theorem census_capstone_ratio {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T)
-    (hd : Distinct a b c d e f g h i) (hne : (b + d).natAbs ≠ (h + f).natAbs)
+    (hd : Distinct a b c d e f g h i)
     (hm : max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs ≤ 1000) :
     (max (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs,
       min (b + d).natAbs (h + f).natAbs / Nat.gcd (b + d).natAbs (h + f).natAbs) ∈
       HeadlineCensus.computationOnly192 :=
-  HeadlineCensus.census_capstone_ratio hs hd hne hm
-
-/-- **The list**: 192 census pairs, none of them in a list closed by a Lean theorem (checked by `decide +kernel`
-in `HeadlineCensus`; `scripts/checks/check_counts.py` checks it against the census data). -/
+  HeadlineCensus.census_capstone_ratio hs hd hm
+
+/-- **The list**: 192 distinct census pairs, none in `CoverDescent.ratios` or in `leanClosed` (the pairs a Lean theorem
+of `lean_rank/` excludes), and with `leanClosed` they cover the 306 pairs of `CoverDescent.exceptions` (`decide +kernel`
+in `HeadlineCensus`; `scripts/checks/check_counts.py` compares the list with the census data). -/
 theorem computationOnly192_facts : HeadlineCensus.computationOnly192.length = 192 ∧
-    ∀ x ∈ HeadlineCensus.computationOnly192, x ∈ G1.exceptions1000 ∧ x ∉ CoverDescent.ratios ∧
-      ((x.1 : ℤ), (x.2 : ℤ)) ∉ HeadlineCensus.leanClosed :=
-  ⟨HeadlineCensus.computationOnly192_length, fun x hx => ⟨HeadlineCensus.computationOnly192_census x hx,
-    (HeadlineCensus.computationOnly192_disjoint x hx).1, HeadlineCensus.computationOnly192_not_leanClosed x hx⟩⟩
+    HeadlineCensus.computationOnly192.Nodup ∧
+    (∀ x ∈ HeadlineCensus.computationOnly192, x ∈ G1.exceptions1000 ∧ x ∉ CoverDescent.ratios ∧
+      ((x.1 : ℤ), (x.2 : ℤ)) ∉ HeadlineCensus.leanClosed) ∧
+    (∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ HeadlineCensus.leanClosed ∨
+      x ∈ HeadlineCensus.computationOnly192) :=
+  ⟨HeadlineCensus.computationOnly192_length, HeadlineCensus.computationOnly192_nodup,
+    fun x hx => ⟨HeadlineCensus.computationOnly192_census x hx, (HeadlineCensus.computationOnly192_disjoint x hx).1,
+      HeadlineCensus.computationOnly192_not_leanClosed x hx⟩, HeadlineCensus.exceptions_cover⟩
 
 /-- **Control**: without distinctness the capstone is false (`HeadlineCensus.capstone_needs_distinct`). -/
@@ -175,4 +197,5 @@
 #print axioms LeanRank.Headline.no_mss_censusClosure
 #print axioms LeanRank.Headline.no_mss_censusRows
+#print axioms LeanRank.Headline.edge_sums_ne
 #print axioms LeanRank.Headline.census_capstone
 #print axioms LeanRank.Headline.census_capstone_ratio
```

</details>

The per-file table (status of main's file against each reviewed tree whose closure held it; `=` byte-identical, `C`
comments or docstrings only, `S` code differs):

| file | reviewed trees whose closure held the file: status of main's file against that tree |
|---|---|
| `MagicSquareOfSquares/CensusCertificates.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusLink.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusLocalStep.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusLocalStep5.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusLocalStep5At719.lean` | R17M K5 5cd814c **C**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusLocalStep5At809.lean` | R17M K9 7256e83 **C**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusLocalStep5At991.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CensusPartners.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/ClassLocal.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CoverDescent.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/CoverDescentTable.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/Defs.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Bridge.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Census1000.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Classes.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Full.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1FullCertificates.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Primes.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Relations.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1Sigma.lean` | R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/G1SigmaGeneric.lean` | R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/SecondDescentIdentities.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/TwoDescentCertificates.lean` | R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `MagicSquareOfSquares/TwoDescentMap.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusClosure.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusClosureMSS.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRows.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB1.lean` | R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB2.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB3.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB4.lean` | R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB6.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB7.lean` | R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB8.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsB9.lean` | R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusRowsCensus.lean` | R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/CensusTorsion.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/Descent809.lean` | R17N K8 cf1081f **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/Descent861.lean` | R17N K8 a10ab35 **S**; R17N K8 4895436 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/E1RankGlue.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/EulerCrit.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/GaussDescent.lean` | R17N K8 a10ab35 **S**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/Headline.lean` | R18H K11 aa7ddb1 **S** |
| `lean_rank/LeanRank/HeadlineCensus.lean` | R18H K11 aa7ddb1 **S** |
| `lean_rank/LeanRank/LemmaB.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/LemmaDBridge.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/LemmaDEquiv.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/LemmaDReduction.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS195.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS195Census.lean` | R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS195Final.lean` | R17L b6af3bb **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS719.lean` | R17M K5 5cd814c **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS719Census.lean` | R17M K5 5cd814c **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS809.lean` | R17M K9 7256e83 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS809Closed.lean` | R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS809Final.lean` | R17M K9 7256e83 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS861.lean` | R17M K10 09c810f **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS861Census.lean` | R17M K10 09c810f **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS861Final.lean` | R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS991.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS991Census.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/NoMSS991Final.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/Rank.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZero.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZero195.lean` | R17L b6af3bb **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZero719.lean` | R17M K5 5cd814c **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZero991.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZero991Rows.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroCensus.lean` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroCert3.lean` | R17M K6 ea77771 **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroGen.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroGenCurve.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroIsog.lean` | R17M K5 5cd814c **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroMaps.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroNode.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroPoints.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroRows.lean` | R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroTwist.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/RankZeroTwist2.lean` | R17M K6 ea77771 **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/SecondDescent195.lean` | R17L b6af3bb **C**; R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/SecondDescent719.lean` | R17M K5 5cd814c **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/SecondDescent809.lean` | R17M K9 7256e83 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/SecondDescent861.lean` | R17M K10 09c810f **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/SecondDescent991.lean` | R17M K6 ea77771 **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/Sqrt2Descent.lean` | R17N K8 cf1081f **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/Theorem2Family.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/LeanRank/TwoIsogenyMaps.lean` | R17M K6 ea77771 **C**; R17M K5 5cd814c **C**; R17M K9 7256e83 **C**; R17M K10 09c810f **C**; R17N K8 a10ab35 **C**; R17N K8 4895436 **C**; R17N K8 cf1081f **C**; R17O K7 abbaaad **C**; R18H K11 aa7ddb1 **=** |
| `lean_rank/lakefile.toml` | R17L b6af3bb **S**; R17M K6 ea77771 **S**; R17M K5 5cd814c **S**; R17M K9 7256e83 **S**; R17M K10 09c810f **S**; R17N K8 a10ab35 **S**; R17N K8 4895436 **S**; R17N K8 cf1081f **S**; R17O K7 abbaaad **S**; R18H K11 aa7ddb1 **=** |
| `lean_rank/lake-manifest.json` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |
| `lean_rank/lean-toolchain` | R17L b6af3bb **=**; R17M K6 ea77771 **=**; R17M K5 5cd814c **=**; R17M K9 7256e83 **=**; R17M K10 09c810f **=**; R17N K8 a10ab35 **=**; R17N K8 4895436 **=**; R17N K8 cf1081f **=**; R17O K7 abbaaad **=**; R18H K11 aa7ddb1 **=** |

`lean_rank/lakefile.toml` (marked `S`) differs from the run-17 trees only in the list of roots of the library
`MagicSquareOfSquares` (`CensusLocalStep5`, `…At719`, `…At991`, `…At809` added as the closures landed); its
options and requirements are unchanged, and `lean_rank/lake-manifest.json` and `lean_rank/lean-toolchain` are
byte-identical in every reviewed tree. The comment-only diffs are kept with the run-20 agent's files (not in the
repository).

## 5. CI run #98

Run [46469789665](https://github.com/drew2apps/magic-square-of-squares-lean/actions/runs/46469789665) (#98, push of
`44bf07b` to main, 30 November 2026, attempt 1) failed in one job, `rank`; `build`, `quick`, `four-points`,
`census-support` and `twist-search` succeeded. In `rank`, step 3 (`lean-action`, which runs `lake build` of
`lean_rank/`) was marked failed at 17:20:25 UTC, 12 min 27 s after it started; step 4 (the axioms of every headline
theorem, the checks, the forges) was skipped; the job was closed at 18:04:56, 57 minutes after it started. Its only
annotation reads "The hosted runner lost communication with the server. Anything in your workflow that terminates the
runner process, starves it for CPU/Memory, or blocks its network access can cause this error."; GitHub kept no log of
the job (the logs API answers "BlobNotFound"; `gh run view --log-failed`: "log not found"). So #98 says nothing about
the Lean files, for or against: the runner died. Run 18 put it down to memory (`scripts/checks/ci_memlog.sh`: a full build of
`lean_rank/` with Lean's default of four threads used 13.2 of the runner's 16 GB and all of its swap); since then the
Lean jobs set `LEAN_NUM_THREADS=2`. The next push, `e3c8fb6`, changed 9 files and no `.lean` or lake file
(`CHANGES.md`, `CITATION.cff`, `MANIFEST.sha256`, `README.md`, `docs/DECISIONS.md`, four files under `experiments/`);
its run [46503623460](https://github.com/drew2apps/magic-square-of-squares-lean/actions/runs/46503623460) (#99) passed
every job, `rank` in 934 s, compiling 75 `LeanRank` and 9 main-library modules (`Built`) with "1558 print-axioms lines
in the sources; 1558 answered by lake build; 0 with a non-standard axiom", and so did the tag run #100 (46524663495).
Main `0f3cc52` itself: runs #109 (46934033948, push) and #110 (46960842166, tag v0.8.3), every job green.

## 6. How to verify it first-hand

```
git clone https://github.com/drew2apps/magic-square-of-squares-lean
cd magic-square-of-squares-lean            # check out the release you want to verify
curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh   # elan, if you have none
bash scripts/checks/verify_targets.sh
```

The script (from any directory) runs, in `lean_rank/`: `lake exe cache get` (Mathlib's `.olean` files, from
`https://cache.mathlib.org/mathlib4` unless `MATHLIB_CACHE_GET_URL` is set); `lake build` of the seven modules that
`VerifiedTargets.lean` imports (lake builds their imports, and nothing else of `lean_rank/`: `EllipticCurves` and the 88
repository files are compiled from source); `lake env lean scripts/VerifiedTargets.lean`; and a byte-for-byte
comparison of its output with `lean_rank/scripts/axioms_targets.txt`. It ends with `VERIFY OK: …` and exit 0, or
prints the difference and exits 1 (exit 2: a build step failed). `LEAN_NUM_THREADS` (default 2) and `VERIFY_NO_CACHE=1`
(compile Mathlib too; hours) are the only settings.

**Measured on GitHub's runner** (vb-2, job `verify-fresh`: ubuntu-latest, 4 cores, 15983 MB of memory, 3071 MB of swap,
`LEAN_NUM_THREADS=2`, run 47010938105): 24 min 9 s in all: `lake exe cache get` 69 s, `lake build` of the closure 1372
s, `VerifiedTargets.lean` 8 s. Peak memory in use 10.5 GB of the runner's 16 GB, with 1.8 GB of swap
(`scripts/checks/ci_memlog.sh`, every 15 s; single Lean processes reached a resident size of 13 GB, which counts the mapped
`.olean` files); `lean_rank/.lake` took 8.6 GB of disk. The slowest modules: `CensusRowsB3` (285 s), `RankZero991Rows`
(229 s), `G1Census1000` (214 s), `CensusRowsB6` (195 s); `EllipticCurves`' 39 modules took about 5 minutes of module
time. A machine with less memory may need a lower `LEAN_NUM_THREADS` (not measured here). A second call with the
expected file forged (one answer given `sorryAx`) printed the difference and exited 1, as it must.

**What a `VERIFY OK` shows.** On your machine, if `lean_rank/.lake/build` did not exist before the run (a fresh clone;
otherwise lake replays what is there, and the script says so), Lean's kernel accepted every declaration of the 88 repository files the
targets import and of `EllipticCurves` (compiled there, not taken from a cache); the statements written in
`VerifiedTargets.lean` are exactly what the library theorems prove (each `example` is checked against the theorem's
type); and each target's proof depends on the axioms printed, the standard three at most.

**What it does not show.**
- Mathlib itself is taken from Mathlib's cache, built by Mathlib's CI, not by you (set `VERIFY_NO_CACHE=1` to compile
  it); the Lean kernel, Lean's compiler and lake are trusted. No independent checker (`lean4checker`, `nanoda`, which
  `lean-action` can run) was run here.
- That the statements say what the census means: read `isMSS_iff`, `Distinct` and the capstone in
  [`Headline.lean`](../lean_rank/LeanRank/Headline.lean), and the statements in `VerifiedTargets.lean` against the
  problem.
- Anything about the 192 pairs of `computationOnly192`: the capstone reduces the census to them; they are closed by
  computations outside Lean (`LEDGER.md`, tier B; [`CENSUS_TABLE.md`](CENSUS_TABLE.md)).
- The rest of the library (the main library and its audit, the other `lean_rank/` modules, the forged claims of the
  other files, the generated files): the full CI checks those ([`REPRODUCE.md`](../REPRODUCE.md), §4).
- That `axioms_targets.txt` and `VerifiedTargets.lean` are the right files: check them against the release you mean
  (`git log`, the sha256 above).

## 7. In CI (so that `axioms_targets.txt` cannot go stale)

Since 0.8.4 the job `rank` of `ci.yml` (every push to main, tags, pull requests) and of `lean-ci.yml` (full mode) runs
`lake env lean scripts/VerifiedTargets.lean` after the build and fails if it is refused or if its output differs from
`scripts/axioms_targets.txt` (`diff -u`); `VerifiedTargetsForge` joins the list of forge files whose forged claims must
be refused at their own lines (and, since the review REF21H, `Ref21hForge` too, with REF21H's seven controls
`Ref21hChecks.lean` among the files that must compile). Tested on a `lean-ci` branch with the changed `lean-ci.yml`: run 47010938105 (§2).
