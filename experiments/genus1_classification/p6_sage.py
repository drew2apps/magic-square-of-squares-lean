"""Written by an AI model (g1e), not read by a person.

p6_sage.py -- P6: a second implementation of the per-line certificate, in Sage (passagemath) / Singular / PARI,
sharing no code with g1e_lib.py or line_cert.py (only the tensor file and the convention for the matrices C_j:
integers in [-9, 9] from random.Random(seed), the same as line_cert.make_Cs, so that the same M_j are compared).

For the line y = c1 x + c0:
 (1) the rows N, a, b and the minors M_j = det((N; a; b) C_j) over QQ[x, u] (Sage polynomial arithmetic);
     printed: exact values M_j(3/7, 11/13), to be compared with line_cert's minors;
 (2) at each special point and fibre centre: the exact local expansion (Sage substitution), the minimal monomials of
     supp Mhat_0 u supp Mhat_j, and e(J) computed by SINGULAR as the local length (vdim of a standard basis in the
     local ordering ds) of two random integer combinations of the generators of J -- an independent computation of
     the bound of Lemma E (no covolume formula);
 (3) modulo p: the resultants by PARI (polresultant over F_p, per evaluation point x = 0..T-1, and polinterpolate
     is avoided: Lagrange through PARI's own interpolation polinterpolate is too slow, so the resultants are taken
     directly as bivariate PARI resultants), gcd, homogeneous gcd degree D_p.
usage: sage-python p6_sage.py c1 c0 [--seed S] [--p P] [--skip-modp]
"""
import json
import random
import sys
import time

from sage.all__sagemath_singular import PolynomialRing, QQ, ZZ, GF, matrix, Integer
from sage.libs.singular.function import singular_function

TENSORS = '/home/claude/conductor/ref082/experiments/research-pairing/round17/round17_tensor_scan/new24_exact.json'
std = singular_function('std')
vdim = singular_function('vdim')


def load():
    with open(TENSORS) as fh:
        fh.readline()
        data = json.loads(fh.read())['tensors']
    return [data[n] for n in sorted(n for n in data if n.startswith('pp'))]


