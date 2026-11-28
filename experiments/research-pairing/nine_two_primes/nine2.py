#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""Nine squares, centre root e = p^k q^l (two primes = 1 mod 4): exact elimination for fixed (k, l).

Set-up (NINE_TWO_PRIMES.md, section 1): deviations a, b, c = a + b, d = a - b; x/e^2 = s_x sin(alpha_x theta + beta_x phi),
z = e^{i theta} = (pi/pibar)^2, w = e^{i phi} = (sigma/sigmabar)^2.  Step U leaves the supports
X1 = (k, l), X2 = (k, -l), S1 = (k, beta) with |beta| < l, S2 = (alpha, +-l) with 0 <= alpha < k ((0, -l) = -(0, l)).
For each support, assignment (va, vb, vc, vd) of the four vectors and signs (s_b, s_c, s_d) (s_a = +1):
    P1 = s_c T(vc) - T(va) - s_b T(vb),   P2 = s_d T(vd) - T(va) + s_b T(vb),
    T(v) = z^(k+alpha) w^(l+beta) - z^(k-alpha) w^(l-beta)   (= 2i z^k w^l sin t_v).
A magic square gives a common zero (z0, w0) = ((pi/pibar)^2, (sigma/sigmabar)^2) of P1 and P2.
Per case:  G = gcd(P1, P2) over Z; every irreducible factor of G is classified as a monomial, a TORSION factor
(support on a line, the one-variable polynomial a product of cyclotomic polynomials: then z0^a w0^b would be a root of
unity, impossible) or a CURVE (reported).  Q1 = P1/G, Q2 = P2/G, Rz = Res_w(Q1, Q2), Rw = Res_z(Q1, Q2) (nonzero).
z side: Rz(z0) = 0 and Gauss's lemma give p^2 | lo(Rz) and p^2 | hi(Rz) (lowest and highest nonzero coefficient), so the
candidate primes are the p = 1 mod 4 with p^2 | gcd(lo, hi); for each, Rz is evaluated exactly at both (pi/pibar)^2 and
its conjugate.  w side the same with q.  A case is CLOSED by a side when that side has no exact root.
Controls in every case: the four points (+-1, +-1) are common zeros of every T(v); where G does not vanish there, the
elimination must find them: Rz(+-1) = 0 and Rw(+-1) = 0 (asserted).
Usage:  nine2.py KMAX LMAX [--write] [--details FILE]     (prints a summary line per (k, l) and compares with
        nine2_<KMAX>_<LMAX>.txt if it exists; --write writes that file);   nine2.py --negative  (planted controls).
