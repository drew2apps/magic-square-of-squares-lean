> Integrator's note (I16a, run 16): scripts and outputs in `experiments/referee_z42/` (`scratch/`, a copy of the tree, is not committed); the three summary files it proposed are in `experiments/l6-els-sieve/data/` (committed by round 18). Paths under `/home/claude/conductor/` are the reviewer's working copies. Written by an AI model, not read by a person.

# z42 report

Written by an AI model (z42), not read by a person.

Start: Sun Nov 29 01:35:50 UTC 2026

Task: hostile review of `int16/experiments/research-pairing/local_law_2_5/` (LL-2, LL-5, LL-S, LL-T, LL-U) and the
round-17 L6 bundle (`l6-els-sieve/l6_law_check.py`, `NOTES_L6.md`, untrusted `runs/l6/ext3e7/`).

## Log

- 01:36 read briefs; starting.
- [01:3x-01:5x] read LOCAL_LAW.md, NOTES.md, tuple_descent.py (Local), exact_local.py, NOTES_L6.md, l6_law_check.py,
  the untrusted ext3e7 outputs and NOTE_FOR_CONDUCTOR_R17.md. Repository forms (tuple_descent.magic) match
  LOCAL_LAW §1: γ0 = mv + inu, γ8 = nv − imu, γL = (m+n)(u−v) + i(m−n)(u+v), γU = (m−n)(u−v) + i(m+n)(u+v).
  l6_law_check.py sha256 e74db64b… = the note's hash. Exact-stage counts from exact_*.txt: 127+43+47+51+49+48 = 365
  survivors; good-left 84+30+28+38+33+29 = 242; bad: 2: 67+25+23+32+24+25 = 196, 5: 16+5+5+6+8+4 = 44, 13: 1
  (parts 0-2), 17: 1 (part 6); 196+44+1+1 = 242. Both tuples identical lines.
- [01:3x-01:5x] hand proof of LL-2 read line by line: every step re-derived (see Part A1 below). Hand proof of LL-5 cases
  A, B, C, D1 re-derived; D2 sketched case being completed. Writing own local test (z42/z42_local.py).
- [01:3x-01:5x] own code `z42/z42_local.py` (definitions only from tuple_descent docstring + LOCAL_LAW §1; no ll_lib, no
  repository code), `z42_enum2.py` (2-adic: all primitive (m,n) and (u,v) mod 16; mod 32, 64 projective) and
  `z42_enum_odd.py`/`z42_run_odd.py` (numpy; p = 3, 5, 7). Results (`z42_enum2.txt`, `z42_run_odd.txt`, 33 s total):
  - p = 2, N = 4: 192 of 192 primitive (m0,n0) mod 16 decided for all 256 label tuples; τ⁺, τ⁻ pass iff 4 | m0
    (0 mismatches); tables a function of (m:n) mod 8 and equal to LOCAL_LAW §6 (×3 orbits); same at N = 5, 6.
    Facts used checked: unit squares mod π⁵ = {±1}; Hensel stability mod 2^j, j = 3..7 (0 disagreements);
    cls2 vs all squares mod 2⁷: 79,600 (z, d), 0 disagreements.
  - p = 5, N = 5: 3,750 of 3,750 classes decided (0 undecided); τ^± pass iff 25 | m²+n² (0 mismatches; 250 pass);
    table a function of (m:n) mod 25, equal to §6. Reduced discs + unit closure = full (u,v) enumeration at N = 2, 3
    (all classes, all 256 tuples). τ-undecided classes at N = 1..4: 2, 2, 4, 20 (as LOCAL_LAW §5).
  - p = 3, N = 1..4: (1,1,1,1) only, everywhere. p = 7, N = 2, 3: all decided, tables as §6; τ^± iff 7 | m²−n².
