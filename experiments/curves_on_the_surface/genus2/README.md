Written with Claude (an AI model) for this project (agent I25, the integrator of release 0.8.5). 4 December 2026 (UTC).

# Toward curves of genus 2–4 on `Ṽ` (agent g2, 2–4 December 2026): **partial; stopped on 4 December 2026; not a theorem**

**Status.** Partial: the work was **stopped by the owner on 4 December 2026**; not a theorem about the curves of genus 2,
and reviewed only in part (REV25-C, `reviews/review_rev25c.md`: the case (2, 1) of two parallel rows of §10.8 recomputed, Lemma CB read). **Tier D throughout** (one AI agent): written arguments whose computational steps are exact scripts
(Singular through passagemath, Magma over ℚ through the public calculator, SymPy, PARI), and computations modulo a
prime marked EVIDENCE. Nothing here changes a census count, a tier or a closure (425 listed, 425 closed, 0 open; 233
Lean, 192 computation only); nothing has been read by a person. Start with [G2.md](G2.md) §0 (bottom line) and §11
(what repeats or extends the repository); its log was `reports/g2.md` on the conductor's machine (not included). The
last commit of g2's own folder is a snapshot of uncommitted `q6/` work made when the agent was stopped.

**Since 0.9.0, two items are tier C** (written proofs by a separate AI writer, w3, a separate AI review, r3, and a
pass confirming the fixes; put in tier C by the owner on 5 December 2026, passed by 0.9.0's hostile review REV09-T, a separate AI review;
`LEDGER.md`, section "Tier promotions of 0.9.0"; review trail `reviews/tier_promotions_0.9.0/`): genus 2–4 not over
plane curves of degree ≤ 3, and genus 2 and 4 not over rational plane curves of degree 4 or 5
([tierC/low_degree/](tierC/low_degree/README.md)); Theorem 9.6, `H⁰(Ṽ, S²Ω) = 0` and `H⁰(Z, S²Ω_Z) = 0`
([tierC/thm96/](tierC/thm96/README.md), with an exact count over `ℚ` by a second construction). Everything else here
stays tier D, among it genus 3 over rational quartics and quintics, Lemma C (c) for `d ≥ 6`, §4.1's Gröbner/Magma
verdicts and twists by characters of `π₁(Z)`.

The conjecture "no curve of genus 2, 3 or 4 on `Ṽ`" stands; none was found. What g2 has, at tier D: a curve of genus 2
on `Ṽ` meets an exceptional curve (Theorem 9.4, given Miyaoka's Remark G as G1-B), has Kummer data of the shapes of
Lemma K2, and lies over a plane curve of degree `8 ≤ d ≤ 292` (Theorem 10.7, exact over ℚ with Magma and Singular, and
Q2, given Remark G); `H⁰(Z, S²Ω_Z) = 0` (Theorem 9.6; tier C since 0.9.0, above, with exact counts over ℚ by two constructions); new curves of genus 25
and 41 over octics (exact); genus 2–4 excluded over plane curves of degree ≤ 3 (exact; tier C since 0.9.0, above).

## G2's own status table for plane degree `d = 8` (`G2.md` §10.8)

Of the **81** genus-2 configurations at `d = 8` (`q1/configs2.py`, `h = 0`; shape (1,1) excluded by Lemma CB (b)):

| status | configurations |
|---|---|
| **exact** (over ℚ, or by the written parallel-row analysis) | **47** (2 + 4 + 10 by the centre-star factorisation; 20 by the parallel-line analysis; 11 whose `K0` contains the six cells off a diagonal) |
| **modulo a prime only** (32003; evidence) | **22** |
| **open** | **12** |

The rows of §10.8's table (case, configurations, method, status, what would make it exact) are in `G2.md` (one cell there had its two bars `|u_00|` escaped by I25 so that the table renders; nothing else in `G2.md` was changed). The runs over ℚ that §10.8 calls "running" (six-cell `K0`
without the centre, `starP`) stopped with the agent; those configurations stay "modulo a prime only". A
curve of genus 2 with `d = 8` is therefore not excluded: genus 2 is exact only up to plane degree 7, and partly at 8.

## Labels (from `G2.md` §11, checked against the repository by I25 and by agent INDEX, `history/docs/RECONCILE_0.8.5.md` RC-20 to RC-28, RC-81 to RC-85)

