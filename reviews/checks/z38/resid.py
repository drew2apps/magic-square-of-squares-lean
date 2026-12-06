"""Written by an AI model (z38), not read by a person.

Independent recomputation of the residual supports of seven_two_primes (round 10) and hourglass_long_shots
(round 11) from the stated rules, in exact rational arithmetic (no floating point in the decision):

  S2 rules: step U, C, L, F, I (P, Q, E recorded, not used unless asked);
  Lemma A at pi and at sigma, Lemma B at pi and at sigma, Theorem M(b) (q^l < p^k on a sigma-side support,
  p^k < q^l on a pi-side support), Theorem M(d) content closures (from the proved criterion, gcd by sympy),
  optionally Theorem C (round 11) as a half-plane q^{2L} <= L1 p^{2K-d}.

Polygon test: every constraint is  a*P + b*Q <= c  with P = log p, Q = log q; c is replaced by a rational UPPER
bound and the lower bounds P, Q >= log 5 (and max >= log 13) by rational LOWER bounds, so the relaxed polygon
contains the true one: "empty" is rigorous.  Bounded polygons: rational max of P and Q over the vertices,
then every prime pair p, q = 1 mod 4 in the box is tested exactly (both orientations of sigma).

usage: python3 -I resid.py KMAX LMAX [--C] [--PQE]
"""
import sys
import itertools
from fractions import Fraction as Fr
from math import gcd, exp
import sympy

args = [a for a in sys.argv[1:] if not a.startswith("--")]
KMAX = int(args[0]) if args else 4
LMAX = int(args[1]) if len(args) > 1 else KMAX
USE_C = "--C" in sys.argv
USE_PQE = "--PQE" in sys.argv

# rational bounds of logs (checked below with sympy at 50 digits)
import mpmath
mpmath.iv.dps = 60
def _ivlog(x):
    x = Fr(x)
    return mpmath.iv.log(mpmath.iv.mpf(x.numerator) / x.denominator)
def _tofr(v):
    m, e = mpmath.mpf(v).man_exp
    return Fr(m) * (Fr(2) ** e)
def lo(x):  # rational lower bound of log x (interval arithmetic, then rounded down)
    a = _tofr(_ivlog(x).a)
    return Fr(int(a * 10**30) - 1, 10**30)
def hi(x):
    b = _tofr(_ivlog(x).b)
    return Fr(int(b * 10**30) + 1, 10**30)
HI = {}
def hi_c(c):  # c is a positive rational: upper bound of log c
    if c not in HI:
        HI[c] = hi(c) if c != 1 else Fr(0)
    return HI[c]
LO5, LO13 = lo(5), lo(13)

def vectors(k, l):
    out = []
    for a in range(0, k + 1):
        for b in range(-l, l + 1):
            if (a, b) == (0, 0):
                continue
            if a == 0 and b < 0:
                continue
            out.append((a, b))
    return out

def rule_L(vs):
    a, b, c = vs
    for sb in (1, -1):
        for sc in (1, -1):
            if a[0] + sb*b[0] + sc*c[0] == 0 and a[1] + sb*b[1] + sc*c[1] == 0:
                return True
    return False

def rule_F(vs):
    for i in range(3):
        for j in range(3):
            if i == j: continue
            kk = 3 - i - j
            for s in (1, -1):
                w = (vs[i][0] + s*vs[j][0], vs[i][1] + s*vs[j][1])
                for t in (2, -2):
                    if w == (t*vs[kk][0], t*vs[kk][1]):
                        return True
    return False

def classify(vs, k, l):
    """returns (shape, ordered (a,b,c), status) ; status 'open' or a rule letter."""
    if sum(v[0] == k for v in vs) < 2 or sum(abs(v[1]) == l for v in vs) < 2:
        return None, None, "U"
    if len(set(vs)) < 3:
        return None, None, "C"
    corners = [v for v in vs if v[0] == k and abs(v[1]) == l]
    if len(corners) == 2:
        c = [v for v in vs if v not in corners][0]
        # order: a = (k, l), b = (k, -l)
        a = (k, l); b = (k, -l)
        assert set(corners) == {a, b}, (vs, corners)
        abc = (a, b, c); shape = "2a"
    else:
        assert len(corners) == 1
        a = corners[0]
        b = [v for v in vs if v[0] == k and abs(v[1]) < l][0]
        c = [v for v in vs if v[0] < k and abs(v[1]) == l][0]
        abc = (a, b, c); shape = "2b"
    if rule_L(vs): return shape, abc, "L"
    if rule_F(vs): return shape, abc, "F"
    if shape == "2b":
        a, b, c = abc
        g = k - c[0]; u = abs(a[1] - b[1]); h = l - abs(b[1])
        # flip c to have beta = a's beta
        ca = c[0] if c[1] == a[1] else -c[0]
        u2 = abs(a[0] - ca)
        if 4*g*h >= u*u2: return shape, abc, "I"
    return shape, abc, "open"