- [01:3x-01:5x] LL-5 witnesses (`z42_witness5.py`, 2 s): all six families of case D, incl. the two ratio-dependent ones and
  z42's completion of the sketched D2 case (v = 25v', v' ≡ w/(2n) + 50 mod 125), hold on all 39,684 coprime ratios
  1 ≤ m ≤ 700, |n| ≤ 700, 25 | m²+n² (7,942 in the sketched case); an alternative completion also 3,971/3,971.
  Identities of LL-S, the m↔n swap, D3, D2 (P, Q) by sympy: all hold (`z42_identities.txt`).
- [01:3x-01:5x] Part B: `l6_law_check.py` rerun on ext3e7/part_*.txt: byte-identical to law_check.txt, exit 0, 1 s. On the
  r16 m ≤ 10⁷ parts (/home/claude/untrusted/r16cp2/runs/l6/sieve_part_{0,1}.txt): identical to law_check_1e7.txt.
  Own test (`z42_partB.py`, 10 s): 365 S lines, distinct, coprime, 10⁷ < m ≤ 3·10⁷, n < m; SUMMARY totals = NOTES
  (points 2,043,847,965,563; skipped 681,252,370,366; noncoprime 20,005,150; survivors 365). Own test at 2 and 5 =
  rule on 365/365 pairs, both tuples (pass at 2: 70, at 5: 16, both: 3). The 3 pairs passing both:
  (18635716, 15544663) part 1, own first failure 13; (25608892, 2173569) part 6, own first failure 17;
  (25928836, 19551823) part 7, own first failure 29. Repository l6_exact.py on these 3 (32 s): good prime 1613
  kills one, bad 13 and 17 the other two — matches exact_012/exact_6/exact_7 and own test.
- [01:3x-01:5x] 1e7 parts and s20k: own test = rule on 47/47 and 910/910 (pass at 2: 6 and 165; at 5: 3 and 60). CI line
  `l6_sieve t113 20000 0 1 3 | l6_law_check.py` run: tables <1 s, gcc <1 s, sieve <1 s, law check 1 s, 910 pairs,
  0 differ, exit 0. ll_enum/crosscheck/witness/general/octic rerun from the root and from their folder: byte-identical,
  0.5 + 2.4 + 0.1 + 4.6 + 2.9 s; each prints "# matches" only if its checks pass. int16 working tree untouched
  (git status clean after every run; all runs with -B).
- [01:3x-01:5x] first-good-prime list of ext3e7 recounted: 28 distinct primes (5 named + 23), 123 total, max 3089 ✓.
  Own scripts made portable (sys.path from __file__, timings to stderr) and rerun: outputs deterministic.

(Log times above: the work from start to here took 01:36-01:56 UTC; the earlier entries carried guessed times, replaced.)

## Part A: verdicts (restated with every hypothesis)

Definition used throughout (tuple_descent docstring, LOCAL_LAW §1): forms γ0 = mv + inu, γ8 = nv − imu,
γL = (m+n)(u−v) + i(m−n)(u+v), γU = (m−n)(u−v) + i(m+n)(u+v); a tuple (d0, d8, dL, dU) of nonzero rationals *passes
at p for (m : n)* iff some primitive (u, v) ∈ ℤ_p² makes each d_j·γ_j(u, v) a nonzero square of ℚ_p ⊗ ℚ(i).

