# Written by an AI model (agent G1C), not read by a person.
#
# Extension of eta20_check.py (same criterion, same author, imports its functions):
#  (1) eta_20 and row1 at the three triple points at infinity P1, P2, P3 (centres of the pencils x = c, y = c,
#      x + y = c) and along the line at infinity beta = 0 (not a branch line: no pole allowed);
#  (2) the twelve exact degree-24 tensors of round 17 (new24_exact.json: A_k = W_k Q_k) on the nine cell lines,
#      at the five affine triple points, at P1, P2, P3 and along the line at infinity.
#
# Charts at infinity: (x, y) = (a/q, b/q) with (a, b) = (p, 1) for P1, (1, p) for P2, (1, p - 1) for P3, so that the
# point is (p, q) = (0, 0) and the line at infinity is q = 0.  With A_k(a/q, b/q) = At_k(p,q)/q^M (M = max degree),
# dx = (q da - a dq)/q^2, Den = Nden/q^9:
#     eta = q^(9m/2 - 2m - M) * sum_k At_k (q da - a dq)^k (q db - b dq)^(m-k) / Nden^(m/2).
# Regular along q = 0 iff the numerator is divisible by q^e, e = M + 2m - 9m/2.  At the point the three cell lines
# are f1 = X, f2 = Y, f3 = X + Y with p = X + Y and q = Y - X (P1, P2) or q = (Y - X)/2 (P3); Nden = 4 X Y (X+Y) * U.
#
# Usage: python3 -I check_more.py new20_exact.json new24_exact.json > check_more.txt

import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eta20_check as ec
from fractions import Fraction
from sympy.polys.rings import ring
from sympy import QQ, ZZ
from sympy.polys.polyerrors import ExactQuotientFailed

T0 = time.time()
Rpq, P, Q, DP, DQ = ring('p q dp dq', QQ)
Rxy, XX, YY = ring('x y', ZZ)

def to_ring_xy(Ad):
    f = Rxy(0)
    for (a, b), c in Ad.items():
        f += Rxy(int(c)) * XX**a * YY**b
    return f

def from_ring(f):
    return {mon: int(c) for mon, c in f.terms()}

def load24(path):
    d = json.loads(open(path).read().split('\n', 1)[1])
    out = {}
    for nm, T in d['tensors'].items():
        A = []
        for k in range(25):
            Qk = {tuple(map(int, s.split(','))): int(c) for s, c in T.get(str(k), {}).items()}
            e1 = 12 - k // 2
            e2 = 12 - (24 - k) // 2
            W = (XX**3 - XX)**e1 * (YY**3 - YY)**e2
            A.append(from_ring(W * to_ring_xy(Qk)))
        out[nm] = A
    return out

