> Integrator's note (I16a, run 16): `PRIOR_ART_TABLE.md` and its two scripts in `experiments/referee_z44/`; the clones in `/home/claude/untrusted/z44/` are not committed. Paths under `/home/claude/conductor/` are the reviewer's working copies. Written by an AI model, not read by a person.

Written by an AI model (z44), not read by a person.

# z44 report: prior-art search (round 12, round 17, run 15 Lean)

Started: Sun Nov 29 01:35:50 UTC 2026

## Log
- 01:36 read BRIEF_COMMON16.md and brief_z44.md; read SEVEN_CYCLO.md.
- 01:36 read LOCAL_LAW.md, NOTES_L6.md, ROUND12 notes, FIXED_COFACTOR.md (Theorem HC), review_z35.md, Lean headers
  (FewSplitPrimes, NineTwoPrimes*, NineTwoPrimesFinal).
- 01:37 cloned github.com/uwe-schwarz/magic-squares-of-squares into /home/claude/untrusted/z44/us: HEAD = main =
  d35c18fd28ed6606e3d0c26c833c2fc2f8c73491 (2026-08-27 11:03 UTC), 29 commits: **no commit since d35c18f**
  (`git ls-remote` 01:37 UTC: refs/heads/main = d35c18f). One other ref: refs/pull/1/head = 8da8c49 (2026-08-23,
  prime-power-rigidity package; already squash-merged as 34fbe79). Nothing run.
- 01:37–01:39 read block-balance.md §§1–11, hourglass-sunit.md §§5–7, two-block-exponent-one.md §§1, 9, 10 (part),
  three-block-p2qr.md §§8–9, coupled-curves.md §1, dominant-identity-scan.md, literature-audit.md, paper line 344.
  Findings (details in PRIOR_ART_TABLE.md):
  * block-balance.md §9 eq. (23) `G_0 − π^{4h}U_0 = n_0 π̄^{4|j|}`, `n_0 ∈ ℤ∖{0}` is the identity of Theorem HC
    Step B (iii) (`H′ = σ^{4h}U_0 + ε₃W₃`, prim `H′ = ±σ̄^{4n}`); FC §6 and review z37 said Step B (iii) was not found.
    Its use to read off `l` for a fixed cofactor is not there.
  * three-block-p2qr.md §9 ("Factoring the axis expressions", 20 Aug 2026) has instances of 7C-A: `b²` divides one of
    `X, Y, X−Y, X+Y` (levels 2–8), and at level 6 the factor lists `(x−y)(x+y)(x²−4xy+y²)(x²+4xy+y²)`,
    `2xy(x²−3y²)(3x²−y²)` with "a centre prime cannot meet two of these factors" (`b² < 3c`); the paper (line 344)
    calls it "divisibility by one cyclotomic factor". Nine squares, `p²qr`. No general statement for all `n`.
  * coupled-curves.md §1 (23 Aug 2026): slope coordinates `ρ = (1+it)/(1−it)`, pattern equations independent of the
    primes, `t₃` eliminated by a resultant (curves, nine squares `p²qr`): the method of 7C-P in a one-dimensional
    setting; the pinched zero-dimensional system with cofactor norm equations is not there.
- 01:40–01:48 web: arXiv 2609.09351 (Auel–Singer, Sep 2026; geometry, no local solubility; already cited), 2604.09753
  (prime magic squares, irrelevant). Cloned Kepler71 (d18639c, 26 Sep 2026): **local 2-adic/5-adic criteria for the
  G1 three-form system** (12 Sep 2026) with the same congruences as LL-2 / the LL-T "5 ‖ m²+n²" row (different
  system: centre form, trivial ℚ-classes). GitHub search (gh, 29 Nov 01:45): new repos cloned into untrusted/z44:
  Kantharr/MagicSquareOfSquaresResearch (**Lean, 26 Nov 2026: centre not a prime power; centre has two distinct
  primes; three-pair (seven-square) shape not a prime power; formal-conjectures statement copied verbatim**),
  ksamiein-eng/magic-squares-agents (two-prime normal form + resultant certificates, nine squares, k+ℓ ≤ 7/10,
  Oct 2026), Igkerdouki/magic-square-congrua (**seven squares: D(p²q) sum-free claimed, 6 Sep 2026**),
  aconsciousfractal (Babanskyy; transversal-difference supports, not centre), thearchitector/msos (28 Sep 2026,
  three-block nine-square restrictions, e.g. c ≠ 5·13^f p^k), rheard (Lean, rank ≥ 2; already cited).
