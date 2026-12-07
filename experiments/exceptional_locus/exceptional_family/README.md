# exceptional_family: the square-type ratios through the curves E(a, b) (run 16, research round 14, sub-agent `exc`)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `EXCEPTIONAL_FAMILY.md` (XF-1 … XF-8) and `NOTES.md`. XF-1: the 2-Selmer group of `E(a, b)` as the kernel of
a symmetric Legendre matrix (the same law as X8's Theorem B, published in substance by Wang–Zhang, see `docs/NOVELTY.md`
DES-31); XF-2: forced symbols; XF-3/XF-4: the Cassels–Tate pairing as a product of explicit local signs when `|a|`, `k`
are prime and every prime of `b` is `≡ 7 (mod 8)`; XF-7: why an unconditional infinite family meets the parity problem
(an assessment); XF-8: a finite criterion S3 under which every five-form solution has `d0·d8 = 2`, so that with rank 0
and X8's step C (R3) the ratio and its partner are closed: 1,331 of the 5,356 square-type ratios `m ≤ 30000`,
containing Theorem U's 1,162; with U′, 1,774; none of the nine census ratios open in 0.7.0. Nothing here changes the census.

**Tier.** C (XF-1, XF-2, L1–L3 and XF-8 by hand; XF-3/XF-4 given Cassels' formula as quoted, T4 at 3–11 not proved, the
factor at 2 an enumeration) and D (the counts and tests).

**Reviewer.** z51 (`reviews/review_z51.md`, `reviews/checks/z51/`, in CI): XF-3/XF-4 hold and equal X8's Theorem
P on all 1,189 prime-triple curves `r < 700` in the pairing case (the round-14 remark of a possible disagreement
fails; P needs no correction); L1–L3 and XF-8 hold, counts reproduced by own code; step (C) is X8's R3 unchanged;
XF-7 holds with gaps (it needs `Ш[2^∞]` finite or a descent/`L`-value proof, and statistical methods are not
excluded). z51's replacement texts are applied (§0, §7, §8, §11).

**Prior art.** The agent's searches (§9); Theorem B / XF-1 as in `docs/NOVELTY.md` DES-31. No novelty is claimed.

**Depends on.** Theorem E per form (review z29), LL-2, X8's R3 (review z45), PARI/cypari2.

**Files.** As delivered (each script prints the AI line; see the round-14 notes on which were rerun after that change).
