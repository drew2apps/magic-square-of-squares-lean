# Written with Claude (an AI model). Tier D. push2_aprime step 5: per-fibre certificates that the e = 1 curve S2
# (equivalently: e = 1 at a non-degenerate rational point of F_tau) has no rational point, for tau in T'.
# A certificate is an elliptic quotient of S2 (or of Y_tau) of rank 0 whose rational points are all found and are
# shown not to come from S2:
#  Cm : rank E_m = 0, m = s1 s2                     -> Y_tau(Q) empty (Theorem 1; torsion of E^+ over Q(i) = 4)
#  CP : rank E_P = rank E_P^- = 0 and #E'(Q(i)) = 8 -> C'(Q(i)) = {4 roots, x = +-1}, x = +-1 has Wt = 2 (not square)
#  C12: rank E12 = 0, all #tors points of y^2 = C1 C2 found with x in {0, oo, +-1}
#  CA, CB: rank E_A = 0 (resp. E_B), all torsion points found; each u found is checked (u = x^2, x rational, x != 0,
#       C1, C2, Wt squares and e = 1 at x would be needed)
#  Cab: rank E_ab = 0 (X12 = {C1 Wt, C2 Wt}-torsors finite).
# Also records: DM_ab (rank E_ab <= 1: Demjanenko-Manin on the two E_ab maps, finiteness only), DM_m (rank E_m <= 1),
# Chab1 (2 rk E_m + rk E12 + rk E_A + rk E_B < 5 = genus of Y_tau: Chabauty applicable on Y_tau, not run).
import sys, json
from math import gcd, isqrt
sys.dont_write_bytecode = True
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500 * 10**6)
K = pari.nfinit(pari('t^2+1'))
x, y = pari('x'), pari('y')
def rk(E):
    R = pari.ellrank(pari.ellminimalmodel(pari.ellinit(E))); return [int(R[0]), int(R[1])]
def ntors(E): return int(pari.elltors(pari.ellinit(E))[0])
def quartic_points(q, H):
    """rational points of y^2 = q(x) (deg 3 or 4) with naive height <= H, as a list of (x or 'oo', y)"""
    pts = pari.hyperellratpoints(q, H)
    out = []
    for P in pts:
        out.append((str(P[0]), str(P[1])))
    # points at infinity of the smooth model
    d = int(pari.poldegree(q)); lc = pari.pollead(q)
    if d == 4 and pari.issquare(lc): out += [('oo', '+'), ('oo', '-')]
    if d == 3: out += [('oo', '0')]
    return out
def issq(n): return n >= 0 and isqrt(n)**2 == n
def on_S2(xr, a, b):
    """x = t1/t2 rational (string), returns True if (t1,t2) gives a point of S2 with t1 t2 != 0"""
    X = pari(xr); t1, t2 = int(pari.numerator(X)), int(pari.denominator(X))
    if t1 * t2 == 0: return False
    C1 = a*a*t1*t1 + b*b*t2*t2; C2 = b*b*t1*t1 + a*a*t2*t2; Wt = t1*t1 + t2*t2
    if not (issq(C1) and issq(C2) and issq(Wt)): return False
    Fx, Fy = a*b*(t1*t1 - t2*t2), (a*a + b*b)*t1*t2
    w = isqrt(Fx*Fx + Fy*Fy); v = 2*(w + Fx) if w + Fx else 2*(Fx - w)
    return issq(abs(v))

def sqtab(p):
    t = [False] * p
    for z in range(1, p): t[z * z % p] = True
    return t
def has_pts(p, forms_lin, chars, tab):
    """forms_lin: dict name -> (c1, c2) linear form c1 t1 + c2 t2 mod p; chars: list of tuples of names (products
    that must be squares). Returns True if the (Z/2)^k-cover has an F_p-point (smooth model), testing every
    x in P^1(F_p); at a zero of one linear factor only the characters not containing it are tested."""
    for (t1, t2) in [(1, 0)] + [(z, 1) for z in range(p)]:
        val = {k: (c1 * t1 + c2 * t2) % p for k, (c1, c2) in forms_lin.items()}
        zero = [k for k, v in val.items() if v == 0]
        if len(zero) > 1: return None      # bad prime (two factors meet)
        ok = True
        for ch in chars:
            if zero and zero[0] in ch: continue
            v = 1
            for k in ch: v = v * val[k] % p
            if not tab[v]: ok = False; break
        if ok: return True
    return False
def local_cert(r, s, PMAX=400):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    bad = 2*s1*s2*a*b*N*(s1**8 + 14*s1**4*s2**4 + s2**8)
    found = []
    for p in range(5, PMAX, 4):
        if not pari.isprime(p) or bad % p == 0: continue
        io = int(pari.sqrt(pari.Mod(-1, p)).lift())
        # components of Z1 = a t1 + i b t2, Z2 = b t1 + i a t2 under i -> io and i -> -io; Wt = (t1 + io t2)(t1 - io t2)
        L = {'Z1p': (a, b*io), 'Z1m': (a, -b*io), 'Z2p': (b, a*io), 'Z2m': (b, -a*io), 'wp': (1, io), 'wm': (1, -io)}
        tab = sqtab(p)
        chS2 = [('Z1p', 'Z1m'), ('Z2p', 'Z2m'), ('Z1p', 'Z2p'), ('wp', 'wm')]
        # all 16 characters generated (products), as name multisets mod 2
        import itertools
        def prod(cs):
            cnt = {}
            for c in cs:
                for k in c: cnt[k] = cnt.get(k, 0) ^ 1
            return tuple(sorted(k for k, v in cnt.items() if v))
        allS2 = {prod(c) for n in range(1, 5) for c in itertools.combinations(chS2, n)}
        allS1 = {prod(c) for n in range(1, 4) for c in itertools.combinations([('Z1p', 'Z2p'), ('Z1m', 'Z2m'), ('wp', 'wm')], n)}
        h2 = has_pts(p, L, [c for c in allS2 if c], tab)
        h1 = has_pts(p, L, [c for c in allS1 if c], tab)
        if h2 is False: found.append(('S2', p))
        if h1 is False: found.append(('Y', p))
        if found: break
    return found if found else False
