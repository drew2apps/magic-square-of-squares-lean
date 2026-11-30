"""Written by an AI model, not read by a person.

ck_pseudo.py: the mechanism of Theorem M1-H on pseudo-instances, with the reviewer's own local test (ck_lib).

For a degenerate base ratio (m0, n0) and a degenerate point (u0, v0):
    tau0 = classes of the five forms at the point (own square-root search),
    Phi = product of the five norms at the point, D0 = m0 n0 (m0^2 - n0^2) S0 Q1 Q2,
    N = 8 Phi D0 prod_{p <= P} p   with P = 43 (the proof wants P >= 2,370,560: these are PSEUDO-instances).
Family A (the theorem's): (m0 + N k, n0), k = 1..KA.   Family B (to get bad primes in n as well):
    (m0 + N (300 + 7k), n0 + N k), k = 1..KB  (Lemma M1-N covers it: both coordinates are congruent to the base).
Checks, every prime p <= 3000:
 (i)   p <= P or p | D0 Phi ("M1-N primes"): the proof says tau0 is locally soluble, with five forms.  All checked.
 (ii)  other bad primes (p | m n (m^2-n^2) S Q1 Q2): exact test against
        (a) the closed forms: for (4,3) these are the rows of M1-C5 (five classes) and LG-C (four classes); for every
            base the reviewer's general version CK-C (derived in REVIEW_M1.md section 3):
              q = 3 mod 4, q | mn(m^2-n^2): pass.
              q = 1 mod 4, chi = Legendre symbol at q, c2 = (2/q):
                q | m:   chi(dL dU) = 1 [five: and chi(dL d4) = c2]
                q | n:   chi(dL dU) = 1 [five: and chi(dL d4) = 1]
                q | m-n: chi(d0 d8) = 1 [five: and chi(d0 d4) = c2]
                q | m+n: chi(d0 d8) = 1 [five: and chi(d0 d4) = 1]
                q | S:   four classes: chi(d0 d8) = chi(dL dU) = c2;
                         five classes, odd valuation: q = 1 mod 8 and chi(d_j) the same for all five j;
                         five classes, even valuation: no prediction.
                q | Q1, Q2: for the tuples of (4,3): Q1: (2/q) = (7/q) = 1; Q2: (14/q) = 1; other bases: no two-sided
                         prediction.
            Predictions are made for q >= 11 not dividing an entry of the tuple.
        (b) Lemma M1-B (one-sided): q = 1 mod 8 and every entry a square modulo q (and v_q(S) odd if q | S, five
            classes) implies soluble; proved there for q >= 1361 (five) and q >= 29 (four); recorded by range.
 (iii) good primes: the proof claims nothing below 2,370,560 (five) / 67,583 (four); pass counts are recorded and the
       pass rate is compared with the local densities f5, f4 printed in m1_density.txt (base (4,3) only).
Run from the repository root:
    python3 -I experiments/research-pairing/moonshot_m1_check/ck_pseudo.py            (all bases; about 12 min)
    python3 -I experiments/research-pairing/moonshot_m1_check/ck_pseudo.py 0          (one base: 0, 1 or 2)
"""
import sys, pathlib
from math import gcd, isqrt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L

PB = 43
PMAX = 3000
PR = L.primes_upto(PMAX)
BASES = [((4, 3), [(1, 1), (-1, 1)], 200, 200),
         ((12, 5), [(1, 1), (-1, 1)], 200, 100),
         ((7, 1), [(0, 1), (1, 0)], 200, 100)]
PAPER = {29: (0.3333, 0.1667), 41: (0.3333, 0.3333), 61: (0.2903, 0.1935), 101: (0.3333, 0.2353), 197: (0.6970, 0.3485),
         397: (0.6784, 0.4422), 601: (0.9601, 0.7475), 997: (0.8958, 0.7134), 1153: (0.9896, 0.8752)}
M1_TUPLES = {(2, 1, 1, 7, 2), (2, 1, 14, 2, 1)}


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


def chi(a, q):
    a %= q
    if a == 0:
        return 0
    return 1 if pow(a, (q - 1)//2, q) == 1 else -1


def kind_of(m, n, p):
    for name, val in (('m', m), ('n', n), ('m-n', m - n), ('m+n', m + n), ('S', m*m + n*n), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))):
        if val % p == 0:
            return name, L.vp(val, p)
    return None, 0


