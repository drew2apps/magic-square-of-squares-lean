"""Written by an AI model (z34), not read by a person.
Review z34, checks (a) and (b): Lemma X and Lemma H as exact identities on data that are NOT solutions, with my own
cofactors (derived in the review, different in form from the checker's), plus the universal claims (non-vanishing,
size bounds) that must hold for all data, and mutations that must be detected.

For a configuration with Lemma H applicable at pi, and any Gaussian primes pi | p, sigma | q (p != q, = 1 mod 4):
  (X1) 2i r_T = pi^{4k} T - pibar^{4k} Tbar,     (X2) 2i r_U = sigmabar^{4l} U - sigma^{4l} Ubar      (exact)
  r_T, r_U = the integer values of the relations on {X1,X2,S1}, {X1,X2,S2}; T, U as in Lemma X.
  With V' = B*V (V = U or Ubar, the orientation), R' := sig1bar^{4l} V'bar - sig1^{4l} V' (= -+ B 2i r_U exactly),
  j = 2l - m, N = 4k - 2g:
  (I1) sig1bar^{2j} pibar^{N} M      ==  pibar^{4k} Tbar + c1 R'                                   (mod pi^N)
  (I2) sig1bar^{4l} pibar^{N} M2     ==  sig1^{2j} pibar^{4k} Tbar + (c1 sig1^{2j} + c3 sig1bar^{2j}) R'   (mod pi^N)
  (I3) pibar^{4k} Tbar == -2i r_T  (mod pi^{4k})
  hence v_pi(M), v_pi(M2) >= min(N, v_p(r_T), v_p(r_U))   (graded form; Lemma H is the case r_T = r_U = 0).
  Universal: T != 0, U != 0, |T| <= (sum|c|) q^{2l}, |U| <= (sum|c|) p^{2k}, M != 0, M2 != 0,
             |M| <= (1+|k0|+|k1|) q^m p^g, |M2| <= (2+|k0|+|k1|) q^j p^g.
Run: nice -n 10 python3 -I -B z34_numeric.py KID KUNIV SAMPLE   (identities for k,l <= KID with all 16 signs;
     universal claims for k,l <= KUNIV on SAMPLE random configurations per (k,l))"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import isqrt
from z34_gauss import gm, gp, ga, gs, gc, gn, gdiv_exact, vpi, configs, pattern, relation_on, mirror, deviation, NAMES
from z34_formal_lib import hdata

MAIN = __name__ == '__main__'
KID = int(sys.argv[1]) if MAIN and len(sys.argv) > 1 else 3
KUNIV = int(sys.argv[2]) if MAIN and len(sys.argv) > 2 else 6
SAMPLE = int(sys.argv[3]) if MAIN and len(sys.argv) > 3 else 50
MUT = sys.argv[4] if MAIN and len(sys.argv) > 4 else ''
rnd = random.Random(34_2026_11_28)
I2 = (0, 2)

def gprime(p):
    for a in range(1, isqrt(p) + 1):
        b2 = p - a*a; b = isqrt(b2)
        if b*b == b2 and b > 0: return (a, b)
PR = [p for p in range(5, 400) if p % 4 == 1 and all(p % r for r in range(2, isqrt(p) + 1))]
def rand_pair():
    p, q = rnd.sample(PR, 2)
    pi, si = gprime(p), gprime(q)
    if rnd.random() < .5: pi = gc(pi)
    if rnd.random() < .5: si = gc(si)
    if rnd.random() < .5: pi = gm(pi, (0, 1))      # an associate: z0 does not change
    return p, q, pi, si

def div_pow(u, pi, N):
    """pi^N | u ?"""
    if u == (0, 0): return True
    return vpi(u, pi) >= N
def vp_int(x, p):
    if x == 0: return 10**9
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

def T_of(cf, ct, si):
    l = cf['l']
    return ga(*[gs(c * cf['s'][n], gm(gp(si, 2*(l + cf['vec'][n][1])), gp(gc(si), 2*(l - cf['vec'][n][1])))) for n, c in ct.items()])
def U_of(cf, cu, pi):
    k, l = cf['k'], cf['l']; parts = []
    for n, c in cu.items():
        a, b = cf['vec'][n]; cs = c * cf['s'][n]
        if b == -l: parts.append(gs(cs, gm(gp(pi, 2*(k + a)), gp(gc(pi), 2*(k - a)))))
        else: parts.append(gs(-cs, gm(gp(pi, 2*(k - a)), gp(gc(pi), 2*(k + a)))))
    return ga(*parts)

def lemma_h_numbers(cf, d, pi, si, mut=''):
    k, l = cf['k'], cf['l']; g, m = d['g'], d['m']; pb = gc(pi); j = 2*l - m
    k0, k1, c3, e1, e2 = d['k0'], d['k1'], d['c3'], d['e1'], d['e2']
    if mut == 'k1': k1 = -k1
    if mut == 'e2': e2 = -e2
    s1 = gc(si) if d['sig1'] == 'sigmabar' else si; s1b = gc(s1)
    mm = m + 1 if mut == 'm' else m
    M = ga(gs(c3, gm(gp(s1, 2*mm), gp(pb, 2*g))), gm(gp(s1b, 2*mm), ga(gs(k0, gp(pb, 2*g)), gs(k1, gp(pi, 2*g)))))
    M2 = ga(gs(c3 * e1, gm(gp(s1b, 2*j), ga(gp(pb, 2*g), gs(e1*e2, gp(pi, 2*g))))),
            gm(gp(s1, 2*j), ga(gs(k0, gp(pb, 2*g)), gs(k1, gp(pi, 2*g)))))
    return M, M2, s1, s1b

stat = {}; bad = {}
def C(k_, n=1): stat[k_] = stat.get(k_, 0) + n
def B(k_): bad[k_] = bad.get(k_, 0) + 1

def check_config(cf, p, q, pi, si, identities=True, mut=''):
    k, l = cf['k'], cf['l']; pb = gc(pi)
    x = {n: deviation(cf, n, pi, si) for n in NAMES}
    if any(v == 0 for v in x.values()): B('zero deviation')
    RT, ct = relation_on(cf, ('X1', 'X2', 'S1')); RU, cu = relation_on(cf, ('X1', 'X2', 'S2'))
    rT = sum(c * x[n] for n, c in ct.items()); rU = sum(c * x[n] for n, c in cu.items())
    if rT == 0 and rU == 0: B('a solution of both relations (!)')
    # Lemma X (i) needs alpha = k on X1, X2, S1: always; (ii) needs |beta| = l on X1, X2, S2: always
    T = T_of(cf, ct, si); U = U_of(cf, cu, pi)
    if T == (0, 0) or U == (0, 0): B('T or U zero')
    if identities:
        if gs(rT, I2) != ga(gm(gp(pi, 4*k), T), gs(-1, gm(gp(pb, 4*k), gc(T)))): B('X1 identity')
        if gs(rU, I2) != ga(gm(gp(gc(si), 4*l), U), gs(-1, gm(gp(si, 4*l), gc(U)))): B('X2 identity')
        C('Lemma X identity tests')
    sT = sum(abs(c) for c in ct.values()); sU = sum(abs(c) for c in cu.values())
    if gn(T) > (sT * q**(2*l))**2 or gn(U) > (sU * p**(2*k))**2: B('T/U size bound')
    out = []
    for d in hdata(cf):
        C('Lemma H (case, orientation) tests')
        g, m, h = d['g'], d['m'], d['h']; j = 2*l - m; N = 4*k - 2*g
        M, M2, s1, s1b = lemma_h_numbers(cf, d, pi, si, mut)
        if M == (0, 0) or M2 == (0, 0): B('M or M2 zero')
        k0, k1 = d['k0'], d['k1']
        if gn(M) > ((1 + abs(k0) + abs(k1)) * q**m * p**g)**2: B('|M| bound')
        if gn(M2) > ((2 + abs(k0) + abs(k1)) * q**j * p**g)**2: B('|M2| bound')
        if identities:
            V = U if d['orient'] == 'U' else gc(U)
            Vp = gs(d['B'], V)
            Rp = ga(gm(gp(s1b, 4*l), gc(Vp)), gs(-1, gm(gp(s1, 4*l), Vp)))
            sgn = -d['B'] if d['orient'] == 'U' else d['B']
            if Rp != gs(sgn * rU, I2): B("R' != -+B 2i r_U")
            Tb = gc(T)
            I1 = ga(gm(gm(gp(s1b, 2*j), gp(pb, N)), M), gs(-1, gm(gp(pb, 4*k), Tb)), gs(-d['c1'], Rp))
            I2_ = ga(gm(gm(gp(s1b, 4*l), gp(pb, N)), M2), gs(-1, gm(gm(gp(s1, 2*j), gp(pb, 4*k)), Tb)),
                     gs(-1, gm(ga(gs(d['c1'], gp(s1, 2*j)), gs(d['c3'], gp(s1b, 2*j))), Rp)))
            I3 = ga(gm(gp(pb, 4*k), Tb), gs(rT, I2))
            ok1, ok2, ok3 = div_pow(I1, pi, N), div_pow(I2_, pi, N), div_pow(I3, pi, 4*k)
            if not ok1: B('I1')
            if not ok2: B('I2')
            if not ok3: B('I3')
            # graded consequence
            need = min(N, vp_int(rT, p), vp_int(rU, p))
            if vpi(M, pi) < need or vpi(M2, pi) < need: B('graded valuation')
            if need > 0: C('graded tests with need > 0')
            C('Lemma H identity tests')
            out.append((ok1, ok2, ok3, vpi(M, pi) >= N))
    return out

def main():
    global Mdiv, Mtot
    # ---- (a) identities, k, l <= KID, all supports, 24 roles, all 16 signs
    Mdiv = 0; Mtot = 0
    for k in range(1, KID + 1):
        for l in range(1, KID + 1):
            for cf in configs(k, l, all_signs=True):
                p, q, pi, si = rand_pair()
                C('configs (a)')
                res = check_config(cf, p, q, pi, si, identities=True, mut=MUT)
                for r in res: Mtot += 1; Mdiv += r[3]
                # mirrored configuration at sigma: the same deviations, Lemma H at sigma
                mc = mirror(cf)
                xm = {n: deviation(mc, n, si, pi) for n in NAMES}
                x = {n: deviation(cf, n, pi, si) for n in NAMES}
                if xm != {'X1': x['X1'], 'X2': x['X2'], 'S1': x['S2'], 'S2': x['S1']}: B('mirror deviations')
                for r in check_config(mc, q, p, si, pi, identities=True, mut=MUT): Mtot += 1; Mdiv += r[3]
    # ---- universal claims for larger k, l on a random sample
    for k in range(1, KUNIV + 1):
        for l in range(1, KUNIV + 1):
            allc = None
            # sample without materialising everything: reservoir over the generator
            res = []
            for i, cf in enumerate(configs(k, l)):
                if len(res) < SAMPLE: res.append(cf)
                else:
                    r = rnd.randrange(i + 1)
                    if r < SAMPLE: res[r] = cf
            for cf in res:
                p, q, pi, si = rand_pair()
                C('configs (universal)')
                check_config(cf, p, q, pi, si, identities=(k <= 8 and l <= 8), mut=MUT)
                check_config(mirror(cf), q, p, si, pi, identities=(k <= 8 and l <= 8), mut=MUT)
    print('KID=%d KUNIV=%d SAMPLE=%d MUT=%r' % (KID, KUNIV, SAMPLE, MUT))
    for k_ in sorted(stat): print('  %s: %d' % (k_, stat[k_]))
    print('  pi^{4k-2g} | M on these non-solutions: %d of %d (not automatic)' % (Mdiv, Mtot))
    print('failures:', bad if bad else 'none')
    print('# z34 numeric: OK' if not bad else '# z34 numeric: FAIL')

if MAIN:
    main()
    sys.exit(0 if not bad else 1)
