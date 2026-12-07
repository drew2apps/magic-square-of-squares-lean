Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# Closed forms of the root numbers of `E_08`, `E_LU`, and `E′` when 4 divides `mn`, written proof (tier D, second kind, since DR26, the prime-2 factors included)

**Statement** (`PROOF.md`, Theorems 1–3): the global root numbers (the product of the local root numbers; `w` is not
used as the sign of a functional equation) of `E_08` and `E_LU` at every coprime opposite-parity ratio, and of `E′` at
every ratio with `4 | mn` (which includes every coprime ratio with `m − n` odd that obeys the edge-norm law `IsMSS.edge_norm`,
since then `m² + n² ≡ 1 (mod 8)`), are given by the closed forms of `../PARITY_NOTE.md`
Result 1, with every local factor derived, those at 2 and 3 and the additive odd cases included (models by exact
identities; odd primes by the node's tangent and quadratic twists of semistable curves; `p = 2` by the Frey-shape model
and the same twist lemma). This re-derives `../prime2/` (PRIME2_NOTE Steps 1–5) in full.

**Tier (since the deep review DR26, owner's decisions of 5 December 2026):** the closed forms, their **prime-2
factors `w₂` included**, are **tier D (second kind)**. They agree with PARI per ratio and per place (review r2: 42,881
ratios, 1,271,390 local factors, 0 mismatches). The reduction types are proved by hand (`PROOF.md` §3–§5; at 2 by the
Frey-shape model), but the step from type to sign, at every bad place, uses Rohrlich 1993's statements (R0)–(R4) as
quoted by a PDF-to-text tool, the printed page not seen; the formulas those readings found illegible are not used.
(H), (TC) and, for `E_08`, `E_LU`, (T5) are stated from memory. Path back to C: Rohrlich 1993's (R0)–(R4) read from
the printed paper, and (H), (TC), (T5) checked against their sources
([`review_dr26.md`](../../../../../reviews/review_dr26.md), finding 6; `LEDGER.md`). **Before DR26:** promoted to tier C (a written
proof, a second exact program, the separate AI review r2 and a separate pass confirming its fixes), **passed by 0.9.0's
hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../reviews/review_rev09t.md): all seven promotions hold). Row "Closed forms of the global root numbers" of `LEDGER.md`, section "Tier promotions of 0.9.0".
**Stays tier D (from data):** `E″` at every ratio, and `E′`'s factor at 2 when `v₂(mn) = 1` (no quadratic twist
semistable at 2 was found there, a search and not a proof, so Rohrlich's twist rules are not known to apply).

**Note for `../PARITY_NOTE.md`** (pinned by `../SHA256SUMS`, so the note is here and in `../../README.md`, not in the
file): its I25 notes "additive cases were read off data tables" and "Not proved: 2-adic and additive local factors" are
superseded for `E_08`, `E_LU`, and `E′` when `4 | mn`: every local factor, the 2-adic ones and the additive odd cases
included, is proved in `PROOF.md` here; `E″` and `E′` with `v₂(mn) = 1` stay from data.

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w2, its folder `w2/root_numbers/`): `PROOF.md`;
the programs `rootnum.py` (the closed forms (A), a generic local computation on the explicit models (B), PARITY_NOTE's
prose (C)), `compare_rootnum.py`, `identities.py` and the helper `arith.py` (Python 3.13 standard library, exact
arithmetic; not derived from the `.gp` files or `parity_barrier_check_*.py`, whose committed outputs only are read);
their outputs; `RUNLOG.txt`; `SHA256SUMS`. Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w2/`): they cover
this item and `E_08`'s Selmer rule (`../../e08_selmer/tier_c_w2/`, where identical copies are; `arith.py` and
`identities.py` are byte-identical there too).

- `SHA256SUMS`: the writer's file is its first 8 lines (that file had sha256
  `04caf0970903ff75ed64395ff5a27320c5f8db2c4ab821efa8497f5e446032b7`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md`. This README is not listed. `sha256sum -c SHA256SUMS` passes. The `SHA256SUMS` of
  `../` does not list this folder and still passes.
- The files name the paths of release 0.8.5 (`experiments/selmer_e08/` is now
  `experiments/fibre_arithmetic_and_selmer/selmer_e08/`): read them with `history/MOVED_IN_0.9.0.md`.
- PARI: the writer did not run PARI; review r2 ran PARI/GP 2.19.1 per ratio and per place: equal to the closed forms
  and their local factors on 42,881 ratios, 107,362 global and 1,271,390 local root numbers, 0 mismatches (`PROOF.md`
  §7a, the reviewer's data; its programs and outputs in `reviews/tier_promotions_0.9.0/r2/`).
- Review trail: `reviews/tier_promotions_0.9.0/r2/` (review r2: both items hold; gaps of wording only) and
  `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed).

## Rerun

From this folder, Python 3.13 (the programs put their own folder on `sys.path`, so `-I` works):

    python3 -I -B identities.py | cmp - identities.out        # 0.04 s
    python3 -I -B compare_rootnum.py .. 300 2000 3000 | grep -v '^   time ' | diff - <(grep -v '^   time ' compare_rootnum.out)   # 1-1.5 min
    sha256sum -c SHA256SUMS

`compare_rootnum.py`'s arguments: the folder `parity_barrier/` (it reads `chkf.out`, `bigchk.out`, `prime2/loc2.out`
there), `m ≤ 300` exhaustive, 2,000 random ratios (fixed seed), point counting for `p < 3000`. Rerun at integration
(0.9.0), on a fresh clone: both equal (modulo the time lines), exit 0; `compare_rootnum.py` took 63 s.

## Rests on (tier E)

Rohrlich 1993 (Compositio 87): the product formula, Prop. 1, Prop. 2(iv), Prop. 3(ii),(iii), and the twist formula in
the proof of Prop. 5(i), **read only through a PDF-to-text extraction** (some displayed formulas illegible there; review
r2 confirmed the quotations through a page reader of the same kind; the PDF itself was not seen; PARI recomputed every
local factor used, above); Hilbert symbols (Serre III, Thm 1); Tate curves and the split/non-split tangent criterion;
minimal models and reduction types from `c₄`, `Δ` (Silverman, AEC III.1 Table 3.1, VII.5.1); for `E_08`, `E_LU` the
Jacobian-of-a-quartic formula (from memory). Not used: modularity (the sign of the functional equation); the parity
barrier's use of the signs needs the 2-parity theorem (tier E, Monsky 1996, Dokchitser–Dokchitser 2010), outside this
item.