def closed(kind, val, q, d, five):
    """The closed forms (a) of the docstring: True / False / None (no prediction)."""
    d0, d8, dL, dU, d4 = d
    used = d if five else d[:4]
    if q < 11 or any(x % q == 0 for x in used):
        return None
    if q % 4 == 3:
        return True if kind in ('m', 'n', 'm-n', 'm+n') else None
    c2 = chi(2, q)
    if kind == 'm':
        return chi(dL*dU, q) == 1 and (not five or chi(dL*d4, q) == c2)
    if kind == 'n':
        return chi(dL*dU, q) == 1 and (not five or chi(dL*d4, q) == 1)
    if kind == 'm-n':
        return chi(d0*d8, q) == 1 and (not five or chi(d0*d4, q) == c2)
    if kind == 'm+n':
        return chi(d0*d8, q) == 1 and (not five or chi(d0*d4, q) == 1)
    if kind == 'S':
        if not five:
            return chi(d0*d8, q) == c2 and chi(dL*dU, q) == c2
        if val % 2 == 0:
            return None
        return c2 == 1 and len({chi(x, q) for x in d}) == 1
    if tuple(d) in M1_TUPLES:
        if kind == 'Q1':
            return chi(2, q) == 1 and chi(7, q) == 1
        if kind == 'Q2':
            return chi(14, q) == 1
    return None


def m1c5(kind, val, q, five):
    """The table of M1-C5 as printed (tuples of (4,3)); None where the table has no entry."""
    if q < 11:
        return None
    if q % 4 == 3:
        return True if kind in ('m', 'n', 'm-n', 'm+n') else None
    s7 = chi(7, q) == 1; q18 = q % 8 == 1
    if kind == 'm':
        return s7
    if kind == 'n':
        return s7 and (q18 or not five)
    if kind in ('m-n', 'm+n'):
        return q18
    if kind == 'S':
        if five:
            return (q18 and s7) if val % 2 else None
        return chi(14, q) == 1
    if kind == 'Q1':
        return q18 and s7
    if kind == 'Q2':
        return chi(14, q) == 1
    return None