def main():
    args = sys.argv[1:]
    c1, c0 = int(args[0]), int(args[1])
    seed = int(args[args.index('--seed') + 1]) if '--seed' in args else 20261202
    p = int(args[args.index('--p') + 1]) if '--p' in args else 67108763
    t0 = time.time()
    tens = load()
    nt = len(tens)
    Rxy = PolynomialRing(QQ, 'X,Yv')
    X_, Y_ = Rxy.gens()
    Rx = PolynomialRing(QQ, 'xx')
    xx = Rx.gen()
    yl = c1 * xx + c0
    Rxu = PolynomialRing(QQ, 'x,u')
    x, u = Rxu.gens()
    # rows as polynomials in (x, u)
    rows = [[], [], []]
    Xl = xx ** 3 - xx
    Yl = yl ** 3 - yl
    dXl = 3 * xx ** 2 - 1
    dYl = 3 * yl ** 2 - 1
    Xp = [Xl ** k for k in range(14)]
    Yp = [Yl ** k for k in range(14)]
    for T in tens:
        Nn = Rxu(0)
        aa = Rxu(0)
        bb = Rxu(0)
        for k in range(25):
            Q = Rxy({(int(key.split(',')[0]), int(key.split(',')[1])): Integer(c) for key, c in T[str(k)].items()})
            al, be = 12 - k // 2, 12 - (24 - k) // 2
            Wl = Xp[al] * Yp[be]
            Wxl = al * Xp[al - 1] * dXl * Yp[be] if al else Rx(0)
            Wyl = be * Yp[be - 1] * dYl * Xp[al] if be else Rx(0)
            Ql = Rx(Q(xx, yl))
            Qxl = Rx(Q.derivative(X_)(xx, yl))
            Qyl = Rx(Q.derivative(Y_)(xx, yl))
            Al = Wl * Ql
            Axl = Wxl * Ql + Wl * Qxl
            Ayl = Wyl * Ql + Wl * Qyl
            e = 24 - k
            Nn += Rxu(Al(x)) * u ** e
            aa += Rxu(Axl(x)) * u ** e + Rxu(Ayl(x)) * u ** (e + 1)
            if e:
                bb += e * Rxu(Al(x)) * u ** (e - 1)
        rows[0].append(Nn)
        rows[1].append(aa)
        rows[2].append(bb)
    print('rows built: %.0f s' % (time.time() - t0), flush=True)
    rnd = random.Random(seed)
    Cs = [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(nt)] for _ in range(3)]
    Ms = []
    for C in Cs:
        Mat = matrix(Rxu, 3, 3, [[sum(C[i][cc] * rows[r][i] for i in range(nt)) for cc in range(3)] for r in range(3)])
        Ms.append(Mat.det())
    print('minors: degrees %s; %.0f s' % ([M.degrees() for M in Ms], time.time() - t0), flush=True)
    for j, M in enumerate(Ms):
        print('  M_%d(3/7, 11/13) = %s' % (j, M(QQ(3) / 7, QQ(11) / 13)))
    # special points and centres (same geometry as line_cert.special_layout, written again here)
    F = QQ
    sp = {}
    for c in (0, 1, -1):
        sp['x=%d' % c] = F(c)
        sp['y=%d' % c] = F(c - c0) / c1
    for c in (0, 2, -2):
        sp['x+y=%d' % c] = F(c - c0) / (1 + c1)
    sp['alpha=0'] = F(c0) / (1 - c1)
    sp['alpha=beta'] = F(2 - c0) / (c1 - 1)
    sp['alpha=-beta'] = F(-2 - c0) / (c1 - 1)
    cent = {}
    for nm, s in sp.items():
        if nm.startswith('x='):
            cent[nm] = ['inf']
        elif nm.startswith('y='):
            cent[nm] = [F(0)]
        elif nm == 'x+y=0':
            cent[nm] = [F(-1), F(1)]
        elif nm.startswith('x+y='):
            cent[nm] = [F(-1)]
        elif nm == 'alpha=0':
            cent[nm] = [F(1), F(-1)]
        else:
            ys = c1 * s + c0
            cx, cy = (F(1), F(-1)) if nm == 'alpha=beta' else (F(-1), F(1))
            cent[nm] = [F(1), (cy - ys) / (cx - s)]
    Ret = PolynomialRing(GF(32003), 'e,t', order='negdegrevlex')   # e(J) check: lengths of random combinations
    e, tt = Ret.gens()
    rr = random.Random(99)

    def eJ(supports):
        pts = set().union(*supports)
        # minimal monomials
        mins = [q for q in pts if not any(r != q and r[0] <= q[0] and r[1] <= q[1] for r in pts)]
        if not any(b == 0 for a, b in mins) or not any(a == 0 for a, b in mins):
            return 0, mins
        gens = [e ** a * tt ** b for a, b in mins]
        Fr = sum(rr.randint(1, 32002) * g for g in gens)
        Gr = sum(rr.randint(1, 32002) * g for g in gens)
        return int(vdim(std(Ret.ideal([Fr, Gr])))), sorted(mins)

    from cypari2 import Pari
    pari = Pari()
    pari.allocatemem(2 * 10 ** 9)
    pM = [pari(str(M)) for M in Ms]
    support_gp = pari('(Q)->my(S=List()); for(a=0,poldegree(Q,e), my(c=polcoef(Q,a,e)); '
                      'for(b=0,poldegree(c,t), if(polcoef(c,b,t)!=0, listput(S,[a,b])))); Vec(S)')
    print('minors converted to PARI: %.0f s' % (time.time() - t0), flush=True)

    def local(j, s, centre):
        """support of M_j at (x = s or infinity, centre) in (e, t): exact substitution by PARI (substvec)."""
        P = pM[j]
        if s == 'inf':
            Mrev = Ms[j].parent()({(233 - mon[0], mon[1]): cf for mon, cf in Ms[j].dict().items()})
            Q = pari.substvec(pari(str(Mrev)), ['x', 'u'], [pari('e'), pari('%d + %d*e + t' % (c1, c0))])
        elif centre == 'inf':
            Mrev = Ms[j].parent()({(mon[0], 71 - mon[1]): cf for mon, cf in Ms[j].dict().items()})
            Q = pari.substvec(pari(str(Mrev)), ['x', 'u'], [pari('%s + e' % s), pari('t')])
        else:
            Q = pari.substvec(P, ['x', 'u'], [pari('%s + e' % s), pari('%s + t' % centre)])
        Q = pari.simplify(Q)
        return set((int(v[0]), int(v[1])) for v in support_gp(Q))

    out = {}
    total = 27184 if '--only-modp' in args else 0
    pts_all = list(sp.items()) + [('inf', 'inf')]
    for nm, s in (pts_all if '--only-modp' not in args else []):
        centres = cent.get(nm, ['curve'])
        t2 = time.time()
        sups = [[local(j, s, ce) for ce in centres] for j in range(3)]
        t3 = time.time()
        conts = [min(a for S in sups[j] for a, b in S) for j in range(3)]
        lam = []
        for j in (1, 2):
            tot = 71 * (conts[0] + conts[j])
            for ci in range(len(centres)):
                S0 = {(a - conts[0], b) for a, b in sups[0][ci]}
                Sj = {(a - conts[j], b) for a, b in sups[j][ci]}
                ev, mins = eJ([S0, Sj])
                tot += ev
            lam.append(tot)
        out[nm] = lam
        total += min(lam)
        print('  %-12s contents %s, lower bounds (Singular e(J)) %s  (supports %.0f s, e(J) %.0f s; total %.0f s)' % (
            nm, conts, lam, t3 - t2, time.time() - t3, time.time() - t0), flush=True)
    print('sum of lower bounds: %d' % total, flush=True)
    if '--skip-modp' in args:
        return
    # modulo p with Singular (through Sage): bivariate resultants over F_p
    t1 = time.time()
    Rp = PolynomialRing(GF(p), 'x,u')
    up = Rp.gen(1)
    Mp = [Rp(M) for M in Ms]
    r01 = Mp[0].resultant(Mp[1], up)
    print('Singular resultant R01 mod p: degree %d (%.0f s)' % (r01.degree(), time.time() - t1), flush=True)
    r02 = Mp[0].resultant(Mp[2], up)
    print('Singular resultant R02 mod p: degree %d (%.0f s)' % (r02.degree(), time.time() - t1), flush=True)
    g = r01.gcd(r02)
    d01, d02, dg = r01.degree(), r02.degree(), g.degree()
    D = dg + min(33086 - d01, 33086 - d02)
    print('Singular mod %d: deg R01 = %d, deg R02 = %d, affine gcd degree %d, homogeneous gcd degree D_p = %d (%.0f s)'
          % (p, d01, d02, dg, D, time.time() - t1))
    print('VERDICT (second implementation): %s' % ('CERTIFIED' if D == total else 'FAIL'))


if __name__ == '__main__':
    main()
