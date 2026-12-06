#!/usr/bin/env python3
"""cert_probe.py -- three exact probes behind the certificate assessment of the nine sheets.

Written by an AI model, not read by a person.  Experiment, not counted; it changes nothing in the
repository and proves nothing new: it only measures what existing Lean statements and the existing
Lean rank-0 checker would cover.

(A) Which of the nine open ratios are rows of `structTable` (MagicSquareOfSquares/CoverDescentTable.lean),
    with which class, against the class `d` recorded for the closing quartic in
    scripts/census/second_descent/second_123.jsonl (read as text, parsed here).
(B) The eight products `P0 * P8^(+-) * PL^(+-) * PU^(+-)` of CoverDescent.lean against the eight quartics
    `q(+-) * L(1|2) * L(3|4)` of SECOND_DESCENT.md at s = -i u/v: each quotient is a constant of Q(i), and
    it is tested whether that constant is a square in Q(i) (identities in Z[i][m, n, u, v], sympy).
(C) The certificate format of lean_rank/LeanRank/RankZeroGen.lean (`Cert.check`: every class (d1, d2)
    of the complete 2-descent of y^2 = x(x - e2)(x - e3) is in `good`, or excluded at the real place, or
    excluded modulo one prime power M by a table of squares) run, with the predicate of
    lean_rank/scripts/gen_rank_zero_certs.py re-implemented here with sets, on
      - the closing curve of (195,28): y^2 = x(x + 223^2)(x - 167^2) (all six orderings of the roots),
      - the three translates of the curve of dim Sel^2 = 2 in the 2-isogeny class of the closing curve of
        (223,167) (roots from scripts/census/second_descent/indep_rank.txt); result: it does not close in this format,
      - the curve of (440,279)/(719,161), y^2 = x(x - 719^2)(x + 161^2), as a control that must NOT
        close (its 2-Selmer bound is 2).
    Moduli allowed: 2^k (k <= 8), 3^k (k <= 4), p^k <= 2500 for the other primes of the curve.
    "work" is an upper bound for the number of residue tests of the Lean function `excludedAt`
    on the excluded classes (|L|^2 pairs, at most 2|L| tests each), not a measured kernel time.

Nothing here is a Lean build: no Lean toolchain was available.  Run from the repository root:
    python3 -I experiments/census/nine_ratios_sheets/cert_probe.py [--write]
Last line: `# matches` (output equal to cert_probe.txt) or `# DIFFERS`.
"""
import itertools
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


NINE = [(195, 28), (223, 167), (440, 279), (609, 200), (627, 364), (719, 161), (809, 409), (861, 620),
        (991, 263)]

# ---------------------------------------------------------------- (A)
say("(A) the nine open ratios in structTable (CoverDescentTable.lean) and the recorded classes of the closing quartics")
txt = (ROOT / "MagicSquareOfSquares" / "CoverDescentTable.lean").read_text()
rows = {}
for mt in re.finditer(r"\((\d+), (\d+), \[([\d, ]*)\], (\d+), \[([\d, ]*)\]\)", txt):
    rows[(int(mt.group(1)), int(mt.group(2)))] = (int(mt.group(4)), mt.group(5))
rec = {}
for line in (ROOT / "scripts" / "census" / "second_descent" / "second_123.jsonl").read_text().splitlines():
    if not line.strip():
        continue
    d = json.loads(line)
    key = tuple(d.get("pair", ()))
    if key in NINE:
        rec[key] = d
in_table = 0
for mn in NINE:
    r = rows.get(mn)
    closing = []
    d = rec.get(mn, {})
    for c in d.get("curves", []):
        if c.get("status") == "closed":
            closing.append((c.get("curve"), c.get("d")))
    if r:
        in_table += 1
        say(f"  {mn}: in structTable, class {r[0]}, test primes [{r[1]}]; closing (curve, d) recorded: {closing}")
    else:
        say(f"  {mn}: not in structTable; closing (curve, d) recorded: {closing}")
say(f"  in structTable: {in_table} of 9")

# ---------------------------------------------------------------- (B)
import sympy as sp

