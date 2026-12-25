# Magic squares of squares: what is proved, what is computed, what is open

[![CI](https://github.com/drew2apps/magic-square-of-squares-lean/actions/workflows/ci.yml/badge.svg)](https://github.com/drew2apps/magic-square-of-squares-lean/actions/workflows/ci.yml) [![Lean 4](https://img.shields.io/badge/Lean-4-blue)](lean-toolchain) [![DOI](https://zenodo.org/badge/1466891268.svg)](https://doi.org/10.5281/zenodo.24435351) [![License](https://img.shields.io/badge/license-Apache--2.0-lightgrey)](LICENSE)

> Is there a 3×3 magic square whose nine entries are distinct perfect squares? Nobody knows (it is
> `MagicSquares.exists_magic_square_squares` in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures)).
> This repository does not solve it. It proves and computes partial results, and says for each one how far it can be
> trusted.

## At a glance

| Result | What it says | Tier |
|---|---|---|
| **The census** | Edge ratio `m : n = \|b + d\| : \|h + f\|` (roots `a b c / d e f / g h i`). Congruences leave 425 ratios with `m ≤ 1000`, and all 425 are excluded: 293 by proofs checked by the Lean kernel (tier A), 132 by computer algebra (tier B); 60 of the 293, new in 0.9.1, are built by the CI workflow `qf78`. 425 listed, 425 closed, 0 open ([counting rule](docs/DECISIONS.md)). | ![tier A](https://img.shields.io/badge/tier-A_Lean-2e7d32) 293 · ![tier B](https://img.shields.io/badge/tier-B_computer_algebra-1565c0) 132 |
| **Curves on the surface** (Theorem G1E) | The magic squares of squares form a surface with 256 singular points; on its resolution the only curves of geometric genus 0 or 1 are the 256 exceptional curves over those points, 128 conics and 16 curves of genus 1. With Faltings' theorem, no curve carries infinitely many such squares up to scaling. Genus 0 was stated first by C. Dzoba and checked by V. Jandhyala; no priority is claimed. | ![tier C](https://img.shields.io/badge/tier-C_AI--reviewed_proof-6a1b9a) |
| **Infinitely many ratios excluded** (Theorem B (forced class)) | An explicit infinite family of edge ratios that pass every congruence test of the census, none of them the ratio of a magic square of squares. | ![tier C](https://img.shields.io/badge/tier-C_AI--reviewed_proof-6a1b9a) |
| **A positive proportion** (Theorems P, P′, P″ (forced class)) | Ordered by `N = (m² + n²)/2`, the partner classes that pass those tests and that Theorems B, B′ and OP exclude have density 0.5210 among all such classes. | ![tier C](https://img.shields.io/badge/tier-C_AI--reviewed_proof-6a1b9a) |
| **The open problem** | None of this shows that such a square exists, or that none does. | — |

Tiers, with the evidence for every row: [LEDGER.md](LEDGER.md). **A** Lean kernel · **B** computer algebra · **C** a written
proof checked by separate AI reviews · **D** computed · **E** quoted · **W** withdrawn.

## How the pieces fit

```mermaid
flowchart LR
  A[Magic square of nine distinct squares] -->|edge ratio m:n, Lean| B[Five integer squares]
  B --> C[Congruences, Lean:<br/>425 ratios with m ≤ 1000 survive]
  B --> D[A genus-49 curve per ratio;<br/>its Jacobian splits into 39 pieces]
  D --> E[The census m ≤ 1000:<br/>Lean and computer algebra]
  D --> F[The forced class on E′:<br/>Theorems B and P]
  B --> G[The surface V:<br/>G1E, curves of genus ≤ 1]
  G --> H[With Bombieri–Lang:<br/>finitely many squares up to scaling]
```

## Check it yourself

```bash
bash scripts/checks/quick.sh        # under a minute, Python 3 only: files, counts, tiers, links, theorem lists
lake exe cache get && lake build    # about 20 minutes and 10 GB of memory: every proof of the main library
```

More (the second Lean project, everything CI reruns): [REPRODUCE.md](REPRODUCE.md).

## Read more

| If you want… | Start here |
|---|---|
| every result and what it rests on | [LEDGER.md](LEDGER.md) · [docs/RESULTS_INDEX.md](docs/RESULTS_INDEX.md) |
| the Lean statements | [docs/LEAN_RESULTS.md](docs/LEAN_RESULTS.md) |
| the census; the surface; the forced class | [census](experiments/census/README.md) · [curves](experiments/curves_on_the_surface/README.md) · [forced class](experiments/fibre_arithmetic_and_selmer/README.md) |
| one result, for a mathematician | [docs/reading/](docs/reading/README.md) |
| the surface W: what is known, under which hypotheses (0.9.2, with §5 since 23 December 2026; tier D; one page) | [docs/SURFACE_W.md](docs/SURFACE_W.md) |
| what is open on the surface W, stated exactly: three statements that would exclude every square (an implication at tier D; no method is known), and what the theorems claimed in December 2026 would change (quoted, tier E) | [docs/SURFACE_W_OPEN.md](docs/SURFACE_W_OPEN.md) |
| prior art | [docs/NOVELTY.md](docs/NOVELTY.md) |
| every document; every topic | [docs/](docs/) · [experiments/](experiments/README.md) |
| how to check this work (five claims, where the proofs are) | [docs/REVIEWING.md](docs/REVIEWING.md) |
| how to help | [CONTRIBUTING.md](CONTRIBUTING.md) |

## Papers

Three preprints by Drew Carlson, written with AI tools as each paper's acknowledgements say, not peer-reviewed, are in
[papers/](papers/README.md): rational curves (genus 0; [aiXiv:2612.00004v2](https://aixiv.online/abs/2612.00004)), curves of
genus at most one (G1E; [aiXiv:2612.02329v2](https://aixiv.online/abs/2612.02329)), and edge ratios (the forced class;
[aiXiv:2612.02330v1](https://aixiv.online/abs/2612.02330)), as the author posted them on aiXiv (aixiv.online, not arXiv) on
7 December 2026. They cite release v0.9.0 (commit `5322aec`,
Zenodo [10.5281/zenodo.24885474](https://doi.org/10.5281/zenodo.24885474)); no file they cite has changed since.

## How this was made

The project is led by Drew Carlson (`drew2apps`), who set its direction, researched the literature, reviewed the
results and discussed them with others. The Lean code, the written proofs, the programs and these documents were
written with Claude, Anthropic's AI model. Each result's tier says what has checked it: the Lean kernel (tier A),
computer algebra (tier B), or separate AI reviews of a written proof (tier C). The written proofs have not yet been
through independent peer review, and no person has yet checked them line by line. Release by release: [CHANGES.md](CHANGES.md).

## Cite

Last release: v0.9.3 (24 December 2026). [CITATION.cff](CITATION.cff); Zenodo
[10.5281/zenodo.24435351](https://doi.org/10.5281/zenodo.24435351) (all versions). Licence: Apache 2.0 ([LICENSE](LICENSE)).