| claim (restated) | verdict | evidence |
|---|---|---|
| LL-A2: z = 2^b(x+iy), x, y ∈ ℤ_2 not both even. (i) x, y odd, or one odd and the other ≡ 2 (4) ⇒ z not rational·square; (ii) o odd, e ≡ 0 (4) ⇒ z ~ 2^{b+ε}[o][1+e]; (iii) z mod 2^{b+3} decides | holds | re-derived line by line; own brute force: Hensel stability mod 2^j (j = 3..7), 79,600 (z, d) against all squares mod 2⁷ |
| LL-A5 (odd p: valuation < k decides; p ≡ 3 (4): rational·square iff norm of unit part is a square mod p) | holds | standard; own code tests squares of F_{p²} directly (no norm criterion) and agrees |
| LL-S: for every prime p and coprime m, n, (d0,d8,dL,dU) passes iff (d0,d8,2dU,2dL) passes; so τ⁺ passes iff τ⁻ passes; m↔n exchanges d0, d8 | holds | the 4 + 4 identities by sympy (`z42_identities.txt`); own enumerations: τ⁺, τ⁻ same status on every class at 2, 3, 5, 7; 266/266 sampled (prime, ratio) cases at 11..37 |
| **LL-2**: m, n coprime integers (any sign); τ ~ (2,1,1,1) or (2,1,2,2) in ℚ_2(i)*/□ (τ⁺, τ⁻): τ passes at 2 iff 4 ∣ m; for 4 ∣ m every primitive (u,v) with u ≡ v (8) (resp. u ≡ −v) is a witness | **holds** (tier C proof complete; tier D enumeration) | hand proof read line by line, every step re-derived (cases m, n odd; m even; converse with 8 ∣ m and m ≡ 4 (8)); own enumeration of all 192 primitive (m0, n0) mod 16 against all 192 primitive (u, v) mod 16 (no projective reduction, no unit closure): every class decided for all 256 rational label tuples, τ^± pass iff 4 ∣ m0; the same at levels 5 and 6 |
| precision at 2 | holds | g_j bilinear with ℤ[i] coefficients ⇒ (m,n), (u,v) mod 2^N give g_j mod 2^N = π^{2N}; z = π^w·e decided when w + 5 ≤ 2N because 1 + π⁵ℤ_2[i] ⊂ squares (Hensel on X² + X − πβ); unit squares mod π⁵ = {±1} (computed). At N = 4 every class is decided, so the mod-16 enumeration is a proof for every coprime (m, n) |
| **LL-5**: m, n coprime; τ 5-adic units with (χ(d0),χ(d8),χ(dL),χ(dU)) = ±(−,+,+,−) (τ⁺, τ⁻): τ passes at 5 iff 25 ∣ m² + n² | **holds with a gap in the hand proof, closed by the replacement text below**; the enumeration is complete | cases A, B, C, D1 (incl. both c = 2 subcases), D2 (c = 1, c ≥ 3, c = 2 with χ(w) = −χ(n)), D3 (symmetry) re-derived; the sketched case D2, c = 2, χ(w) = χ(n) completed (below). Own enumeration of P¹(ℤ/5⁵): 3,750/3,750 classes decided for all 256 label tuples, τ^± pass on exactly the 250 classes with 25 ∣ m² + n²; reduced discs + unit closure = full (u, v) enumeration at levels 2, 3. Witnesses of all six D families: 39,684/39,684 ratios (m ≤ 700, \|n\| ≤ 700), 7,942 in the completed case |
| precision at 5 near the bad locus | holds | P¹(ℤ/5⁵) partitions P¹(ℤ_5), including ±ι and the classes with c = v_5(m² + n²) ≥ 5; "pass" for a class needs one disc on which all 8 components have valuation < 5 (uniform in c: the c ≥ 3 witnesses (−49,1), (1,25) give valuations 0 and 2); "fail" needs every disc dead. 0 undecided at level 5, so no class near the bad locus is left; τ-undecided at levels 1..4: 2, 2, 4, 20 (as §5) |
| LL-3 (pass at 3 at every ratio), LL-7 (pass at 7 iff 7 ∣ m² − n²) | hold (tier D, enumeration) | own: p = 3 levels 1..4, p = 7 levels 2, 3, every class decided |
| LL-T (allowed set a function of (m:n) mod 8, 1, 25, 7 at 2, 3, 5, 7; the §6 tables) | holds (tier D) | own full enumerations (not a sample): tables equal to §6 at all four primes, incl. "no odd valuation at 5" and "12 of 24 classes mod 16 empty"; the H2 remark checked against THEOREM_E_LEAN_READY (H2: 4 ∣ mn or m, n odd, m ≡ ±n (8)) |
| LL-U | conjecture, worded as one in LOCAL_LAW §0, §6, §10, NOTES.md, ROUND12_NOTES | wording nit below |
| §1 "By Theorem LL-T the depth-4 search at 2 is already exact, so the repository's set at 2 is exact as well" | holds with gaps | non sequitur: LL-T is about ll_lib's class search, not tuple_descent.Local(·, 2, 12) on an integer ratio; equality is tested (840 ratios; with L6 also 1,322 pairs for τ^±), not proved |
| §0/§7 weak form: τ^± pass at 2, 3, 5, 7 iff 4 ∣ m, 25 ∣ m²+n², 7 ∣ m²−n²; density 1/6·1·1/15·1/4 = 1/360 (1/90 of admissible) | holds; no conflict with Proposition N | Prop N's class (4,3) mod 2³5³7² has m/n ≡ 4 (8), 18 (25), −1 (7): inside the set; Prop N (b) gives infinitely many ratios there. "sharpens the modulus" is loose (the exact set is a union of classes mod 700 containing Prop N's class), not wrong |