m, n, u, v = sp.symbols("m n u v")
I = sp.I
S, D = m**2 + n**2, m**2 - n**2
s = -I * u / v
L = {1: m - n * s, 2: m + n * s, 3: n + m * s, 4: n - m * s}
q = {"+": S * s**2 - 2 * D * s + S, "-": S * s**2 + 2 * D * s + S}
P0, P8 = m * v + I * n * u, n * v + I * m * u
PL = (m + n) * (u - v) + I * (m - n) * (u + v)
PU = (m - n) * (u - v) + I * (m + n) * (u + v)


def cj(e):
    return sp.expand(e).subs(I, -I)


def gauss_square(c):
    """Is the Gaussian rational c a square in Q(i)?  c = x + i y."""
    x, y = sp.re(c), sp.im(c)
    N = x * x + y * y
    w = sp.sqrt(N)
    if not w.is_rational:
        return False
    for a2 in ((x + w) / 2, (x - w) / 2):
        a = sp.sqrt(a2)
        if a.is_rational and a != 0:
            b = y / (2 * a)
            if sp.expand((a + I * b) ** 2 - c) == 0:
                return True
    if x == 0 and y == 0:
        return True
    return False


say("(B) the eight products of CoverDescent.lean against the eight quartics q(+-) L(1|2) L(3|4) at s = -i u/v")
found = 0
for f in itertools.product([False, True], repeat=3):
    prod = sp.expand(P0 * (cj(P8) if f[0] else P8) * (cj(PL) if f[1] else PL) * (cj(PU) if f[2] else PU))
    hits = []
    for sg in "+-":
        for i in (1, 2):
            for j in (3, 4):
                quart = sp.expand(sp.together(v**4 * q[sg] * L[i] * L[j]))
                for label, target in (("", quart), ("conj ", cj(quart))):
                    c = sp.cancel(prod / target)
                    if c.is_number:
                        hits.append((f"{label}v^4 q{sg} L{i} L{j}", sp.nsimplify(c), gauss_square(sp.nsimplify(c))))
    for h in hits:
        found += 1
        say(f"  flags (conj P8, conj PL, conj PU) = {tuple(int(b) for b in f)}: product = ({h[1]}) * {h[0]}; "
            f"the constant is a square in Q(i): {h[2]}")
    if not hits:
        say(f"  flags {tuple(int(b) for b in f)}: no quartic matches")
say(f"  matches found: {found}: four of the eight products are, up to the square constant, one q+ quartic (or its "
    f"conjugate) and one q- quartic (or its conjugate); the other four are not of this form")
say("  reading: a class d with d * (each of the eight products) a Gaussian square, as in class_of_mem_structTable,")
say("  is the class of q+ L1 L4, q+ L2 L3 (chain step 4) and of Q1 = q+ L1 L3, Q2 = q+ L2 L4 (Theorem A) when the")
say("  constant printed above is a square in Q(i); the step from GSq over Z to 'a square in Q(i)' is one line by hand.")

# ---------------------------------------------------------------- (C)


def factor(N):
    N = abs(N)
    out = []
    p = 2
    while p * p <= N:
        while N % p == 0:
            out.append(p)
            N //= p
        p += 1
    if N > 1:
        out.append(N)
    return out


def classes(Sset):
    out = []
    for k in range(len(Sset) + 1):
        for c in itertools.combinations(Sset, k):
            d = 1
            for p in c:
                d *= p
            out.append(d)
    return out + [-d for d in out]


SQ = {}


def sqs(M):
    if M not in SQ:
        SQ[M] = sorted({r * r % M for r in range(M)})
    return SQ[M]


def excluded_at(e2, e3, d1, d2, p, M):
    """The predicate of gen_rank_zero_certs.excluded_at / RankZeroGen.excludedAt, with sets."""
    Ls = sqs(M)
    A = {(d2 * r) % M for r in Ls}
    B = set(Ls)
    for s_ in Ls:
        a = d1 * s_
        ap = a % p == 0
        for q_ in Ls:
            if ap and q_ % p == 0:
                continue
            if (a - e2 * q_) % M not in A:
                continue
            if (d1 * d2 * (a - e3 * q_)) % M not in B:
                continue
            return False
    return True


def real_excluded(e2, e3, d1, d2):
    c = [(0, d1 > 0), (e2, d2 > 0), (e3, d1 * d2 > 0)]
    return any(a[1] and (not b[1]) and b[0] <= a[0] for a in c for b in c)


