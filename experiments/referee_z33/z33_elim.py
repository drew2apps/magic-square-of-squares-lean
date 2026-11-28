# Written by an AI model (z33), not read by a person.
# Independent elimination for every case with k, l <= KMAX (from the prose of NINE_TWO_PRIMES.md §1.5; n9's code
# not used).  For each case: G = gcd(P1, P2) over Q (PARI); each irreducible factor of G is classified by my own
# test (exponent vectors collinear + the one-variable polynomial is a product of cyclotomics => torsion; else CURVE);
# Q_j = P_j / G; Rz = Res_w(Q1, Q2), Rw = Res_z(Q1, Q2) (asserted non-zero); ALL roots of Rz and Rw in Q(i) are
# found exactly with nfroots (not the lowest-coefficient shortcut); a root r is "admissible" iff r = (pi/pibar)^2
# for a Gaussian prime pi of norm p = 1 mod 4 (tested: den(r) = p^2, r*p^2 a Gaussian integer equal to a unit times
# pi^4).  Every pair (z-root, w-root) of admissible roots with different primes is evaluated exactly in Q1, Q2.
# Usage: python3 -I z33_elim.py KMAX [--plant]
import sys, itertools, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(800 * 10**6)
pari('nfK = nfinit(y^2+1)')
z, w = pari('z'), pari('w')   # PARI variable priority: z created first is higher? we use explicit resultants

def Tpol(v, k, l):
    a, b = v
    return pari('z')**(k + a) * pari('w')**(l + b) - pari('z')**(k - a) * pari('w')**(l - b)

def is_torsion(F):
    # exponent vectors of F
    Fs = str(F)
    ex = []
    vz = int(pari.poldegree(F, pari('z')))
    for i in range(vz + 1):
        c = pari.polcoef(F, i, pari('z'))
        vw = int(pari.poldegree(c, pari('w'))) if c != 0 else -1
        for j in range(vw + 1):
            if pari.polcoef(c, j, pari('w')) != 0:
                ex.append((i, j))
    if len(ex) == 1:
        return 'monomial'
    (i0, j0) = ex[0]
    dirs = [(i - i0, j - j0) for (i, j) in ex[1:]]
    import math
    # collinear?
    di, dj = dirs[0]
    for (a, b) in dirs[1:]:
        if a * dj - b * di != 0:
            return 'CURVE'
    g = 0
    for (a, b) in dirs:
        g = math.gcd(g, math.gcd(abs(a), abs(b)))
    # primitive direction (a0, b0); exponents (i0, j0) + t*(a0, b0) up to sign
    a0, b0 = di // math.gcd(abs(di), abs(dj)), dj // math.gcd(abs(di), abs(dj))
    # build univariate f(t) with t = z^a0 w^b0, shifted so min exponent 0
    ts = []
    for (i, j) in ex:
        t = (i - i0) // a0 if a0 != 0 else (j - j0) // b0
        ts.append(t)
    tmin = min(ts)
    f = pari(0)
    T = pari('t')
    for (i, j), t in zip(ex, ts):
        c = pari.polcoef(pari.polcoef(F, i, pari('z')), j, pari('w'))
        f += c * T ** (t - tmin)
    return 'torsion' if int(pari.poliscycloprod(f)) else 'CURVE'

def admissible(r):
    """r in Q(i) (PARI t_POLMOD or rational); return p if r = (pi/pibar)^2 with N(pi) = p prime = 1 mod 4."""
    r = pari.lift(r) if str(pari.type(r)) == 't_POLMOD' else r
    x = pari.polcoef(r, 0, pari('y')); yv = pari.polcoef(r, 1, pari('y'))
    if yv == 0:
        return None
    den = int(pari.lcm(pari.denominator(x), pari.denominator(yv)))
    s = pari.issquare(den)
    if not s:
        return None
    p = int(pari.sqrtint(den))
    if p % 4 != 1 or not pari.isprime(p):
        return None
    A, B = int(x * den), int(yv * den)          # r * p^2 = A + B i
    if A * A + B * B != p ** 4:
        return None
    # A + Bi must be unit * pi^4 for pi | p: equivalently not divisible by p and norm p^4
    if A % p == 0 and B % p == 0:
        return None
    return p

def roots_Qi(R):
    """All roots of R (univariate over Z, variable z or w) in Q(i)."""
    if pari.poldegree(R) <= 0:
        return []
    v = pari.variable(R)
    Ry = pari.subst(R, v, pari('x'))
    rts = pari.nfroots(pari('nfK'), Ry)
    return list(rts)

