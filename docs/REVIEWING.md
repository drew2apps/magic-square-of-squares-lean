# How to check this work

Written with Claude (an AI model) for this project (conductor, 7 December 2026).

Five claims carry the repository. Each line says what is claimed, how it is backed, where the proof is, what to run,
and how long a check takes. Tiers are those of [`LEDGER.md`](../LEDGER.md): **A** means checked by the Lean kernel;
**C** means a written proof checked by separate AI reviews and independent recomputation, not yet by a referee.
A report that one step is wrong, or that it is fine, is equally welcome (see the end of this page).

| # | Claim | Tier | Where the proof is | Check it | Time |
|---|---|---|---|---|---|
| 1 | No 3×3 magic square of nine distinct squares has edge ratio `m : n` with `m ≤ 1000` (all 425 ratios that congruences allow are closed) | A for 293 ratios, B (computer algebra) for 132 | Lean: `census_capstone_qf78` in [`lean_rank/LeanRank/QF78/Census.lean`](../lean_rank/LeanRank/QF78/Census.lean) reduces the census to the 132 computed pairs; the table: [`docs/CENSUS_TABLE.md`](CENSUS_TABLE.md) | Read the statement of `census_capstone_qf78`; build as in [`REPRODUCE.md`](../REPRODUCE.md) (Lean level) | 30 min to read; 4–5 h to build |
| 2 | Every prime `≡ 5 (mod 8)` divides `m² + n²` to an even power, for the edge ratio `m : n` of any magic square of squares | A | `IsMSS.edge_norm` in [`MagicSquareOfSquares/G1Norm.lean`](../MagicSquareOfSquares/G1Norm.lean) | Read the statement; `lake build` | 15 min |
| 3 | The rational curves on the surface are the 256 exceptional curves and the 128 conics (first stated by Dzoba; this is a complete written proof) | C | [`papers/rational-curves/`](../papers/rational-curves/); packet [`docs/reading/M3_12_referee_packet.md`](reading/M3_12_referee_packet.md) | Read the paper with the packet; rerun the supplement as its README says | 3 h |
| 4 | The 16 centre curves are the only curves of genus 1 on the surface, in every degree (read by V. Jandhyala, 7 December 2026: no gap found, three computations recomputed with his own code; [`LEDGER.md`](../LEDGER.md)) | C | [`papers/genus-one/`](../papers/genus-one/); packet [`docs/reading/G1E_READER.md`](reading/G1E_READER.md) | Read the five points of the packet; rerun the supplement | 3–4 h |
| 5 | Theorem B: on an explicit family of edge ratios the forced Cassels–Tate class pairs to `(−1)^(s/4)`, so infinitely many ratios that pass every congruence test carry no magic square | C | [`papers/edge-ratios/`](../papers/edge-ratios/); packet [`docs/reading/THEOREM_B.md`](reading/THEOREM_B.md) | Read the packet's proof outline; rerun `ctp_check.py` from the supplement | 2 h |

Start with `bash scripts/checks/quick.sh` (under a minute, Python 3 only): it checks that the files are the committed
ones and that the counts, tiers and links in the documents match their sources.

## What would help most

- Claims 3–5: a mathematician's line-by-line reading of one proof, or a pointer to where it already appears in the
  literature. [`docs/NOVELTY.md`](NOVELTY.md) lists what was searched; MathSciNet and zbMATH were not.
- Claim 4: the two parts no outside reader has rerun yet, the transfer to the generic line (Proposition 4.10 of the
  paper) and the counts of §5.
- Claim 1: a reading of the Lean statements against their English (do they say what the table says?), and of the
  computer-algebra steps behind the 132 tier-B rows ([`docs/AUDIT_REQUEST.md`](AUDIT_REQUEST.md)).

## How to report

Open an issue with the template "Report an error" or "Confirm a step"
([issues](https://github.com/drew2apps/magic-square-of-squares-lean/issues/new/choose)), or write to the author. Every
confirmed error is fixed in the next release and credited, by name if you wish, in `LEDGER.md` and `CHANGES.md`.
