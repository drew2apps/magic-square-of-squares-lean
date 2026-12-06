Written with Claude (an AI model) for this project.

# `experiments/local_laws_and_pairings/`: local laws, the Cassels–Tate pairing and the τ± sieve

Added in 0.9.0, when `experiments/` was regrouped by topic; the paths in this folder's notes and programs were updated to the new layout (the old paths: [docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Labels used here (tiers, result names such as G1E or M3-12, agent and review ids such as z15 or REV25-A, run numbers) are explained in [docs/GLOSSARY.md](../../docs/GLOSSARY.md).

The research session's pairing notes and explorations (the pairing on `E_08`, `E_LU` in closed form, explorations 3 to 5 and their corrected text, the pairing conjecture and Theorem E, the good-prime mechanism, the local laws LL-2 and LL-5, the weak form for `τ±`), and the long-running session's strong-form test, smallest killing prime, `τ±` sieve and failure atlas. Tiers C (written proofs, not yet peer-reviewed) and D (computed); LL-2, LL-5 are also in Lean (tier A, `MagicSquareOfSquares/LocalLaw*.lean`). Not counted in the census.

**Kept as delivered (0.9.0).** The exploration scripts of `explore3/`, `explore4/`, `explore5/` and `note2/h2_check.py` read the research session's own `/tmp/rn`, `/tmp/mix`, `/tmp/t10`, `/tmp/z12` folders: they are records that do not run from the tree. CI runs `explore4/pipeline.py` through `five_form_pairing/five.py`, `family_theorem/shapes_family.py` and `pairing_conjecture/family_verify.py`, which rewrite its paths in memory and refuse to run if such a folder exists. `explore5/ghost/f4_open.py` also reads a file from the session's output folder by its machine path (`/mnt/user-data/outputs/…`); it is kept byte for byte because review z16 pins it (`reviews/checks/z16/data/SHA256SUMS.sess`, checked from `explore5/`: `sha256sum -c ../../../reviews/checks/z16/data/SHA256SUMS.sess`).

| Folder | What (from its README) | Tier | Until 0.8.5 |
|---|---|---|---|
| [`explore3/`](explore3/README.md) | exploration 3 (research session, run 11) | D. | `experiments/research-pairing/explore3/` |
| [`explore4/`](explore4/README.md) | exploration 4 (research session, run 11) | D. | `experiments/research-pairing/explore4/` |
| [`explore5/`](explore5/README.md) | exploration 5 (research session, run 11) | C (Theorem B, §1) and D. | `experiments/research-pairing/explore5/` |
| [`explore_rev/`](explore_rev/README.md) | explorations 3 to 5, corrected (run 13) | D (with tier C parts as in explore5). | `experiments/research-pairing/explore_rev/` |
| [`family_theorem/`](family_theorem/README.md) | law (b) and Theorem F (research session, rounds 6–7) | C. | `experiments/research-pairing/family_theorem/` |
| [`fisher2017_check/`](fisher2017_check/README.md) | a reading of Fisher (2017) (research session) | E (a quoted source, read by AI models through a summarising tool). | `experiments/research-pairing/fisher2017_check/` |
| [`five_form_pairing/`](five_form_pairing/README.md) | the pairing on the five-form problem (research session) | D. | `experiments/research-pairing/five_form_pairing/` |
| [`good_prime_mechanism/`](good_prime_mechanism/README.md) | Proposition N and Theorem E over ℤ (research session, round 8) | C (Proposition N, part (c) given Hasse–Weil; Theorem E over ℤ) and D (the model). | `experiments/research-pairing/good_prime_mechanism/` |
| [`good_prime_removals_and_pairing/`](good_prime_removals_and_pairing/README.md) | good-prime removals against the pairing (run 9) | D. | `experiments/conductor-t10/` |
| [`local_law_2_5/`](local_law_2_5/README.md) | local laws at 2 and 5 (research session, round 12) | C (written proofs), D (the enumerations); A for the Lean statements. | `experiments/research-pairing/local_law_2_5/` |
| [`note2/`](note2/README.md) | the local terms of the pairing (research session, run 11) | C. | `experiments/research-pairing/note2/` |
| [`note4/`](note4/README.md) | the fourth pairing note (research session) | C (given T1–T4). | `experiments/research-pairing/note4/` |
| [`pairing_conjecture/`](pairing_conjecture/README.md) | Theorem E and the pairing conjecture (research session) | C (Theorem E) and D. | `experiments/research-pairing/pairing_conjecture/` |
| [`pairing_conjecture_strong_form/`](pairing_conjecture_strong_form/README.md) | the strong form of the pairing conjecture (long-running session, rounds 15, 16) | D. | `experiments/l1-strong-form/` |
| [`pairing_formula/`](pairing_formula/README.md) | the Cassels–Tate pairing on `E_08`, `E_LU` in closed form (research session, run 10) | D (computed; the closed form a written argument) | experiments/research-pairing/ (its top: NOTES.md, PAIRING_FORMULA.md and the run-10 scripts) |
| [`smallest_killing_prime/`](smallest_killing_prime/README.md) | the smallest killing good prime (long-running session, round 14) | D. | `experiments/l3-killing-prime/` |
| [`tau_els_sieve/`](tau_els_sieve/README.md) | the `τ±` sieve (long-running session, rounds 15–18 and 20) | D. | `experiments/l6-els-sieve/` |
| [`tau_failure_atlas/`](tau_failure_atlas/README.md) | the failure primes of the `τ±` test (long-running session, round 18) | D. | `experiments/l9-failure-atlas/` |
| [`weak_form_tau/`](weak_form_tau/README.md) | the weak form for `τ±` (research session, rounds 13, 13b) | C (LG-C; LG-H conditional) and D (the sieve). | `experiments/research-pairing/weak_form_tau/` |
