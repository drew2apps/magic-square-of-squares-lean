#!/usr/bin/env python3
"""Written by an AI model (k5, run 17), not read by a person.

gen_cert5.py: certificates for the five-class local step of `MagicSquareOfSquares/CensusLocalStep5.lean`
(`entryCls5`), searched and checked with the exact twin `sim5.py` (a literal transcription of the Lean
functions `rec5`, `recs5`, `step5`, `line5`, `boxesCls5`, `entryCls5`; Python integers only).

For each target: the ratio `(m, n)`, the primes of `2mn(m - n)(m + n)`, and the rules (`Rule5`: the class of
`P4` it applies to, the classes selected in the order P0, P8, P4, PL, PU, the constant C). The script searches
the smallest set of lines `(p, k)` (moduli in the main library's `masks`) after which every tuple of every box
satisfies the rules, prints the boxes left (which must be the tuples of the degenerate solutions), the square
roots needed, the Lean text of the entry, and runs forged variants that must be refused.

usage:  python3 -I scripts/census/census_local_step5/gen_cert5.py        (deterministic; a few seconds)
"""
import sys, itertools, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sim5 import fold, entrycls5, needed_roots, candA, candB

F, T = False, True
# moduli with masks in CoverDescentTable.masks
MASKS = {5, 8, 13, 17, 25, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113}
POOL = [(2, 3), (5, 1), (5, 2), (13, 1), (17, 1), (29, 1), (37, 1), (41, 1), (53, 1), (61, 1)]

TARGETS = [
    # 719:161 (k5): case t = 0, Q0 = q+ L3 L5, class 322: 2*d8*d4*dL*dU*322 square, i.e. 644*d8*d4*dL*dU;
    #               case t = inf, Qinf = q+ L2 L5: 644*d0*d4*dL*dU.
    dict(name="719_161", m=719, n=161, ps=[2, 3, 5, 7, 11, 23, 31, 719],
         rules=[(2, (F, T, T, T, T), 644), (1, (T, F, T, T, T), 644)],
         forged={
             "one quartic for both cases (NR_LEMMA F2)": [(2, (F, T, T, T, T), 644), (1, (F, T, T, T, T), 644)],
             "class of gamma4 left out (NR_LEMMA F1)": [(2, (F, T, F, T, T), 644), (1, (T, F, F, T, T), 644)],
             "factor 2 of 2v^2q+ dropped": [(2, (F, T, T, T, T), 322), (1, (T, F, T, T, T), 322)],
             "cases swapped": [(1, (F, T, T, T, T), 644), (2, (T, F, T, T, T), 644)],
         }),
    # 991:263 (for K6): case t = 0 only (u even <=> d4 = 2): 263*d8 a square, i.e. GSqP 263 (P8 991 263 u v).
    dict(name="991_263", m=991, n=263, ps=[2, 3, 7, 11, 13, 19, 263, 991],
         rules=[(2, (F, T, F, F, F), 263)],
         forged={"class 1 instead of 263": [(2, (F, T, F, F, F), 1)],
                 "the rule for d4 = 1": [(1, (F, T, F, F, F), 263)]}),
]

def search(t):
    m, n, ps, rules = t["m"], t["n"], t["ps"], t["rules"]
    for k in range(1, 7):
        for sub in itertools.combinations(POOL, k):
            if any(p ** e not in MASKS for p, e in sub):
                continue
            bx = fold(m, n, ps, list(sub))
            roots = needed_roots(rules, bx)
            if roots is not None:
                return list(sub), roots, bx
    return None

def lean_rules(rules):
    b = lambda x: "true" if x else "false"
    return "[" + ", ".join("⟨%d, (%s), %d⟩" % (c4, ", ".join(b(x) for x in sel), C) for c4, sel, C in rules) + "]"

ok = True
print("Written by an AI model (k5, run 17), not read by a person.")
for t in TARGETS:
    m, n, ps = t["m"], t["n"], t["ps"]
    print("\n== %d:%d  candidates A = %s, B = %s, P4: [1, 2]" % (m, n, candA(m, n, ps), candB(m, n, ps)))
    found = search(t)
    if found is None:
        print("  no certificate with lines from", POOL); ok = False; continue
    lines, roots, bx = found
    e = (m, n, ps, lines)
    good = entrycls5(e, t["rules"], roots)
    print("  lines", lines, " roots", roots, " entryCls5 (twin):", good)
    print("  boxes left:", bx)
    print("  Lean: entryCls5 masks (%d, %d, %s, %s)\n        %s %s = true" % (m, n, ps, lines, lean_rules(t["rules"]), roots))
    ok &= good
    # forged: fewer lines, wrong rules, wrong root, a prime missing
    forged = dict(t["forged"])
    for name, rr in forged.items():
        r = entrycls5(e, rr, roots); print("  forged (%s): %s" % (name, r)); ok &= not r
    for i in range(len(lines)):
        r = entrycls5((m, n, ps, lines[:i] + lines[i + 1:]), t["rules"], roots)
        print("  forged (line %s dropped): %s" % (lines[i], r)); ok &= not r
    r = entrycls5(e, t["rules"], [x + 1 for x in roots]); print("  forged (wrong roots):", r); ok &= not r
    r = entrycls5((m, n, ps[:-1], lines), t["rules"], roots); print("  forged (prime %d missing): %s" % (ps[-1], r)); ok &= not r
print("\nALL CHECKS PASSED" if ok else "\nFAILURE")
sys.exit(0 if ok else 1)