| part | label |
|---|---|
| Lemma A (genus formula) | **extends** M3-12's Lemma `lem:genera` (NOVELTY M3-12) to any `h` |
| §4, low plane degree | **extends** G1-Q4/Q5 (NOVELTY G1-20-3) and M3-16/17 from genus 1 to genus 2–4 |
| §6 (Q2), degree bounds `d ≤ 292 / 437 / 578 / 723` for `g = 2 … 5`, given Remark G | **extends** G1-B (NOVELTY G1-20-1) from `g = 1` to `g ≤ 5` |
| Theorem 9.4 (a curve of genus 2 meets an exceptional curve) | **extends** G1C's genus-1 statement and G1-n |
| Theorem 9.6 (`H⁰(Z, S²Ω_Z) = 0`, `H⁰(Ṽ, S²Ω) = 0`) | for `Z` **new** (to the repository); for `Ṽ` **extends** M3-S (LEDGER, tier D) by a written proof; `G2.md`'s proof uses G1-Z (NOVELTY G1-20-2), the tier C proof (`tierC/thm96/`) re-derives it |
| the centre-star factorisation (§10.6, §10.8) | **extends** the integer two-lines argument of `G1Centre.lean` (`IsMSS.twoLines`, …) to polynomials |
| Lemmas K2, CB, PL; Theorem 10.7 (`d ≥ 8`); the `d = 6` and `d = 8` cases; the curves of genus 25 and 41; the `F_7` sextics; the Kummer family; Q3, Q4 | **new** (no counterpart found in the repository; no outside prior-art search was made, so nothing is claimed beyond that) |
| Lemma M (node passages) | **extends** G1C's G1-n |
| §5.1, the leaves of the `ω₄`-web carry only curves of genus ≥ 2305 | **already in repo** (`MOONSHOT_M3.md` §11.2) |
| the genera 13, 33 and the case-(2,1) genera 25, 41 reported earlier | **withdrawn** by g2 (composite maps, §10.8) |

Since release 0.8.5 the curves of genus ≤ 1 on `Ṽ` are classified at tier C (G1E,
[../genus1_classification/](../genus1_classification/README.md)); g2's "G1-E" in §11 is G1C's statement about
exceptional curves, not G1E. G1E does not extend to genus 2 in the same form (`G2.md` §7, Q3).

## Files, and what was left out

`G2.md`; `q1/` (Q1: configurations `configs*.py`/`.json`, `g2lib.py`, `k2_check.py`, `verify*.py`, the families and
`F_p` searches), `q2/` (Q2: degree bounds, certificate, scans), `q3/` (Q3: `chi_table`), `q4/` (Q4: `gamma_plus`),
`q5/` (the hyperelliptic route: `orbi_count.py`, counts, the quartic test with its control; `m4_basis_modp.pkl` is
`sq_test.py`'s output, which `sq_control.py` loads with `pickle`), `q6/` (genus 2 through the nodes, §10: the
centre-star programs `star8.py`, `star_k.py`, `star_kt.py`, `starJ.py`, `starP.py`, the parallel-row programs
`par21_explicit.py`, `par22_exact.py`, the diagonal configurations `diag6b.py`, Magma inputs in `q6/magma/`, outputs
`*_QQ.txt` (over ℚ) and `*_p32003.txt` (modulo 32003), the run scripts). Outputs and data files cannot carry the
AI-written line; they were written by g2's programs or are Magma's answers.

Exactly the files of g2's own git repository at its last commit `9c49208` were copied (its working tree was clean),
less: its `.gitignore`; ten committed Python caches (`q1/`, `q5/`, `q6/__pycache__/`); and `q5/cache_anti_m2.json`,
`q5/cache_inv_m2.json`, `q5/cache_inv_m5.json` (checkpoint caches, 1 KB each, not cited by `G2.md`); and, removed after
the final review of `081e699`, the compiled program `q1/fpsearch/sextic_k3` (an x86-64 ELF binary; its source
`q1/fpsearch/sextic_k3.c` is kept). Build it before `q1/fpsearch/run_all.sh` (checked by I25 with gcc at default
warnings: no message):

    cd experiments/curves_on_the_surface/genus2/q1/fpsearch && cc -O2 -o sextic_k3 sextic_k3.c Not copied
because g2's `.gitignore` excluded them (never in its record): 14 raw Singular outputs `q6/*.raw` and 27 cache files
`q6/stark*_cache_*.txt`, `q6/starP_cache_*.txt`, `q6/starkt_cache_*.txt` (876 KB in all; `G2.md` cites none of them).
No file of g2's folder is larger than 2 MB. Twenty scripts name the paths of the conductor's machine
(`<workspace>/g2/q1/…`, `<workspace>/g2/q6/…`, i.e. this folder); to run one here, replace that
prefix by this folder. Nothing was rerun by I25. REV25-B reran `q2/genus_bound.py` from a clean clone (it names no machine path): 213 s, output identical to `q2/genus_bound.txt`; so did I25 in the fix batch (identical):

    cd experiments/curves_on_the_surface/genus2/q2 && python3 -I -B genus_bound.py | diff - genus_bound.txt   # about 4 minutes

`q5/m4_basis_modp.pkl` is read by `q5/sq_control.py` with `pickle.load`; as committed it holds only lists, tuples,
ints and strings (REV25-B, with `pickletools`: no GLOBAL or REDUCE opcode), and `MANIFEST.sha256` pins it; it was kept
as the record rather than converted. [0.9.0: a text export beside it, `q5/m4_basis_modp.json`, written by `q5/pkl_to_json.py`
(it lists the pickle's opcodes first and refuses any that can import or call, loads it with no class allowed, writes
tuples and dictionaries with explicit tags, and checks the round trip; `--check` compares the export with the pickle):
read that file instead of unpickling. `sq_control.py` still reads the pickle; its output is unchanged.]