### Replacement text

1. LOCAL_LAW.md §4, D2, replace from "If `c = 2`, `χ(w) = χ(n)`: `v = 25v'` …" to "… as in D1." by:
   "If `c = 2` and `χ(w) = χ(n)`: `(u, v) = (1, 25v′)` with `v′ ≡ w/(2n) + 50 (mod 125)`. Here
   `(1 − ι)/(1 + ι) = −ι`, so `P = 25(w − 2nv′ + 25ιwv′)` and `Q = 25(w + 2nv′ − 25ιwv′)`. Write
   `v′ = w/(2n) + 50 + 125k`: then `w − 2nv′ = −25(4n + 10nk)` and `25ιwv′ = 25(ιw²/(2n) + 5(…))`, so
   `P = 5⁴(−4n + ιw²/(2n) + 5(…))`. As `χ(w) = χ(n)`, `w ≡ ±n` and `w² ≡ n² (mod 5)`; `η = −1` means `ι ≡ 2 (mod 5)`;
   so `−4n + ιw²/(2n) ≡ −4n + 3ιn ≡ 2n (mod 5)` and `χ*(P) = χ(2n) = −χ(n)`. And `Q = 25(2w + 5(…))`,
   `χ*(Q) = χ(2w) = −χ(n)`. Valuations 4 and 2 are even, both characters are `−χ(nu)` (`u = 1`): a witness. The term
   `25ιwv′` (order `5^{c+2}`) is not negligible: it supplies the summand `ιw²/(2n)` of the leading digit of `P/5⁴`;
   without it the character would be `χ(−4n) = χ(n)`, the wrong one. (Checked on 7,942 ratios, review z42.)"
   Then §4 "Depends on" paragraph: delete "The last existence case of D2 … is written less explicitly than the
   others; it is covered by" and write "Second, independent proof:"; §10 first bullet: "The hand proof of LL-5 is
   complete since review z42 (the case D2, c = 2, χ(w) = χ(n) written out there)". NOTES.md "Proved" bullet and
   "Failed, corrected" bullet, and ROUND12_NOTES line 49: replace "(hand proof with one existence case only sketched;"
   by "(hand proof, completed in its last existence case by review z42;".
2. LOCAL_LAW.md §1 last bullet, replace "By Theorem LL-T the depth-4 search at 2 is already exact, so the
   repository's set at 2 is exact as well (840 of 840 ratios equal, §8)." by "The depth-4 search of `ll_lib` at 2 is
   exact (Theorem LL-T). That the repository's depth-12 test equals the exact set is tested, not proved: 840 of 840
   ratios (§8) and, for `τ^±`, the 1,322 L6 survivor pairs (review z42)."
3. LOCAL_LAW.md §6 Conjecture LL-U heading: "(tested as above; for `p = 3, 5, 7` it is Theorem LL-T)" and move
   "at 2 it depends on `(m : n)` modulo 8" out of the conjecture into a sentence "At 2 the analogue is Theorem LL-T
   (modulo 8)."
