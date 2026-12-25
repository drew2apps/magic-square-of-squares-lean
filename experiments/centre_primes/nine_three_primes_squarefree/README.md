Written with Claude (an AI model) for this project (integration INT095, agent PACK3, 24 December 2026; led by
Drew Carlson, who set the direction; the arguments, programs and documents were written with Claude).

# nine_three_primes_squarefree: no square with centre root `M0·p·q·r`, a second route

**What the folder claims (tier D).** There is no 3×3 magic square of nine distinct squares whose centre root is `M0·p·q·r`,
with `p, q, r` distinct primes `≡ 1 (mod 4)` and `M0` free of primes `≡ 1 (mod 4)`. The square gives one of 356
pattern orbits (3×4 matrices with entries in `{−1, 0, 1}`, 39 classes) or one of 28 orbits of rank 2; four links
close 202 + 74 + 54 + 26 of the 356, and the rank-2 orbits are the system of a centre root `p·q`. Read
[THREE_PRIMES_SQUAREFREE.md](THREE_PRIMES_SQUAREFREE.md).

**Tier D:** an AI-written argument with exact programs, resting on quoted ranks of elliptic curves (PARI `ellrank`);
separate AI reviews, not peer review. **Label: extends** the tier-A row "Theorem T2 with Lemma R1 in Lean" and the
tier-C row "Nine squares, three primes (research round 9)" ([../nine_three_primes/](../nine_three_primes/README.md):
its 177 supports are recomputed here, and 67,968 = 177 × 4! × 2⁴ matrices). Nothing here is counted in the census.

**What would falsify it.** A certificate of links 2 to 4 that does not follow from its matrix `K`; an orbit of the
enumeration missing from the committed list or assigned to no link; a rank of one of the nine curve models above 0;
an error in a written lemma (each review lists the sections to attack before the others). **Controls** (`check_all.py`
part (v)): four planted faults must be refused: a corrupted certificate of link 2 (one sign), of link 3 (one exponent),
of link 4 (one coefficient of `g`), and a wrong link assignment (an orbit of link 1 moved to link 3). Positive
controls, which the tests must not exclude: (a) for `M = 1105` and `M = 1885` the 13 pattern values equal `C(M)`
computed by brute force; (b) explicit pairs of Gaussian primes (norms below 1500) satisfy both one-variable relations
of a link-4 cycle at level 1 (84 pairs), and the level-1 size inequalities hold on every one of them.

**Commands** (from the repository root; Python 3 standard library only; 6 to 7 s and about 40 MB):

    python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py           # prints the summary
    python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py --write   # also writes check_all.txt
    python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py --plant cert2   # (or cert3, cert4, link): ends REFUSED, exit 1
    python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py --pari    # recomputes the ranks with cypari2 (pinned in requirements.txt), about 2 s more
    (cd experiments/centre_primes/nine_three_primes_squarefree && sha256sum -c SHA256SUMS)

**Committed outputs.** `check_all.txt` (the summary; the output of the plain command, byte for byte). Data, listed in
`SHA256SUMS` (never edit a listed file; put corrections here): `data/orbits_356.json` (the 356 representatives with
relation `μ`, coset and link; built from `pattern/m3_table.json` of the wall rounds and the three certificate files),
`data/link2_certificates_74.json` (REV_SQ's `rq_closed_74_certificates.json`), `data/link3_certificates_54.json`
(REV_SQ's `rq_half_closed_54_certificates.json`), `data/link4_certificates_26.json` (LAST26's
`l26_certificates_26.json`), all copied byte for byte, and `data/ranks_transcript.txt` (PARI/GP 2.19.1 through
cypari2; `--pari` recomputes it and compares).

**Prior art.** U. Schwarz, github uwe-schwarz/magic-squares-of-squares, commit d35c18fd (August 2026),
`research/prime-support/three-block-squarefree.md`: the same statement with a written argument for it (AI-generated, unrefereed);
C. D. Long, github long-mathematics/magic-square-of-squares, commit 1699c2ee (December 2026),
`notes/rational-points.md`: a stronger proposed statement (four primes for a squarefree centre root; unrefereed). No
novelty is claimed; section 8 of the note says what is theirs. Search record: `docs/NOVELTY.md`.

**Reviews** (separate AI reviews, not peer review): [review_rev_pat.md](../../../reviews/review_rev_pat.md) (the
reduction and link 1), [review_rev_sq.md](../../../reviews/review_rev_sq.md) (link 2, and the lead for link 3),
[review_rev_half.md](../../../reviews/review_rev_half.md) (link 3), [review_rev_l26.md](../../../reviews/review_rev_l26.md)
(link 4); their main programs are in `reviews/checks/rev_pat/`, `rev_sq/`, `rev_half/`, `rev_l26/`. The folder as
packaged: [review_rev3.md](../../../reviews/review_rev3.md) (an independent re-implementation of every test from the
note alone; no finding graded fatal; its findings are applied, section 10 of the note), programs in `reviews/checks/rev3/`.
