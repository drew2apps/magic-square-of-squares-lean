"""Written by an AI model, not read by a person.

check_lower.py (reviewer g2check): attempts to falsify G2-7 and the W_p term of G2-8 with own code.
Part 1 (G2-7): curves of the family with points beyond the section (PARI ellrank points and all points with
   x = a/d^2, |a|, d^2 <= 300; ellsaturation overflowed a 600 MB stack and is not used); the least value of the height form on integer combinations with |a_i| <= 4 is compared with
   lam = (log e3 - Binf)/e^2.  Curves: every 5th pair with 46 <= r <= 85, both types.
Part 2 (G2-8, the term W_p): all curves with r <= 120 at which an odd prime p divides the Tamagawa number of a prime
   of type I_n.  For every basis point P found there (section included), and p: the least even q such that
   q p P lies in E0(Q_l) for every bad l (l-adic arithmetic, precision l^300); the proof of G2-8 then asserts
   q^2 hhat(P) >= log e3 - Binf - W_p.  Cases where q P is NOT in E0 at a prime with p | c_l test the bound
   Psi_l <= (n/4) log l, which the section itself never tests.
Part 3: the criterion G2-8 on the section (p = 3, 5, 7), against PARI's ellisdivisible on sigma + T, T in E[2];
   and the planted test (sigma replaced by p sigma) in the form q0^2 hhat(sigma) >= log e3 - Binf.
Run: python3 -I check_lower.py   (needs cypari2; about 6 minutes).  Last line # matches / # DIFFERS.
"""
import sys, pathlib, itertools, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log, gcd
from check_common import *

T0 = time.time()
_rank = pari('(E)->ellrank(E)')
_padic_in_E0 = pari('''(E,P,l,q)->{my(x=P[1]+O(l^300),y=P[2]+O(l^300),Q,Fx,Fy);
  Q=ellmul(E,[x,y],q); if(Q==[0],return(1));
  if(valuation(Q[1],l)<0,return(1));
  Fx=E.a1*Q[2]-3*Q[1]^2-2*E.a2*Q[1]-E.a4; Fy=2*Q[2]+E.a1*Q[1]+E.a3;
  !(valuation(Fx,l)>0 && valuation(Fy,l)>0)}''')


def basis(Em, sig):
    """Independent points: the section, PARI's ellrank points, and all points with x = a/d^2, |a|, d^2 <= 300
    (ellratpoints); sorted by height, then a greedy independent subset (Gram determinant > 1e-6)."""
    rk = _rank(Em)
    pts = [sig] + [rk[3][i] for i in range(len(rk[3]))]
    rp = pari.ellratpoints(Em, 300)
    pts += [rp[i] for i in range(len(rp))]
    hs = [(float(pari.ellheight(Em, P)), i) for i, P in enumerate(pts)]
    order = [i for (h, i) in sorted(hs) if h > 1e-9]
    pts = [pts[i] for i in order]
    keep = []
    for P in pts:
        cand = keep + [P]
        if len(cand) > int(rk[1]): break
        M = pari.ellheightmatrix(Em, cand)
        if float(pari.matdet(M)) > 1e-6:
            keep = cand
    if not keep: keep = [sig]
    return keep, int(rk[0]), int(rk[1])


def min_form(Em, pts):
    n = len(pts)
    M = pari.ellheightmatrix(Em, pts)
    Mf = [[float(M[i][j]) for j in range(n)] for i in range(n)]
    best = None
    for a in itertools.product(range(-4, 5), repeat=n):
        if not any(a): continue
        v = sum(a[i] * a[j] * Mf[i][j] for i in range(n) for j in range(n))
        if best is None or v < best: best = v
    return best


