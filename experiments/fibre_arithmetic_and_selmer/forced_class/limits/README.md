Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1, from research rounds r26–r33. Not checked by a person.

# `limits/`: how far the forced class goes, and where it stops

All tier D: computations, heuristics, conjectures and outlines, each labelled in its own file. None of it is a
theorem about all ratios, and none changes the census. The separate AI review **REV-L** ([reviews/review_revl.md](../../../../reviews/review_revl.md)) confirmed round 33's
realised classes with explicit points and corrected the wording of its `κ` criterion, proved the partner swap's isogeny
and replaced round 30's "two chances" sentence (its texts applied in RECOUNT.md and R33.md, marked); nothing else here was
reviewed. REV-P reviewed the positive proportion, not this folder.

| File | What it says | Status (the round's own word) |
|---|---|---|
| [RECOUNT.md](RECOUNT.md) (r30 NOTE §0, §1, §2, §5, §8) | **the recount by partner classes**: of 340 sampled tier-A partner classes with `m` in `[1000, 2000)`, `[4000, 8000)`, `[16000, 32000)`, 318 close (93.5%; 92–95% per bin) by a −1 pairing on either member or a rank-0 curve in any isogeny class; **none is a ceiling** (both members with `c` realised as far as can be computed); 22 undecided. Round 29's "15% of survivors" withdrawn (it counted ratios). **The partner swap** (§2): the identities `ff0(R,S,t) = ffL(m,n,τ)/(4(τ−1)²)` etc., so `E_08` of the opposite-parity member is `E_LU` of the odd member; `E′` of one and `E″` of the other are quotients of one genus-2 curve, isogenous on 4 classes (equal conductors and `a_p`, `p < 2000`). The 4-descent attempt (§5): on the three smallest undecided classes `c` lifts to the 4-Selmer image; PARI has no 4-descent | computed; identities proved, isogeny numerical |
| [recount/](recount/) | `recount.py` (every tool on both members), `summarize.py`, `sample_tierA.py`, `quotients.py`; data `rc_1k.jsonl`, `rc_4k.jsonl`, `rc_16k.jsonl`, `rc_64k_paused_partial.jsonl` (4 of 24 classes; paused at the owner's request, biased toward fast cases), the samples `s64k.txt`, `s256k.txt` (not run), `quotients.txt` | `python3 -I -B recount.py <repo> <programs> d32000b.txt 1000 2000 120 1 4 rc_1k.jsonl` (47 s; `4000 8000 120 2 4` 90 s; `16000 32000 100 3 4` 561 s); `python3 -I -B summarize.py rc_1k.jsonl rc_4k.jsonl rc_16k.jsonl`; `python3 -I -B quotients.py 1175:393 1015:713 1351:519 7915:3061 > quotients.txt` (r30). `d32000b.txt` is round 29's density output ([../positive_proportion/README.md](../positive_proportion/README.md)) |
| [descent4/](descent4/) | the full Cassels–Tate matrix on `Sel²(E′)` of both members (`ctmatrix.py`), rank 0 anywhere in the isogeny class (`undecided.py`, closes 7 of 29 undecided classes), `exact.py` (decided none) | computed (r30). Give them the repository's `rank_second.py`; INT31 added one statement that turns on its opt-in fallback |
| [STRUCTURE.md](STRUCTURE.md), [structure/](structure/) | a partner class carries four elliptic curves, not eight; `Sel²(E′)` as the kernel of a Rédei–Monsky matrix; **Conjecture K2**: the share closed at the 2-descent level tends to a constant below 1 (a model gives 0.945; observed 0.903–0.935), so **no density one at level 2**; root numbers per class (`rootno.py`, `w_*.jsonl`) | outlined, conjectured (r31) |
| [FINISH.md](FINISH.md) | Lemma F1 (r31's form; proved in full in [../sign_laws/O4.md](../sign_laws/O4.md) §3); `κ(W) = 1`, no geometric obstruction on the covers; **ceiling classes** at small positive density; Bombieri–Lang for `V` implies finitely many ratios carry a square (the repository's C1); a uniform bound when the rank is at most `g − 3` (conditional; the quoted theorem not opened); **the research found no conjecture weaker than Bombieri–Lang that would finish** | outlined, heuristic, conditional (r31) |
| [LEVEL4.md](LEVEL4.md) | on minimal F⁺ classes the only level-4 test is one sign `σ₄` (Proposition 4.1, quoting Poonen–Stoll and FSS); the quartic model and the level-4 field `ℚ(√d, √t)` (Lemma 4.2); Conjectures L4, L4p (untested); κ ≈ 0.57–0.61 if L4 held | proved (4.1, 4.2), conjectured, heuristic (r32) |
| [R33.md](R33.md), [r33/](r33/) | Theorem B's sign on all 66 decided minimal cases with prime `N ≤ 20000` (numerical); at `p = 233, 281` every forced class is the image of a rational point on both members, so no descent law on `E′` or `J` closes them (the census closes them by other means); rank-0 genus-1 pieces close six F⁺ primes `≤ 700` (the census's own method); a second forced class `κ` on `J`; **`σ₄` decided on 12 classes (BSD-conditional): 6 give −1, 6 give +1, and the candidate law `(2/p)₈·(−1)^{s/8}` fits only 5 of 12, so it is ruled out as an exact law, conditionally on BSD** | computed, empirical (r33); spot-checked by REV-L |
| [CUBOID_PILOT.md](CUBOID_PILOT.md) | **the cuboid pilot**: if degenerate solutions lie on every fibre, the level-2 test is empty (Proposition D); the perfect cuboid's edge-ratio and edge : space-diagonal fibrations have no forced class; every ratio-of-two-lengths fibration likewise (outlined); rational distance and the perfect triangle look more suited, conditionally | proved for two fibrations, outlined for all (r32) |
| [R29_NOTE.md](R29_NOTE.md), [ceiling/](ceiling/) | round 29: the density heuristic, the OP sign law first checked, closure by every Selmer class (77% of both-odd, 58% of OP in samples), the wall: about 7% of survivors look like a conditional ceiling per ratio (`ceiling.py`, `chk.py`, `eff.py` and outputs) | computed, heuristic (r29); its "15%" withdrawn in round 30 |
| [R27_NEGATIVE.md](R27_NEGATIVE.md) | round 27's negative results (the 143 : 28 rational point rechecked, the pencil search, the arrangement) | computed (r27) |
| [EARLY_SCANS.md](EARLY_SCANS.md) | round 26's first scans of the forced class and of `E_08` families | exploratory (r26) |

`<programs>` is `../programs`. Round 33's scripts need PARI/GP 2.19 through cypari2 (`r33/README.md`); its
`lawhunt.py` local-solubility search is unreliable at `q = p` (R33.md §4 gives the criterion to use instead).
Round 29's `classes/` and `op/` folders and round 30's `rc_64k_partial_stopped.jsonl` are not in the repository.

[INT31b, release 0.9.1] Also not in the repository (named in the rounds' notes): round 33's `sigma4.py`, `closure.py`,
`pairs.py` ([r33/README.md](r33/README.md); early versions); round 27's `check_143_28.py`
([R27_NEGATIVE.md](R27_NEGATIVE.md)); round 26's own scripts named in [EARLY_SCANS.md](EARLY_SCANS.md) (`arr.py`,
`arr2.py`, `cand.py`, `ct.py`, `ctlin.py`, `ctrl2.py`, `ctscan.py`, `desc.py`, `ep.py`, `fac.py`, `fam.py`, `mine.py`,
`more0.py`, `pm.py`, `pt.py`, `selm.py`, `sing.py`, `surv.py`, `union.py`; files of the same name elsewhere in the
repository are other programs); round 29's `closure.py` with its output `closure_out.txt`, and `op_share.py`,
`verify_op.py` ([R29_NOTE.md](R29_NOTE.md)).

## The command behind each output (INT31b, release 0.9.1, after the referee REF091's item 19)

Run each from its own folder with `python3 -I -B`; `<repo>` is the repository root, `<RS>` is
`<repo>/scripts/census/g1_full/rank_second.py`, `<programs>` is `../../programs`. "Rerun" means rerun by INT31b on the
0.9.1 tree (Python 3.13.18, cypari2 2.2.9 = PARI 2.17.4, 2 cores) or by the referee REF091 ([its report](../../../../reviews/review_ref091.md), section "Reproducibility").

| Output | Command (round) | Status |
|---|---|---|
| `recount/rc_1k.jsonl`, `rc_4k.jsonl`, `rc_16k.jsonl` | the `recount.py` commands in the table above (r30) | rc_1k and rc_4k rerun by REF091: every row equal; rc_16k not rerun (561 s on 4 cores) |
| `recount/rc_64k_paused_partial.jsonl` | `recount.py <repo> <programs> s64k.txt 64000 128000 24 5 NPROC rc_64k_paused_partial.jsonl` (r30; LO, HI, COUNT, SEED from its header line; NPROC not recorded), paused after 4 of 24 classes | not regenerable as such: a paused run whose rows finish out of order |
| `recount/s64k.txt` | `sample_tierA.py <repo> 64000 128000 80 5 s64k.txt` (r30) | rerun: byte-identical, under a second (the seed was not recorded; found by trying seeds) |
| `recount/s256k.txt` | `sample_tierA.py <repo> 256000 512000 60 6 s256k.txt` (r30) | rerun: byte-identical, under a second (seed found likewise) |
| `descent4/und_1k_4k.jsonl` | `undecided.py <repo> <RS> 1 ../recount/rc_1k.jsonl ../recount/rc_4k.jsonl > und_1k_4k.jsonl` (r30; effort 1, as RECOUNT.md §5 says) | rerun: byte-identical, 154 s |
| `descent4/und_16k.jsonl` | `undecided.py <repo> <RS> 1 ../recount/rc_16k.jsonl > und_16k.jsonl` (r30) | rerun: byte-identical, 83 s |
| `descent4/ex_1k.jsonl` | `exact.py 1 ../recount/rc_1k.jsonl > ex_1k.jsonl` (r30) | rerun: the same 14 JSON lines, 38 s (the rerun's stdout also has PARI's stack-size line first) |
| `descent4/ctmatrix.py` | no committed output; its results (1015 : 713, 864 : 151, 1175 : 393, 784 : 391, 1351 : 519, 935 : 416) are quoted in RECOUNT.md §5; `ctmatrix.py <repo> <RS> m:n ...` | not rerun |
| `structure/w_1k.jsonl`, `w_4k.jsonl`, `w_16k.jsonl` | `rootno.py ../recount/recount.py ../recount/rc_1k.jsonl > w_1k.jsonl` (and `rc_4k`, `rc_16k`) (r31) | rerun by REF091: identical |
| `ceiling/ceil_odd.txt`, `ceil_op.txt` | `ceiling.py closure_out.txt NPROC ceil_odd.txt` (effort 0; likewise for the opposite-parity rows) on round 29's `closure.py` output (r29) | not regenerable from the repository: `closure_out.txt` and `closure.py` are not in it |
| `ceiling/rs.txt`, `nr.txt` | the `rank_short` (43) and `notreal` (13) rows of `ceil_odd.txt`, written by the round in `closure_out.txt`'s format (fifth field 0); how, not recorded (r29) | inputs of the next two rows |
| `ceiling/rs_e4.txt` | `ceiling.py rs.txt NPROC rs_e4.txt 4` (r29: "effort 4 changed none") | rerun with NPROC = 2: the same 44 lines up to their order, 2 minutes |
| `ceiling/nr_e2.txt` | `ceiling.py nr.txt NPROC nr_e2.txt 2` (r29) | rerun with NPROC = 2: the same 14 lines up to their order, 4 s |
| `ceiling/chk.py`, `eff.py` | scratch tools with no committed output: `chk.py <repo> <programs> m:n ...`; `eff.py m n EFFORT` (r29) | — |
| `r33/data/lawhunt_20000.jsonl` | `lawhunt.py data/lawhunt_20000.jsonl 20000 WORKERS` (r33; WORKERS and the wall time not recorded; the rows' `secs` add up to 613 s) | `lawhunt.py OUT 200 1` (INT31b, from another folder): 21 rows, equal to the committed ones apart from `secs`; the full run not repeated |
| `r33/data/pieces_p700.jsonl` | `pieces.py data/pieces_p700.jsonl 700 2` (r33) | rerun by REF091 (26 s): the same 12 rows and closures; one `ellrank` lower bound differs (p = 601, PARI 2.17.4) |
| `r33/data/forced_p700.jsonl` | `forced.py data/forced_p700.jsonl 700 2` (r33) | rerun by REF091 (8 s): identical apart from `secs` |
| `r33/sigma4_lval.jsonl` | `sigma4_lval.py data/lawhunt_20000.jsonl sigma4_lval.jsonl WORKERS [MAXCOND_DIGITS]` (r33; arguments not recorded), by an earlier version of the script: its errors show a PARI stack of 8·10⁸, the committed script allocates 4·10⁸ up to 6·10⁹ | not regenerable byte for byte; BSD-conditional, needs several GB |
| `r33/sigma4_lval2.jsonl` | the classes still undecided, picked by `rerun_filter.py data/lawhunt_20000.jsonl sigma4_lval.jsonl PMAX > todo.jsonl`, then `sigma4_lval.py todo.jsonl sigma4_lval2.jsonl WORKERS` (r33; PMAX, WORKERS not recorded) | not rerun (`secs` add up to 1,628 s) |
| `r33/sigma4_all.jsonl` | the 12 decided values, six from each file above, with notes added by hand at p = 2473 and 7993 (r33; no program) | — |
| `r33/sigma4_laws.txt` | `sigma4_laws.py . sigma4_laws.txt sigma4_all.jsonl` (r33) | rerun by REF091: identical |
| `level2.py` | prints to the terminal, no committed output: `level2.py data/lawhunt_20000.jsonl` (r33; R33.md §1's 66 decided cases) | rerun by REF091 and INT31b (from another folder): (s ≡ 4, −1) 57, (s ≡ 0, +1) 9 |