def run(base, points, KA, KB):
    okall = True
    m0, n0 = base
    S0 = m0*m0 + n0*n0
    D0 = m0*n0*(m0*m0 - n0*n0)*S0*Q1(m0, n0)*Q2(m0, n0)
    for (u0, v0) in points:
        vals = [L.gval(m0, n0, j, u0, v0) for j in range(5)]
        tau = tuple(L.sqfree_class(z) for z in vals)
        Phi = 1
        for (x, y) in vals:
            Phi *= x*x + y*y
        N = 8*Phi*D0
        for p in PR:
            if p <= PB:
                N *= p
        lift = [p for p in PR if p <= PB or (D0*Phi) % p == 0]
        ratios = [('A', k, m0 + N*k, n0) for k in range(1, KA + 1)] + [('B', k, m0 + N*(300 + 7*k), n0 + N*k) for k in range(1, KB + 1)]
        ratios = [r for r in ratios if gcd(r[2], r[3]) == 1]
        deg = sum(1 for r in ratios if isqrt(r[2]**2 + r[3]**2)**2 == r[2]**2 + r[3]**2 or 2*isqrt((r[2]**2 + r[3]**2)//2)**2 == r[2]**2 + r[3]**2)
        print('base (%d,%d), point (%d,%d), tuple %s; N = 8 Phi D0 prod(p <= %d) has %d digits; M1-N primes <= %d: %s'
              % (m0, n0, u0, v0, tau, PB, len(str(N)), PMAX, lift))
        print('  ratios: %d of family A, %d of family B (coprime), degenerate among them: %d' % (sum(r[0] == 'A' for r in ratios), sum(r[0] == 'B' for r in ratios), deg))
        nlift = 0; slift = 0
        cf = {}; tb = {}; dis = []; b1 = {}; nop = {}
        good = {}; allgood5 = 0; allgood4 = 0; minfail5 = 10**9; minfail4 = 10**9
        for (fam, k, m, n) in ratios:
            f5 = 0; f4 = 0
            for p in PR:
                s5 = L.soluble(m, n, tau, p)
                if p in lift:
                    nlift += 1; slift += s5
                    if not s5:
                        dis.append(('M1-N FAILS', fam, k, p))
                    continue
                s4 = True if s5 else L.soluble(m, n, tau, p, (0, 1, 2, 3))
                kind, val = kind_of(m, n, p)
                if kind is None:
                    g = good.setdefault(p, [0, 0, 0]); g[0] += 1; g[1] += s5; g[2] += s4
                    f5 += not s5; f4 += not s4
                    continue
                for five, s in ((True, s5), (False, s4)):
                    pr = closed(kind, val, p, tau, five)
                    key = (kind, p % 8, five)
                    if pr is None:
                        e = nop.setdefault((kind, five, val % 2), [0, 0]); e[0] += 1; e[1] += s
                    else:
                        e = cf.setdefault(key, [0, 0]); e[0] += 1; e[1] += (pr == s)
                        if pr != s:
                            dis.append(('closed form', fam, k, p, kind, val, 'five' if five else 'four', 'predicted', pr, 'exact', s))
                    if base == (4, 3):
                        pt = m1c5(kind, val, p, five)
                        if pt is not None:
                            e = tb.setdefault(five, [0, 0]); e[0] += 1; e[1] += (pt == s)
                            if pt != s:
                                dis.append(('M1-C5 table', fam, k, p, kind, val, 'five' if five else 'four', 'table', pt, 'exact', s))
                    # Lemma M1-B, one-sided
                    used = tau if five else tau[:4]
                    if p % 8 == 1 and all(chi(x, p) == 1 for x in used) and not (five and kind == 'S' and val % 2 == 0):
                        thr = 1361 if five else 29
                        rg = 'proved range (q >= %d)' % thr if p >= thr else 'below the proved range'
                        e = b1.setdefault((five, rg), [0, 0]); e[0] += 1; e[1] += s
                        if not s and p >= thr:
                            dis.append(('M1-B FAILS', fam, k, p, kind, val, 'five' if five else 'four'))
            allgood5 += f5 == 0; allgood4 += f4 == 0
            minfail5 = min(minfail5, f5); minfail4 = min(minfail4, f4)
        print('  (i) M1-N primes: %d (ratio, prime) cases, tuple locally soluble (five forms) in %d' % (nlift, slift))
        if nlift != slift:
            okall = False
        print('  (ii-a) bad primes 11 <= q <= %d outside the M1-N primes, exact test against the closed forms CK-C:' % PMAX)
        for five in (True, False):
            tot = [0, 0]
            for kind in ('m', 'n', 'm-n', 'm+n', 'S', 'Q1', 'Q2'):
                row = []
                for r8 in (1, 3, 5, 7):
                    e = cf.get((kind, r8, five))
                    if e:
                        row.append('q = %d (8): %d of %d' % (r8, e[1], e[0])); tot[0] += e[0]; tot[1] += e[1]
                if row:
                    print('      %s classes, q | %-3s agree: %s' % ('five' if five else 'four', kind, '; '.join(row)))
            print('      %s classes, total: %d of %d agree' % ('five' if five else 'four', tot[1], tot[0]))
            if tot[0] != tot[1]:
                okall = False
        if base == (4, 3):
            for five in (True, False):
                e = tb.get(five, [0, 0])
                print('      the table of M1-C5 as printed, %s: %d of %d agree' % ('five classes' if five else 'four-class column (LG-C)', e[1], e[0]))
        for key in sorted(nop):
            print('      no prediction: q | %-3s, %s classes, valuation %s: %d cases, soluble %d' % (key[0], 'five' if key[1] else 'four', 'odd' if key[2] else 'even', nop[key][0], nop[key][1]))
        print('  (ii-b) Lemma M1-B (q = 1 mod 8, all entries squares mod q): soluble / cases')
        for key in sorted(b1):
            print('      %s classes, %s: %d / %d' % ('five' if key[0] else 'four', key[1], b1[key][1], b1[key][0]))
        ng = sum(g[0] for g in good.values()); n5 = sum(g[1] for g in good.values()); n4 = sum(g[2] for g in good.values())
        lo = [p for p in good if p <= 1153]; hi = [p for p in good if p > 1153]
        print('  (iii) good primes <= %d outside the M1-N primes: %d (ratio, prime) cases; five classes pass %d, four classes pass %d' % (PMAX, ng, n5, n4))
        print('      primes <= 1153: cases %d, five pass %d, four pass %d;  primes in (1153, %d]: cases %d, five fail %d, four fail %d'
              % (sum(good[p][0] for p in lo), sum(good[p][1] for p in lo), sum(good[p][2] for p in lo), PMAX,
                 sum(good[p][0] for p in hi), sum(good[p][0] - good[p][1] for p in hi), sum(good[p][0] - good[p][2] for p in hi)))
        last5 = max([p for p in good if good[p][1] < good[p][0]], default=None)
        last4 = max([p for p in good if good[p][2] < good[p][0]], default=None)
        print('      largest good prime with a failure: five classes %s, four classes %s' % (last5, last4))
        print('      ratios passing every good prime <= %d: five classes %d, four classes %d of %d; least number of failing good primes for one ratio: five %d, four %d'
              % (PMAX, allgood5, allgood4, len(ratios), minfail5, minfail4))
        if base == (4, 3):
            row = []
            for p in sorted(PAPER):
                if p in good:
                    g = good[p]
                    row.append('%d: %.3f/%.3f (paper %.4f/%.4f)' % (p, g[2]/g[0], g[1]/g[0], PAPER[p][0], PAPER[p][1]))
            print('      pass rate four/five at good residues against f4/f5 of m1_density.txt (those are over all of P^1(F_p)): ' + '; '.join(row))
        nd = len(dis)
        print('  disagreements: %d' % nd)
        for x in dis[:12]:
            print('      ', x)
        if any(x[0] != 'closed form' and x[0] != 'M1-C5 table' for x in dis):
            okall = False
        sys.stdout.flush()
    return okall


if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]] or list(range(len(BASES)))
    ok = True
    for i in sel:
        ok &= run(*BASES[i])
    print('# matches' if ok else '# DIFFERS')