- 01:49–01:53 formal-conjectures cloned (HEAD 7efc6d1, 28 Nov 23:01 UTC): only the open statement; issues/PRs via
  REST search: #8128 (drew2apps PR, 21 Nov), #8127, #8274 (Brunori, no comments). Lean Zulip/Mathlib: nothing.
  arXiv since 1 Nov: nothing relevant (search pages robots-disallowed; web search + math.NT new listing).
  MagicNumbers: nothing after 4 Oct. multimagie: not reachable. PRIOR_ART_TABLE.md §§2–4 written.
- 01:53–01:56 refined rows: Kepler71 EVEN_N_2ADIC §3 Theorems 2–3 (2-adic criterion for the five-cell G1 system,
  witnesses t ≡ ±1 mod 8, disc-refinement algorithm with "v₂ ≤ k−3 decides") — same congruence, witness set and
  method as LL-2 for a different system; own check `z44/check_mod16.py` (0 mismatches on 39,895 coprime pairs ≤ 256:
  Kepler71's 2-adic set = the set where LL-T at 2 allows a tuple). Igkerdouki method note (prime-free per-relation
  curves). GitHub server timestamps recorded (PRIOR_ART_TABLE §5), incl. uwe-schwarz created 20 Aug 2026 07:42 UTC.
  Rome–Yamagishi (arXiv 2406.09364, fetch tool): no 3×3 local-solubility statement. Voronsbekher record: still v1.
- 01:57 multimagie (also via web.archive.org: blocked), UnsolvedMath NT-036 (not found), Wikipedia (nothing new),
  Bremner 1999 PDF (not reachable) — recorded as not reachable / nothing new.

## Item 1 in detail: Theorem HC (rounds 10–11) against US block-balance.md §§5–9, seven-square case

US clone HEAD d35c18f (unchanged since 27 Aug 2026; nothing added). US's §§5–9 are written for nine squares, but
§§5–7 and §9 (14)–(17), (23) use only three offsets in one {1,1,1} relation; for the edge exception `c = a + b` with
`U = F_a + F_b` that relation *is* the seven-square relation. Line by line (ours → US):

| HC item (FIXED_COFACTOR.md) | US block-balance.md | same / differs |
|---|---|---|
| §1 lines `x = 2uv`, `G = u + iv`, `N(G) = e²`, `x = Im G²` | §1 | same |
| §1 reduction to primes ≡ 1 (4) by dividing out 2 and `r ≡ 3 (4)` | §2 (primitive ⇒ all primes ≡ 1 (4)) | same content (US assumes primitivity) |
| §1 `G = unit·w·σ^{l+n}σ̄^{l−n}`, `x(W,n) = ±q^{2(l−n)} Im(Wσ^{4n})` | §3 eq. (1)–(2) | same |
| Lemma 1 (valuation; least valuation twice) | §3, §4 (nine squares: ≥ 3 units); hourglass-sunit §2 (seven) | same |
| Lemma 2 (three equal moduli in ℚ(i) do not sum to 0) | §6 (cube roots of unity) | same |
| Lemma 3 (direction: `Xg ∈ ℚ`, primitive ⇒ `g = ±X̄`) | §7 eq. (5) and after (8): `H = π̄^{4k}n`, `n ∈ ℤ` | same conclusion, different wording |
| Step 0 (centre root `M`, `l = 0`) | — (center-relation-scan.md scans all `e ≤ 5·10⁸`) | not in block-balance |
| Step A: `σ^{4l}H ∈ ℤ`, `N(prim H) = q^{4l}` | §5 (3)–(4), §7 (5)–(9) | same identity; US uses it for `p^{2k} < 3M²` and, dominant, `H = ±π̄^{4k}`; US's dominant-identity-scan tests `N(H) = q⁴` (quotient 1) for `M ≤ 10⁶` |
| Step B (i) `σ̄^{2h} | κ` | §9 (15)–(17) | same |
| Step B (ii) one factor `w₁ ± uw₂`, `q² | N(f) ≤ 4M²`; Remark: `q^{2h} < √2 M` | §9 after (17), (18)–(19) | same (z37 found it); US's (18) uses the fourth offset, its linear-factor step does not |
| **Step B (iii)** `H′ = κω^{2h} + ε₃W₃`, `prim H′ = ±σ̄^{4(l−h)}` | **§9 (23)** `G₀ − π^{4h}U₀ = n₀π̄^{4|j|}`, `n₀ ∈ ℤ∖{0}` | **same identity** (FC §6 and z37 said "not found"); US has `k` fixed and does not read `l` off `N(prim H′)` |
| (a)–(c): finiteness, procedure for fixed `M`, (HC1) `M ≤ 10⁷`, (HC2) `p^k ≤ 10⁹` | — | not found |
| — | §9 (24)–(36): small-factor normal form, `v_p(ν) = 4h` for corner exceptions, `(n/p) = (3ν/p)`, content `δ` | beyond HC (nine squares) |

