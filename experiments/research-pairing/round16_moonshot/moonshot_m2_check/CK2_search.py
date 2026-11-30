"""Written by an AI model, not read by a person.

CK2_search.py (hostile review of Theorem M2-U, item 4): a direct attack on the conclusion.
Run from the repository root (after CK2_table.py, whose CK2_table.jsonl it reads):

    python3 -I experiments/research-pairing/moonshot_m2_check/CK2_search.py

Needs gcc (compiles CK2_search.c into a temporary folder made by tempfile) and cypari2 (part 3 only).

Part 1 (controls of the C program).
  (a) the list of all coprime (u, v), 0 <= u, v <= 10^4, with u^2 + v^2 a square (list B) or twice a square (list A),
      by brute force, equals the list from the parametrisation;
  (b) on the box m, n <= 60, H = 400, the C scan and a pure Python scan (exact integers) find the same hits, and
      the box contains hits other than the trivial ones (so the scan can find things): reported with counts.
Part 2 (the search).  For every exceptional ratio with r <= 120 (both types; 5,860 ratios) and every t = u/v > 0
  with max(u, v) <= H = 10^6 (the forms are even in t, so t < 0 is covered): is F0, F8, F4 all squares?
  F4 square <=> (u, v) on list A (square type), list B (twice-square type): the lists are complete for the height.
  Expected by Theorem M2-U at the ratios with rank 1 (PARI's upper bound 1): only t = 1 (square type), t = 0 and
  infinity (twice-square type).  Reported per rank class.
Part 3 (the curve C: y^2 = F0 F8 F4 itself, PARI's hyperellratpoints, height 3000, on the 40 + 40 + 40 ratios with
  smallest r of: square type rank bound 1; twice-square type rank bound 1; any type rank bound >= 2): points of C
  whose t is not degenerate (the product F0 F8 F4 a square), whether the three forms are squares there; the 2-descent
  class of phi1(t) against the class of G.  Controls: the degenerate point is found on every curve, and a planted
  point (t = 3/2 on the quadratic twist by the class of f(3/2)) is found on every twist.
Prints only counts and exact facts.  Last line "# matches" if the controls hold and no non-degenerate t was found
at a ratio with rank bound 1, "# DIFFERS" otherwise.
"""
import sys, json, subprocess, tempfile
from math import gcd, isqrt
from fractions import Fraction as Fr
from pathlib import Path
HERE = Path(__file__).resolve().parent
H = 10 ** 6
ok = True


def issq(x):
    return x >= 0 and isqrt(x) ** 2 == x


def sqf_class(q):
    """squarefree part (with sign) of a non-zero rational, by trial division (numbers here are smooth enough)."""
    q = Fr(q); x = q.numerator * q.denominator
    s = -1 if x < 0 else 1; x = abs(x); out = 1; p = 2
    while p * p <= x and p < 10 ** 6:
        e = 0
        while x % p == 0:
            x //= p; e += 1
        if e & 1:
            out *= p
        p += 1
    if issq(x):
        x = 1
    return s * out * x


with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp) / 'ck2s')
    subprocess.run(['gcc', '-O2', '-o', exe, str(HERE / 'CK2_search.c'), '-lm'], check=True)
    # ---- part 1a
    l1 = sorted(subprocess.run([exe, 'list', '10000'], capture_output=True, text=True, check=True).stdout.split('\n'))
    l2 = sorted(subprocess.run([exe, 'param', '10000'], capture_output=True, text=True, check=True).stdout.split('\n'))
    nA = sum(1 for x in l1 if x.startswith('A')); nB = sum(1 for x in l1 if x.startswith('B'))
    print('1a. lists to height 10^4: brute force %d (A) + %d (B) pairs (u, v); parametrisation gives the same set: %s' % (nA, nB, l1 == l2))
    ok = ok and l1 == l2
    # ---- part 1b
    box = [(m, n) for m in range(1, 61) for n in range(1, 61) if gcd(m, n) == 1]
    inp = ''.join('%d %d %d\n' % (typ, m, n) for typ in (1, 2) for (m, n) in box)
    out = subprocess.run([exe, 'scan', '400'], input=inp, capture_output=True, text=True, check=True).stdout.split('\n')
    chits = sorted(tuple(int(x) for x in l.split()[1:]) for l in out if l.startswith('hit'))
    lst = subprocess.run([exe, 'param', '400'], capture_output=True, text=True, check=True).stdout.split('\n')
    LA = [tuple(int(x) for x in l.split()[1:]) for l in lst if l.startswith('A')]
    LB = [tuple(int(x) for x in l.split()[1:]) for l in lst if l.startswith('B')]
    phits = sorted((typ, m, n, u, v) for typ, L in ((1, LA), (2, LB)) for (m, n) in box for (u, v) in L
                   if issq(m * m * v * v + n * n * u * u) and issq(n * n * v * v + m * m * u * u))
    nontriv = [h for h in phits if h[1] != h[2] and h[3] * h[4] != 0 and h[3] != h[4]]
    print('1b. box m, n <= 60, H = 400: C scan %d hits, Python scan %d hits, equal: %s; hits with m != n, u != v, uv != 0: %d, e.g. %s' % (
        len(chits), len(phits), chits == phits, len(nontriv), nontriv[:3]))
    ok = ok and chits == phits and len(nontriv) > 0
    # ---- part 2
    rows = [json.loads(l) for l in open(HERE / 'CK2_table.jsonl')]
    info = {(1 if d['typ'] == 'sq' else 2, d['m'], d['n']): d for d in rows}
    inp = ''.join('%d %d %d\n' % k for k in sorted(info))
    out = subprocess.run([exe, 'scan', str(H)], input=inp, capture_output=True, text=True, check=True).stdout.split('\n')
    hits = [tuple(int(x) for x in l.split()[1:]) for l in out if l.startswith('hit')]
    tested = [l for l in out if l.startswith('tested')][0]
    lstH = subprocess.run([exe, 'param', str(H)], capture_output=True, text=True, check=True).stdout.split('\n')
    print('2. lists to height 10^6: %d (A), %d (B) pairs (u, v); %s candidate (ratio, t) in all' % (
        sum(1 for x in lstH if x.startswith('A')), sum(1 for x in lstH if x.startswith('B')), tested.split()[1]))

