Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, from the research of 22–23 December 2026 (the report `rankstones`). Not checked by a person.

# `parity/`: the parity laws R6, R4, R5, the M4a lower bound and the half-trace points (surface W)

**Tier D** (not counted; no census count changes). Supports the row "The parity laws R6, R4, R5, the M4a lower bound
and the half-trace points (surface W)" of [LEDGER.md](../../../../LEDGER.md), section "The surface W, continued", and
supplies the closed forms that `m4a_box/` imports. The review is
[reviews/review_rev_parity.md](../../../../reviews/review_rev_parity.md); its own programs, which re-derive the link,
the resultants, the congruences and the 2-adic signs independently, are in
[reviews/checks/rev_parity/](../../../../reviews/checks/rev_parity/README.md); the report, with the review's texts, is
[history/surface_w_2026-12-23/parity/rankstones.md](../../../../history/surface_w_2026-12-23/parity/rankstones.md).
The research folder `rankstones/`, changed only by a first line "Written with Claude (an AI model)" where a program
had none and by machine paths made relative (run every program from its own folder). Not copied: its pickled caches
(the programs rewrite them, below), four debugging scripts, a backup of the report, and `bw/` (copies of programs of the
unreviewed report `backwards`; `big_28_11.log` is its output on `28 + 11i`). Needs `cypari2` and `sympy`.

**`inputs/`** holds what these programs read from two unreviewed research folders, copied with provenance: from
`wildA`, `sym46.py` and `sym46b.py` (they write the closed forms of `M4a` and `M6`, `models46.pkl`, not committed) and
the module `cf46.py` (its pickle path made relative to its own file, since it is imported from other folders), and the
Selmer and rank data `sel_r40.jsonl`, `sel_rand.jsonl`; from `backwards`, `roots_r60.jsonl` and `batch_r26.jsonl`
(root numbers and multiplicities). The closed forms are re-derived from scratch by rev_parity (`rp_link.py`,
`rp_census.py`); the data are inputs of the coverage counts only.

**`pari_caveat/`**: two programs by the conductor of this research (the AI agent that coordinated it, `docs/GLOSSARY.md`; not the conductor of a curve) (a second run of rev_parity's finding F-TOOL), with
their outputs: `conductor_pbug_stab.py` fixes `c4` and lets `c6 = 2^v·u → 0` 2-adically at `v2(Δ) = 12`, where local
constancy forces `w2` to be eventually constant in `v`; PARI 2.17.4's `ellrootno(E, 2)` changes sign at
`v` = 66–70, 130–134, 194–198 for some `u` (`conductor_pbug_stab_out.txt`), with period 64 in the valuation;
`conductor_pbug_models.py` finds the value model-invariant there (`conductor_pbug_models_out.txt`). A caveat on a tool,
not on a proof: no PARI check quoted by the row is in that range. No report has been sent to PARI's authors.

## Rerun (from this folder unless said; times on 2 shared cores, 23 December 2026)

| Command | Time | Output |
|---|---|---|
| `cd inputs && python3 -I sym46.py && python3 -I sym46b.py` | 8 s | writes `inputs/models46.pkl` (needed by everything below) |
| `python3 -I s1_sym.py` | 15 s | the closed forms are the `ℚ(i)`-Jacobians of the pieces; `c4`, `c6`, `Δ` of the four curves; writes `s1_c4c6D.pkl` |
| `python3 -I s1_check.py` | 1 s | resultants among the forms (only the primes 2, 3: `pairs with a prime > 3 or degenerate: []`) and the 2-, 3-adic congruences, all `True` |
| `python3 -I r45_proofcheck.py` | 13 s | the proof inputs of R4, R5 (`core/form pairs with a prime > 3 in the resultant: []`; the Kellock–Dokchitser row against PARI on 1,500 random curves, 0 disagreements) |
| `python3 -I r45_sym.py M4c` and `python3 -I r45_sym.py M4e M4b`, then `python3 -I r45_qforms.py`, `python3 -I r45_check.py` | more than 3 minutes (`r45_sym.py M4c` was stopped at 180 s here) | `r45_M4c.log`, `r45_M4eb.log`; the pickles `r45_sym_*.pkl`, `r45_qforms.pkl` (not committed) that `r45_check.py` reads |
| `python3 -I s1_global.py 1 3000 30000 60` | 390 s in `s1_global.log` (not rerun here) | R6 on random fibres `3000 ≤ r < 30000`: `violations []` |
| `python3 -I s2_m4a.py`, then `s2_m4a_b.py`, `s2_m4a_c.py`, `s2_halfpts.py` | more than 3 minutes (`s2_m4a.py` was stopped at 180 s here) | the degenerate point on `M4a` over `ℚ(i)`, `P ± P^conj`, Nagell–Lutz resultants; `s2_m4a_b.log`; the pickled stages `s2_m4a_stage{1,2,3}.pkl` (not committed) that `s2_half*.py`, `s4_index.py` and `b3box*.py` read |
| `cd pari_caveat && python3 -I conductor_pbug_stab.py` | under a second | equal to `conductor_pbug_stab_out.txt` |

| File | What (from the report's own list) |
|---|---|
| `s1_sym.py` | closed forms against the Jacobians of the pieces over `ℚ(i)(r, s)`; `c4`, `c6`, `Δ` |
| `s1_check.py` | resultants among the 11 forms; 2-adic and 3-adic congruences |
| `s1_table.py` | the Rizzo row against PARI (random curves); the family's 2-adic signs on random `τ` |
| `s1_global.py`, `s1_global.log` | R6 on random fibres `r ∈ [3000, 30000)` |
| `s2_m4a.py`, `s2_m4a_b.py`, `s2_m4a_c.py`, `s2_m4a_b.log` | the degenerate point `P` on `M4a` over `ℚ(i)`, `P ± P^conj`, Nagell–Lutz resultants |
| `s2_half.py`, `s2_half_m.py`, `s2_halfpts.py`, `s2_halfpts_y.py` | 2-divisibility of `P ± P^conj`; closed forms of `G_±` |
| `s4_index.py` | index of the degenerate trace on rank-1 twists |
| `k1_quad.py`, `k1_quad.jsonl`, `k1_quad.log`, `k1_summ.py`, `k1_redo.py`, `k1_redo.jsonl`, `k1_redo.log` | the R6 quadruple's ranks at `60 ≤ r ≤ 160` |
| `s5_join.py` | parity of the CM routes against the quadruple (`r ≤ 40`) |
| `b3box.py`, `b3box_K5.log`, `b3box_qt.py`, `b3box_qt_K{2,3,4,5}.log`, `boxsumm.py`, `b3box3.py` | first box falsifiers for a "Theorem 108-M4a" (superseded by `m4a_box/`) |
| `r45_sym.py`, `r45_qforms.py`, `r45_check.py`, `r45_proofcheck.py`, `r45_more.py`, `r45_3adic.py`, `r45_M4c.log`, `r45_M4eb.log` | `ℚ`-forms of `M4c`, `M4e`, `M4b` and the proof inputs of R4, R5 |
