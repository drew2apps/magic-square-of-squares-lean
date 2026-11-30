Written by an AI model, not read by a person.

# seven_cone_crosscheck (coordinator of the research session, round 14, 29 November 2026)

Tier D. Purpose: the closures of the six separable cone supports (`seven_cone_diagonal`, `seven_cone_symmetric`) rest
on rank bounds from two 2-descent programs written in this round by two sub-agents that did not see each other's
work (`h2descent.py`, `hyp2descent.py`). Neither was checked against Magma. Here each family's curves are run through
the other family's program.

| file | what | run time (idle machine) |
|---|---|---|
| `cross_sym_by_diag.py`, `.txt` | the 12 Jacobians of the symmetric family (C1–C4, k = 4, 5, 6) with `seven_cone_diagonal/h2descent.py` | 35 s |
| `cross_diag_by_sym.py`, `.txt` | D1 (k = 4, 5, 6), A0 and B0 (k = 4), A0 (k = 5) of the diagonal family with `seven_cone_symmetric/hyp2descent.py`; with argument `all` also B0 (k = 6) | 7.5 min (measured with another job running); with `all` about 25 min more |

Run from the repository root, e.g. `python3 -I experiments/research-pairing/seven_cone_crosscheck/cross_sym_by_diag.py`.
Both need the two sibling folders next to this one. PARI through cypari2, no Sage. Both end `# matches`.

## Result (computed)

- Symmetric family: `(dim Sel², dim J(ℚ)[2])` agrees for 12 of 12 curves. For two of them (k = 6: C2, C4) the first
  seed of `h2descent.py` stops with "local image at 2 has dimension 5, expected 6" (its sampling of 2-adic points was
  incomplete; the program refuses to give a bound in that case); with seed 2 it completes and agrees.
  The three values the closures use: k = 4, C2: 0; k = 5, C1: 2; k = 6, C2: 1.
- Diagonal family: agrees for 6 of 6 curves (7 of 7 with `all`, run once in the session: k = 6, B0: (6, 1)). The three
  values the closures use: D1: 2, 3, 4 for k = 4, 5, 6.
- The two programs use different sets `S` (`{2} ∪ {p : p² | disc}` against all primes dividing the discriminant) and
  different ways of sampling local points.

## What this does and does not show

It shows that two independently written implementations of the same method (Schaefer/Stoll, odd degree) give the
same Selmer dimensions on all 19 curves compared. It does not exclude an error common to both (both use PARI's
`bnfinit`/`bnfcertify`/`bnfsunit` and the same published statement of the method), and it says nothing about the
Chabauty steps. Those were cross-checked separately by the two sub-agents, each with its own disk analysis
(`seven_cone_diagonal/7H-D-xcheck-sym.py`, `seven_cone_symmetric/7H-S_xcheck-diag.py`); both still use the same
Coleman integration (passagemath). A check with Magma (`TwoSelmerGroup`, `Chabauty`) was not possible here and
remains the natural review.