for typ, name in ((1, 'sq'), (2, 'tw')):
    keys = [k for k in info if k[0] == typ]
    deg = {k: [] for k in keys}; non = {k: [] for k in keys}
    for (ty, m, n, u, v) in hits:
        if ty != typ:
            continue
        assert issq(m * m * v * v + n * n * u * u) and issq(n * n * v * v + m * m * u * u)   # exact re-check in Python
        isdeg = (u == v == 1) if typ == 1 else (u * v == 0)
        (deg if isdeg else non)[(ty, m, n)].append((u, v))
    want = 1 if typ == 1 else 2
    cdeg = sum(1 for k in keys if len(deg[k]) == want)
    for cls, sel in (('rank bound 1', lambda d: d['hi'] == 1), ('rank bound 2', lambda d: d['hi'] == 2), ('rank bound >= 3', lambda d: d['hi'] >= 3)):
        ks = [k for k in keys if sel(info[k])]
        bad = [(k[1], k[2], non[k]) for k in ks if non[k]]
        print('2. %s, %s: %d ratios; ratios with a non-degenerate t of height <= 10^6 with F0, F8, F4 squares: %d %s' % (name, cls, len(ks), len(bad), bad[:5]))
        if cls == 'rank bound 1' and bad:
            ok = False
    print('2. %s: the degenerate t (%s) found at %d of %d ratios (control)' % (name, 't = 1' if typ == 1 else 't = 0 and infinity', cdeg, len(keys)))
    ok = ok and cdeg == len(keys)

# ---- part 3
import cypari2
pari = cypari2.Pari(); pari.allocatemem(400 * 10 ** 6, silent=True)
x = pari('x')
groups = [('sq, rank bound 1', [d for d in rows if d['typ'] == 'sq' and d['hi'] == 1][:40]),
          ('tw, rank bound 1', [d for d in rows if d['typ'] == 'tw' and d['hi'] == 1][:40]),
          ('rank bound >= 2', [d for d in rows if d['hi'] >= 2][:40])]
for name, grp in groups:
    npts = 0; nsol = 0; nG = 0; ex = []; ncurves = 0; nknown = 0; nplant = 0
    for d in grp:
        m, n = d['m'], d['n']; S = m * m + n * n; c = 2 * S * m * m * n * n
        f = 2 * S * (x ** 2 + 1) * (m * m + n * n * x ** 2) * (n * n + m * m * x ** 2)      # (2y)^2 = 4 F0 F8 F4
        pts = pari.hyperellratpoints(f, 3000)
        ts = sorted({Fr(int(pari.numerator(p[0])), int(pari.denominator(p[0]))) for p in pts})
        nknown += (Fr(1) in ts) if d['typ'] == 'sq' else (Fr(0) in ts)                    # control: the degenerate point is found
        # planted control: the twist d f with d = squarefree class of f(3/2) has the point t = 3/2
        dd = sqf_class(Fr(2 * S) * (Fr(9, 4) + 1) * (m * m + n * n * Fr(9, 4)) * (n * n + m * m * Fr(9, 4)))
        nplant += any(p[0] == pari('3/2') for p in pari.hyperellratpoints(dd * f, 3000))
        ts = [t for t in ts if t > 0 and not ((d['typ'] == 'sq' and t == 1))]            # t = 0, infinity are not affine t > 0
        if ts:
            ncurves += 1
        gcls = (1, 2, 2) if d['typ'] == 'sq' else (1, 1, 1)
        for t in ts:
            npts += 1
            F0 = m * m + n * n * t * t; F8 = n * n + m * m * t * t; F4 = Fr(S, 2) * (t * t + 1)
            three = all(q.numerator >= 0 and issq(q.numerator) and issq(q.denominator) for q in (Fr(F0), Fr(F8), Fr(F4)))
            nsol += three
            X = c * t * t
            cls = (sqf_class(X + c), sqf_class(X + 2 * S * m ** 4), sqf_class(X + 2 * S * n ** 4))
            nG += cls == gcls
            if len(ex) < 3:
                ex.append('(m, n) = (%d, %d), t = %s, class of phi1(t) = %s' % (m, n, t, cls))
    print('3. %s: %d ratios; %d have points of C with t > 0 not degenerate, height <= 3000: %d points; with the three forms square: %d; with the class of G: %d; e.g. %s' % (
        name, len(grp), ncurves, npts, nsol, nG, '; '.join(ex) if ex else 'none'))
    print('   controls: the degenerate point (t = 1, resp. t = 0) found at %d of %d; a planted point t = 3/2 on the twist found at %d of %d' % (nknown, len(grp), nplant, len(grp)))
    ok = ok and nknown == len(grp) and nplant == len(grp)
    if 'bound 1' in name and nsol:
        ok = False
print('# matches' if ok else '# DIFFERS')
