# Written with Claude (an AI model). Tier D. Full 2-Selmer group over Q(i) of y^2 = (x-e1)(x-e2)(x-e3), e_j in Z[i],
# by linear algebra: Sel^2 = {(d1,d2) in K(S,2)^2 : local image conditions at v in S}; local images by sampling.
# rank E(Q(i)) <= dim Sel^2 - 2. Square classes: split p via Q(i) -> Q_p; inert p via norm; 1+i via units mod 8.
import random
from fractions import Fraction as Fr
from math import gcd
import cypari2
pari = cypari2.Pari()

def vp(n, p):
    if n == 0: return 10**9
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

class G:  # Gaussian rational as (A + B i)/D, integers
    __slots__ = ('A', 'B', 'D')
    def __init__(s, A, B=0, D=1):
        if D < 0: A, B, D = -A, -B, -D
        g = gcd(gcd(A, B), D) or 1
        s.A, s.B, s.D = A // g, B // g, D // g
    def __add__(s, o): return G(s.A*o.D + o.A*s.D, s.B*o.D + o.B*s.D, s.D*o.D)
    def __sub__(s, o): return G(s.A*o.D - o.A*s.D, s.B*o.D - o.B*s.D, s.D*o.D)
    def __mul__(s, o): return G(s.A*o.A - s.B*o.B, s.A*o.B + s.B*o.A, s.D*o.D)
    def iszero(s): return s.A == 0 and s.B == 0

# ---- local square-class maps: return tuple of bits ----
_U8 = None
def _u8_setup():
    global _U8
    units = [(a, b) for a in range(8) for b in range(8) if (a + b) % 2 == 1]
    def mul(x, y): return ((x[0]*y[0] - x[1]*y[1]) % 8, (x[0]*y[1] + x[1]*y[0]) % 8)
    H = set()
    for w in units:
        w2 = mul(w, w)
        for t in [(0, 0), (1, 0), (0, 1), (1, 1)]:
            H.add(((w2[0] + 4*t[0] - 4*t[1]) % 8, (w2[1] + 4*t[0] + 4*t[1]) % 8))   # + (4+4i) t
    cos = {}
    gens = []
    def coset(u): return frozenset(mul(u, h) for h in H)
    # greedy basis of U/H
    span = {coset((1, 0)): (0, 0, 0)}
    for g in units:
        if len(gens) == 3: break
        cg = coset(g)
        if cg in span: continue
        k = len(gens); gens.append(g)
        new = {}
        for c, vec in span.items():
            rep = next(iter(c))
            c2 = coset(mul(rep, g)); v2 = list(vec); v2[k] ^= 1
            new[c2] = tuple(v2)
        span.update(new)
    assert len(span) == 8, len(span)
    look = {}
    for c, vec in span.items():
        for u in c: look[u] = vec
    _U8 = (look, mul)

def cls_two(z):
    """square class of z in Q_2(i)*: (v mod 2, 3 unit bits)."""
    if _U8 is None: _u8_setup()
    look, mul = _U8
    A, B, D = z.A, z.B, z.D
    t = vp(D, 2); Dodd = D >> t
    # z = i^t (A+Bi) (1+i)^(-2t) / Dodd
    v = -2*t
    while (A + B) % 2 == 0:          # divisible by 1+i
        A, B = (A + B) // 2, (B - A) // 2   # (A+Bi)/(1+i) = (A+Bi)(1-i)/2
        v += 1
    # unit u = i^t (A+Bi) / Dodd  mod 8
    inv = pow(Dodd, -1, 8)
    u = ((A*inv) % 8, (B*inv) % 8)
    for _ in range(t % 4): u = mul(u, (0, 1))
    return (v % 2,) + look[u]

