#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""Nine squares, centre root p^k q^l: fast exact test per case through the FIRST STEP (Lemma FS of NINE_TWO_PRIMES.md).

Same cases and polynomials P1, P2 as nine2.py.  Lemma FS: P_j(z0, w0) = B_j(w0) mod pi^(2g), B_j(w) = P_j(0, w),
g = k - alpha(S2) >= 1, so p^(2g) | ResB := Res_w(B1, B2); likewise q^(2h) | ResB' := Res_z(B1', B2'), B_j'(z) = P_j(z, 0),
h = l - |beta(S1)| >= 1.  Per case and side (z side shown; w side symmetric):
  - if ResB != 0, the admissible p are the primes p = 1 mod 4 with p^(2g) | ResB (a finite list, often empty);
  - for each such p and each Gaussian prime pi above it, z0 = (pi/pibar)^2 is fixed and the case needs a common root
    w0 of P1(z0, w), P2(z0, w) in Q(i); their gcd over Q(i) is computed and its roots in Q(i) other than the torsion
    values {+-1, +-i} are reported (ROOT).  A side with ResB != 0 and no ROOT closes the case.
  - if ResB = 0 the side is 'unrestricted' (pattern A of the note).
A case with both sides unrestricted is family (i) ({S1, S2} = {a, b}); it is closed by Proposition A (a written
proof), and with --full it is also decided by the full resultants of nine2.py.
Usage: nine2fast.py KMAX LMAX [--kmin K --lmin L] [--full] [--write]  (summary per (k, l); compares with
       nine2fast_<kmin>_<lmin>_<KMAX>_<LMAX>[_full].txt if present, '# matches').
