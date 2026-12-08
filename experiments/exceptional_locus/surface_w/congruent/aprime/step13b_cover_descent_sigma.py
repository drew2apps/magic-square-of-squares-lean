# Written with Claude (an AI model). Tier D. 2-cover descent on S2 in sigma-coordinates.
# Lemma (from the gcd form of push_lawAB, hand proof there): if sigma = p0 + i q0 (gcd(p0,q0) = 1) gives a point of S2
# (C1, C2 squares, Z1 Z2 in Q(i)^2, t = sigma^2), then Z1(sigma) and Z2(sigma) are each in Q(i)^2.
# [kappa(Z1(t)) = core(gcd(a,t2) gcd(b,t1)) * 2^{[t1 even]} for primitive t; on S2 each of gcd(a,t1), gcd(a,t2),
#  gcd(b,t1), gcd(b,t2) is a square; t = sigma^2 is primitive with t1 odd, or t = 2t' with t'1 even: kappa = 1 or 4.]
# So S2(Q) = D(Q) as sets of sigma, D = {sigma : Z1(sigma), Z2(sigma) in Q(i)^2}: genus 17, (Z/2)^4-cover of P^1_sigma
# branched at the 8 roots of Z1, conj Z1, Z2, conj Z2 (quadratic forms in sigma; invariant under sigma -> mu sigma).
# Local test at good p = 1 mod 4: sigma = (u:v) in P^1(F_p), t1 = u^2 - v^2, t2 = 2uv, components
# Z1p = a t1 + io b t2, Z1m = a t1 - io b t2, Z2p = b t1 + io a t2, Z2m = b t1 - io a t2: all four must be squares
# (at a simple zero of one of them, the other three). Weil: genus 17, so only p < ~1160 can fail.
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step5_certs import sqtab, pari
def D_has_pts(p, a, b, io, tab, which=('Z1p', 'Z1m', 'Z2p', 'Z2m')):
    for (u, v) in [(1, 0)] + [(z, 1) for z in range(p)]:
        t1, t2 = (u*u - v*v) % p, (2*u*v) % p
        val = {'Z1p': (a*t1 + io*b*t2) % p, 'Z1m': (a*t1 - io*b*t2) % p, 'Z2p': (b*t1 + io*a*t2) % p, 'Z2m': (b*t1 - io*a*t2) % p}
        val = {k: val[k] for k in which}
        zero = [k for k, x in val.items() if x == 0]
        if len(zero) > 1: return None
        if all(tab[x] for k, x in val.items() if k not in zero): return True
    return False
def S2_has_pts(p, a, b, io, tab):
    # same model, characters C1, C2, Z1p Z2p (pairs) -- must agree with the t-coordinate test of step5 (sanity)
    for (u, v) in [(1, 0)] + [(z, 1) for z in range(p)]:
        t1, t2 = (u*u - v*v) % p, (2*u*v) % p
        val = {'Z1p': (a*t1 + io*b*t2) % p, 'Z1m': (a*t1 - io*b*t2) % p, 'Z2p': (b*t1 + io*a*t2) % p, 'Z2m': (b*t1 - io*a*t2) % p}
        zero = [k for k, x in val.items() if x == 0]
        if len(zero) > 1: return None
        chars = [('Z1p', 'Z1m'), ('Z2p', 'Z2m'), ('Z1p', 'Z2p'), ('Z1m', 'Z2m'), ('Z1p', 'Z2m'), ('Z1m', 'Z2p'), ('Z1p', 'Z1m', 'Z2p', 'Z2m')]
        if all(tab[(val[c[0]] * val[c[1]] * (val[c[2]] * val[c[3]] if len(c) == 4 else 1)) % p] for c in chars if not (zero and zero[0] in c)):
            return True
    return False
def run(r, s, PMAX):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    bad = 2*s1*s2*a*b*N*(s1**8 + 14*s1**4*s2**4 + s2**8)
    firstD = firstS2 = None
    for p in range(5, PMAX, 4):
        if not pari.isprime(p) or bad % p == 0: continue
        io = int(pari.sqrt(pari.Mod(-1, p)).lift()); tab = sqtab(p)
        if firstS2 is None and S2_has_pts(p, a, b, io, tab) is False: firstS2 = p
        if firstD is None:
            h = D_has_pts(p, a, b, io, tab)
            if h is None: raise RuntimeError(('bad', r, s, p))
            if h is False: firstD = p
        if firstD and firstS2: break
    return firstD, firstS2
if __name__ == '__main__':
    PMAX = int(sys.argv[1]); C = json.load(open('step5_certs_300.json')); which = sys.argv[2]
    keys = [k for k, v in C.items() if which == 'all' or (not v['proved'] and k != '148,117')]
    closed = 0; open_ = []; s2chk = 0
    for k in keys:
        r, s = map(int, k.split(','))
        d, s2 = run(r, s, PMAX)
        cl = C[k]['certs']['CL']; s2step5 = cl[0][1] if cl else None
        s2chk += (s2 == s2step5) or (s2step5 is None and s2 is None)
        closed += d is not None
        if d is None: open_.append(k)
        print((r, s), 'D(F_p) empty first at', d, '| S2 first (sigma-model)', s2, 'step5', s2step5, flush=True)
    print(f'{closed} of {len(keys)} fibres: D (hence S2) has no F_p-point at some good p < {PMAX}; open: {open_}; '
          f'S2 sigma-model agrees with step5 t-model on {s2chk} of {len(keys)}')