def decide(P1, P2, stats, tag):
    G = pari.gcd(P1, P2)
    curves = 0
    if pari.poldegree(G, pari('z')) > 0 or pari.poldegree(G, pari('w')) > 0:
        fa = pari.factor(G)
        for i in range(int(pari.matsize(fa)[0])):
            cl = is_torsion(fa[i, 0])
            if cl == 'CURVE':
                curves += 1
                print('CURVE', tag, fa[i, 0])
        stats['gcd_nontrivial'] = stats.get('gcd_nontrivial', 0) + 1
    Q1 = P1 / G; Q2 = P2 / G
    Rz = pari.polresultant(Q1, Q2, pari('w'))
    Rw = pari.polresultant(Q1, Q2, pari('z'))
    assert Rz != 0 and Rw != 0, tag
    zr = [(r, admissible(r)) for r in roots_Qi(Rz)]
    wr = [(r, admissible(r)) for r in roots_Qi(Rw)]
    za = [(r, p) for r, p in zr if p]
    wa = [(r, q) for r, q in wr if q]
    stats['zroots_adm'] = stats.get('zroots_adm', 0) + len(za)
    stats['wroots_adm'] = stats.get('wroots_adm', 0) + len(wa)
    sols = 0
    for rz, p in za:
        for rw, q in wa:
            if p == q:
                continue
            e2 = pari.subst(pari.subst(Q2, pari('z'), rz), pari('w'), rw)
            e1 = pari.subst(pari.subst(Q1, pari('z'), rz), pari('w'), rw)
            if e1 == 0 and e2 == 0:
                sols += 1
                print('SOLUTION', tag, p, q, rz, rw)
    stats['curves'] = stats.get('curves', 0) + curves
    stats['solutions'] = stats.get('solutions', 0) + sols
    return curves, sols

def main():
    K = int(sys.argv[1])
    if '--plant' in sys.argv:
        # planted: (z0, w0) = ((pi/pibar)^2, (sigma/sigmabar)^2) for (p, q) = (13, 29), (5, 17); coprime pair
        for (p, (a, b)), (q, (c, d)) in (((13, (3, 2)), (29, (5, 2))), ((5, (2, 1)), (17, (4, 1))), ((37, (6, 1)), (41, (5, 4)))):
            r4 = 2 * ((a * a - b * b) ** 2 - (2 * a * b) ** 2)  # 2 Re(pi^4)
            s4 = 2 * ((c * c - d * d) ** 2 - (2 * c * d) ** 2)
            Mp = p * p * pari('z')**2 - r4 * pari('z') + p * p
            Mq = q * q * pari('w')**2 - s4 * pari('w') + q * q
            P1 = Mp + Mq * pari('z')
            P2 = Mp * pari('w')**2 + 5 * Mq
            st = {}
            c_, s_ = decide(P1, P2, st, ('plant', p, q))
            print('# plant', p, q, st)
            assert s_ >= 1, 'planted solution not found'
            # planted non-torsion common factor
            st = {}
            c_, s_ = decide(P1 * (pari('z') + pari('w') + 3), P2 * (pari('z') + pari('w') + 3), st, ('plantcurve', p, q))
            assert c_ == 1 and s_ >= 1
            # planted torsion common factor z*w + 1 and z^2 - w^3 ... (z^2 w^3 - 1 is torsion)
            st = {}
            c_, s_ = decide(P1 * (pari('z')**2 * pari('w')**3 - 1), P2 * (pari('z')**2 * pari('w')**3 - 1), st, ('planttors', p, q))
            assert c_ == 0 and s_ >= 1
        print('# plant ok')
    t0 = time.time()
    for k in range(1, K + 1):
        for l in range(1, K + 1):
            if '--onlymax' in sys.argv and max(k, l) != K:
                continue
            X1, X2 = (k, l), (k, -l)
            S1s = [(k, b) for b in range(-l + 1, l)]
            S2s = [(a, l) for a in range(0, k)] + [(a, -l) for a in range(1, k)]
            st = {}
            n = 0
            for S1 in S1s:
                for S2 in S2s:
                    for perm in itertools.permutations([X1, X2, S1, S2]):
                        va, vb, vc, vd = perm
                        for sb, sc, sd in itertools.product((1, -1), repeat=3):
                            P1 = sc * Tpol(vc, k, l) - Tpol(va, k, l) - sb * Tpol(vb, k, l)
                            P2 = sd * Tpol(vd, k, l) - Tpol(va, k, l) + sb * Tpol(vb, k, l)
                            decide(P1, P2, st, (k, l, perm, sb, sc, sd))
                            n += 1
            print('k=%d l=%d cases=%d %s  t=%.0fs' % (k, l, n, ' '.join('%s=%d' % x for x in sorted(st.items())), time.time() - t0), flush=True)

main()