"""
import sys, os, itertools, argparse, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(400 * 10**6)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nine2 as N
z, w, I = N.z, N.w, N.I
NF = pari('nfinit(y^2+1)')

def to_nf(P, v):
    """Polynomial in v with exact complex rational coefficients -> polynomial over Q(y), y^2 = -1."""
    d = int(pari.poldegree(P, v))
    y = pari('Mod(y, y^2+1)')
    out = pari(0)
    for i in range(d + 1):
        c = pari.polcoef(P, i, v)
        out += (pari.real(c) + pari.imag(c) * y) * v**i
    return out

def admissible(rc, pbad):
    """rc in Q(i), |rc| = 1, not torsion: is its denominator q^2 with q prime = 1 mod 4, q != pbad?  (Every
    (sigma/sigmabar)^2 = sigma^4/q^2 has this denominator; over-inclusive by design.)"""
    D = int(pari.denominator(pari.real(rc)) * pari.denominator(pari.imag(rc)) / pari.gcd(
        pari.denominator(pari.real(rc)), pari.denominator(pari.imag(rc))))
    if pari.norm(rc) != 1: return False
    s = int(pari.sqrtint(D))
    return s * s == D and s != pbad and s % 4 == 1 and bool(pari.isprime(s))

def roots_Qi(P1s, P2s, v, pbad=None):
    """Common roots in Q(i) of two univariate polynomials (exact complex rational coefficients) in v, other than
    0, +-1, +-i; with pbad given, split into admissible (denominator q^2, q prime = 1 mod 4, q != pbad) and others."""
    assert not (P1s == 0 and P2s == 0), 'vertical common component: CURVE'
    g = pari.gcd(P1s, P2s)
    if pari.poldegree(g, v) <= 0: return []
    gn = pari.lift(to_nf(g, v))
    gn = pari.subst(gn, v, pari('x'))
    rts = pari.nfroots(NF, gn)
    out = []
    for r in rts:
        r = pari.lift(r)
        rc = pari.subst(r, pari('y'), I)
        if rc in (1, -1, I, -I) or rc == 0: continue
        if pbad is None or admissible(rc, pbad): out.append(str(rc))
        else: NONADM.append(str(rc))
    return out

NONADM = []

def side(P1, P2, B1, B2, var, other, gap):
    """First step on one side. var: the variable eliminated by the first step (w for the z side)."""
    R = pari.polresultant(B1, B2, var)
    if R == 0: return 'unrestricted', [], []
    R = abs(int(R))
    cps = []
    if R > 1:
        fa = pari.factor(R)
        for i in range(int(pari.matsize(fa)[0])):
            p, e = int(fa[i, 0]), int(fa[i, 1])
            if p % 4 == 1 and e >= 2 * gap: cps.append(p)
    roots = []
    for p in cps:
        a, b = N.two_squares(p)
        for xi in (a + b * I, a - b * I):
            x0 = (xi / pari.conj(xi))**2
            r = roots_Qi(pari.subst(P1, other, x0), pari.subst(P2, other, x0), var, p)
            if r: roots.append((p, str(x0), r))
    return 'restricted', cps, roots

def run_case(k, l, S1, S2, perm, signs, full=False):
    P1, P2 = N.polys(k, l, perm, signs)
    g = k - S2[0]; h = l - abs(S1[1])
    B1, B2 = pari.subst(P1, z, 0), pari.subst(P2, z, 0)      # polynomials in w
    C1, C2 = pari.subst(P1, w, 0), pari.subst(P2, w, 0)      # polynomials in z
    zs = side(P1, P2, B1, B2, w, z, g)       # z side: p restricted by Res_w(B1, B2), then z0 fixed, gcd in w
    ws = side(P1, P2, C1, C2, z, w, h)       # w side: q restricted by Res_z(C1, C2), then w0 fixed, gcd in z
    res = dict(fam=N.family(S1, S2, perm), z=zs, w=ws)
    if zs[0] == 'unrestricted' and ws[0] == 'unrestricted':
        assert set(res['fam']) == set('ab'), ('both sides unrestricted outside family (i)', k, l, perm, signs)
        if full:
            key = canon(P1, P2, l)
            if key not in CACHE:
                CACHE[key] = N.run_case(k, l, S1, S2, perm, signs)
            res['full'] = CACHE[key]
    return res

CACHE = {}

def canon(P1, P2, l):
    """Key of the pair {+-P1, +-P2} up to order and sign, and up to w -> 1/w (times w^(2l)).  Cases with equal keys
    have the same common zero set, or images under w -> 1/w; (sigma/sigmabar)^2 -> its inverse, still admissible."""
    def one(A, B):
        a = min(str(A), str(-A)); b = min(str(B), str(-B))
        return tuple(sorted((a, b)))
    rev = lambda P: pari.subst(P, w, 1 / w) * w**(2 * l)
    return min(one(P1, P2), one(rev(P1), rev(P2)))

def run(kmin, lmin, kmax, lmax, full=False, details=None, jobs=1):
    pairs = [(k, l) for k in range(kmin, kmax + 1) for l in range(lmin, lmax + 1)]
    if jobs > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(jobs) as pool:
            res = pool.starmap(run_kl, [(k, l, full, None) for (k, l) in pairs], chunksize=1)
        for line, t in res: print(line, '# %.1fs' % t, flush=True)
        return [line for line, t in res]
    lines = []
    for (k, l) in pairs:
        line, t = run_kl(k, l, full, details)
        print(line, '# %.1fs' % t, flush=True)
        lines.append(line)
    return lines

def run_kl(k, l, full, details):
    CACHE.clear()
    st = dict(cases=0, famI=0, zclosed1=0, wclosed1=0, zcandcases=0, wcandcases=0, zroot=0, wroot=0,
              open=0, fullopen=0)
    zp, wp = {}, {}
    t0 = time.time()
    for S1, S2, perm, signs in N.cases(k, l):
        r = run_case(k, l, S1, S2, perm, signs, full)
        st['cases'] += 1
        zs, ws = r['z'], r['w']
        closed_z = zs[0] == 'restricted' and not zs[2]
        closed_w = ws[0] == 'restricted' and not ws[2]
        if zs[0] == 'restricted' and not zs[1]: st['zclosed1'] += 1
        if ws[0] == 'restricted' and not ws[1]: st['wclosed1'] += 1
        if zs[1]: st['zcandcases'] += 1
        if ws[1]: st['wcandcases'] += 1
        for p in zs[1]: zp[p] = zp.get(p, 0) + 1
        for q in ws[1]: wp[q] = wp.get(q, 0) + 1
        st['zroot'] += bool(zs[2]); st['wroot'] += bool(ws[2])
        if zs[0] == 'unrestricted' and ws[0] == 'unrestricted':
            st['famI'] += 1
            if full:
                fr = r['full']
                if fr['gtype'] == 'curve' or (fr['zroots'] and fr['wroots']): st['fullopen'] += 1
        elif not (closed_z or closed_w):
            st['open'] += 1
            if details: details.write('OPEN %d %d %s %s %s %s %s\n' % (k, l, S1, S2, perm, signs, r))
        if details and (zs[2] or ws[2]):
            details.write('ROOT %d %d %s %s %s %s %s\n' % (k, l, S1, S2, perm, signs, r))
    fmt = lambda d: '{' + ','.join('%d:%d' % (p, d[p]) for p in sorted(d)) + '}'
    line = ('k=%d l=%d cases=%d famI=%d zclosed_by_first_step=%d wclosed_by_first_step=%d zcandcases=%d '
            'wcandcases=%d zprimes=%s wprimes=%s zroot=%d wroot=%d open=%d' % (
                k, l, st['cases'], st['famI'], st['zclosed1'], st['wclosed1'], st['zcandcases'],
                st['wcandcases'], fmt(zp), fmt(wp), st['zroot'], st['wroot'], st['open']))
    if full: line += ' famI_full_open=%d' % st['fullopen']
    line += ' nonadmissible_roots=%d' % len(NONADM); NONADM.clear()
    if full: line += ' famI_distinct=%d' % len(CACHE)
    return line, time.time() - t0

def negative():
    """Planted controls for the fast path: (1) for a fixed (p, q) the gcd step must find w0 when the pair is
    forced to vanish at (z0, w0); (2) the first step must flag p when B1, B2 are given a common root mod p^2."""
    ok = 0
    for p, q in ((13, 29), (5, 17), (17, 5)):
        a, b = N.two_squares(p); c, d = N.two_squares(q)
        z0 = ((a + b * I) / (a - b * I))**2; w0 = ((c + d * I) / (c - d * I))**2
        m = p * p * z**2 - 2 * int(pari.real((a + b * I)**4)) * z + p * p
        n = q * q * w**2 - 2 * int(pari.real((c + d * I)**4)) * w + q * q
        A1 = m * (z**3 + w + 2) + n * (z * w - 3); A2 = m * (w**2 - z) + n * (z**2 + 1)
        r = roots_Qi(pari.subst(A1, z, z0), pari.subst(A2, z, z0), w)
        assert str(w0) in r, ('planted gcd', p, q, r)
        ok += 1
        # (2): B1 = w - c0, B2 = w^2 - c0^2 + p^2 (common root mod p^2) -> Res divisible by p^2
        B1 = w - 7; B2 = w**2 - 49 + p * p * 3
        R = abs(int(pari.polresultant(B1, B2, w)))
        assert R % (p * p) == 0
        ok += 1
    ok += lemma_fs_check()
    print('negative controls passed:', ok)
    return ok

def vpi(x, pi):
    """pi-adic valuation of a nonzero Gaussian rational x (pi a Gaussian prime of odd prime norm p)."""
    D = int(pari.denominator(pari.real(x)) * pari.denominator(pari.imag(x)) / pari.gcd(
        pari.denominator(pari.real(x)), pari.denominator(pari.imag(x))))
    u = x * D; p = int(pari.norm(pi)); c = 0
    while D % p == 0: D //= p; c -= 1
    while True:
        t = u / pi
        if pari.denominator(pari.real(t)) == 1 and pari.denominator(pari.imag(t)) == 1: u = t; c += 1
        else: return c

def lemma_fs_check():
    """Lemma FS on actual points (not solutions): v_pi(P_j(z0,w0) - P_j(0,w0)) >= 2g and
    v_sigma(P_j(z0,w0) - P_j(z0,0)) >= 2h, for (p,q) in three pairs, both choices of pi, sigma, every 7th case with
    k, l <= 3.  Returns 1 if all hold (and at least one equality 2g is attained, so the bound is sharp)."""
    n = sharp = 0
    for p, q in ((5, 13), (29, 17), (13, 37)):
        a, b = N.two_squares(p); c, d = N.two_squares(q)
        for pi in (a + b * I, a - b * I):
            for si in (c + d * I, c - d * I):
                z0 = (pi / pari.conj(pi))**2; w0 = (si / pari.conj(si))**2
                for k in (1, 2, 3):
                    for l in (1, 2, 3):
                        for t, (S1, S2, perm, signs) in enumerate(N.cases(k, l)):
                            if t % 7: continue
                            g = k - S2[0]; h = l - abs(S1[1])
                            for P in N.polys(k, l, perm, signs):
                                val = pari.subst(pari.subst(P, z, z0), w, w0)
                                x = val - pari.subst(pari.subst(P, z, 0), w, w0)
                                y = val - pari.subst(pari.subst(P, w, 0), z, z0)
                                if x != 0:
                                    vx = vpi(x, pi); assert vx >= 2 * g, ('FS pi', p, q, k, l, perm, vx, g)
                                    sharp += (vx == 2 * g)
                                if y != 0:
                                    assert vpi(y, si) >= 2 * h, ('FS sigma', p, q, k, l, perm)
                                n += 1
    assert n > 1000 and sharp > 0
    print('Lemma FS checked on', n, 'evaluations; bound attained', sharp, 'times')
    return 1

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('kmax', nargs='?', type=int, default=2)
    ap.add_argument('lmax', nargs='?', type=int, default=2)
    ap.add_argument('--kmin', type=int, default=1)
    ap.add_argument('--lmin', type=int, default=1)
    ap.add_argument('--full', action='store_true')
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--negative', action='store_true')
    ap.add_argument('--details', default=None)
    ap.add_argument('--jobs', type=int, default=1)
    a = ap.parse_args()
    if a.negative:
        assert negative() == 7; print('# negative ok'); sys.exit(0)
    det = open(a.details, 'w') if a.details else None
    lines = run(a.kmin, a.lmin, a.kmax, a.lmax, a.full, det, a.jobs)
    if det: det.close()
    for line in lines:
        assert ' zroot=0 ' in line and ' wroot=0 ' in line and ' open=0' in line, line
        if a.full: assert 'famI_full_open=0' in line, line
    here = os.path.dirname(os.path.abspath(__file__))
    ref = os.path.join(here, 'nine2fast_%d_%d_%d_%d%s.txt' % (a.kmin, a.lmin, a.kmax, a.lmax, '_full' if a.full else ''))
    if a.write:
        open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
    elif os.path.exists(ref):
        assert open(ref).read().split('\n')[:-1] == lines, 'mismatch with ' + ref
        print('# matches')
    else:
        print('# no reference file', ref)