4. §0 weak form: "This sharpens the modulus `2³·5³·7²` of Proposition N to `2²·5²·7`" → "At 2, 5 and 7 the exact
   passing set is a union of classes modulo `2²·5²·7` and contains Proposition N's class modulo `2³·5³·7²`".

## Part B: verdicts (L6 round 17)

| claim | verdict | evidence (own) |
|---|---|---|
| `l6_law_check.py` (sha256 e74db64b…, = the note's) tests both tuples, both primes, exactly the rule (2: `m % 4 == 0`; 5: `(m²+n²) % 25 == 0`, equivalent to m/n ≡ 7, 18 mod 25 for coprime pairs), with `tuple_descent.magic(m, n)` in the sieve's orientation (m the larger), against `exact_local.allowed_at` (at 2 the depth-12 superset test) | holds, two caveats | (a) exits 0 on an empty input (0 pairs): a CI line must pin the pair count; (b) docstring "the rule is sampled, not proved" is now out of date |
| rerun on ext3e7/part_*.txt = `law_check.txt` | holds | byte-identical, exit 0, 1 s; also r16's m ≤ 10⁷ parts = `law_check_1e7.txt`; s20k (113 table, H = 20,000): 910 pairs, 0 differ, 2 s |
| own recheck of the exclusions at 2 and 5 | holds | z42's test at 2 and 5 = rule on all 365 pairs (730 cases each), and on 47 and 910 (stronger than the sample of 10 asked for); counts 70 pass at 2, 16 at 5, 3 at both |
| exclusions at 13 and 17 | hold | the 3 pairs passing 2 and 5: (18635716, 15544663) [part 1]: own test fails at 13 (passes 3, 7, 11); (25608892, 2173569) [part 6]: own fails at 17 (passes 3, 7, 13); (25928836, 19551823) [part 7]: own fails at 29; repository `l6_exact.py` on these 3 (33-42 s): good prime 1613 kills the third, bad 13 and 17 the others — matches exact_012/6/7 |
| 365 → 365 → 242 → 0 | holds | S lines 44+35+48+43+47+51+49+48 = 365, distinct, coprime, 10⁷ < m ≤ 3·10⁷, n < m; SUMMARY totals = NOTES; exact files: 365 → 242; 196 + 44 + 1 + 1 = 242; 28 first good primes (5 named + 23, max 3089), 123 total; both tuples identical lines |
| NOTES_L6 "51,505 core-seconds" | nit | times.txt is wall time per part on 4 shared cores: say "51,505 s summed over the 8 parts (wall time)" |
| NOTES_L6 "about 640,000 core-seconds (90 times the m ≤ 10⁷ run)" | nit (inconsistent) | area ratio (10¹⁶ − 9·10¹⁴)/10¹⁴ = 91; 91 × 6,458 s ≈ 588,000 s (and 8 × 6,458 ≈ 51,505 confirms the scaling): say "about 590,000 s (91 times the m ≤ 10⁷ run, by area)" |
| repository depth-12 test at 2 = exact set | tested, not proved | own `z42_depth12.py`: 412 ratios incl. 2-adic valuations of m, n, m ± n up to 30: equal on 412 |

### CI lines (judged; times on this machine, 2 shared cores)

- NOTES_L6 block, `l6_tables … 1153 --check 300` and `l6_tables … 113` + `l6_brute 2500`: already in ci.yml run-15
  block (lines 938-942). Self-contained.
- NOTES_L6 block, `"$T/l6_sieve" "$T/t113" 20000 0 1 3 > "$T/s20k" && … l6_law_check.py "$T/s20k"`: **broken as
  written in NOTES_L6** (the gcc step is only a comment there, so `$T/l6_sieve` does not exist); the note's version
  (explicit gcc line) is right. Self-contained, 2 s. Exit 0 on 0 pairs: pin counts.
- `l6_exact.py … runs/l6/sieve_part_0.txt runs/l6/sieve_part_1.txt # about 14 min`: needs uncommitted runs/, has no
  `-B` (writes `__pycache__` into the tree, against review z36's rule) and no comparison: not a CI line; REPRODUCE only,
  as `python3 -I -B … | cmp - runs/l6/exact_1e7.txt`.
- `l6_law_check.py runs/l6/ext3e7/part_*.txt | cmp - runs/l6/ext3e7/law_check.txt`: needs uncommitted runs/ (and the
  exact basenames part_0..7.txt, which the output's header prints). Self-contained if a summary is committed (below).
- note's `l6_exact.py … part_3.txt | cmp - exact_3.txt` (15 min, runs/): REPRODUCE only.
- **Proposal: commit three small files** to `experiments/l6-els-sieve/` (built and tested in a scratch copy,
  `z42/scratch/`): `survivors_3e7.txt` (a header line + the 365 S lines + 8 SUMMARY lines of ext3e7/part_0..7, 374
  lines, 8,645 bytes), `survivors_1e7.txt` (47 S + 2 SUMMARY, 1,326 bytes), `pass25_3e7.txt` (the 3 pairs passing 2
  and 5), with outputs `law_check_3e7.txt`, `law_check_1e7.txt`, `exact_pass25_3e7.txt`. Then (run-15 block helpers
  `d`, `ok`, `neg`, `$T15` from line 940), all run and passing in the scratch copy:
```
d $L6 law_check_3e7.txt -I -B l6_law_check.py survivors_3e7.txt          # 1 s: 365 pairs, 0 differ
d $L6 law_check_1e7.txt -I -B l6_law_check.py survivors_1e7.txt          # 1 s: 47 pairs, 0 differ
d $L6 exact_pass25_3e7.txt -I -B l6_exact.py '2,1,1,7;2,1,14,2' pass25_3e7.txt   # 33-42 s: good prime 1613; bad primes 13, 17
"$T15/l6_sieve" "$T15/t113" 20000 0 1 3 > "$T15/s20k"; test "$(grep -c '^S ' "$T15/s20k")" = 910
ok -I -B $L6/l6_law_check.py "$T15/s20k"; grep -q 'differ: 0$' "$T15/ok.out"; grep -q 'passing 330, failing 1490' "$T15/ok.out"   # 2 s
LL=experiments/research-pairing/local_law_2_5
for s in ll_enum ll_crosscheck ll_witness ll_general ll_octic; do d $LL $s.txt -I -B $s.py; done   # 11-16 s (0.5, 2.4-3.4, 0.1, 4.6-5.5, 2.9-6.1)
Z=experiments/referee_z42      # if z42's scripts are committed (z42/z42_*.py and outputs; each ends "# matches", exits 1 otherwise)
for s in enum2 identities witness5 llS_sample depth12; do d $Z z42_$s.txt -I -B z42_$s.py; done   # 11-15 s
d $Z z42_run_odd.txt -I -B z42_run_odd.py                                # 30-57 s: P¹(ℤ/5⁵), 3, 7
d $Z z42_partB_3e7.txt -I -B z42_partB.py ../l6-els-sieve/survivors_3e7.txt; neg $Z -I -B z42_partB.py --neg ../l6-els-sieve/survivors_1e7.txt   # 15 s, 1 s (negative control: a wrong rule must fail)
```

### Can the rule go into the wheel?

**Yes, by the brief's criterion**: LL-2 holds as a complete written proof plus exact enumeration; LL-5 holds as a
complete written proof once the D2 replacement text (Part A) is applied, plus exact enumeration; both enumerations
are reproduced by z42's independent code. **The 10⁸ run with the rule is sound under exactly these conditions:**
1. the wheel keeps exactly the coprime pairs with `4 ∣ m` and `25 ∣ m² + n²` (equivalently `m ≡ 0 (mod 4)` and
   `m ≡ 7n` or `18n (mod 25)`), where `m` is the first argument of `tuple_descent.magic(m, n)` — the larger
   coordinate of the sieve's pairs `1 ≤ n < m` (LL-2 is not symmetric: `4 ∣ n` gives other tuples); nothing else in
   the sieve, tables or exact stage changes; it is used only for `τ⁺`, `τ⁻`;
2. before the run, the modified program reproduces the rule-filtered survivors of the unmodified one: on the 113
   table at H = 20,000 exactly the 13 of the 910 that satisfy the rule (hash compare, wheels of 1, 3, 5, 7 primes),
   and on the 1153 table either m ≤ 10⁷ (expected: exactly (4, 3); about 6,458/90 s) or 10⁷ < m ≤ 3·10⁷ (expected:
   exactly the 3 pairs of `pass25_3e7.txt`; about 10 min);
3. the exact stage still tests 2 and 5 on every survivor, and a survivor failing there stops the run (wheel bug);
4. the result names LL-2 and LL-5 (tier C + D, review z42) among its dependencies and reports the pairs removed at 2
   and 5 as removed by the wheel. Parts already finished without the rule remain valid (a superset).

## LEDGER row proposals

- Replace the row "The 2/5 class rule for L6's tuples, SAMPLED, not proved …" by: "**LL-2, LL-5: for coprime `m, n`,
  `τ⁺ = (2,1,1,7)` and `τ⁻ = (2,1,14,2)` pass the exact local test at 2 iff `4 ∣ m`, and at 5 iff `25 ∣ m² + n²`**
  (tier C: written proofs, `LOCAL_LAW.md` §3-4, the last existence case of LL-5 written out by review z42; tier D:
  every class of `ℙ¹(ℤ/16)` and `ℙ¹(ℤ/5⁵)` decided, by two independent programs, `ll_enum.py` and
  `referee_z42/z42_enum2.py`, `z42_run_odd.py`) (run 16, research round 12, sub-agent `loc`; review z42: hold; no
  novelty claimed). The repository's depth-12 test at 2 agrees on 840 + 412 + 1,322 ratios (tested, not proved) |
  `experiments/research-pairing/local_law_2_5/LOCAL_LAW.md` | `research`: `ll_enum`, `ll_crosscheck`,
  `ll_witness`, `z42_enum2`, `z42_run_odd`, `z42_witness5`".
- New row: "LL-S (proved, identities), LL-3, LL-7, LL-T (tier D: the allowed set of every tuple at 2, 3, 5, 7 is a
  function of `(m : n)` modulo 8, 1, 25, 7; tables in `LOCAL_LAW.md` §6; two programs; review z42); Conjecture LL-U
  (tested only, primes 13-37)".
- L6 row: add "and for `10⁷ < m ≤ 3·10⁷` (round 17): 365 survivors → 242 after good primes → 0 (196 at 2, 44 at 5,
  1 at 13, 1 at 17); review z42: the 2/5 verdicts agree with LL-2/LL-5 and z42's own test on all 365 pairs; the 13
  and 17 exclusions confirmed by z42's own test and by `l6_exact.py` on the 3 pairs that pass 2 and 5 (CI with the
  committed `survivors_3e7.txt`, `pass25_3e7.txt`)".

