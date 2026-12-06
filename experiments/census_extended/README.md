Written with Claude (an AI model) for this project.

# `experiments/census_extended/`: beyond the census: m > 1000 (not counted)

Added in 0.9.0, when `experiments/` was regrouped by topic; the paths in this folder's notes and programs were updated to the new layout (the old paths: [docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Labels used here (tiers, result names such as G1E or M3-12, agent and review ids such as z15 or REV25-A, run numbers) are explained in [docs/GLOSSARY.md](../../docs/GLOSSARY.md).

Scans of the edge ratios above the census (`1000 < m ≤ 11000`, degenerate types to 14000, survivor hunts to 30000 and beyond), the extended table with its second program (run 18), the rows conditional on a rank of 1, and the three roadmaps of the long-running session (stress test, phantoms, designed survivor hunt). **Nothing here is counted in the census.** Tier D (computed), with tier-C written arguments where a folder's README says so (Fisher's pairings, `Θ′₃` at (18313,120)).

**Records (0.9.0).** A few scripts of `designed_survivor_hunt/` and `stress_test_and_degenerate_types/` look for sibling folders one level off (`resume_18000.sh`, the default folders of `i1/`, `i2/`, `i5/`), as they did at 0.8.5; they were rewritten by path only. The census-wide programs now find the repository from their own place (or `MSS_REPO`) instead of the session's absolute path.

| Folder | What (from its README) | Tier | Until 0.8.5 |
|---|---|---|---|
| [`census_1000_3000/`](census_1000_3000/README.md) | ratios with `1000 < m ≤ 3000` (not counted) | D (computed, not proved; more in its README | `experiments/census2000/` |
| [`census_3000_11000/`](census_3000_11000/README.md) | ratios with `3000 < m ≤ 11000` (not counted) | D; not counted. | `experiments/census-wide/` |
| [`designed_survivor_hunt/`](designed_survivor_hunt/README.md) | Roadmap I of the long-running session (run 11) | D. | `experiments/roadmap-i/` |
| [`extended_table/`](extended_table/README.md) | the extended census with a second program (run 18, x9k) | D (MAP.md) | `experiments/census-extended/` |
| [`fisher_pairings_rank_one_rows/`](fisher_pairings_rank_one_rows/README.md) | Fisher's higher descents on I5's nine curves (run 11) | C (written argument), with computations. | `experiments/conductor-t11/` |
| [`phantoms_and_survivor_hunt/`](phantoms_and_survivor_hunt/README.md) | Roadmap H of the long-running session (run 7) | D. | `experiments/roadmap-h/` |
| [`stress_test_and_degenerate_types/`](stress_test_and_degenerate_types/README.md) | Roadmap G of the long-running session (run 6; not counted) | D; not counted. | `experiments/roadmap-g/` |
| [`theta3_18313_120/`](theta3_18313_120/README.md) | (18313,120) by `Θ′₃` (long-running session, round 12 C) | C. | `experiments/r12c/` |
