"""Written by an AI model, not read by a person.

ck_seven.py: the reviewer's checks of M1-7, M1-E', M1-P and of the two local steps of M1-Z (own code, ck_lib).

Part 1 (M1-7).  (a) modulo 7: for m/n = 2, 3, 4, 5 (the residues with 7 not dividing mn(m^2-n^2)) and every
    (u, v) != (0, 0) in F_7^2: the four norms are never 0 and never all squares.  (b) modulo 49: every (m, n) modulo
    49 with 7 not dividing mn(m^2-n^2) and every primitive (u, v) modulo 49: the same.  (c) exact local test, all 16
    tuples with entries in {1, 7}, every coprime ratio m <= 60: no soluble tuple iff 7 does not divide mn(m^2-n^2)?
Part 2 (M1-E').  For q = 3, 5, 11, 13, 19, 29, 37 (q = +-3 mod 8) and every coprime ratio m <= 40 with
    q | mn(m^2-n^2), plus ratios with q^2, q^3 in each position: every four-class tuple with entries in a full set
    of classes of Q_q^* (16 or 256 tuples); count the soluble tuples with an entry divisible by q (claim: none).
    Controls q = 7, 17, 23, 31, 41 (q = +-1 mod 8).
Part 3 (steps of M1-Z).  (a) q = 1 mod 4, q | n: soluble implies chi(dL dU) = 1; q | m - n: chi(d0 d8) = 1 (unit
    tuples, q = 5, 13, 17, 29).  (b) the prime 2: the classes sqf(d0 d8 dL dU) in Q_2^*/<-1, squares> of all soluble
    four-class tuples, every coprime ratio m <= 64 (claim used by M1-Z: never the trivial class; Theorem C says: always 2).
Part 4 (M1-P).  Ratios m <= 200 whose odd primes of mn(m^2-n^2) are all +-3 mod 8: count, and how many have
    7 | mn(m^2-n^2) (must be 0, since 7 = 7 mod 8).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_seven.py   (about 2 min)
"""
import sys, pathlib, random
from math import gcd
from itertools import product
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
from sympy import factorint

random.seed(1607)
ok = True
F4 = (0, 1, 2, 3)


def norms(m, n, u, v, five=False):
    out = []
    for j in range(5 if five else 4):
        x, y = L.gval(m, n, j, u, v)
        out.append(x*x + y*y)
    return out


# ---------------------------------------------------------------- Part 1
print('Part 1: M1-7')
sq7 = {1, 2, 4}
for five in (False, True):
    pts = 0; zero = 0; allsq = 0
    for t in (2, 3, 4, 5):
        for u in range(7):
            for v in range(7):
                if (u, v) == (0, 0):
                    continue
                pts += 1
                N = [x % 7 for x in norms(t, 1, u, v, five)]
                zero += any(x == 0 for x in N[:4])
                allsq += all(x in sq7 for x in N)
    print('  (a) modulo 7, %s norms, m/n in {2,3,4,5}: %d vectors (u,v); one of F0,F8,L,U is 0 at %d; all are squares at %d' % ('five' if five else 'four', pts, zero, allsq))
    if zero or allsq:
        ok = False
cnt = 0
for t in (0, 1, 6):
    for u in range(7):
        for v in range(7):
            if (u, v) != (0, 0):
                cnt += all(x % 7 in sq7 for x in norms(t, 1, u, v))
cnt_inf = sum(all(x % 7 in sq7 for x in norms(1, 0, u, v)) for u in range(7) for v in range(7) if (u, v) != (0, 0))
print('  (a) control: residues m/n = 0, 1, 6: %d vectors with four unit square norms; m/n = infinity: %d' % (cnt, cnt_inf))
# (b) modulo 49, vectorised
sq49 = np.zeros(49, dtype=bool)
for x in range(1, 49):
    if x % 7:
        sq49[(x*x) % 49] = True
U, V = np.meshgrid(np.arange(49), np.arange(49), indexing='ij')
prim = ((U % 7) != 0) | ((V % 7) != 0)
U = U[prim]; V = V[prim]
ratios49 = 0; viol = 0; nonunit = 0
for m in range(49):
    for n in range(49):
        if (m*n*(m*m - n*n)) % 7 == 0:
            continue
        ratios49 += 1
        allsq = np.ones(len(U), dtype=bool)
        for j in range(4):
            (ar, ai), (br, bi) = L.coeffs(m, n)[j]
            x = (ar*U + br*V) % 49; y = (ai*U + bi*V) % 49
            N = (x*x + y*y) % 49
            nonunit += int(np.count_nonzero(N % 7 == 0))
            allsq &= sq49[N]
        viol += int(np.count_nonzero(allsq))
print('  (b) modulo 49: %d classes (m, n) with 7 not dividing mn(m^2-n^2), %d primitive (u, v) each: a norm divisible by 7: %d times; four norms all squares modulo 49: %d times'
      % (ratios49, len(U), nonunit, viol))
if viol or nonunit:
    ok = False
tup7 = list(product((1, 7), repeat=4))
r_no = 0; r_no_sol = 0; r_yes = 0; r_yes_sol = 0
for m in range(2, 61):
    for n in range(1, m):
        if gcd(m, n) != 1:
            continue
        anysol = any(L.soluble(m, n, t + (1,), 7, F4) for t in tup7)
        if (m*n*(m*m - n*n)) % 7:
            r_no += 1; r_no_sol += anysol
        else:
            r_yes += 1; r_yes_sol += anysol
print('  (c) exact test at 7, 16 tuples, coprime ratios m <= 60: 7 not dividing mn(m^2-n^2): %d ratios, with a soluble tuple %d; 7 | mn(m^2-n^2): %d ratios, with a soluble tuple %d'
      % (r_no, r_no_sol, r_yes, r_yes_sol))
