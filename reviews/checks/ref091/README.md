Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31b for release 0.9.1. Not checked by a person.

# `reviews/checks/ref091/`: the small programs of the referee REF091

REF091 is the separate pre-publication AI referee of the 0.9.1 candidate `e0bb507` (the forced-class research of 5–6
December 2026 and its reviews REV-B, REV-P, REV-L); its report is [../../review_ref091.md](../../review_ref091.md). What
it checks is in LEDGER.md, section "The forced Cassels–Tate class" (tiers C and D by the owner's decision of 7 December
2026). These are the referee's own programs (all
under 1 MB), changed only by a two-line provenance header on each. `<repo>` is the repository root. Run each with
`python3 -I -B` from any folder. No CI job runs them. The referee did not keep its outputs except `wide_cmp.out`;
the other `.out` files were made by INT31b from the copies here, on the 0.9.1 tree (Python 3.13.18, sympy 1.14.0,
cypari2 2.2.9 = PARI 2.17.4), with the commands below.

| File | What (report) | Command; time here |
|---|---|---|
| `bls_q.py`, `bls_q.out` | **an independent proof that Corollary 3's `q` is prime**, in pure Python, without PARI: `q − 1 = F·R` with `F = 8M` fully factored (2 and the 34 primes of the 484 classes), a Pocklington witness for every prime of `F`, `F³ ≥ q`, and `q = c2·F² + c1·F + 1` with `c1² − 4c2 = −4` not a square, so `q` is prime by the Brillhart–Lehmer–Selfridge theorem (Crandall–Pomerance, *Prime Numbers*, Thm 4.1.6). `q = a² + b²`, `a = 1 + 8M·187`, `b = 8M`, is the `q` of `theorem_b/corollary.out`. With PARI's ECPP certificate (REV-B's `../revb/cor3_check.py`) `q` is proved prime twice (log 09:56; answers REV-B §7 item 5) | `bls_q.py <repo> > bls_q.out`; under a second |
| `gauss.py`, `gauss.out` | Gauss's criterion for `(2/p)₄` on all 21,377 primes `p ≡ 1 (mod 8)` below `1.1·10⁶`: no failure (log 09:52; item 21) | `gauss.py > gauss.out` (sympy); 2 s |
| `sqclause.py`, `sqclause.out` | `closed()` of `gen_census1000.py` already implies the mod-7, 17, 31, 47 clause of `IsMSS.edge_norm` on all 2,404 survivors with `m ≤ 3000` (log 09:52; item 28) | `sqclause.py <repo> > sqclause.out`; 2 s |
| `sqrtmod.py`, `sqrtmod.out` | does `sympy.sqrt_mod` (the repository's `rank_second.sqrt_mod_p`) hang or err? 30 draws for each of 437 primes (up to about 10⁸⁰); the 6,550 draws that are quadratic residues give 0 timeouts, 0 wrong roots, none over 1 s (log 09:58; item 15; the report's "about 15,000 inputs" counts draws before the residue test, which are 13,110) | `sqrtmod.py > sqrtmod.out` (sympy); 1 s |
| `wide_cmp.py`, `wide_cmp.out` | the repository's `DFull` with `WIDE_LOCAL_XS = True` and its own square root (unpatched) against round 27's `cassels_own.py` on 10 of the 107 rows of `local_xs_reproducers.tsv` (the `p = 17` row and 9 random `p = 2` rows, seed 5): 67 of 67 Selmer-basis pairings agree (log 10:13; item 14). The output is the referee's, from its clone of `e0bb507` | `wide_cmp.py <repo> 9 5 > wide_cmp.out` (cypari2, sympy); 220 s by its own per-ratio lines (not rerun by INT31b) |
| `blockcheck.py`, `blockcheck_revl.out` | are the blockquoted replacement texts of a review present in a folder (up to whitespace)? On REV-L's report against `forced_class/`: 20 of 21 sentences found; the one "MISSING", "- Local criterion at q = p …", is there with INT31's marker "[REV-L item 7, applied by INT31]" between the dash and the text (`limits/R33.md` §4), so it is a matching artefact | `blockcheck.py <repo>/reviews/review_revl.md <repo>/experiments/fibre_arithmetic_and_selmer/forced_class > blockcheck_revl.out`; under a second. (Given the repository root it also searches `reviews/`, where every text is found in the review itself) |

Not committed: the referee's clones (`repo/`, `ci_clone/`), its rerun folder (`run/`: about 31 MB of program outputs,
the lane drivers and `results.tsv`, all with machine paths); the reruns themselves are listed in the report, section
"Reproducibility".
