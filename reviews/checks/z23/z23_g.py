"""Written by an AI model (z23), not read by a person.

Independent recount of the coverage of Theorems E and G (PAIRING_CONJECTURE.md C5, family_counts.txt (b), (c)).
- tier A: the 484 classes of scripts/census/g1_full/modp_classes.txt (read as data) and a prime = 5 (8) to an odd power in C;
- Cand: z23lib.cand (from the prose, sympy only);
- S' and Theta: implemented here from note4/PAIRING_FORMULA_4.md section 4, formula (3), with my own Hilbert symbol
  (no note2 code), triple (m^2-n^2, 2mn, m^2+n^2) halved when m, n are odd.
usage: python3 -I z23_g.py MA MB"""
import sys, math, collections, itertools
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z

MA = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
MB = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
REPO = Z.REPO


def vp(x, p):
    v = 0
    while x % p == 0:
        x //= p; v += 1
    return v


def hilbert(a, b, p):
    """Hilbert symbol (a, b)_p for non-zero integers a, b, p prime (p = 2 allowed)."""
    al, be = vp(a, p), vp(b, p)
    u, w = a // p ** al, b // p ** be
    if p == 2:
        eps = lambda x: ((x - 1) // 2) % 2
        om = lambda x: ((x * x - 1) // 8) % 2
        e = eps(u) * eps(w) + al * om(w) + be * om(u)
        return -1 if e % 2 else 1
    s = 1
    if (al * be * ((p - 1) // 2)) % 2:
        s = -s
    if be % 2:
        s *= Z.legendre(u, p)
    if al % 2:
        s *= Z.legendre(w, p)
    return s


def is_sq_Qp(x, p):
    v = vp(x, p)
    if v % 2:
        return False
    u = x // p ** v
    if p == 2:
        return u % 8 == 1
    return Z.legendre(u, p) == 1


def triple08(m, n):
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    if (m * n) % 2:
        A, B, C = A // 2, B // 2, C // 2
    return A, B, C


def sprime(A, B, C):
    """S' of note4 s4: squarefree beta, products of -1 and primes of B, with beta or -beta a square in Q_p for every
    p | AC, and in Q_2 if A is even. Returned as (basis, test function); elements are signed squarefree integers."""
    gens = [-1] + sorted(Z.fac(B))
    conds = sorted(set(Z.fac(A * C)) - {2}) + ([2] if A % 2 == 0 else [])
    elems = []
    for mask in range(1 << len(gens)):
        b = 1
        for j, g in enumerate(gens):
            if mask >> j & 1:
                b *= g
        if all(is_sq_Qp(b, p) or is_sq_Qp(-b, p) for p in conds):
            elems.append(b)
    return elems


def theta(A, B, C, d, b):
    """formula (3) of note4 s4."""
    s = 1
    for p in Z.fac(B):
        if p == 2:
            if (C + A) % 8 == 0:
                s *= hilbert(d, b, 2)
        elif (C + A) % p == 0:
            s *= hilbert(d, b, p)
    places = set(Z.fac(A * C)) - {2}
    if A % 2 == 0:
        places.add(2)
    for v in places:
        if not is_sq_Qp(d, v) and is_sq_Qp(-d, v):
            s *= hilbert(A * C, b, v)
    return s


def side(m, n):
    K = Z.cand(m, n)
    if not K:
        return 'E', K, []
    A, B, C = triple08(m, n)
    S = sprime(A, B, C)
    for d in K:
        assert d in S, ('candidate outside S\'', m, n, d)
    R = [d for d in K if all(theta(A, B, C, d, b) == 1 for b in S)]
    return ('G' if not R else None), K, R


def crit(m, n):
    return side(m, n)[0], side(*Z.partner(m, n))[0]


if __name__ == '__main__':
    CL = collections.defaultdict(set)
    for l in open(REPO + '/scripts/census/g1_full/modp_classes.txt'):
        p, r = map(int, l.split()); CL[p].add(r)
    TAB = {}
    for p in CL:
        T = np.zeros((p, p), dtype=bool)
        for b in range(1, p):
            for r in CL[p]:
                T[(r * b) % p, b] = True
        TAB[p] = T
    c = collections.Counter(); passers = []
    for m in range(2, MA + 1):
        ns = np.arange(1, m)
        ns = ns[np.gcd(ns, m) == 1]
        bad = np.zeros(len(ns), dtype=bool)
        for p, T in TAB.items():
            bad |= T[m % p, ns % p]
        for n in ns[~bad].tolist():
            if Z.exceptional(m, n):
                continue
            C = m * m + n * n
            if any(q % 8 == 5 and e % 2 for q, e in Z.fac(C).items()):
                continue
            passers.append((m, n))
    c['tier-A passers (non-degenerate, coprime, m <= %d)' % MA] = len(passers)
    c['  of them H2'] = sum(Z.h2(m, n) for m, n in passers)
    nE = nEG = n2E = n2EG = n2 = 0
    for m, n in passers:
        s = crit(m, n)
        e = 'E' in s; eg = e or 'G' in s
        nE += e; nEG += eg
        if m <= 2000:
            n2 += 1; n2E += e; n2EG += eg
    c['E on a side'] = nE; c['E or G on a side'] = nEG
    c['m <= 2000'] = n2; c['m <= 2000, E'] = n2E; c['m <= 2000, E or G'] = n2EG
    for k, v in c.items():
        print('%s: %d' % (k, v))
    if MA == 5000:
        exp = (3566, 3566, 1851, 3082, 548, 283, 487)
        print('# matches' if tuple(c.values()) == exp else '# DIFFERS', '(expected %s)' % (exp,))
    with open(Z.HERE + '/passers_%d.txt' % MA, 'w') as f:
        for m, n in passers:
            f.write('%d %d %s %s\n' % ((m, n) + crit(m, n)))
    if MB:
        g = collections.Counter()
        for m in range(2, MB + 1):
            for n in range(1, m):
                if math.gcd(m, n) != 1 or Z.exceptional(m, n):
                    continue
                g['ratios'] += 1
                if not Z.h2(m, n):
                    continue
                g['H2'] += 1
                Kp = Z.cand(m, n); Kq = Z.cand(*Z.partner(m, n))
                g['E on a side'] += (not Kp) or (not Kq)
        print('m <= %d: %s' % (MB, dict(g)))