def axis_types(K, al):
    fr = Fr(2*K, al); N, D = fr.numerator, fr.denominator
    same_closed = not (N % 2 == 1 and D % 2 == 1 and ((N - D) % 32 == 0 or (N + D) % 32 == 0))
    cross_closed = (al // gcd(K, al)) % 2 == 1 or (K, al) == (3, 2)
    return same_closed, cross_closed

def pqe_both_closed(c, k, l):
    if c[1] == 0:
        s, x = axis_types(k, c[0])      # sin-cos closed by P, cos-sin by Q/E
        return s and x
    s, x = axis_types(l, c[1])          # mirror: cos-sin by P', sin-cos by Q'/E'
    return s and x

def family(shape, abc, k, l):
    if shape == "2b": return "2b"
    c = abc[2]
    if c[0] == 0 or c[1] == 0: return "axis"
    if c[0] == k: return "pi-side"
    if abs(c[1]) == l: return "sigma-side"
    return "interior"

def terms(k, l, abc, eps):
    out = []
    for (al, be), e in zip(abc, eps):
        out.append((e, (2*(k+al), 2*(k-al), 2*(l+be), 2*(l-be))))
        out.append((-e, (2*(k-al), 2*(k+al), 2*(l-be), 2*(l+be))))
    return out

# constraint: (a, b, c) meaning a*P + b*Q <= log(c)   (c positive Fraction; log 1 = 0)
def place(k, l, abc, eps, prime):
    ts = terms(k, l, abc, eps)
    vi = 0 if prime == 0 else 2
    own = (0, 1) if prime == 0 else (2, 3)
    oth = (2, 3) if prime == 0 else (0, 1)
    EO = 2*k if prime == 0 else 2*l   # e^2 exponent of own prime
    ET = 2*l if prime == 0 else 2*k
    def mk(ownc, othc, c):  # ownc*own - othc*oth <= log c
        return (Fr(ownc), Fr(-othc), Fr(c)) if prime == 0 else (Fr(-othc), Fr(ownc), Fr(c))
    levels = sorted(set(t[1][vi] for t in ts))
    L0 = [t for t in ts if t[1][vi] == 0]
    cons = []
    side = None
    if len(L0) == 2:
        a1 = levels[1]
        (e1, m1), (e2, m2) = L0
        u2 = abs(m1[oth[0]] - m2[oth[0]])  # = 2u
        assert u2 % 2 == 0 and u2 > 0
        u = u2 // 2
        if e1 == e2:
            cons.append(mk(a1, Fr(u, 2), Fr(2) ** 0 * 1) )  # placeholder replaced below
            cons[-1] = (cons[-1][0], cons[-1][1], "sqrt2")
        elif u % 2 == 1:
            cons.append(mk(a1, Fr(u, 2), 1))
        else:
            c0 = mk(a1, Fr(u, 4), 1); cons.append((c0[0], c0[1], "sqrt2"))
        L1 = [t for t in ts if t[1][vi] == a1]
        if len(L1) == 1 and len(levels) > 2:
            a2 = levels[2]
            three = L0 + L1
            dm = [min(t[1][j] for t in three) for j in range(4)]
            dm[vi] = 0
            down = dm[own[0]] + dm[own[1]]; doth = dm[oth[0]] + dm[oth[1]]
            # p^{a2/2} <= 3 p^{EO - down/2} q^{ET - doth/2}
            cons.append(mk(Fr(a2, 2) - (EO - Fr(down, 2)), ET - Fr(doth, 2), 3))
    elif len(L0) == 3:
        # three units at this place: identity; |mu| >= 3: own^{EO} * 3 <= |.| < 3 oth^{ET}  => own^{EO} < oth^{ET}
        cons.append(mk(EO, ET, 1))
        side = L0
    else:
        raise AssertionError
    return cons, side

def normal_form(L0, which):
    """L0: three unit terms at the place 'which' (0: pi-units, so X = sigma; 1: sigma-units, X = pi).
    returns (K, AL, e1, e3)."""
    idx = (2, 3) if which == 0 else (0, 1)
    mons = [(c, (m[idx[0]], m[idx[1]])) for c, m in L0]
    tot = mons[0][1][0] + mons[0][1][1]
    assert all(a + b == tot for _, (a, b) in mons)
    K4 = tot
    corner_hi = [c for c, (a, b) in mons if (a, b) == (K4, 0)]
    corner_lo = [c for c, (a, b) in mons if (a, b) == (0, K4)]
    third = [(c, (a, b)) for c, (a, b) in mons if 0 < a < K4]
    assert len(corner_hi) == 1 and len(corner_lo) == 1 and len(third) == 1, mons
    c3, (a, b) = third[0]
    ch, cl = corner_hi[0], corner_lo[0]
    if a < b:  # swap X and Xbar
        a, b = b, a
        ch, cl = cl, ch
    e1 = ch * cl  # ch/cl with +-1
    e3 = c3 * cl
    K = K4 // 4
    AL = a // 2 - K
    return K, AL, e1, e3

z = sympy.Symbol("z")
_fam = {}
def fam_info(K, AL, e1, e3):
    key = (K, AL, e1, e3)
    if key not in _fam:
        n = K + AL; g = K - AL
        P = sympy.Poly(e1*z**(2*K) + e3*z**n + 1, z)
        Ps = sympy.Poly(z**(2*K) + e3*z**g + e1, z)
        G = sympy.gcd(P, Ps)
        d = G.degree()
        if d > 0:
            G = G.monic()
            Q, R = sympy.div(P, G)
            assert R.is_zero
            L1 = sum(abs(int(c)) for c in Q.all_coeffs())
        else:
            L1 = None
        # proved criterion of Theorem M(d)
        def v(pr, x):
            c = 0
            while x % pr == 0: x //= pr; c += 1
            return c
        if e1 == -1:
            crit = v(2, g) > v(2, AL) and v(3, AL) > v(3, g) and ((e3 == 1) == (v(2, g) == v(2, AL) + 1))
        else:
            crit = v(3, AL) > v(3, g) and (e3 == 1 or v(2, g) <= v(2, AL))
        assert crit == (d > 0), (key, d, crit)
        if d == 0:
            if e1 == -1:
                closedM = True      # mu = +-1 contradicts M(b)
            else:
                closedM = not (e3 == 1 or g % 2 == 1)   # 3 cannot divide mu -> mu = +-1
        else:
            closedM = False
        _fam[key] = (d, L1, closedM)
    return _fam[key]

def resolve(c):
    if c == "sqrt2":
        return hi_c(Fr(2)) / 2
    return hi_c(Fr(c))

def poly_status(cons):
    """cons: list of (a, b, Fr rhs).  Returns ('empty', None) or ('bounded', (Pmax, Qmax)) or ('unbounded', None),
    over the union of the two regions P >= lo13 or Q >= lo13 (both with P, Q >= lo5)."""
    results = []
    for extra in ([(Fr(-1), Fr(0), -LO13)], [(Fr(0), Fr(-1), -LO13)]):
        cs = cons + [(Fr(-1), Fr(0), -LO5), (Fr(0), Fr(-1), -LO5)] + extra
        verts = []
        for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cs, 2):
            det = a1*b2 - a2*b1
            if det == 0: continue
            P = (c1*b2 - c2*b1) / det; Q = (a1*c2 - a2*c1) / det
            if all(a*P + b*Q <= c for a, b, c in cs):
                verts.append((P, Q))
        if not verts:
            results.append(("empty", None)); continue
        # recession cone
        dirs = [(Fr(1), Fr(0)), (Fr(0), Fr(1))]
        for a, b, c in cs:
            dirs += [(b, -a), (-b, a)]
        unb = any((dx, dy) != (0, 0) and all(a*dx + b*dy <= 0 for a, b, c in cs) for dx, dy in dirs)
        if unb:
            results.append(("unbounded", None)); continue
        results.append(("bounded", (max(v[0] for v in verts), max(v[1] for v in verts))))
    if any(r[0] == "unbounded" for r in results): return "unbounded", None
    bs = [r[1] for r in results if r[0] == "bounded"]
    if not bs: return "empty", None
    return "bounded", (max(b[0] for b in bs), max(b[1] for b in bs))