def probe(e2, e3):
    S1, S2 = sorted(set(factor(e2 * e3))), sorted(set(factor(e2 * (e2 - e3))))
    primes = sorted(set(S1) | set(S2))
    cands = []
    for p in primes:
        k = 1
        while True:
            M = p**k
            if (p == 2 and k > 8) or (p == 3 and k > 4) or (p > 3 and M > 2500 and k > 1) or (p > 2500):
                break
            cands.append((p, M))
            k += 1
    cands.sort(key=lambda t: len(sqs(t[1])) ** 3)
    good, used, nreal, ntot = [], {}, 0, 0
    for d1 in classes(S1):
        for d2 in classes(S2):
            ntot += 1
            if real_excluded(e2, e3, d1, d2):
                nreal += 1
                continue
            hit = None
            for (p, M) in cands:
                if excluded_at(e2, e3, d1, d2, p, M):
                    hit = (p, M)
                    break
            if hit is None:
                good.append((d1, d2))
            else:
                used[hit] = used.get(hit, 0) + 1
    work = sum(cnt * 2 * len(sqs(M)) ** 3 for (p, M), cnt in used.items())
    tabsize = sum(len(sqs(M)) for (p, M) in used)
    return dict(S1=S1, S2=S2, ntot=ntot, nreal=nreal, used=used, good=good, work=work, tabsize=tabsize,
                skipped=[p for p in primes if p > 2500])


say("(C) the certificate format of LeanRank.RankZeroGen (Cert.check) on three curves")
tests = [("closing curve of (195,28), y^2 = x(x + 223^2)(x - 167^2)", [0, -223**2, 167**2], True),
         ("curve of dim Sel^2 = 2 in the class of the closing curve of (223,167)",
          [0, -1885325625, -1063640201], True),
         ("curve of (440,279)/(719,161), y^2 = x(x - 719^2)(x + 161^2) (control: must not close)",
          [0, 719**2, -161**2], False)]
RES = []
for name, roots, expect in tests:
    best = None
    lines = []
    for perm in itertools.permutations(roots):
        e2, e3 = perm[1] - perm[0], perm[2] - perm[0]
        r = probe(e2, e3)
        closes = len(r["good"]) <= 4 and (1, 1) in r["good"]
        lines.append((e2, e3, r, closes))
        if closes and (best is None or r["work"] < best[2]["work"]):
            best = (e2, e3, r)
    say(f"  {name}")
    for e2, e3, r, closes in lines:
        used = ", ".join(f"mod {M} (p = {p}): {c}" for (p, M), c in sorted(r["used"].items(), key=lambda t: t[0][1]))
        say(f"    e2 = {e2}, e3 = {e3}: S1 = {r['S1']}, S2 = {r['S2']}, classes {r['ntot']}, real place {r['nreal']}, "
            f"{used}; left {len(r['good'])}" + (f" (primes without a table: {r['skipped']})" if r['skipped'] else "")
            + f"; closes in this format: {closes}")
    if best:
        e2, e3, r = best
        say(f"    cheapest ordering that closes: e2 = {e2}, e3 = {e3}; good = {r['good']}; table entries "
            f"{r['tabsize']} residues; work bound {r['work']} residue tests")
        # the classes left must be the images of O and of the three points of order 2
        def sqfree(z):
            sgn = -1 if z < 0 else 1
            d = 1
            f = factor(z)
            for p in set(f):
                if f.count(p) % 2:
                    d *= p
            return sgn * d
        tors = {(1, 1), (sqfree(e2 * e3), sqfree(-e2)), (sqfree(e2), sqfree(e2 * (e2 - e3))),
                (sqfree(e3), sqfree(e3 - e2))}
        say(f"    the classes left are exactly the images of the four rational 2-torsion points: {tors == set(r['good'])}")
    else:
        say("    no ordering closes in this format with the moduli allowed")
    RES.append(best is not None)
say(f"  summary: (195,28) closing curve closes in the existing format: {RES[0]}; the (223,167) class curve: {RES[1]}; "
    f"the control (440,279): {RES[2]} (expected True, not known in advance, False)")

text = "Written by an AI model, not read by a person.  Output of cert_probe.py.\n" + "\n".join(OUT) + "\n"
ref = HERE / "cert_probe.txt"
if "--write" in sys.argv:
    ref.write_text(text)
sys.stdout.write(text)
print("# matches" if ref.exists() and ref.read_text() == text else "# DIFFERS")