### Replacement text, L6

- NOTES_L6 "The primes 2 and 5 appear to act as congruence conditions on this family (sampled, not proved)" →
  "The primes 2 and 5 act as congruence conditions on this family: LL-2 and LL-5 of
  `research-pairing/local_law_2_5/LOCAL_LAW.md` (written proofs and exact enumerations; review z42)". In the
  round-17 bullet, "*(computed, exact, on these pairs; the rule is still sampled, not proved)*" → "*(computed,
  exact, on these pairs; the rule itself is LL-2/LL-5, proved in tier C/D)*"; in the 10⁸ bullet, "but the rule is
  not proved, and using it unproved could drop a survivor (review z36)" → "the rule is LL-2/LL-5 (review z42); a run
  with it is sound under review z42's conditions (Part B)". `l6_law_check.py` docstring: "A test on these pairs
  only: the rule is sampled, not proved." → "A test of the repository's local code against LL-2/LL-5 on these pairs."
- NOTES_L6 CI block: replace the comment line by `gcc -O2 -Wall -o "$T/l6_sieve" experiments/l6-els-sieve/l6_sieve.c`;
  `l6_exact.py` line: add `-B` and move it to REPRODUCE; the two `runs/` lines → the committed-summary lines above.

## Further checks (02:00-02:08)

