Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (the "wall" session); source file `r33/README.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Round 33 files (AI-written, unreviewed)

Read R33.md first, then SUMMARY.md. Scripts take paths as arguments; run them with `python3 -I`. They need PARI/GP
2.19 through cypari2.

- R33.md: the write-up.
- pieces.py: rank and point counts on every genus-1 piece (pairs over t and curves over X = t²).
- forced.py: is a forced class the Kummer image of a rational point (E′ class c, J classes κ04, κ84).
- lawhunt.py: per-class descent data for all primes p = r² + s² up to a bound. Its local-solubility search is
  unreliable at q = p; use the criterion in R33.md §4.
- level2.py: the Theorem B check (§1).
- features.py: candidate symbols. sigma4_laws.py: tests them against σ₄.
- sigma4_lval.py: σ₄ from L(E′,1) and ellbsd (BSD-conditional). rerun_filter.py picks the classes still undecided.
- sigma4.py, closure.py, pairs.py: early versions, superseded by the files above.
- sigma4_all.jsonl: the 12 decided σ₄ values. sigma4_lval*.jsonl: raw runs, overflow errors included.
- sigma4_laws.txt: the law search output.
- data/lawhunt_20000.jsonl (p ≤ 20000), data/pieces_p700.jsonl, data/forced_p700.jsonl.
