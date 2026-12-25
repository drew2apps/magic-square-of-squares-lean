Written with Claude (an AI model), 23 December 2026 (UTC), by a verification agent of this project and the conductor. Not checked by a person.

# `reviews/checks/mynka/`: building V. Mynka's Lean certificates for the genus-one Computations

V. Mynka's aiXiv:2612.04760 (v4, 16 December 2026; AI-authored, as its page says) ships Lean 4.36.0 certificates,
without Mathlib, for finite identities behind Computations 3.2 and 4.9 of the genus-one paper (`papers/genus-one/`).
This folder holds what this project added to build and audit them; the conclusions are in
[LEDGER.md](../../../LEDGER.md), section "Genus 1, the classification" (paragraph "Lean certificates by another
author"), and the tier-E row "Lean certificates for the genus-one Computations". The tier of Theorem G1E stays C.

## How it was built

1. Clone github.com/VladimirMynka/magic-squares-paper5-hyperbolicity at commit `84dea2b` (its `SHA256SUMS` checks).
   Its Lean library is `Certificates` (six root modules, no imports, no dependencies).
2. Put its six modules under `lean_rank/Certificates/`, with `lakefile.toml` and `lake-manifest.json` from this folder
   (a package `certificates` with no dependencies) and the files `Myn*.lean` of this folder beside them.
3. Build in a container with no host folder mounted (Lean 4.36.0, the toolchain of `lean_rank/`):
   `lake build Certificates.MynVersion Certificates.MynAxiomsH Certificates.MynControlsH` (the module Wave3H builds as
   their import, about 8 minutes), then `Certificates.MynAxiomsRest` and `Certificates.MynControlsH2`.

## What the files do

| File | Purpose |
|---|---|
| `lakefile.toml`, `lake-manifest.json` | The wrapper package (no dependencies) |
| `MynVersion.lean` | Prints the Lean version of the build (4.36.0, githash `611c117b…`) |
| `MynAxiomsH.lean`, `MynAxiomsRest.lean` | `#print axioms` for all 237 theorems the author lists (114 of Wave3H, 123 of the other five modules); the output lines are byte-identical to the author's `evidence/axiom_report.txt` |
| `MynControlsH.lean`, `MynControlsH2.lean` | `#eval` controls (not proofs): the shipped data pass every checker; one-coefficient changes (low degree, and top degree for the check at infinity), a wrong jet target and a changed source coefficient each make the relevant checker false |
| `decode_blocks.py` | Reads the packed integer literals `Wave3H.Modular.block0..block24` and compares them with `pp_1..pp_9` of `new24_exact.json` (all 25 blocks, 79,779 non-zero coefficients: equal). Usage: `python3 -I decode_blocks.py <their Wave3H file> <new24_exact.json>` |
| `res1000.py` | With the genus-one supplement's `minors.py` and `modp.py`, computes the two residual values at `x = 1000` on the line `c = −2` modulo 67108763 (25383804 and 35173898), equal to the values in the author's `pointNormalizations`. Usage: `python3 -I res1000.py <unpacked supplement dir> <new24_exact.json>` |

## Results (23 December 2026)

Three builds, exit 0 and 0 warnings each; standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), no
`sorryAx`; the regularity and residual certificates use `propext` alone (69 theorems) or `propext` and `Quot.sound`
(1). The audit of the six modules found no `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, `implemented_by`,
`extern`, `unsafe`, `macro`, `elab` or `#eval`; proofs are `decide +kernel`, `decide`, `omega`, `grind`, `simp`.

What the kernel checks is that these programs return true on data equal to the paper's tensors and that stated
polynomial identities hold modulo the prime. No Lean statement mentions orders, regularity, resultants or gcds; the
passage to Computations 3.2 and 4.9 is the author's prose. Computation 4.8 is replaced in that paper by a different
route, not read here; the computation of the pencil of lines is not covered.
