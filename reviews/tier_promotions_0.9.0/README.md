Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# The review trail of the seven tier promotions of 0.9.0

Separate AI reviews (Claude), 4–5 December 2026; **none of them is a peer review.** Three writers (w1, w2, w3;
AI sessions outside this repository's runs, reading the tree of `081e699` plus three docs patches, HEAD `2b489fc` of a
branch `tierwork` that is not in this repository) wrote proofs and second programs for seven tier-D items; a separate
AI agent reviewed each writer's items; the writers fixed every gap the reviews raised; a further separate pass checked
the fixes. On 5 December 2026 the owner put the seven items in tier C, conditional on 0.9.0's hostile review; that review,
REV09-T ([`../review_rev09t.md`](../review_rev09t.md), programs in [`../checks/rev09t/`](../checks/rev09t/README.md)), found
that all seven hold. The items are in:

| item | folder (0.9.0) | review |
|---|---|---|
| Lemma F | `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/lemma_f/` | r1 |
| Δ = 1/2 for the edge-ratio fibration | `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/tier_c/delta_half/` | r1 |
| generic-rank lower bounds of Lemma F's classes | `experiments/fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/generic_rank/tier_c/` | r1 |
| `E_08`'s 2-Selmer matrix rule | `experiments/fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/tier_c_w2/` | r2 |
| root-number closed forms (`E_08`, `E_LU`, `E′` when 4 divides `mn`) | `experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/tier_c_w2/` | r2 |
| genus 2–4 over plane curves of low degree | `experiments/curves_on_the_surface/genus2/tierC/low_degree/` | r3 |
| Theorem 9.6 (`H⁰(Ṽ, S²Ω) = 0`, `H⁰(Z, S²Ω_Z) = 0`) | `experiments/curves_on_the_surface/genus2/tierC/thm96/` | r3 |

Files here, copied unedited from the bundle of 5 December 2026 (sha256 `542c6137…`):

- `r1/` (review of w1: Lemma F, Δ = 1/2, the generic-rank lower bounds; holds, with gaps), `r2/` (review of w2: the
  Selmer rule, the root numbers; both hold, gaps of wording), `r3/` (review of w3: low degree, Theorem 9.6; both hold,
  gaps G1–G8): each with `REVIEW.md`, the reviewer's programs (`scripts/`), their outputs (`outputs/`), the reviewer's
  reruns of the writer's programs (`rerun_writer/`, `rerun_of_w2/`, `writer_reruns/`) and a `SHA256SUMS` that covers
  every file of the folder (`sha256sum -c SHA256SUMS` passes in each).
- `CONFIRM.md`: the separate pass of 5 December 2026: every one of the 31 gaps addressed (its first line says 38; its own list has 31: r1 14, r2 9, r3 8), no fix adds an unsupported or
  contradicting claim, all 11 `SHA256SUMS` of the bundle pass; three minor notes. It is the re-review that the
  LEDGER wording "not yet re-reviewed" referred to.

Not here: the bundle's `lean/` (the feasibility study for the 78 rank-0 rows and a Lean pilot; it goes in with that
work, separately) and its `HANDOFF.md` (a hand-off note; what it asked for is done in this release, `CHANGES.md`).

Read with care:

- Paths in these files are those of the reviewers' sessions and of release 0.8.5's layout (`experiments/selmer_e08/`,
  `experiments/genus2/`, `experiments/research-pairing/moonshot_ms/`, and the bundle's `tier-promotions/w1/` …): read
  them with the table above and `docs/MOVED_IN_0.9.0.md`. The machine paths of the reviewers' scratch folders
  (`/home/claude/scratch_r1/` … `scratch_r3/`, `/tmp/confirm/`) are kept, unlike the other reports of `reviews/`,
  because the `SHA256SUMS` of `r1/`, `r2/`, `r3/` pin these files.
- Some of r2's and r3's scripts put their scratch folder on `sys.path` (`r2_controls.py`, `r2_committed_sets.py`,
  `r2_ep_v2one.py`, `run_all.py`, `sanity.py`, `compare.py`): run them from their own folder without `-I`, or use the
  copies in `thm96/` (`r3_*.py`), which the writer w3 changed only in their import and file paths. r1's and r2's
  programs need PARI through `cypari2` (r2 used PARI/GP 2.19.1); r3's `indep_hT.py` needs python-flint.
- The verdicts are the reviewers'; the LEDGER rows quote them. The hand-off said that arXiv:1211.3851 had been read by
  no one: in this repository review z30 read its Theorem 2.2 through a summarising reader (`review_z30.md` §4a); what
  holds is that neither w1 nor r1 read it (r1 read arXiv:1409.7189, a different preprint with the same title).
