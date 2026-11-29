"""Written by an AI model (z34), not read by a person.
Review z34, check (c): the logical structure of Lemma H tested on data where its (p-adic) hypotheses HOLD.
There is no magic square to test on, but Lemma H's proof uses the two relations only through
    p^{4k} | r_T   (relation on X1, X2, S1)     and     p^{4k-2g} | r_U   (relation on X1, X2, S2),
and never uses that sigma is prime: only |sigma|^2 = q, sigma coprime to p and to sigmabar.  So I build, for a
configuration and a Gaussian prime pi, Gaussian integers sigma (usually composite) for which the two relation
values r_T, r_U -- computed exactly from the deviations x = s Im(G^2) -- are divisible by p^{N_T}, p^{N_U}:
 * search rho = phi(sig1)/phi(sig1bar) modulo p^j digit by digit (phi: Z[i] -> Z/p^J, kernel pi^J), keeping rho
   with v(F_T(rho^2)) >= min(j, N) and v(F_U(rho^2)) >= min(j, N), where F_T, F_U are the trinomial and the U-relation
   in omega = rho^2 (my derivation);
 * lattice-reduce {(x, y): x + i_p y = rho (x - i_p y) mod p^J} to get short sigma1 = x + iy, gcd(x, y) = 1, x + y odd;
 * recompute everything exactly from (pi, sigma): v_p(r_T), v_p(r_U), and M, M2 by the note's formulas.
Claims tested on every instance:
  (G)  v_pi(M), v_pi(M2) >= min(4k - 2g, v_p(r_T), v_p(r_U))              [graded form of Lemma H]
  (H)  when v_p(r_T), v_p(r_U) >= 4k - 2g: pi^{4k-2g} | M, M2; M, M2 != 0; p^{2k-2g} <= 7 q^h   [Lemma H(b)]
  (A)  when v_p(r_T), v_p(r_U) >= 2g: BB: p^{2g} | 2^n - delta (n = 2l/gcd(m,2l), delta from the formal signs);
       mixed: omega^m = +-1 mod pi^{2g}, and Lemma S: p^{2g} | Re or Im of sig1^{2d} (non-zero), so p^{2g} < q^h.
Mutations (argument 'k1', 'e2', 'm') replace the note's M by a wrong one; (G)/(H) must then fail somewhere.
Run: nice -n 10 python3 -I -B z34_local.py KMAX LMAX PRIMES [MUT [LMIN [PATTERNS]]]"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import gcd, isqrt
from z34_gauss import gm, gp, ga, gs, gc, gn, gdiv_exact, vpi, configs, pattern, relation_on, deviation, NAMES
from z34_formal_lib import hdata
from z34_numeric import lemma_h_numbers, U_of, T_of, vp_int, gprime

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2
LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3
PRIMES = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [5, 13]
MUT = sys.argv[4] if len(sys.argv) > 4 else ''
LMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 1
PATS = sys.argv[6].split(',') if len(sys.argv) > 6 else ['BB', 'mixed-pi']
rnd = random.Random(3434)

def vp(x, p, cap):
    x %= p**cap
    if x == 0: return cap
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

def ip_root(pi, p, J):
    """i_p in Z/p^J with i_p^2 = -1 and a + b i_p = 0 mod p, pi = a + bi."""
    a, b = pi
    r = (-a * pow(b, -1, p)) % p
    mod = p
    while mod < p**J:
        mod2 = min(mod * mod, p**J)
        # Newton: r <- r - (r^2+1)/(2r)
        r = (r - (r*r + 1) * pow(2*r, -1, mod2)) % mod2
        mod = mod2
    assert (r*r + 1) % p**J == 0 and (a + b*r) % p == 0
    return r

def phi(u, ipr, mod): return (u[0] + u[1]*ipr) % mod

def short_sigmas(rho, ipr, p, J, want=3):
    mod = p**J
    A = (1 - rho) % mod; Bc = (ipr * (1 + rho)) % mod
    if A % p: b1, b2 = (mod, 0), ((-Bc * pow(A, -1, mod)) % mod, 1)
    else: b1, b2 = (0, mod), (1, (-A * pow(Bc, -1, mod)) % mod)
    # Gauss reduction
    def n2(v): return v[0]*v[0] + v[1]*v[1]
    while True:
        if n2(b1) > n2(b2): b1, b2 = b2, b1
        mu = round((b1[0]*b2[0] + b1[1]*b2[1]) / n2(b1)) if n2(b1) else 0
        if mu == 0: break
        b2 = (b2[0] - mu*b1[0], b2[1] - mu*b1[1])
    out = []
    R = 4
    cands = sorted({(i*b1[0] + j*b2[0], i*b1[1] + j*b2[1]) for i in range(-R, R + 1) for j in range(-R, R + 1)}, key=n2)
    for (x, y) in cands:
        if x*x + y*y <= 1 or gcd(x, y) != 1 or (x + y) % 2 == 0 or (x*x + y*y) % p == 0: continue   # sigma not a unit, sigma prime to sigmabar and to p
        # check the ratio
        num, den = (x + ipr*y) % mod, (x - ipr*y) % mod
        if den % p == 0: continue
        if (num - rho*den) % mod: continue
        out.append((x, y))
        if len(out) >= want: break
    return out

stat = {}; bad = {}
def C(k_, n=1): stat[k_] = stat.get(k_, 0) + n
def B(k_, info=None):
    bad[k_] = bad.get(k_, 0) + 1
    if info and bad[k_] <= 3: print('FAIL', k_, info)

for p in PRIMES:
    pi0 = gprime(p)
    for k in range(1, KMAX + 1):
        for l in range(LMIN, LMAX + 1):
            for cf in configs(k, l):
                pat = pattern(cf)
                if pat not in PATS: continue
                for d in hdata(cf):
                    pi = pi0 if rnd.random() < .5 else gc(pi0)
                    g, h, m = d['g'], d['h'], d['m']; Nfull = 4*k - 2*g; J = Nfull
                    mod = p**J; ipr = ip_root(pi, p, J)
                    U = U_of(cf, d['cu'], pi); V = U if d['orient'] == 'U' else gc(U); Vp = gs(d['B'], V)
                    fV, fVb = phi(Vp, ipr, mod), phi(gc(Vp), ipr, mod)
                    c1, c2, c3 = d['c1'], d['c2'], d['c3']
                    def FT(w, md): return (c1*pow(w, 2*l, md) + c2 + c3*pow(w, m, md)) % md
                    def FU(w, md): return (pow(w, 2*l, md)*fV - fVb) % md
                    # digit-by-digit search for rho mod p^j with both values divisible by p^j
                    layer = [r for r in range(1, p)]
                    best = 0; inst = []
                    for j in range(1, J + 1):
                        md = p**j
                        if j > 1:
                            layer = [r + t*p**(j-1) for r in layer for t in range(p)]
                        layer = [r for r in layer if FT(r*r % md, md) == 0 and FU(r*r % md, md) == 0]
                        if not layer: break
                        best = j
                        if len(layer) > 400: layer = rnd.sample(layer, 400)
                        if True:   # record a few instances at every precision reached
                            inst.extend((j, r) for r in rnd.sample(layer, min(3, len(layer))))
                    C('cases searched'); C('max precision reached = %d of %d' % (best, J))
                    for (j, r) in inst:
                        for (x, y) in short_sigmas(r, ipr, p, j):
                            s1 = (x, y); si = s1 if d['sig1'] == 'sigma' else gc(s1); q = gn(si)
                            xs = {n: deviation(cf, n, pi, si) for n in NAMES}
                            rT = sum(c * xs[n] for n, c in d['ct'].items()); rU = sum(c * xs[n] for n, c in d['cu'].items())
                            vT, vU = vp_int(rT, p), vp_int(rU, p)
                            if min(vT, vU) < j: B('construction: relation values not divisible', (p, k, l, j, vT, vU)); continue
                            C('instances')
                            M, M2, _, _ = lemma_h_numbers(cf, d, pi, si, MUT)
                            need = min(Nfull, vT, vU)
                            vM = vpi(M, pi) if M != (0, 0) else 10**9; vM2 = vpi(M2, pi) if M2 != (0, 0) else 10**9
                            if vM < need or vM2 < need: B('(G) graded valuation', (pat, p, k, l, g, j, vT, vU, vM, vM2))
                            C('(G) tests at need=%d' % need)
                            if need >= Nfull:
                                C('(H) full-precision instances (%s)' % pat)
                                if M == (0, 0) or M2 == (0, 0): B('(H) M or M2 zero')
                                if not p**(2*k - 2*g) <= 7 * q**h: B('(H) inequality', (p, k, l, g, h, q))
                                if 2*k - 2*g > 0: C('(H) full-precision instances with g < k')
                            if min(vT, vU) >= 2*g:
                                md2 = p**(2*g)   # omega from the actual sigma1 (r is only known mod p^j)
                                rr = phi(s1, ipr, mod) * pow(phi(gc(s1), ipr, mod), -1, mod) % md2
                                w = rr*rr % md2
                                if pat == 'BB':
                                    dd = gcd(m, 2*l); n_ = 2*l // dd
                                    delta = (-c3 * (d['k0'] // 2)) ** n_ * d['e1'] ** (m // dd)
                                    if (2**n_ - delta) % p**(2*g): B('(A) BB: p^{2g} does not divide 2^n - delta', (p, k, l, n_, delta))
                                    C('(A) BB first-step instances p=%d n=%d' % (p, n_))
                                else:
                                    wm = pow(w, m, md2)
                                    if wm not in (1, md2 - 1): B('(A) mixed: omega^m != +-1')
                                    dd = gcd(m, 2*l)
                                    z = gp(s1, 2*dd)
                                    sgn_ok = [v for v in (z[0], z[1]) if v % p**(2*g) == 0]
                                    if not sgn_ok or 0 in (z[0], z[1]): B('(A) Lemma S: no non-zero coordinate divisible')
                                    elif not p**(2*g) < q**h: B('(A) Lemma S inequality')
                                    C('(A) mixed first-step instances')
print('KMAX=%d LMAX=%d primes=%s MUT=%r' % (KMAX, LMAX, PRIMES, MUT))
for k_ in sorted(stat): print('  %s: %d' % (k_, stat[k_]))
print('failures:', bad if bad else 'none')
print('# z34 local: OK' if not bad else '# z34 local: FAIL')
sys.exit(0 if not bad else 1)