def certs(r, s, have):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; m = s1*s2
    R = dict(have)
    cur = {'E_ab': [0, a*a + b*b, 0, a*a*b*b, 0], 'E12': [0, a**4 + b**4, 0, a**4*b**4, 0],
           'E_P': [0, s2*s2 - s1*s1, 0, -s1*s1*s2*s2, 0], 'E_Pm': [0, s1*s1 - s2*s2, 0, -s1*s1*s2*s2, 0],
           'E_m': [0, 0, 0, -m*m, 0]}
    g = (a*a*x + b*b)*(b*b*x + a*a)*(x + 1)
    cur['E_A'] = pari.ellfromeqn(y**2 - g); cur['E_B'] = pari.ellfromeqn(y**2 - x*g)
    for k, E in cur.items():
        if k not in R: R[k] = rk(E)
    C = {}
    C['Cm'] = R['E_m'][1] == 0 and int(pari.elltors(pari.ellinit([0, 0, 0, 4*m*m, 0], K))[0]) == 4
    if R['E_P'][1] == 0 and R['E_Pm'][1] == 0:
        # C': y^2 = Z1 conj(Z2) Wt over Q(i); with x = i u it is y^2 = q(u), q = (b u - a)(a u + b)(u^2 - 1) over Q.
        # Its Q(i)-points: rank 0 => exactly #E'(Q(i))_tors of them. Known: Q-points of y^2 = q(u) and of
        # -y^2 = q(u) (u rational, so x = i u purely imaginary) and the 4 points x = +-1 (u = -+i, y = +-2 conj(tau)^2,
        # +-2 tau^2). If these already number #tors, every Q(i)-point has x in iQ or x = +-1: none comes from S2.
        E0 = pari.ellinit(pari.ellfromeqn(y**2 - (b*x - a)*(a*x + b)*(x*x - 1)), K)
        T0 = int(pari.elltors(E0)[0])
        qu = (b*x - a)*(a*x + b)*(x*x - 1)
        P1 = quartic_points(qu, 10**4); P2 = quartic_points(-qu, 10**4)
        roots = {P[0] for P in P1 if P[1] == '0'}
        n = len(P1) + len([P for P in P2 if P[1] != '0']) + 4
        # sanity: x = +-1 really are points: q(-+i) = 4 conj(tau)^4 resp. 4 tau^4 up to the substitution
        C['CP'] = True if n == T0 else f'CP count {n} != tors {T0}'
    else: C['CP'] = False
    def check_quartic(key, q, valid_x):
        if R[key][1] != 0: return False
        T = ntors(cur[key]); pts = quartic_points(q, 10**4)
        if len(pts) != T: return f'count {len(pts)} != tors {T}'
        bad = [P for P in pts if P[0] != 'oo' and not valid_x(P[0])]
        return True if not bad else f'unexplained {bad[:3]}'
    q12 = (a*a*x*x + b*b)*(b*b*x*x + a*a)
    C['C12'] = check_quartic('E12', q12, lambda xs: not on_S2(xs, a, b))
    qab = (a*a*x*x + b*b)*(x*x + 1)
    C['Cab'] = check_quartic('E_ab', qab, lambda xs: not on_S2(xs, a, b))
    def valid_u(us):
        U = pari(us)
        if U == 0: return True
        if not pari.issquare(U): return True        # u must be x^2
        return not on_S2(str(pari.sqrt(U)), a, b)
    C['CA'] = check_quartic('E_A', g, valid_u)
    C['CB'] = check_quartic('E_B', x*g, valid_u)
    C['CL'] = local_cert(r, s)
    info = dict(DM_ab=R['E_ab'][1] <= 1, DM_m=R['E_m'][1] <= 1,
                Chab1=(2*R['E_m'][1] + R['E12'][1] + R['E_A'][1] + R['E_B'][1]) < 5)
    return R, C, info
if __name__ == '__main__':
    T = json.load(open('step2_tprime_ranks.json')); Em = json.load(open('step4_Em_T300.json'))
    RMAX = int(sys.argv[1]); out = {}
    for k, rec in T.items():
        r, s = map(int, k.split(','))
        if r > RMAX: continue
        have = {kk: v for kk, v in rec.items() if kk in ('E_ab', 'E12', 'E_A', 'E_B', 'E_P', 'E_Pm')}
        have['E_m'] = Em[k]['rankEm']
        R, C, info = certs(r, s, have)
        ok = [c for c, v in C.items() if v is True or (c == 'CL' and v)]
        out[k] = dict(ranks=R, certs={c: v for c, v in C.items()}, info=info, proved=bool(ok))
        print((r, s), 'proved by', ok or 'NONE', {kk: v for kk, v in R.items()}, info,
              {c: v for c, v in C.items() if isinstance(v, (str, list))}, flush=True)
    json.dump(out, open(sys.argv[2], 'w'))
    n = len(out); pr = sum(v['proved'] for v in out.values())
    print(f'{pr} of {n} fibres of T\' (r <= {RMAX}) have an explicit certificate; remaining:',
          [k for k, v in out.items() if not v['proved']])