def infinity_check(A, m, which, label):
    """which in ('P1','P2','P3'). Returns (line_at_infinity_ok, holomorphic, regular)."""
    M = max(a + b for Ak in A for (a, b) in Ak)
    if which == 'P1':
        a, b, da, db = P, Rpq(1), DP, Rpq(0)
    elif which == 'P2':
        a, b, da, db = Rpq(1), P, Rpq(0), DP
    else:
        a, b, da, db = Rpq(1), P - 1, Rpq(0), DP
    fx = Q * da - a * DQ
    fy = Q * db - b * DQ
    num = Rpq(0)
    apw, bpw, qpw = {0: Rpq(1)}, {0: Rpq(1)}, {0: Rpq(1)}
    def pw(cache, base, n):
        if n not in cache:
            cache[n] = base ** n
        return cache[n]
    for k in range(m + 1):
        if not A[k]:
            continue
        At = Rpq(0)
        for (i, j), c in A[k].items():
            At += Rpq(c) * pw(apw, a, i) * pw(bpw, b, j) * pw(qpw, Q, M - i - j)
        num += At * fx**k * fy**(m - k)
    e = M + 2 * m - (9 * m) // 2
    minq = min(mon[1] for mon in num.monoms())
    line_ok = minq >= e
    # node: keep the part of num / q^e of (p,q)-degree <= Dtop, substitute p, q by X, Y
    Ptot = 3 * (m // 2)
    Dtop = (4 * Ptot - 2 * m) // 4
    lowterms = {}
    for mon, c in num.terms():
        i, j, s, t = mon
        jj = j - e
        if i + jj <= Dtop:
            lowterms[(i, jj, s, t)] = c
    # substitution p = X + Y, q = Y - X (or (Y - X)/2), dp = dX + dY, dq = dY - dX (or /2)
    R2, X, Y, dX, dY = ring('X Y dX dY', QQ)
    half = QQ(1, 2) if which == 'P3' else QQ(1)
    ps, qs = X + Y, (Y - X) * half
    dps, dqs = dX + dY, (dY - dX) * half
    loc = R2(0)
    # negative q-powers (jj < 0) would mean a pole along q = 0 near the point: caught by line_ok, skipped here
    for (i, jj, s, t), c in lowterms.items():
        if jj >= 0:
            loc += R2(c) * ps**i * qs**jj * dps**s * dqs**t
    # unit U = Nden / (X Y (X+Y)) as a polynomial in X, Y
    Nden_pq = (a**3 - a * Q**2) * (b**3 - b * Q**2) * ((a + b)**3 - 4 * (a + b) * Q**2)
    Rl, Xl, Yl = ring('X Y', QQ)
    Nl = Rl(0)
    for mon, c in Nden_pq.terms():
        i, j, s, t = mon
        Nl += Rl(c) * (Xl + Yl)**i * ((Yl - Xl) * (QQ(1, 2) if which == 'P3' else QQ(1)))**j
    Uloc = Nl.exquo(Xl * Yl * (Xl + Yl))
    Ud = {mon: Fraction(int(c.numerator), int(c.denominator)) for mon, c in Uloc.terms()}
    Uinv = ec.series_inv_pow(Ud, m // 2, Dtop)
    # numerators per dX^k dY^(m-k), as dicts in X, Y
    S_k = [dict() for _ in range(m + 1)]
    for mon, c in loc.terms():
        i, j, s, t = mon
        if s + t != m:
            continue
        S_k[s][(i, j)] = S_k[s].get((i, j), Fraction(0)) + Fraction(int(c.numerator), int(c.denominator))
    S_k = [ec.mul_trunc(sk, Uinv, Dtop) for sk in S_k]
    S_k = [{kk: v for kk, v in sk.items() if v != 0} for sk in S_k]
    # reuse the node machinery of eta20_check with the shifted data already at the origin:
    # node_check expects polynomial numerators and line data; call its core by giving zero shift and no other lines
    holo, reg = node_core(S_k, m, Ptot, Dtop, label + ' at ' + which)
    print('  [%s] line at infinity (chart of %s): numerator divisible by q^%d: %s (min q-power %d)' % (label, which, e, line_ok, minq))
    return line_ok, holo, reg

def node_core(S_k, m, Ptot, Dtop, label):
    Xi, Yi, dXi, dYi, theta = ec.Xi, ec.Yi, ec.dXi, ec.dYi, ec.theta
    Rx = ec.Rx
    Qloc = Xi**(m // 2) * Yi**(m // 2) * (Xi + Yi)**(m // 2)
    holo, reg = True, True
    report = []
    mind = min((a + b for sk in S_k for (a, b) in sk), default=None)
    for D in range(0, Dtop + 1):
        nu = 4 * D + 3 * m - 4 * Ptot
        if nu >= m:
            break
        N = Rx(0)
        for k in range(m + 1):
            part = [(mon, v) for mon, v in S_k[k].items() if mon[0] + mon[1] == D]
            if not part:
                continue
            s = Rx(0)
            for (a, b), v in part:
                s += Rx(QQ(v.numerator, v.denominator)) * Xi**a * Yi**b
            N += s * dXi**k * dYi**(m - k)
        if N == 0:
            continue
        if nu < 0:
            holo = False
            report.append('D=%d nu=%d: pole' % (D, nu))
            continue
        try:
            T = N.exquo(Qloc)
        except ExactQuotientFailed:
            holo = False
            report.append('D=%d nu=%d: not divisible by the local line factors' % (D, nu))
            continue
        r = (m - nu) // 2
        try:
            T.exquo(theta**r); th = True
        except ExactQuotientFailed:
            th = False
        cm = ec.chart_minpow(T, m)
        if th != (cm >= 0):
            report.append('D=%d: criteria DISAGREE' % D)
        reg = reg and th and cm >= 0
        report.append('D=%d nu=%d: theta^%d divides: %s; chart min v-power: %s' % (D, nu, r, th, cm))
    print('  [%s] min local degree %s; %s' % (label, mind, '; '.join(report) if report else 'all weights >= m'))
    print('  [%s]   holomorphic: %s ; regular on V~ near the node: %s' % (label, holo, holo and reg))
    return holo, holo and reg

def main():
    print('Written by an AI model (agent G1C), not read by a person.')
    print('check_more.py: eta20/row1 at infinity; the 12 exact degree-24 tensors everywhere (own criterion).')
    data20 = ec.load(sys.argv[1])
    summary = []
    print('\nPart 1. eta20 and row1 at P1, P2, P3 and along the line at infinity (m = 20).')
    for key in ('eta20', 'row1'):
        for w in ('P1', 'P2', 'P3'):
            r = infinity_check(data20[key], 20, w, key)
            summary.append((key, w, r))
        print('  time %.1f s' % (time.time() - T0))
    # negative control: a tensor with a pole along the line at infinity: eta20 times (x+y+5)/(x+y+5) is not
    # polynomial; instead multiply A_k by 1 + x (raises the degree: forbidden at infinity)
    bad = [dict() for _ in range(21)]
    for k in range(21):
        for (a, b), c in data20['eta20'][k].items():
            bad[k][(a, b)] = bad[k].get((a, b), 0) + c
            bad[k][(a + 1, b)] = bad[k].get((a + 1, b), 0) + c
    r = infinity_check(bad, 20, 'P1', 'eta20*(1+x) [NEGATIVE control]')
    summary.append(('eta20*(1+x)', 'P1', r))
    print('\nPart 2. The 12 exact degree-24 tensors (m = 24).')
    d24 = load24(sys.argv[2])
    print('  loaded and expanded (A_k = W_k Q_k), time %.1f s' % (time.time() - T0))
    poles24 = {l: 12 for l in ec.ALL}
    for nm in sorted(d24):
        A = d24[nm]
        okl = ec.line_checks(A, 24, nm)
        summary.append((nm, 'lines', okl))
        for (x0, y0) in ((0, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
            r = ec.node(A, 24, x0, y0, poles24, nm)
            summary.append((nm, (x0, y0), r))
        for w in ('P1', 'P2', 'P3'):
            r = infinity_check(A, 24, w, nm)
            summary.append((nm, w, r))
        print('  time %.1f s' % (time.time() - T0))
    print('\nSummary (lines: True = all nine cell lines pass; nodes: (holomorphic, regular); infinity: (line at infinity ok, holomorphic, regular))')
    for s in summary:
        print('  ', s)
    allok = all((s[2] if isinstance(s[2], bool) else all(s[2])) for s in summary if 'NEGATIVE' not in str(s[0]) and s[0] != 'eta20*(1+x)')
    print('  all positive items pass:', allok)
    print('  negative control fails (expected):', not all(summary[[s[0] for s in summary].index('eta20*(1+x)')][2]))
    print('  total time %.1f s' % (time.time() - T0))

if __name__ == '__main__':
    main()