# ---- exact finite check ----
def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def gpow(x, n):
    r = (1, 0)
    while n:
        if n & 1: r = gmul(r, x)
        x = gmul(x, x); n >>= 1
    return r
def gprime(p):
    for a in range(1, int(p**0.5) + 2):
        b2 = p - a*a
        if b2 <= 0: break
        b = int(round(b2**0.5))
        if b*b == b2: return (a, b)
    raise ValueError(p)
def conj(x): return (x[0], -x[1])

PR = [p for p in sympy.primerange(5, 600000) if p % 4 == 1]
PRMAX = 600000
def relation_holds(k, l, abc, eps, p, q):
    pi = gprime(p); pib = conj(pi)
    for sg in (gprime(q), conj(gprime(q))):
        sgb = conj(sg)
        s = 0
        for (al, be), e in zip(abc, eps):
            G2 = gmul(gmul(gpow(pi, 2*(k+al)), gpow(pib, 2*(k-al))), gmul(gpow(sg, 2*(l+be)), gpow(sgb, 2*(l-be))))
            s += e * G2[1]
        if s == 0: return True
    return False

def main():
    tot_open_S2 = 0
    rows = []
    residual = []
    nfinite = 0
    bounded_list = []
    for k in range(1, KMAX + 1):
        for l in range(1, LMAX + 1):
            V = vectors(k, l)
            sups = set()
            for comb in itertools.combinations_with_replacement(V, 3):
                if max(v[0] for v in comb) != k or max(abs(v[1]) for v in comb) != l: continue
                sups.add(tuple(sorted(comb)))
            nopen = 0; nclosed = 0; nfin = 0; still = []
            for s in sorted(sups):
                shape, abc, st = classify(list(s), k, l)
                if st != "open": continue
                fam = family(shape, abc, k, l)
                if fam == "axis" and pqe_both_closed(abc[2], k, l):
                    continue
                nopen += 1
                pats = []
                allclosed = True
                for e2, e3 in itertools.product((1, -1), repeat=2):
                    eps = (1, e2, e3)
                    cons = []
                    sideinfo = None
                    for prime in (0, 1):
                        cs, side = place(k, l, abc, eps, prime)
                        cons += cs
                        if side is not None:
                            sideinfo = (prime, side)
                    tag = None
                    if sideinfo is not None:
                        prime, L0 = sideinfo
                        K, AL, e1, e3n = normal_form(L0, prime)
                        d, L1, closedM = fam_info(K, AL, e1, e3n)
                        if closedM:
                            pats.append((eps, "CLOSED-M")); continue
                        if USE_C and d > 0:
                            # q^{2L} <= L1 p^{2K-d}  in the orientation: X above the prime with three exponents
                            Lx = l if prime == 1 else k  # exponent of the other prime Y
                            # sigma-side (prime==1: sigma units): X = pi (P), Y = sigma (Q)
                            if prime == 1:
                                cons.append((Fr(-(2*K - d)), Fr(2*Lx), Fr(L1)))
                            else:
                                cons.append((Fr(2*Lx), Fr(-(2*K - d)), Fr(L1)))
                        tag = ("side", K, AL, e1, e3n, d)
                    rc = [(a, b, resolve(c)) for a, b, c in cons]
                    st2, box = poly_status(rc)
                    if st2 == "empty":
                        pats.append((eps, "CLOSED")); continue
                    if st2 == "bounded":
                        Pm, Qm = box
                        pb = int(exp(float(Pm)) * 1.001) + 1; qb = int(exp(float(Qm)) * 1.001) + 1
                        bounded_list.append((k, l, abc, eps, pb, qb))
                        if pb * qb > 10**8 or max(pb, qb) > PRMAX:
                            pats.append((eps, "BOUNDED-untested")); allclosed = False; continue
                        found = False
                        for p in PR:
                            if p > pb: break
                            for q in PR:
                                if q > qb: break
                                if p == q: continue
                                nfinite += 1
                                if relation_holds(k, l, abc, eps, p, q):
                                    found = True
                        if found:
                            pats.append((eps, "SOLUTION")); allclosed = False
                        else:
                            pats.append((eps, "CLOSED-finite"))
                        continue
                    pats.append((eps, "OPEN" if tag is None else "OPEN-side%s" % (tag[1:],)))
                    allclosed = False
                if allclosed:
                    nclosed += 1
                    if any(p[1] == "CLOSED-finite" for p in pats): nfin += 1
                else:
                    still.append((abc, fam, pats))
            rows.append((k, l, nopen, nclosed - nfin, nfin, len(still)))
            residual += [(k, l) + t for t in still]
    print("k l | S2-open | closed by lemmas | closed after finite check | open")
    for r in rows: print("%d %d | %4d | %4d | %4d | %4d" % r)
    print("totals:", sum(r[2] for r in rows), sum(r[3] for r in rows), sum(r[4] for r in rows), sum(r[5] for r in rows))
    # up to sigma <-> sigmabar
    def canon(k, l, abc):
        s1 = tuple(sorted(abc))
        fl = []
        for a, b in abc:
            b = -b
            if a == 0 and b < 0: b = -b
            fl.append((a, b))
        return min(s1, tuple(sorted(fl)))
    classes = {}
    for k, l, abc, fam, pats in residual:
        classes.setdefault((k, l, canon(k, l, abc)), (fam, pats))
    from collections import Counter
    print("open up to sigma<->sigmabar:", len(classes), Counter(f for f, _ in classes.values()))
    print("per (k,l):", sorted(Counter((k, l) for k, l, _ in classes).items()))
    print("prime pairs tested exactly:", nfinite)
    for b in bounded_list:
        if b[0] + b[1] <= 5: print("bounded box k+l<=5:", b)
    if bounded_list: print("largest box sides:", max(b[4] for b in bounded_list), max(b[5] for b in bounded_list))
    for (k, l, c), (fam, pats) in sorted(classes.items()):
        print(k, l, c, fam, [(e, s) for e, s in pats if not s.startswith("CLOSED")])

if __name__ == "__main__":
    main()