def main():
    ok = True
    # ---------------- part 1
    prs = [(r, s) for r in range(46, 86) for s in range(1, r) if is_pair(r, s)][::5]
    n_curves = n_extra = 0
    worst = 9e9
    for (r, s) in prs:
        for typ in ('sq', 'tw'):
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            lb = lam_of(Em)
            if lb['lam'] is None: continue
            pts, lo, hi = basis(Em, sg)
            n_curves += 1
            if len(pts) > 1: n_extra += 1
            mn_ = min_form(Em, pts)
            q = mn_ / lb['lam']
            worst = min(worst, q)
            if q < 1: ok = False; print('G2-7 VIOLATED', typ, r, s, mn_, lb['lam'])
        if time.time() - T0 > 150: break
    print('part 1 (G2-7): curves %d, with points beyond the section %d; least (height)/lam = %.2f; violations %s'
          % (n_curves, n_extra, worst, 'none' if worst >= 1 else 'SOME'))
    # ---------------- part 2
    n2 = cases = nontriv = 0
    least_slack = 9e9
    for r in range(2, 121):
        for s in range(1, r):
            if not is_pair(r, s): continue
            for typ in ('sq', 'tw'):
                m, n = mn(r, s, typ); k = r * r + s * s
                # cheap pre-filter: some odd prime with exponent divisible by 3 or 5 in m n k
                fa = pari.factor(abs(m * n * k))
                if not any(int(fa[1][i]) % 3 == 0 or int(fa[1][i]) % 5 == 0 or int(fa[1][i]) % 7 == 0
                           for i in range(len(fa[0])) if int(fa[0][i]) != 2): continue
                d = setup(r, s, typ)
                E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
                lb = lam_of(Em)
                ps = sorted({p for (l, kod, cp, ex) in lb['loc'] if kod >= 5 for p in (3, 5, 7, 11, 13) if cp % p == 0})
                if not ps: continue
                if time.time() - T0 > 400: continue
                n2 += 1
                pts, lo, hi = basis(Em, sg)
                # also sums of two basis points
                more = list(pts) + [pari.elladd(Em, pts[i], pts[j]) for i in range(len(pts)) for j in range(i)]
                for P in more:
                    hP = float(pari.ellheight(Em, P))
                    for p in ps:
                        W = sum((-0 + (kod - 4)) / 4 * log(l) for (l, kod, cp, ex) in lb['loc'] if kod >= 5 and cp % p == 0)
                        q = None
                        for qq in range(2, 2 * lb['e'] * p + 1, 2):
                            if all(int(_padic_in_E0(Em, P, l, qq * p)) for (l, kod, cp, ex) in lb['loc']):
                                q = qq; break
                        assert q is not None
                        nt = any(not int(_padic_in_E0(Em, P, l, q)) for (l, kod, cp, ex) in lb['loc'])
                        cases += 1; nontriv += nt
                        slack = q * q * hP - (lb['num'] - W)
                        least_slack = min(least_slack, slack)
                        if slack < 0: ok = False; print('G2-8 W_p BOUND VIOLATED', typ, r, s, p, q, hP, lb['num'], W)
    print('part 2 (W_p of G2-8): curves with an odd p | c_l at a prime of type I_n: %d (r <= 120, time-capped); '
          '(point, p) cases %d, of which q P outside E0 somewhere: %d; least slack of q^2 hhat(P) - (log e3 - Binf - W_p) = %.3f'
          % (n2, cases, nontriv, least_slack))
    # ---------------- part 3
    n3 = excl = contra = 0
    minq = 9e9
    add_bad = 0
    L = [(r, s) for r in range(2, 301) for s in range(1, r) if is_pair(r, s)][::37]
    for (r, s) in L:
        for typ, q0 in (('sq', 2), ('tw', 4)):
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            lb = lam_of(Em)
            h = float(pari.ellheight(Em, sg))
            n3 += 1
            if lb['num'] > 0: minq = min(minq, q0 * q0 * h / lb['num'])
            for (l, kod, cp, ex) in lb['loc']:
                if kod < 5 and cp % 3 == 0: add_bad += 1
            tors = [None] + [pari.ellchangepoint(pari([ei, 0]), ch) for ei in d['e']]
            for p in (3, 5, 7):
                W = sum((kod - 4) / 4 * log(l) for (l, kod, cp, ex) in lb['loc'] if kod >= 5 and cp % p == 0)
                if p * p * (lb['num'] - W) > q0 * q0 * h:
                    excl += 1
                    for T in tors:
                        Q = sg if T is None else pari.elladd(Em, sg, T)
                        if int(pari.ellisdivisible(Em, Q, p)): contra += 1; ok = False; print('CRITERION WRONG', typ, r, s, p)
    print('part 3: curves %d (every 37th pair, r <= 300, both types); (curve, p) with p in {3,5,7} excluded by G2-8: %d of %d; '
          'contradicted by ellisdivisible: %d; least q0^2 hhat(sigma)/(log e3 - Binf) = %.3f (must be >= 1); '
          'additive primes with 3 | c: %d' % (n3, excl, 3 * n3, contra, minq, add_bad))
    if minq < 1: ok = False
    print('# matches' if ok else '# DIFFERS')


main()
