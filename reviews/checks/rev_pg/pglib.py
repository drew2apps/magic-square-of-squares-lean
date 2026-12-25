Written with Claude (an AI model)
# REV_PG library (hostile review of proof_g.md, bm_r3, 24 December 2026 UTC). Tier D.
# Load:  exec(open(G1LIB).read().split('\n', 1)[1], globals()); exec(open(PGLIB).read().split('\n', 1)[1], globals())
# Reuses REV_G1's g1lib.py (read in full: textbook Hilbert symbols, p-adic sqrt, geometry, deep sampler); nothing from
# bm_r3/code or agents/proof_g is imported.  New here: the cover X^(d) with w34 for general d, Gamma'_d, Gamma_d (9 terms),
# beta_d, the identity d(y3+X3)(y4+X4) in Q_p*^2, own corner modes, and own predicted constants.
import math, random

def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

def gauss_prime_pg(p):
    """x + iy, N = p, x odd > 0, y even > 0 (same convention as the author's surf.py, written afresh)."""
    for x in range(1, math.isqrt(p) + 1, 2):
        y2 = p - x * x
        y = math.isqrt(y2)
        if y * y == y2 and y > 0 and y % 2 == 0:
            return (x, y)
    raise ValueError(p)

def factor(n):
    f = []
    q = 2
    while q * q <= n:
        while n % q == 0:
            f.append(q); n //= q
        q += 1
    if n > 1:
        f.append(n)
    return f

def pi_product(k):
    pi = (1, 0)
    for p in factor(k):
        pi = gmul(pi, gauss_prime_pg(p))
    return pi

def flag(pi):
    a, b = pi
    assert a % 2 == 1 and b % 4 == 0
    return ((a % 8 in (3, 5)) + (b % 8 == 4)) % 2

def leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def quart(a, p):
    """(a/p)_4 for p = 1 mod 4 and (a/p) = 1."""
    t = pow(a % p, (p - 1) // 4, p)
    assert t in (1, p - 1), (a, p)
    return 1 if t == 1 else -1

def pred_Gp(k, pi, d, p):
    """proof_g's predicted c_p(Gamma'_d) (own implementation of the stated rule)."""
    if p == 0:
        return 0
    if p == 2:
        return flag(pi)
    if k % p == 0:
        return ((p % 16 == 9) + (quart(d, p) == -1)) % 2
    return 0

def pred_beta(k, d, p):
    """wildE/lawq: c_q(beta_d) = [prod_{p|k} (q/p)_4 = -1] at q | d, else 0."""
    if p in (0, 2) or d % p:
        return 0
    s = 1
    for pk in factor(k):
        s *= quart(p, pk)
    return 1 if s == -1 else 0

# ------------------------------------------------------------------ evaluation on X^(d) at a finite place
def eval_point(k, d, pi, r, s, u, v, p, n, PN):
    """all (e3, e4, w-branch) points of X^(d)(Q_p) of W_k over (r:s, u:v), with the values of the classes.
       returns None if degenerate/undetermined, else a list of dicts."""
    if (r % PN == 0 and s % PN == 0) or (u % PN == 0 and v % PN == 0):
        return None
    G = geom(pi, r, s, u, v)
    F = G['F']
    for j in (1, 2, 3, 4):
        if F[j] == 0:
            return None
    for j in (1, 2, 3, 4):
        if not is_sq_exact(F[j], p):
            return []
    s1, s2 = G['s1'], G['s2']
    X3, Y3 = G['Z'][3]
    X4, Y4 = G['Z'][4]
    R, I = G['Z34']
    if I == 0 or X3 == 0 or Y3 == 0 or X4 == 0 or Y4 == 0 or s1 == 0 or s2 == 0:
        return None
    Nt = r * r + s * s
    y3a = sqrt_exact(F[3], p, n); y4a = sqrt_exact(F[4], p, n)
    out = []
    for e3 in (1, -1):
        for e4 in (1, -1):
            y3 = e3 * y3a % PN; y4 = e4 * y4a % PN
            P = y3 * y4 % PN
            cp = 2 * d * (P + R) % PN
            cm = 2 * d * (P - R) % PN
            Ap = parts(cp, p, n, PN); Am = parts(cm, p, n, PN)
            if Ap is None and Am is None:
                return None
            # cp * cm = 4 d^2 I^2: same class.  w34 = sqrt(cp); if cp is imprecise use w34 = 2 d I / sqrt(cm)
            use = 'p' if (Am is None or (Ap is not None and Ap[0] <= Am[0])) else 'm'
            c = cp if use == 'p' else cm
            q = is_sq(c, p, n, PN)
            if q is None:
                return None
            if not q:
                continue
            vc, uc = parts(c, p, n, PN)
            nn = n - vc - (3 if p == 2 else 1)
            if nn < 8:
                return None
            root = (p ** (vc // 2)) * sqrt_unit(uc % p ** nn, p, nn)        # accurate mod p^(vc/2 + nn)
            if use == 'p':
                w = root % PN
            else:
                # w34 = 2 d I / w'  : represent by its class: valuation and unit part
                vi = val(2 * d * I, p)
                ui = (2 * d * I) // p ** vi
                vr = vc // 2
                ur = root // p ** vr
                modu = p ** nn
                wu = (ui * pow(ur % modu, -1, modu)) % modu
                vw = vi - vr
                if vw < 0:
                    return None
                w = (p ** vw * wu) % PN
            # entries; y3 +- X3 have the same class (product Y3^2), etc.
            wx = pick_class((y3 + X3) % PN, (y3 - X3) % PN, p, n, PN)
            wy = pick_class((y3 + Y3) % PN, (y3 - Y3) % PN, p, n, PN)
            wx4 = pick_class((y4 + X4) % PN, (y4 - X4) % PN, p, n, PN)
            if wx is None or wy is None or wx4 is None:
                return None
            H = lambda a, b: hilb(a % PN if a > 0 else a % PN, b, p, n, PN)
            terms = {
                '2k,y3': hilb(2 * k, y3, p, n, PN),
                'k,y3': hilb(k, y3, p, n, PN),
                '2,y3': hilb(2, y3, p, n, PN),
                's1,y3': hilb(s1, y3, p, n, PN), 's1,wx': hilb(s1, wx, p, n, PN),
                's2,y3': hilb(s2, y3, p, n, PN), 's2,wy': hilb(s2, wy, p, n, PN),
                'd,y3': hilb(d, y3, p, n, PN), 'd,wx': hilb(d, wx, p, n, PN),
                'd,wx4': hilb(d, wx4, p, n, PN), 'k,w': hilb(k, w, p, n, PN),
                'd,-1': hilb(d, -1 % PN, p, n, PN), 'd,Nt': hilb(d, Nt, p, n, PN),
            }
            if any(t is None for t in terms.values()):
                return None
            T = terms
            G1 = (T['2k,y3'] + T['s1,y3'] + T['s1,wx'] + T['s2,y3'] + T['s2,wy']) % 2
            Gp = (G1 + T['d,y3'] + T['d,wx'] + T['k,w']) % 2              # (2k,y3)+(d s1, y3(y3+X3))+(s2,y3(y3+Y3))+(k,w34)
            G9 = (G1 + T['d,y3'] + T['d,wx4'] + T['k,w']) % 2
            naive = (G1 + T['d,y3']) % 2
            # identity I3 pointwise: d (y3 + X3)(y4 + X4) is a square in Q_p (use the y+-X classes: same class)
            idsq = is_sq(d * wx % PN * wx4 % PN, p, n, PN)
            out.append(dict(e3=e3, e4=e4, Gp=Gp, G9=G9, dm1=T['d,-1'], G1=G1, naive=naive, beta=T['d,Nt'],
                            id_ok=(G9 == (Gp + T['d,-1']) % 2), I3sq=idsq,
                            vy3=val(y3, p), vw=val(w, p), vs1=val(s1, p), vs2=val(s2, p), vNt=val(Nt, p)))
    return out

# ------------------------------------------------------------------ own corner modes on top of g1lib.Sampler
FORMS = ('1', '2', '+', '-', 'N')

def set_pi(S, pi):
    S.pi = pi
    S.FC = form_coeffs(pi)
    S.cache = {}

def draw_corner(S, deepmax=12):
    """tau near a root of a tau-form AND sigma near a root of a sigma-form, independent depths up to deepmax."""
    R = S.rng
    f1, f2 = R.choice(FORMS), R.choice(FORMS)
    m1 = R.choice([1, 1, 2, 3, 4, 5, 6, 8, 10, deepmax])
    m2 = R.choice([1, 1, 2, 3, 4, 5, 6, 8, 10, deepmax])
    t = S.near_form(f1, m1)
    g = S.near_form(f2, m2)
    if t is None or g is None:
        return None
    return t[0], t[1], g[0], g[1], 'c:t%s@%d|s%s@%d' % (f1, m1, f2, m2)

def draw_tZ(S, deepmax=12):
    """split p: tau near a root of a tau-form (depth m1), then sigma near a root of Z_j^{+-}(tau, .) (depth m2):
       points on a corner curve close to a corner point."""
    R = S.rng
    if S.iota is None:
        return None
    f1 = R.choice(FORMS)
    m1 = R.choice([0, 1, 1, 2, 3, 4, 6, 8])
    if m1 == 0:
        t = S.rand_P1()
    else:
        t = S.near_form(f1, m1)
    if t is None:
        return None
    j = R.choice((3, 4, 3, 4, 1, 2)); sg = R.choice((1, -1))
    m2 = R.choice((1, 2, 2, 3, 4, 5, 6, 8, 10, deepmax))
    c = S.zform(j, sg, t, 'sig')
    Rt = roots_P1(tuple(q % S.p ** (m2 + 2) for q in c), S.p, m2, R, cap=8)
    if not Rt:
        return None
    g = S.perturb(R.choice(Rt), m2)
    return t[0], t[1], g[0], g[1], 'tZ:t%s@%d|Z%d%s@%d' % (f1, m1, j, '+' if sg > 0 else '-', m2)

def draw_sZ(S, deepmax=12):
    R = S.rng
    if S.iota is None:
        return None
    f2 = R.choice(FORMS)
    m1 = R.choice([0, 1, 1, 2, 3, 4, 6, 8])
    g = S.rand_P1() if m1 == 0 else S.near_form(f2, m1)
    if g is None:
        return None
    j = R.choice((3, 4, 3, 4, 1, 2)); sg = R.choice((1, -1))
    m2 = R.choice((1, 2, 2, 3, 4, 5, 6, 8, 10, deepmax))
    c = S.zform(j, sg, g, 'tau')
    Rt = roots_P1(tuple(q % S.p ** (m2 + 2) for q in c), S.p, m2, R, cap=8)
    if not Rt:
        return None
    t = S.perturb(R.choice(Rt), m2)
    return t[0], t[1], g[0], g[1], 'sZ:s%s@%d|Z%d%s@%d' % (f2, m1, j, '+' if sg > 0 else '-', m2)

def draw_any(S, weights=(0.3, 0.35, 0.2, 0.15)):
    x = S.rng.random()
    w0, w1, w2, w3 = weights
    if x < w0:
        return S.draw()
    if x < w0 + w1:
        return draw_corner(S)
    if x < w0 + w1 + w2:
        return draw_tZ(S) or draw_corner(S)
    return draw_sZ(S) or draw_corner(S)

def run_place(k, d, pi, p, nbase, seed, weights=(0.3, 0.35, 0.2, 0.15), maxtries=None, nbits=900):
    """sample X^(d)(Q_p); returns stats dict: values seen per class, counts, identity failures, examples."""
    S = Sampler(k, p, seed=seed, nbits=nbits)
    set_pi(S, pi)
    seen = {c: {} for c in ('Gp', 'G9', 'dm1', 'G1', 'naive', 'beta')}
    ex = {}
    nb = 0; nev = 0; nund = 0; idf = 0; i3f = 0; tries = 0
    modes = {}
    maxtries = maxtries or 60 * nbase
    while nb < nbase and tries < maxtries:
        tries += 1
        D = draw_any(S, weights)
        if D is None:
            continue
        r, s, u, v, md = D
        out = eval_point(k, d, pi, r, s, u, v, p, S.n, S.PN)
        if out is None:
            nund += 1
            continue
        if not out:
            continue
        nb += 1
        mk = md.split(':')[0] if ':' in md else 'g1'
        modes[mk] = modes.get(mk, 0) + 1
        for P in out:
            nev += 1
            if not P['id_ok']:
                idf += 1
            if P['I3sq'] is False:
                i3f += 1
            for c in seen:
                val_ = P[c]
                seen[c][val_] = seen[c].get(val_, 0) + 1
                key = (c, val_)
                if key not in ex:
                    ex[key] = (r, s, u, v, P['e3'], P['e4'], md)
    return dict(p=p, nbase=nb, nev=nev, nund=nund, idfail=idf, i3fail=i3f, tries=tries, modes=modes,
                seen={c: sorted(seen[c].items()) for c in seen}, ex={'%s=%d' % kk: vv for kk, vv in ex.items()})
