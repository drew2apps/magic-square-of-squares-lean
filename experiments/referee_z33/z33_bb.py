# Written by an AI model (z33), not read by a person.
# Independent re-implementation (from the prose of NINE_TWO_PRIMES.md §1.5 and §4, not from n9's code) of the
# pattern-BB step of Theorem 124: g = h = 1, {X1, X2} = {a, b}, {S1, S2} = {c, d}, every sign, every ordered pair
# of distinct primes from PSET, *no* FS2 filter.  For each case decide whether P1 = P2 = 0 at
# (z0, w0) = ((pi/pibar)^2, (sigma/sigmabar)^2).
# Method: map Z[i][1/(pibar*sigmabar)] -> F_ell for two primes ell = 1 mod 4 (i -> sqrt(-1)); a non-zero image
# proves non-vanishing.  Any case that vanishes mod both ells is decided exactly in Z[i] (denominators cleared).
# Usage: python3 -I z33_bb.py KMAX LMAX [--plant]
import sys

def gauss_prime(p):
    for a in range(1, int(p ** 0.5) + 1):
        b2 = p - a * a
        b = int(round(b2 ** 0.5))
        for bb in (b - 1, b, b + 1):
            if bb > 0 and bb * bb == b2:
                return (a, bb)
    raise ValueError(p)

def sqrtm1(ell):
    for g in range(2, 1000):
        r = pow(g, (ell - 1) // 4, ell)
        if r * r % ell == ell - 1:
            return r
    raise ValueError

def is_prime_small(n):
    if n < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % d == 0:
            return n == d
    dd, s = n - 1, 0
    while dd % 2 == 0:
        dd //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, dd, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True  # deterministic for n < 3.3e24 with these bases

def pick_ells():
    out = []
    n = (1 << 62) + 1
    while len(out) < 2:
        if n % 4 == 1 and is_prime_small(n):
            out.append(n)
        n += 4 if n % 4 == 1 else 1
    return out

def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def gpow(x, e):
    r = (1, 0)
    for _ in range(e):
        r = gmul(r, x)
    return r

def exact_eval(poly, p, q, k, l):
    """poly: dict (i, j) -> integer coefficient, monomial z^i w^j, 0<=i<=2k, 0<=j<=2l.
    Returns P(z0,w0) * pibar^(4k) * sigmabar^(4l) as a Gaussian integer (zero iff P(z0,w0) = 0)."""
    a, b = gauss_prime(p); c, d = gauss_prime(q)
    pi, pib, si, sib = (a, b), (a, -b), (c, d), (c, -d)
    tot = (0, 0)
    for (i, j), co in poly.items():
        t = gmul(gmul(gpow(pi, 2 * i), gpow(pib, 4 * k - 2 * i)), gmul(gpow(si, 2 * j), gpow(sib, 4 * l - 2 * j)))
        tot = (tot[0] + co * t[0], tot[1] + co * t[1])
    return tot

def Tpoly(v, k, l, co):
    al, be = v
    return {(k + al, l + be): co, (k - al, l - be): -co}

def addp(*ps):
    out = {}
    for pp in ps:
        for m, c in pp.items():
            out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c}

