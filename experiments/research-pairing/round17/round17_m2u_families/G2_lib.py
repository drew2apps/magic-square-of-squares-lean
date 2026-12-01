"""Written by an AI model, not read by a person.

G2_lib.py: shared routines of round17_m2u_families (goal 2, "Route A": Theorem M2-U in families).  Needs cypari2.
Imported by the G2_*.py scripts of this folder; nothing is run on import.

The curve.  (r, s) coprime, opposite parity, r > s > 0;  k = r^2 + s^2;  M = max(r, s) = r.
  square type        (m, n) = (r^2 - s^2, 2 r s),                    S = m^2 + n^2 = k^2
  twice-square type  (m, n) = (r^2 + 2 r s - s^2, r^2 - 2 r s - s^2), S = 2 k^2   (n may be negative; only n^2, |n| enter)
  E_a: Y^2 = (X + c)(X + 2 S m^4)(X + 2 S n^4),  c = 2 S m^2 n^2.
  G  = (c, 2 c k^3)             (square type; the degenerate point t = 1)
  Gd = (0, 2 c m n k)           (twice-square type; t = 0),  Gd = 2 R,  R = (s1 s2 + s1 s3 + s2 s3, (s1+s2)(s1+s3)(s2+s3)),
       (s1, s2, s3) = (2 k m n, 2 k m^2, 2 k n^2)
The "section" of a ratio is G (square type) or R (twice-square type).

lower_bound(): the search-free lower bound for canonical heights used in this folder (statement G2-7):
  on a minimal model (PARI's ellminimalmodel; a1, a3 in {0,1}, a2 in {-1,0,1}), let e be the least common multiple of
  2 and of the exponents of the component groups E(Q_p)/E0(Q_p) at the bad primes (from Kodaira type and Tamagawa
  number).  For P of infinite order, Q = e P lies in E0(Q_p) for every p and in the identity component of E(R), so
  (Cremona-Prickett-Siksek 2006, Theorem 2 with every non-archimedean term zero, and the archimedean bound as the
  repository quotes it in exact_last_pair.lam_exact)
      hhat(Q) >= h(x(Q)) - Binf >= log(e3) - Binf,   Binf = log+|j|/4 + log+|b2/12| + log 2* + 1.946,
  where e3 is the largest real root of the 2-division polynomial (x(Q) >= e3 on the identity component, and
  h(x) >= log|x|).  Hence hhat(P) >= lam := (log e3 - Binf)/e^2 when this is positive.  PARI normalisation of hhat
  (hhat = lim h(x(2^n P))/4^n, twice Silverman's).  Precision: cypari2 calls made from Python (ellheight, polrootsreal,
  log) run at 64 bits (about 19 digits) whatever realprecision is; the results are then converted to doubles.
"""
from math import gcd, log
import cypari2
pari = cypari2.Pari()
pari.allocatemem(400 * 10 ** 6, silent=True)
pari.default('parisizemax', 1500 * 10 ** 6)

_min = pari('(E)->my(v,M);M=ellminimalmodel(E,&v);[M,v]')
_half = pari('(E,P)->my(Q);if(ellisdivisible(E,P,2,&Q),Q,0)')
_roots = pari('(E)->my(p=4*x^3+E.b2*x^2+2*E.b4*x+E.b6);polrootsreal(p)')


def pairs(rmax, rmin=2):
    return [(r, s) for r in range(rmin, rmax + 1) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1]


def ratio(r, s, typ):
    if typ == 'sq':
        return r * r - s * s, 2 * r * s
    return r * r + 2 * r * s - s * s, r * r - 2 * r * s - s * s


def curve(r, s, typ):
    """(E_a as a PARI ell, the section as a point of E_a, dict of the integers)."""
    m, n = ratio(r, s, typ)
    k = r * r + s * s
    S = m * m + n * n
    c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    a2, a4, a6 = -(e[0] + e[1] + e[2]), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]
    E = pari.ellinit([0, a2, 0, a4, a6])
    if typ == 'sq':
        assert S == k * k
        P = [c, 2 * c * k ** 3]
    else:
        assert S == 2 * k * k
        s1, s2, s3 = 2 * k * m * n, 2 * k * m * m, 2 * k * n * n
        assert s1 * s1 == c and s2 * s2 == -e[1] and s3 * s3 == -e[2]
        P = [s1 * s2 + s1 * s3 + s2 * s3, (s1 + s2) * (s1 + s3) * (s2 + s3)]
        D2 = pari.ellmul(E, P, 2)
        assert D2[0] == 0, 'R is not a half of Gd'
    assert pari.ellisoncurve(E, P)
    return E, P, dict(m=m, n=n, k=k, S=S, c=c, e=e)


def minimal(E, P):
    red = _min(E)
    Em = pari.ellinit(red[0])
    return Em, pari.ellchangepoint(P, red[1]), red[1]