def cls_split(z, p, rho, K=60):
    M = p**K
    num = (z.A + z.B*rho) % M
    if num == 0: raise ValueError('precision')
    v = vp(num, p) - vp(z.D, p)
    un = (num // p**vp(num, p)) * pow(z.D // p**vp(z.D, p), -1, p) % p
    return (v % 2, 0 if pow(un, (p-1)//2, p) == 1 else 1)

def cls_inert(z, p):
    m = min(vp(z.A, p), vp(z.B, p))
    v = m - vp(z.D, p)
    A1, B1 = z.A // p**m, z.B // p**m
    n = (A1*A1 + B1*B1) % p
    return (v % 2, 0 if pow(n, (p-1)//2, p) == 1 else 1)

def places(primes):
    """list of places: ('two',), ('split', p, rho), ('inert', p); plus global generators."""
    P = []; gens = [G(0, 1)]   # i
    for p in primes:
        if p == 2:
            P.append(('two',)); gens.append(G(1, 1))
        elif p % 4 == 3:
            P.append(('inert', p)); gens.append(G(p))
        else:
            sol = pari.qfbsolve(pari.Qfb(1, 0, 1), p)
            a, b = int(sol[0]), int(sol[1])
            for (x, y) in ((a, b), (a, -b)):       # pi = x + y i ; embedding with pi -> 0: rho = -x/y mod p^K
                M = p**60
                r0 = (-x * pow(y, -1, p)) % p          # sqrt(-1) mod p with pi -> 0
                rho = r0
                for _ in range(8):                      # Newton/Hensel lift of sqrt(-1) to Z/p^60
                    rho = (rho - (rho*rho + 1) * pow(2*rho, -1, M)) % M
                assert (rho*rho + 1) % M == 0 and (x + y*rho) % p == 0
                P.append(('split', p, rho)); gens.append(G(x, y))
    return P, gens

def cls(z, pl):
    if pl[0] == 'two': return cls_two(z)
    if pl[0] == 'inert': return cls_inert(z, pl[1])
    return cls_split(z, pl[1], pl[2])

def f2_rank(rows):
    rows = [int(''.join(map(str, r)), 2) if r else 0 for r in rows]
    basis = []
    for r in rows:
        for b in basis: r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis), basis

def nullspace_f2(M, ncols):
    """M: list of rows (lists of bits) -> basis of {x : M x = 0}."""
    rows = [list(r) for r in M]
    piv = []; r0 = 0
    for c in range(ncols):
        pr = next((i for i in range(r0, len(rows)) if rows[i][c]), None)
        if pr is None: continue
        rows[r0], rows[pr] = rows[pr], rows[r0]
        for i in range(len(rows)):
            if i != r0 and rows[i][c]: rows[i] = [x ^ y for x, y in zip(rows[i], rows[r0])]
        piv.append(c); r0 += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        x = [0]*ncols; x[fc] = 1
        for i, pc in enumerate(piv):
            if rows[i][fc]: x[pc] = 1
        basis.append(x)
    return basis

def local_image(e, pl, tries=4000, seed=1):
    rnd = random.Random(seed)
    e1, e2, e3 = e
    target = 4 if pl[0] == 'two' else 2
    pi = {'two': G(1, 1)}.get(pl[0]) if pl[0] == 'two' else (G(pl[1]) if pl[0] == 'inert' else None)
    if pl[0] == 'split':
        p, rho = pl[1], pl[2]
        # an element of Q(i) with v_pi = 1 under this embedding: p itself has v = 1 in Q_p
        pi = G(p)
    vecs = []
    def kum(x):
        return cls(x - e1, pl) + cls(x - e2, pl)
    # 2-torsion images
    vecs.append(cls((e1 - e2)*(e1 - e3), pl) + cls(e1 - e2, pl))
    vecs.append(cls(e2 - e1, pl) + cls((e2 - e1)*(e2 - e3), pl))
    def is_sq(z):
        c = cls(z, pl)
        return all(b == 0 for b in c)
    def pw(z, k):
        r = G(1)
        if k >= 0:
            for _ in range(k): r = r * z
        else:
            zi = G(z.A*z.D, -z.B*z.D, z.A*z.A + z.B*z.B)
            for _ in range(-k): r = r * zi
        return r
    for it in range(tries):
        if f2_rank(vecs)[0] >= target: break
        k = rnd.randint(-8, 8)
        w = G(rnd.randint(-50, 50), rnd.randint(-50, 50))
        if w.iszero(): continue
        base = rnd.choice([G(0), e1, e2, e3])
        x = base + pw(pi, k) * w
        fx = (x - e1) * (x - e2) * (x - e3)
        if fx.iszero(): continue
        try:
            if is_sq(fx): vecs.append(kum(x))
        except ValueError:
            continue
    r, _ = f2_rank(vecs)
    return vecs, r, target

def selmer2(e, extra_primes=()):
    """e = (e1, e2, e3) as G with integral entries. Returns dim Sel^2(E/Q(i)) and rank bound."""
    e1, e2, e3 = e
    N = 1
    primes = {2} | set(extra_primes)
    for d in (e1 - e2, e1 - e3, e2 - e3):
        assert d.D == 1
        n = d.A*d.A + d.B*d.B
        for p in pari.factor(n)[0]: primes.add(int(p))
    primes = sorted(primes)
    P, gens = places(primes)
    nb = len(gens)
    stacked = []
    for pl in P:
        vecs, r, target = local_image(e, pl)
        if r < target: return None, f'local image short at {pl[:2]}: {r} < {target}'
        _, Ib = f2_rank(vecs)
        w = 8 if pl[0] == 'two' else 4
        Imat = [[(b >> (w - 1 - j)) & 1 for j in range(w)] for b in Ib]
        Lam = nullspace_f2(Imat, w)       # functionals vanishing on Im
        cols = []
        for g in gens:
            cg = cls(g, pl); one = (0,) * (w // 2)
            cols.append(cg + one); 
        cols2 = []
        for g in gens:
            cg = cls(g, pl); one = (0,) * (w // 2)
            cols2.append(one + cg)
        allc = cols + cols2
        for lam in Lam:
            stacked.append([sum(l * c for l, c in zip(lam, col)) % 2 for col in allc])
    ker = nullspace_f2(stacked, 2 * nb) if stacked else [[1]]
    dim = len(ker)
    return dim, dim - 2

def roots_G(ainvs):
    """Integral roots in Z[i] of x^3 + a2 x^2 + a4 x + a6 (ainvs as PARI objects over y^2+1), as G."""
    a2, a4, a6 = [pari.lift(pari.Mod(t, pari('y^2+1'))) for t in (ainvs[1], ainvs[3], ainvs[4])]
    pol = pari(f'x^3 + ({a2})*x^2 + ({a4})*x + ({a6})')
    rts = pari(f'nfroots(nfinit(y^2+1), {pol})')
    out = []
    for r in rts:
        L = pari.lift(pari.lift(r))
        r0, r1 = pari.polcoef(L, 0, 'y'), pari.polcoef(L, 1, 'y')
        assert pari.denominator(r0) == 1 and pari.denominator(r1) == 1
        out.append(G(int(r0), int(r1)))
    assert len(out) == 3
    return tuple(out)

def isogenous_full2(e):
    """For E: y^2 = prod(x - e_i), return root-triples (in Z[i], as G) of the 2-isogenous curves E/<(e_i,0)> that have full
    2-torsion over Q(i) (alpha*beta a square). E/<(0,0)> for y^2 = x(x-al)(x-be): Y^2 = X(X + (sa+sb)^2)(X + (sa-sb)^2)."""
    out = []
    for i in range(3):
        j, k = [t for t in range(3) if t != i]
        al = e[j] - e[i]; be = e[k] - e[i]
        ab = al * be
        rts = pari(f'nfroots(nfinit(y^2+1), x^2 - ({ab.A} + ({ab.B})*y))')
        if len(rts) == 0: continue
        r = pari.lift(pari.lift(rts[0])); s_ = G(int(pari.polcoef(r, 0, 'y')), int(pari.polcoef(r, 1, 'y')))   # sqrt(al*be)
        # (sa + sb)^2 = al + be + 2 sqrt(al be), (sa - sb)^2 = al + be - 2 sqrt(al be)
        two = G(2)
        p1 = al + be + two * s_; p2 = al + be - two * s_
        out.append((i, (G(0), G(-p1.A, -p1.B), G(-p2.A, -p2.B))))
    return out