Seven-square specific in US: hourglass-sunit.md §2 (denominator lemma, support skeleton `gAB, gAC, gBC`), §3 (S-unit
form), §4 (orientation frustration), §5 (two blocks, indices in `{0, ±k} × {0, ±l}`: no 111 relation). The general
seven-square two-prime case is not in US.

## Findings that change existing text (for N1 / the integrator; no edits made)

1. `hourglass_fixed_cofactor/FIXED_COFACTOR.md` §6 (and review z37's verdict): "Not found …: Step B (iii) (`H′`, and
   `l` read off `N(prim H′)`)" → suggested: "Step B (iii)'s identity is eq. (23) of `block-balance.md` §9
   (`G₀ − π^{4h}U₀ = n₀π̄^{4|j|}`, `n₀ ∈ ℤ`), there for a given exponent; reading `l` off `N(prim H′)` and the use of
   Steps A and B as a finite procedure for a fixed cofactor were not found (review z44)."
2. "The two-prime case for seven squares is open in every source read" (BRIEF, LEDGER, README) → add: "apart from
   small exponents: github.com/Igkerdouki/magic-square-congrua (public 7 Sep 2026; computer-assisted, unaudited)
   claims no seven-square configuration with centre root `p²q` (all primes), and `p³q`, `p²q²` partially (12 and 78
   relations open) (review z44)."
3. Lemma R1 in Lean (`FewSplitPrimes.lean`, LEDGER line on R1, README): add "An earlier Lean 4 proof of the
   prime-power case, for nine squares and for the seven-square ('three-pair') shape, stated against the
   formal-conjectures statement, is in github.com/Kantharr/MagicSquareOfSquaresResearch (`lean/MagicSquares/
   PrimePower.lean`, `ThreePair.lean`; pushed by 26 Nov 2026; not built here). R1's hypothesis (at most one prime
   ≡ 1 (4), no primitivity or distinctness) and conclusion are stronger; Kantharr's shape also covers the two
   211 three-pair shapes, which R1 does not (review z44)." The three-prime Lean
   statement (`centre_three_split`) was not found in Lean anywhere.
4. 7C-A (SEVEN_CYCLO §8 "no occurrence of 'cyclotomic'"): US `three-block-p2qr.md` §9 and the paper (line 344,
   "divisibility by one cyclotomic factor") have the method for levels ≤ 8 (nine squares, `p²qr`), including the
   level-6 factor list of SEVEN_CYCLO §2's example; the general statement for all `n` was not found.
5. 7C-P and 7C-T: nine-square counterparts in Samieinejad–Wolinski (github.com/ksamiein-eng/magic-squares-agents,
   paper dated 5 Oct 2026, public 22 Oct 2026): `lem:twoform` (two corners, one deficient line per prime) and an
   exact resultant elimination in prime-free slope coordinates for `k + ℓ ≤ 7` (≤ 10 in their v3). US
   `coupled-curves.md` §1 (23 Aug 2026) has the slope coordinates and resultant elimination for curves. The pinched
   cofactor system for seven squares was not found.
6. LL-2/LL-5 (LOCAL_LAW §9 "Zenodo, GitHub … not searched"): Kepler71 (public by 26 Sep 2026) has the 2-adic
   criterion "even parameter divisible by 4 / both odd with `m ≡ ±n (8)`", the witnesses `t ≡ ±1 (mod 8)` and the
   same disc-refinement procedure, and "`p ≡ 5 (8)` with odd valuation in `m² + n²` ⇒ no `ℚ_p` point", for the
   trivial-class system with the centre form (`RESULTS_FOR_CLAUDE_2026-09-12_G1.md` §4; `EVEN_N_2ADIC_2026-09-12.md`
   §3). LL-2/LL-5 for τ^± (Gaussian classes, no centre) were not found.