def comp_exponent(kod, cp):
    """Exponent of E(Q_p)/E0(Q_p) from PARI's Kodaira code and the Tamagawa number (Kodaira-Neron):
    I_n: cyclic of order c_p;  I_n^*, n even (incl. I_0^*): a subgroup of (Z/2)^2;  I_n^*, n odd: a subgroup of Z/4;
    II, II^*: trivial;  III, III^*: order <= 2;  IV, IV^*: order 1 or 3."""
    if kod == 1 or abs(kod) == 2:
        return 1
    if kod > 4:
        return cp
    if kod == -1:
        return min(cp, 2)
    if kod < -4:
        nu = -kod - 4
        return min(cp, 2) if nu % 2 == 0 else cp
    return cp          # III, III*, IV, IV*


def local_data(Em):
    out = []
    fa = pari.factor(pari.abs(Em.disc()))
    for i in range(len(fa[0])):
        p = int(fa[0][i])
        lr = pari.elllocalred(Em, p)
        kod, cp = int(lr[1]), int(lr[3])
        out.append((p, kod, cp, comp_exponent(kod, cp)))
    return out


def Binf(Em):
    j = Em[12]
    num, den = abs(int(pari.numerator(j))), int(pari.denominator(j))
    b2 = int(Em[5])
    lj = max(0.0, float(pari.log(pari(num) * pari('1.'))) - float(pari.log(pari(den) * pari('1.'))))
    lb = max(0.0, log(abs(b2) / 12)) if b2 else 0.0
    return lj / 4 + lb, (log(2) if b2 else 0.0) + 1.946


def lower_bound(Em):
    """dict: e (exponent), e3, Binf, lam (None when log e3 <= Binf)."""
    loc = local_data(Em)
    e = 2
    for (_, _, _, ex) in loc:
        e = e * ex // gcd(e, ex)
    rts = _roots(Em)
    e3 = float(rts[len(rts) - 1])
    b1, b0 = Binf(Em)
    B = b1 + b0
    lam = (log(e3) - B) / (e * e) if e3 > 0 and log(e3) > B else None
    return dict(e=e, e3=e3, Binf=B, lam=lam, loc=loc, ncomp=len(rts))


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def _addmod(a1, a2, a3, a4, P, Q, q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2 + a1 * x2 + a3) % q == 0:
            return None
        lam = (3 * x1 * x1 + 2 * a2 * x1 + a4 - a1 * y1) * pow(2 * y1 + a1 * x1 + a3, -1, q) % q
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, q) % q
    x3 = (lam * lam + a1 * lam - a2 - x1 - x2) % q
    y3 = (-(lam * (x3 - x1) + y1) - a1 * x3 - a3) % q
    return (x3, y3)


def _mulmod(ai, k, P, q):
    R = None
    while k:
        if k & 1:
            R = _addmod(*ai, R, P, q)
        P = _addmod(*ai, P, P, q)
        k >>= 1
    return R


def saturate_odd(Em, Pm, primes, qmax=200000, tries=40):
    """For each odd prime l of `primes`: a good prime q, not dividing the denominators of P, with l | N = #E(F_q) and
    (N/l) P != O mod q.  Since E[2] is rational, 4 | N, so N/l is even and kills E[2]; the map P -> (N/l) P mod q is a
    homomorphism that kills l E(Q) + E[2].  Returns ({l: q}, [l with `tries` failures])."""
    ai = [int(Em[i]) for i in range(5)]
    a1, a2, a3, a4, a6 = ai
    x, y = Pm[0], Pm[1]
    xn, xd = int(pari.numerator(x)), int(pari.denominator(x))
    yn, yd = int(pari.numerator(y)), int(pari.denominator(y))
    D = int(Em.disc())
    todo = [l for l in primes if l > 2]
    done, fails = {}, {l: 0 for l in todo}
    q = 3
    while todo and q < qmax:
        q = int(pari.nextprime(q + 1))
        if D % q == 0 or xd % q == 0 or yd % q == 0:
            continue
        N = q + 1 - int(pari.ellap(Em, q))
        hit = [l for l in todo if N % l == 0]
        if not hit:
            continue
        assert N % 4 == 0
        Pq = (xn * pow(xd, -1, q) % q, yn * pow(yd, -1, q) % q)
        for l in hit:
            if _mulmod((a1, a2, a3, a4), N // l, Pq, q) is not None:
                done[l] = q
                todo.remove(l)
            else:
                fails[l] += 1
                if fails[l] >= tries:
                    todo.remove(l)
    return done, [l for l in primes if l > 2 and l not in done]


def two_saturated(E, P, info):
    """Exact: the section is not in 2 E(Q) + E[2], by the 2-descent classes (x - e_i modulo squares) of P + T,
    T in E[2] (P + T in 2E(Q) iff the three x(P + T) - e_i are squares)."""
    e = info['e']
    pts = [P] + [pari.elladd(E, P, [ei, 0]) for ei in e]
    for Q in pts:
        if all(pari.issquare(Q[0] - ei) for ei in e):
            return False
    return True
