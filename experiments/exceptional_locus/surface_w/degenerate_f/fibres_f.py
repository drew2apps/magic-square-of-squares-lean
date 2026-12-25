# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Per-fibre check of Theorem 108-f's hypotheses and the closure inequality on primitive tau with r <= R:
# rank E_D(Q) = 1 (D = core(ab)), E(Q) = Z G_Q + E[2] (G_Q = (c_h, 2 N s1 s2) on y^2 = x^3 - (ab)^2 x; BST/Chan index bound +
# ellsaturation), (1+i)-saturation of G_f (G_Q = (1+i) G_f) over Q(i); h(G_f) = h(G_Q)/2 (PARI normalisation);
# C0*_f from c0sym's closed-form X(rho_f), rho_f = |b|/a, odd-p sums (NA-3 transported) and the conjectured p = 2 sup
# B2 = (2 v_2(rs) + 3) log 2 (measured at the degenerate points); ratio C0*_f / h(G_f) vs 5/2 and 72.5.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys, math, json
sys.path.insert(0, '../degenerate_sym/classes'); sys.path.insert(0, '../degenerate_sym')
import importlib.util
spec = importlib.util.spec_from_file_location('acs', '../degenerate_sym/classes/allclass_sym.py')
# import only Xsym (the module runs a driver at import time; copy the function instead)
src = open('../degenerate_sym/classes/allclass_sym.py').read().split('rows = []')[0]
ns = {}; exec(compile(src, 'allclass_sym_Xsym', 'exec'), ns); Xsym = ns['Xsym']; arb = ns['arb']
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
K = pari.nfinit('w^2+1')
def core(n): return int(pari.core(abs(n)))
def run(r, s, effort=1):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; ch = N*N
    ab = abs(a*b); D = core(ab); m = math.isqrt(ab//D); assert m*m*D == ab
    E = pari.ellinit([0, 0, 0, -D*D, 0])
    GQ = [pari(ch)/m**2, pari(2*N*s1*s2)/m**3]; assert pari.ellisoncurve(E, GQ)
    rk = pari.ellrank(E, effort); lo, hi = int(rk[0]), int(rk[1])
    out = dict(tau=[r, s], a=a, b=b, D=D, rank=[lo, hi])
    hQ = float(pari.ellheight(E, GQ)); out['hGf'] = hQ/2
    if not (lo == hi == 1): return out
    # index bound (Chan (2.8)-(2.9)/BST): k^2 <= hhat(G_Q) / ((1/4) log D - (1/2) log 2) when D > 4
    lb = 0.25*math.log(D) - 0.5*math.log(2)
    kmax = int(math.sqrt(hQ/lb)) + 1 if lb > 0 else None
    if kmax is None: out['gen'] = 'D too small for BST bound'; return out
    sat = pari.ellsaturation(E, [GQ], max(kmax, 2))
    hs = float(pari.ellheight(E, sat[0]))
    out['index_sq'] = round(hQ/hs, 6); out['kmax'] = kmax
    # over Q(i): is G_f + T (1+i)-divisible for some T?  <=> (1-i)(G_f + T) in 2E(Q(i)) for some T.
    EK = pari.ellinit([0, 0, 0, -D*D, 0], K)
    # G_f: a point with (1+i) G_f = G_Q; find it from the f-side map? use division: (1-i) G_Q = (1-i)(1+i) G_f = 2 G_f
    w = pari('Mod(w, w^2+1)')
    def mulI(P): return [-P[0], w*P[1]] if len(P) == 2 else P
    GQm = list(pari.elladd(EK, GQ, [ -GQ[0], -w*GQ[1] ]))   # (1 - i) G_Q
    divs = pari.ellisdivisible(EK, GQm, 2)
    out['Gf_exists'] = bool(divs)
    Ts = [[0], [0, 0], [D, 0], [-D, 0]]
    if divs:
        Gf = None
        # all halves of (1-i)G_Q: H + E[2]; pick one with (1+i)H = G_Q
        H0 = list(pari.ellisdivisible(EK, GQm, 2, 1)[1]) if False else None
        res = pari.ellisdivisible(EK, GQm, 2)
    # (1+i)-saturation test: for each T, is (1-i)(G_f + T) in 2E(Q(i))?  (1-i)G_f = (1-i)/(1+i) G_Q = -i G_Q
    bad = []
    for T in Ts:
        P = list(pari.elladd(EK, mulI(mulI(mulI(GQ))), list(pari.elladd(EK, T, mulI(mulI(mulI(T)))) if len(T) == 2 else [0])))
        # (1-i)(G_f + T) = -i G_Q + (1-i) T
        if pari.ellisdivisible(EK, P, 2): bad.append(T)
    out['one_plus_i_saturated'] = (len(bad) == 0)
    # closure inequality
    rho_f = abs(b)/a
    X1, Xi, how = Xsym(abs(b), a) if True else None
    X1 = float(X1.upper()); Xi = float(Xi.upper())
    mo = s1*s2
    while mo % 2 == 0: mo //= 2
    v2rs = 0; t_ = r*s
    while t_ % 2 == 0: t_ //= 2; v2rs += 1
    B2 = (2*v2rs + 3)*math.log(2)
    # f-side c = 1 <-> E_n-side c = i (primes of a'b' = -4 s1 s2); f-side c = i <-> E_n-side c = 1 (primes of 2 c_h)
    C1 = (Xi + 2*math.log(mo) + B2)/8; Ci = (X1 + 2*math.log(ch) + B2)/8
    C0 = math.hypot(C1, Ci)
    out.update(rho_f=rho_f, lemma=how, X1=X1, Xi=Xi, B2=B2, C0=C0, ratio=C0/out['hGf'],
               B2max_16=8*math.sqrt(max(0, (2.5*out['hGf'])**2 - 0) ) and None)
    # largest p=2 allowance beta (added to both NA sums) with C0* < T h(G_f)
    def C0b(beta): return math.hypot((Xi + 2*math.log(mo) + beta)/8, (X1 + 2*math.log(ch) + beta)/8)
    for T, key in ((2.5, 'beta16'), (72.5, 'betaK8')):
        lo_, hi_ = -50.0, 5000.0
        if C0b(lo_) >= T*out['hGf']: out[key] = None; continue
        for _ in range(60):
            mid = (lo_ + hi_)/2
            if C0b(mid) < T*out['hGf']: lo_ = mid
            else: hi_ = mid
        out[key] = lo_
    return out
if __name__ == '__main__':
    R = int(sys.argv[1]); outf = sys.argv[2]
    with open(outf, 'w') as fo:
        for r in range(2, R+1):
            for s in range(1, r):
                if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
                o = run(r, s)
                fo.write(json.dumps(o) + '\n'); fo.flush()