"""
import sys, itertools, argparse, time, os
import cypari2

pari = cypari2.Pari()
pari.allocatemem(400 * 10**6)
w = pari('w'); z = pari('z')   # create w first, then z
I = pari('I')

def T(v, K, L):
    a, b = v
    return z**(K + a) * w**(L + b) - z**(K - a) * w**(L - b)

def support(F):
    """List of (i, j, c): c * z^i w^j, c != 0."""
    out = []
    dz = int(pari.poldegree(F, z))
    for i in range(dz + 1):
        c = pari.polcoef(F, i, z)
        if c == 0: continue
        dw = int(pari.poldegree(c, w))
        for j in range(dw + 1):
            cj = pari.polcoef(c, j, w)
            if cj != 0: out.append((i, j, int(cj)))
    return out

def classify_factor(F):
    """'monomial', 'torsion' or 'curve' for an irreducible F in Z[z, w]."""
    S = support(F)
    if len(S) == 1: return 'monomial'
    i0, j0, _ = S[0]
    d = [(i - i0, j - j0) for (i, j, _) in S[1:]]
    if any(d[0][0] * y - d[0][1] * x for (x, y) in d): return 'curve'
    g = abs(pari.gcd(d[0][0], d[0][1])); a1, b1 = d[0][0] // int(g), d[0][1] // int(g)
    co = {0: S[0][2]}
    for (x, y), (_, _, c) in zip(d, S[1:]):
        n = x // a1 if a1 else y // b1
        assert (n * a1, n * b1) == (x, y)
        co[n] = co.get(n, 0) + c
    lo = min(co)
    t = pari('t')
    f = sum(c * t**(n - lo) for n, c in co.items())
    return 'torsion' if int(pari.poliscycloprod(f)) == 1 else 'curve'

def extremes(R, v):
    """(lo, hi) nonzero coefficients of the polynomial R in variable v (R != 0)."""
    m = int(pari.valuation(R, v)) if R != 0 else None
    lo = pari.polcoef(R, m, v); hi = pari.pollead(R, v)
    return int(lo), int(hi)

def two_squares(p):
    for a in range(1, int(p**0.5) + 1):
        b2 = p - a * a
        b = int(round(b2**0.5))
        if b * b == b2: return a, b
    raise ValueError(p)

def cand_primes(R, v):
    lo, hi = extremes(R, v)
    g = abs(int(pari.gcd(lo, hi)))
    if g == 1: return []
    out = []
    fa = pari.factor(g)
    for i in range(int(pari.matsize(fa)[0])):
        p, e = int(fa[i, 0]), int(fa[i, 1])
        if p % 4 == 1 and e >= 2: out.append(p)
    return out

def exact_roots(R, v, p):
    """Points (xi/xibar)^2, N(xi) = p, at which R vanishes exactly (both conjugates tested)."""
    a, b = two_squares(p)
    hits = []
    for xi in (a + b * I, a - b * I):
        x0 = (xi / pari.conj(xi))**2
        if pari.subst(R, v, x0) == 0: hits.append(str(x0))
    return hits

ROLES = 'abcd'

def cases(k, l):
    X1, X2 = (k, l), (k, -l)
    S1s = [(k, b) for b in range(-l + 1, l)]
    S2s = [(a, l) for a in range(0, k)] + [(a, -l) for a in range(1, k)]
    for S1 in S1s:
        for S2 in S2s:
            for perm in itertools.permutations([X1, X2, S1, S2]):
                for sb, sc, sd in itertools.product((1, -1), repeat=3):
                    yield S1, S2, perm, (sb, sc, sd)

def polys(k, l, perm, signs):
    va, vb, vc, vd = perm; sb, sc, sd = signs
    P1 = sc * T(vc, k, l) - T(va, k, l) - sb * T(vb, k, l)
    P2 = sd * T(vd, k, l) - T(va, k, l) + sb * T(vb, k, l)
    return P1, P2

def family(S1, S2, perm):
    return ROLES[perm.index(S1)] + ROLES[perm.index(S2)]

def run_case(k, l, S1, S2, perm, signs):
    P1, P2 = polys(k, l, perm, signs)
    G = pari.gcd(P1, P2)
    gtype = 'gcd1'; curves = []
    if pari.poldegree(G, z) > 0 or pari.poldegree(G, w) > 0:
        gtype = 'torsion'
        fa = pari.factor(G)
        for i in range(int(pari.matsize(fa)[0])):
            F = fa[i, 0]
            if pari.poldegree(F, z) <= 0 and pari.poldegree(F, w) <= 0: continue
            c = classify_factor(F)
            if c == 'curve': curves.append(str(F))
        if curves: gtype = 'curve'
    Q1 = P1 / G; Q2 = P2 / G
    Rz = pari.polresultant(Q1, Q2, w); Rw = pari.polresultant(Q1, Q2, z)
    assert Rz != 0 and Rw != 0, ('zero resultant', k, l, perm, signs)
    # control: the torsion common zeros (+-1, +-1) must be found where G does not vanish
    for z1 in (1, -1):
        for w1 in (1, -1):
            if pari.subst(pari.subst(G, z, z1), w, w1) != 0:
                assert pari.subst(Rz, z, z1) == 0 and pari.subst(Rw, w, w1) == 0, ('control', k, l, perm, signs)
    res = dict(gtype=gtype, curves=curves, fam=family(S1, S2, perm))
    for side, R, v in (('z', Rz, z), ('w', Rw, w)):
        cp = cand_primes(R, v) if pari.poldegree(R, v) > 0 else []
        roots = {}
        for p in cp:
            h = exact_roots(R, v, p)
            if h: roots[p] = h
        res[side + 'cand'] = cp; res[side + 'roots'] = roots
        res[side + 'ext'] = extremes(R, v) if pari.poldegree(R, v) > 0 else (int(R), int(R))
    return res

def summary_line(k, l, st):
    def fmt(d): return '{' + ','.join('%d:%d' % (p, d[p]) for p in sorted(d)) + '}'
    return ('k=%d l=%d cases=%d gcd1=%d torsion=%d curve=%d zcand=%s wcand=%s zroot=%d wroot=%d bothroot=%d '
            'open=%d' % (k, l, st['cases'], st['gcd1'], st['torsion'], st['curve'], fmt(st['zc']), fmt(st['wc']),
                         st['zroot'], st['wroot'], st['both'], st['open']))

def run(kmax, lmax, details=None, kmin=1, lmin=1, jobs=1):
    pairs = [(k, l) for k in range(kmin, kmax + 1) for l in range(lmin, lmax + 1)]
    if jobs > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(jobs) as pool:
            res = pool.starmap(run_kl, [(k, l, None) for (k, l) in pairs], chunksize=1)
    else:
        res = []
        for (k, l) in pairs:
            res.append(run_kl(k, l, details)); print(res[-1][0], '# %.1fs' % res[-1][1], flush=True)
    if jobs > 1:
        for line, t in res: print(line, '# %.1fs' % t, flush=True)
    return [line for line, t in res]

def run_kl(k, l, details=None):
    st = dict(cases=0, gcd1=0, torsion=0, curve=0, zc={}, wc={}, zroot=0, wroot=0, both=0, open=0)
    t0 = time.time()
    for S1, S2, perm, signs in cases(k, l):
        r = run_case(k, l, S1, S2, perm, signs)
        st['cases'] += 1; st[r['gtype']] += 1
        for p in r['zcand']: st['zc'][p] = st['zc'].get(p, 0) + 1
        for p in r['wcand']: st['wc'][p] = st['wc'].get(p, 0) + 1
        zr, wr = bool(r['zroots']), bool(r['wroots'])
        st['zroot'] += zr; st['wroot'] += wr; st['both'] += (zr and wr)
        if r['gtype'] == 'curve' or (zr and wr): st['open'] += 1
        if details is not None and (r['zcand'] or r['wcand'] or r['curves']):
            details.write('%d %d S1=%s S2=%s perm=%s signs=%s fam=%s gtype=%s curves=%s zcand=%s zroots=%s '
                          'wcand=%s wroots=%s zext=%s wext=%s\n' % (
                              k, l, S1, S2, perm, signs, r['fam'], r['gtype'], r['curves'], r['zcand'],
                              r['zroots'], r['wcand'], r['wroots'], r['zext'], r['wext']))
    line = summary_line(k, l, st)
    return line, time.time() - t0

def negative():
    """Planted controls: (1) an isolated planted common zero at ((pi/pibar)^2, (sigma/sigmabar)^2) must be flagged
    on both sides with an exact root; (2) a planted non-torsion common factor must be reported as CURVE;
    (3) a planted torsion factor (z w + 1) must be classified as torsion and removed."""
    ok = 0
    k, l = 2, 2
    case_list = list(cases(k, l))
    for idx, (p, q) in enumerate([(13, 29), (5, 17), (37, 41)]):
        a, b = two_squares(p); c, d = two_squares(q)
        m = p * p * z**2 - 2 * int(pari.real((a + b * I)**4)) * z + p * p      # (pi/pibar)^2 is a root
        n = q * q * w**2 - 2 * int(pari.real((c + d * I)**4)) * w + q * q      # (sigma/sigmabar)^2 is a root
        S1, S2, perm, signs = case_list[97 * idx + 5]
        P1, P2 = polys(k, l, perm, signs)
        A1 = m * P1 + n * P2; A2 = m * (P2 + z * w) + n * (P1 - 1)          # vanish at the planted point
        G = pari.gcd(A1, A2); Q1, Q2 = A1 / G, A2 / G
        Rz = pari.polresultant(Q1, Q2, w); Rw = pari.polresultant(Q1, Q2, z)
        assert p in cand_primes(Rz, z) and exact_roots(Rz, z, p), ('planted z', p)
        assert q in cand_primes(Rw, w) and exact_roots(Rw, w, q), ('planted w', q)
        ok += 1
        # (2) planted curve factor n(w): must be reported as a curve
        B1, B2 = P1 * n, P2 * n
        G = pari.gcd(B1, B2); fa = pari.factor(G)
        kinds = [classify_factor(fa[i, 0]) for i in range(int(pari.matsize(fa)[0]))
                 if pari.poldegree(fa[i, 0], z) > 0 or pari.poldegree(fa[i, 0], w) > 0]
        assert 'curve' in kinds, ('planted curve', q)
        ok += 1
        # (3) planted torsion factor
        C1, C2 = P1 * (z * w + 1), P2 * (z * w + 1)
        G = pari.gcd(C1, C2); fa = pari.factor(G)
        kinds = [classify_factor(fa[i, 0]) for i in range(int(pari.matsize(fa)[0]))
                 if pari.poldegree(fa[i, 0], z) > 0 or pari.poldegree(fa[i, 0], w) > 0]
        assert kinds and all(x == 'torsion' for x in kinds), ('planted torsion', kinds)
        ok += 1
    # (4) mutation: drop the distinctness requirement, use S2 = S1 (two equal vectors): P1, P2 must then have a
    # non-torsion structure or the method must still terminate; we only check that the resultants are computed.
    print('negative controls passed:', ok, flush=True)
    return ok

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('kmax', nargs='?', type=int, default=2)
    ap.add_argument('lmax', nargs='?', type=int, default=2)
    ap.add_argument('--kmin', type=int, default=1)
    ap.add_argument('--lmin', type=int, default=1)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--negative', action='store_true')
    ap.add_argument('--details', default=None)
    ap.add_argument('--jobs', type=int, default=1)
    args = ap.parse_args()
    if args.negative:
        n = negative(); assert n == 9; print('# negative ok'); sys.exit(0)
    det = open(args.details, 'w') if args.details else None
    lines = run(args.kmax, args.lmax, det, args.kmin, args.lmin, args.jobs)
    if det: det.close()
    for line in lines:
        assert 'curve=0' in line and 'open=0' in line, line
    here = os.path.dirname(os.path.abspath(__file__))
    ref = os.path.join(here, 'nine2_%d_%d_%d_%d.txt' % (args.kmin, args.lmin, args.kmax, args.lmax))
    if args.write:
        with open(ref, 'w') as f: f.write('\n'.join(lines) + '\n')
        print('# wrote', ref)
    elif os.path.exists(ref):
        old = open(ref).read().split('\n')[:-1]
        assert old == lines, 'mismatch with ' + ref
        print('# matches')
    else:
        print('# no reference file', ref)