- Precision sensitivity at 2 (throwaway script): deciding when w + 4, w + 5 (the sound bound) or w + 6 (the
  repository's conservative bound) ≤ 2N gives the same τ^± verdicts at N = 4, 5 (no wrong verdict; undecided only at
  N = 3). The LL-2 result does not hinge on a borderline precision choice.
- Prior art (z35's clone of the uwe-schwarz repository, commit d35c18f, grep only for 2-adic / 5-adic / mod 25 /
  local solubility / Q_2(i)): its 2-adic material concerns a different parametrization (prime-power rigidity, lift
  matrices); no statement of these local laws found. Not a full reading; Voronsbekher and MagicNumbers not searched.
  No novelty is claimed for LL-2/LL-5 (they are routine Hensel computations, as LOCAL_LAW §9 says).
- Intake: the round-17 bundle files (`repo/experiments/...`: NOTES_L6, l6_law_check.py, NOTES_L4, NOTES_L7) are
  byte-identical to int16's.
- int16 untouched: `git status` empty after every run (all Python with `-I -B`); 8b5e82d.

## Final

Written by an AI model (z42), not read by a person. 02:08 UTC.

**Bottom line.** LL-2 holds (hand proof complete, every line re-derived; own exhaustive 2-adic enumeration). LL-5
holds; its hand proof had one sketched existence case (D2, c = 2, χ(w) = χ(n)) whose parenthetical was misleading
(the 5^{c+2} term is essential, not "absorbed"); z42's replacement text completes it, checked on 7,942 ratios; own
enumeration of ℙ¹(ℤ/5⁵) decides all 3,750 classes. LL-S, LL-3, LL-7, LL-T hold (own full enumerations, tables =
§6); LL-U is worded as a conjecture everywhere; the weak form (1/360) does not conflict with Proposition N. One
non sequitur (§1: depth-12 test "exact by LL-T") → "tested" (now 840 + 412 + 1,322 ratios). L6 round 17:
l6_law_check.py tests exactly the rule, both tuples, both primes; reruns byte-identical; own test = rule on all
365 + 47 + 910 pairs; 13/17 exclusions confirmed (own test + l6_exact on the 3 pairs passing 2 and 5); 365 → 242 → 0
recomputed. Two CI lines need uncommitted runs/; NOTES_L6's s20k line lacks its gcc step; committing
`survivors_3e7.txt` (8.6 KB), `survivors_1e7.txt`, `pass25_3e7.txt` makes them self-contained (tested in
`z42/scratch/`). **The rule may go into the wheel**: the 10⁸ run with it is sound if the wheel keeps exactly
4 ∣ m ∧ 25 ∣ m² + n² with m the first argument of `magic(m, n)` (the larger), only for τ^±, after the controls of
Part B (s20k: 13 of 910; m ≤ 10⁷: only (4, 3), or the 3 pairs of 10⁷ < m ≤ 3·10⁷), with 2 and 5 still tested in the
exact stage and LL-2/LL-5 named as dependencies.

Files: `/home/claude/conductor/z42/` (z42_local.py, z42_enum2.py, z42_enum_odd.py, z42_run_odd.py,
z42_witness5.py, z42_identities.py, z42_llS_sample.py, z42_depth12.py, z42_partB.py and their .txt outputs; each
ends "# matches" and exits 1 otherwise; `z42_partB.py --neg` must fail); `z42/scratch/` (a copy of int16 with the
proposed committed files and `experiments/referee_z42/`; every proposed CI line run there and passing).
