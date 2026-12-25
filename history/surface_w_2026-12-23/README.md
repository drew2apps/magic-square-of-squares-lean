Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `history/surface_w_2026-12-23/`: the research record of the surface W, continued

**Nothing in this folder is evidence for a tier or count**: [LEDGER.md](../../LEDGER.md), section "The surface W,
continued", is the authority, and [docs/SURFACE_W.md](../../docs/SURFACE_W.md), section 5, summarises it. This is the
record of the research of 22–23 December 2026 on the degenerate classes of the surface W (an AI research session), as
its reports were delivered: each report is copied byte for byte from the research reports folder, with only the machine
paths of the workspace written `<workspace>/`, under an integrator's note at its head. The programs that rerun the rows
are in [experiments/exceptional_locus/surface_w/](../../experiments/exceptional_locus/surface_w/README.md) (folders
`degenerate_sym/`, `degenerate_f/`, `parity/`, `m4a_box/`, `negative/swap/`, `twists_c4/`); the reviews are in
[reviews/](../../reviews/README.md) (`review_rev_*.md`), their programs in `reviews/checks/rev_*/`. Unlike
`history/surface_w_2026-12-08/`, this folder holds reports only.

**The reviews' replacement texts.** For each reviewed report, the integrator's note carries every replacement text of
its review word for word, marked with its finding ("[rev_parity M3, applied by INT094:]"); each replaces the passage
of the report that the review names, and the report below the note is as delivered. The same texts stand in `LEDGER.md`
where the claim lives; `experiments/exceptional_locus/surface_w/check_review_texts_applied.py` checks both places.
One text is applied with a correction, said in its note and in the LEDGER row: rev_parity M2 ("v2(c6) >= 72" is
"v2(c6) >= 66" by the review's own finding F-TOOL and a second run, `surface_w/parity/pari_caveat/`).

**Reading the record.** Times inside the reports are UTC. The reports name their authors as "research agent …" and
their work folders as `<workspace>/next/<name>/`; those folders are now the repository folders below. The reports'
proposed LEDGER wordings are superseded by `LEDGER.md`. "Proved" in a report means an AI-written argument, tier D.

| File | What | Review | Row of `LEDGER.md` (section "The surface W, continued") |
|---|---|---|---|
| [`degenerate_sym/c0sym.md`](degenerate_sym/c0sym.md) | the explicit archimedean bound, all `ρ` (version 1) | rev_c0sym: holds with gaps | Theorem 108-sym (surface W) |
| [`degenerate_sym/c0sym_fix.md`](degenerate_sym/c0sym_fix.md), [`c0sym_report_v2.md`](degenerate_sym/c0sym_report_v2.md) | the review's fixes applied by the research session (version 2); §4 of `c0sym_fix.md`, the closure of the 575 rank-one classes with the new bound, was computed after the review and is **not reviewed** | — | Theorem 108-sym (surface W) |
| [`degenerate_f/b1_108f.md`](degenerate_f/b1_108f.md) | the class `f = 1` through `E_e0`: the box, the transport, the per-fibre hypothesis (its "Hypothesis P2" is superseded by `p2proof.md`; its B2 census is not reviewed) | rev_108f: holds | Theorem 108-f and Theorem P2 (surface W) |
| [`degenerate_f/p2proof.md`](degenerate_f/p2proof.md) | Theorem P2, the local sup at 2 | rev_108f: holds | Theorem 108-f and Theorem P2 (surface W) |
| [`parity/rankstones.md`](parity/rankstones.md) | the parity laws R6, R4, R5, the M4a lower bound, the half-trace points, killed routes, the statement (U) | rev_parity: holds (M1–M3) | The parity laws R6, R4, R5, the M4a lower bound and the half-trace points (surface W) |
| [`m4a_box/b3box.md`](m4a_box/b3box.md) | the box form of a "Theorem 108-M4a" | rev_b3box: no FATAL; M1–M6 | The M4a box (surface W) |
| [`negative/swap/wildC.md`](negative/swap/wildC.md) | the swap `τ ↔ σ`, the Fermat closure, the pseudosquare sketch | rev_wildC: holds with gaps | The swap τ ↔ σ and the Fermat closure (surface W); Negative results (surface W) |
| [`twists_c4/c4_and_108fk.md`](twists_c4/c4_and_108fk.md) | Theorem C4 and Theorem 108-f^k on `W_k` | rev_c4k: C4 holds; 108-f^k holds with gaps | Theorem C4 (surface W); Theorem 108-f^k (surface W) |
| [`unreviewed/`](unreviewed/) `backwards.md`, `wildA.md`, `wildB.md`, `wildD.md`, `pseudo5.md`, `fib13.md`, `bak_W.md`, `mynka_lean.md` | **not reviewed**: each headed so; no row rests on them, except where a row names one as an input (the closed forms of `wildA`, the multiplicities of `backwards`, the reduction of `wildD`); the conclusions of `bak_W` and `mynka_lean` entered `LEDGER.md` on 23 December 2026 before this folder (row "Negative results (surface W)"; section "Genus 1, the classification") | none | — |

Not copied: the conductor's task list and briefs (internal to the research session), the programs of the unreviewed
reports, and binary or pickled caches.