def main():
    KMAX, LMAX = int(sys.argv[1]), int(sys.argv[2])
    plant = '--plant' in sys.argv
    pset = [5, 13, 17, 1093]
    ells = pick_ells()
    print('# ells', ells)
    data = {}
    for ell in ells:
        I = sqrtm1(ell)
        tab = {}
        for p in pset:
            a, b = gauss_prime(p)
            z = (a + b * I) * pow(a - b * I, -1, ell) % ell
            z = z * z % ell
            pw = [1]
            for _ in range(2 * max(KMAX, LMAX) + 2):
                pw.append(pw[-1] * z % ell)
            tab[p] = pw
        data[ell] = tab
    ncase = 0; nboth0 = 0; nexact = 0; nexact_zero = 0; nmod_zero_any = 0
    pairs = [(p, q) for p in pset for q in pset if p != q]
    for k in range(1, KMAX + 1):
        S2s = [(k - 1, l_) for l_ in (1, -1)] if k >= 2 else [(0, 1), (0, -1)]
        for l in range(1, LMAX + 1):
            S1s = [(k, l - 1), (k, -(l - 1))] if l >= 2 else [(k, 0)]
            S2v = [(k - 1, l), (k - 1, -l)] if k >= 2 else [(0, l), (0, -l)]
            X1, X2 = (k, l), (k, -l)
            for p, q in pairs:
                res_by_ell = []
                for ell in ells:
                    Zp = data[ell][p]; Wq = data[ell][q]
                    def T(v):
                        al, be = v
                        return (Zp[k + al] * Wq[l + be] - Zp[k - al] * Wq[l - be]) % ell
                    res_by_ell.append((ell, T))
                for S1 in S1s:
                    for S2 in S2v:
                        for (va, vb) in ((X1, X2), (X2, X1)):
                            for (vc, vd) in ((S1, S2), (S2, S1)):
                                for sb in (1, -1):
                                    for sc in (1, -1):
                                        for sd in (1, -1):
                                            ncase += 1
                                            zero_all = True
                                            for ell, T in res_by_ell:
                                                ta, tb, tc, td = T(va), T(vb), T(vc), T(vd)
                                                P1 = (sc * tc - ta - sb * tb) % ell
                                                P2 = (sd * td - ta + sb * tb) % ell
                                                if P1 or P2:
                                                    zero_all = False
                                                    break
                                                nmod_zero_any += 1
                                            if zero_all:
                                                nboth0 += 1
                                                P1p = addp(Tpoly(vc, k, l, sc), Tpoly(va, k, l, -1), Tpoly(vb, k, l, -sb))
                                                P2p = addp(Tpoly(vd, k, l, sd), Tpoly(va, k, l, -1), Tpoly(vb, k, l, sb))
                                                nexact += 1
                                                e1 = exact_eval(P1p, p, q, k, l); e2 = exact_eval(P2p, p, q, k, l)
                                                if e1 == (0, 0) and e2 == (0, 0):
                                                    nexact_zero += 1
                                                    print('SOLUTION?', k, l, p, q, va, vb, vc, vd, sb, sc, sd)
        if k % 10 == 0 or k == KMAX:
            print('# k', k, 'cases', ncase, 'mod-zero-both-ells', nboth0, 'exact', nexact, 'exact-zero', nexact_zero, flush=True)
    print('SUMMARY KMAX', KMAX, 'LMAX', LMAX, 'case*pair', ncase, 'vanish_mod_ell1', nmod_zero_any,
          'vanish_mod_both', nboth0, 'exact_zero', nexact_zero)
    # planted control 1: at the degenerate point (1, 1) every T vanishes -> evaluator must report zero
    # planted control 2: P1 = M_p(z) * w^j, P2 = M_q(w) * z^i with M the minimal polynomials of z0, w0: must vanish
    #                    exactly; a perturbed version (constant +1) must not.
    if plant:
        bad = 0
        for p, q in pairs:
            a, b = gauss_prime(p); c, d = gauss_prime(q)
            # xi = pi^2, M_p(z) = p^2 z^2 - (xi^2 + xibar^2) z + p^2 ; xi^2 = pi^4
            r4 = gpow((a, b), 4)[0] * 2
            s4 = gpow((c, d), 4)[0] * 2
            for k, l in ((1, 1), (2, 3), (5, 4)):
                Mp = {(0, 1): p * p, (1, 1): -r4, (2, 1): p * p}
                Mq = {(1, 0): q * q, (1, 1): -s4, (1, 2): q * q}
                if exact_eval(Mp, p, q, k, l) != (0, 0) or exact_eval(Mq, p, q, k, l) != (0, 0):
                    bad += 1
                Mp2 = dict(Mp); Mp2[(0, 0)] = 1
                if exact_eval(Mp2, p, q, k, l) == (0, 0):
                    bad += 1
                for ell in ells:
                    Zp = data[ell][p]; Wq = data[ell][q]
                    vz = (p * p * Zp[k + 2] - r4 * Zp[k + 1] + p * p * Zp[k]) % ell
                    vw = (q * q * Wq[l + 2] - s4 * Wq[l + 1] + q * q * Wq[l]) % ell
                    if vz or vw:
                        bad += 1
        print('# plant: minimal-polynomial controls, failures =', bad)
        assert bad == 0
    assert nexact_zero == 0
    print('# done')

main()