7. L6/Proposition N: Kepler71 `bridge/qc40/MIXED_GENUS2_BRIDGE_2026-09-12.md` §1 proves that near a rational point
   with all forms non-zero squares every finite set of local conditions leaves infinite progressions — the principle
   behind Proposition N (REFERENCES cites that file only for its §§2–3). The sieve result itself was not found.

## Not done

- Voronsbekher's PDF (proxy 403), multimagie.com (not reachable), arXiv search/API pages (robots-disallowed;
  covered by web search and the math.NT new listing only), Bremner 1999/2001 PDFs (not reachable; read in earlier
  runs per CHANGES.md), MathSciNet/zbMATH (not available).
- Kantharr's Lean was read, not built; Igkerdouki's, Kepler71's and Samieinejad–Wolinski's proofs were read in
  part (statements and the sections cited), not checked. Nothing from any clone was run. No author contacted.
- 01:59 7C-A: the ℚ-version of 7C-A (b) is classical Lucas-sequence theory — `Xⁿ − Yⁿ = ∏ Φ_d(X,Y)` and a prime
  `q ∤ n` divides `Φ_d(π, π̄)` for at most one `d | n` (Lucas 1878, Carmichael 1913, from snippets; Stewart's Lemma 1,
  arXiv:1008.1274, via fetch tool). Table row updated: only the ℚ(i) refinement and the seven-square use remain
  "not found". Finding 4 above should read accordingly.
- 02:00 GitHub code search (REST): `"magic square" language:Lean` (133 hits; only formal-conjectures relevant),
  `exists_magic_square_squares` (45; benchmarks, Left-to-Solve material: a Lean reduction to Bremner's rational
  locus; an AI job report of 28 Nov 2026 on a nine-square p²qr class with an 11-adic obstruction). Nothing on this
  brief's claims. Added to §4.

## Final

Written 02:01 UTC 29 Nov 2026 (`date -u`). Bottom line: three corrections and one new
earlier Lean source; nothing in the brief's claims is "not found" without qualification except LL-2/LL-5 for τ^±
(as stated), the L6 sieve result, the 7C pinched cofactor system, the ℚ(i) refinement of 7C-A, the three-prime Lean
statement and the `p²q⁴, p⁴q², p³q³` corollary.

1. uwe-schwarz: unchanged since d35c18f. Theorem HC Step B (iii)'s identity is block-balance.md §9 eq. (23) (FC §6
   and z37 said "not found"); Steps A, B (i)–(ii) were already known there.
2. 7C-A over ℚ is classical Lucas-sequence theory (Lucas, Carmichael 1913; Stewart's lemma); US three-block-p2qr.md §9
   has small-level instances. 7C-P/7C-T have nine-square counterparts (Samieinejad–Wolinski, Oct 2026: normal form,
   prime-free resultant certificates; US coupled-curves.md).
3. Seven squares: Igkerdouki (public 7 Sep 2026, unaudited) claims centre root `p²q` impossible for all primes,
   `p³q`, `p²q²` partly — "open in every source read" needs that qualifier.
4. Local laws: Kepler71 (Sep 2026) has the same 2-adic congruence, witnesses `t ≡ ±1 (8)` and decision procedure,
   and the `p ≡ 5 (8)` emptiness, for the trivial-class system with the centre form; and the principle behind
   Proposition N (MIXED_GENUS2_BRIDGE §1).
5. Lean: Kantharr (pushed by 26 Nov 2026 20:33 UTC, not built here) kernel-checks prime-power centres for nine
   squares and three-pair shapes, about 43 hours before c5a93de; R1's hypothesis and conclusion are stronger.
   No Lean source for three primes ≡ 1 (4).

Files: `/home/claude/conductor/z44/PRIOR_ART_TABLE.md` (§§1–5), `z44/check_mod16.py`, `z44/check_forms.py`; clones
in `/home/claude/untrusted/z44/`. Nothing pushed, posted or run from third-party material; no author contacted.