if r_no_sol:
    ok = False

# ---------------------------------------------------------------- Part 2
print("Part 2: M1-E'")


def classes(q):
    if q % 4 == 3:
        return [1, q]
    r = L.scalings(q)[1]
    return [1, r, q, r*q]


def e_ratios(q):
    out = set()
    for m in range(2, 41):
        for n in range(1, m):
            if gcd(m, n) == 1 and (m*n*(m*m - n*n)) % q == 0:
                out.add((m, n))
    for e in (2, 3):
        for _ in range(4):
            a = random.randint(1, 30); b = random.randint(1, 30)
            for (m, n) in ((q**e*a, b), (b, q**e*a), (q**e*a + b, b), (q**e*a - b, b)):
                if m < n:
                    m, n = n, m
                if n > 0 and m > n and gcd(m, n) == 1:
                    out.add((m, n))
    return sorted(out)


for q, role in ((3, 'claim'), (5, 'claim'), (11, 'claim'), (13, 'claim'), (19, 'claim'), (29, 'claim'), (37, 'claim'),
                (7, 'control'), (17, 'control'), (23, 'control'), (31, 'control'), (41, 'control')):
    cl = classes(q)
    tuples = list(product(cl, repeat=4))
    rs = e_ratios(q)
    if len(tuples) == 256:
        rs = rs[::3]
    nsol = 0; nodd = 0; rat_sol = 0; rat_odd = 0; pos = {}
    for (m, n) in rs:
        A = [t for t in tuples if L.soluble(m, n, t + (1,), q, F4)]
        odd = [t for t in A if any(x % q == 0 for x in t)]
        nsol += len(A); nodd += len(odd); rat_sol += bool(A); rat_odd += bool(odd)
        k = 'm' if m % q == 0 else 'n' if n % q == 0 else 'm-n' if (m - n) % q == 0 else 'm+n'
        e = pos.setdefault(k, [0, 0]); e[0] += 1; e[1] += bool(odd)
    print('  q = %2d (%d mod 8, %s): %3d ratios with q | mn(m^2-n^2) (%s), %d tuples each; ratios with a soluble tuple %3d; soluble tuples %4d; with an entry divisible by q: %d tuples at %d ratios'
          % (q, q % 8, role, len(rs), ', '.join('%s: %d' % (k, pos[k][0]) for k in sorted(pos)), len(tuples), rat_sol, nsol, nodd, rat_odd))
    if role == 'claim' and nodd:
        ok = False

# ---------------------------------------------------------------- Part 3
print('Part 3: steps of M1-Z')
for q in (5, 13, 17, 29):
    r = L.scalings(q)[1]
    tuples = list(product((1, r), repeat=4))
    res = {'n': [0, 0, 0], 'm-n': [0, 0, 0]}
    for m in range(2, 61):
        for n in range(1, m):
            if gcd(m, n) != 1:
                continue
            k = 'n' if n % q == 0 else 'm-n' if (m - n) % q == 0 else None
            if k is None:
                continue
            for t in tuples:
                if L.soluble(m, n, t + (1,), q, F4):
                    res[k][0] += 1
                    pr = t[2]*t[3] if k == 'n' else t[0]*t[1]
                    if pow(pr % q, (q - 1)//2, q) != 1:
                        res[k][1] += 1
            res[k][2] += 1
    print('  (a) q = %2d: q | n: %d ratios, soluble unit tuples %d, with chi(dL dU) = -1: %d;  q | m-n: %d ratios, soluble unit tuples %d, with chi(d0 d8) = -1: %d'
          % (q, res['n'][2], res['n'][0], res['n'][1], res['m-n'][2], res['m-n'][0], res['m-n'][1]))
    if res['n'][1] or res['m-n'][1]:
        ok = False


def class2(d):
    """class of the integer d in Q_2^*/<-1, squares>: one of 1, 2, 3, 6."""
    w = L.vp(d, 2); u = (d >> w) % 8
    c = 1 if u in (1, 7) else 3
    return c*(2 if w % 2 else 1)


tup2 = list(product((1, 2, 3, 6), repeat=4))
seen = {}; nr = 0; nrsol = 0; diag_sol = 0
for m in range(2, 65):
    for n in range(1, m):
        if gcd(m, n) != 1:
            continue
        nr += 1
        A = [t for t in tup2 if L.soluble(m, n, t + (1,), 2, F4)]
        nrsol += bool(A)
        for t in A:
            c = class2(t[0]*t[1]*t[2]*t[3])
            seen[c] = seen.get(c, 0) + 1
            if t[0] == t[1] and t[2] == t[3]:
                diag_sol += 1
print('  (b) the prime 2: %d coprime ratios m <= 64, %d with a soluble four-class tuple (256 tuples each); classes of d0 d8 dL dU of the soluble tuples: %s; soluble tuples of the shape (a, a, b, b): %d'
      % (nr, nrsol, dict(sorted(seen.items())), diag_sol))
if diag_sol or set(seen) - {2}:
    ok = False

# ---------------------------------------------------------------- Part 4
print('Part 4: M1-P')
tot = 0; with7 = 0
for m in range(2, 201):
    for n in range(1, m):
        if gcd(m, n) != 1:
            continue
        D = m*n*(m*m - n*n)
        ps = [p for p in factorint(D) if p != 2]
        if all(p % 8 in (3, 5) for p in ps):
            tot += 1; with7 += D % 7 == 0
print('  coprime ratios m <= 200 with every odd prime of mn(m^2-n^2) = +-3 (mod 8): %d; of them with 7 | mn(m^2-n^2): %d (so all of them fall under Part 1)' % (tot, with7))
if with7:
    ok = False
print('# matches' if ok else '# DIFFERS')
