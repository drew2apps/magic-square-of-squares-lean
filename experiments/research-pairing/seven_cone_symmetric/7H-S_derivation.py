"""Written by an AI model, not read by a person.

7H-S: checks of the derivation in CONE_SYMMETRIC.md sections 1-3 (no Sage; Python fractions and cypari2).
  (a) relation (E) of seven_two_primes/SEVEN_TWO_PRIMES.md section 1 against (C): for Gaussian integers pi, sigma,
      G_x^2 - conj(G_x^2) = 2i e^2 Im(Z^alpha W^beta), Z = (pi/pibar)^2, W = (sigma/sigmabar)^2  (exact);
  (b) the separation: with A = pi sigma/(pibar sigmabar), B = pi sigmabar/(pibar sigma), n = 2k-1, the three terms
      are Im A^(2k), Im(B^n A), Im(B^n / A); sum-to-product; Im A^(2k) = 2 s c U_(k-1)(c^2 - s^2)  (exact);
  (c) the polynomial identities behind the curves: f1(-4c^2) = 4 - (Im A^(2k) / s)^2, f1(-4s^2) = 4 - (Im A^(2k)/c)^2;
  (d) real points: solve the separated relation for eta at random xi, check (C) numerically at
      Theta = (xi + eta, xi - eta) and that (x, y) lies on C1..C4;
  (e) the three symmetries of the sign patterns, numerically;
  (f) the curves: f1, factorisations over Q, genera, the genus 4k-3 of the full curve as the sum over the seven
      quadratic subfields of Q(x)(sqrt(-x), sqrt(x+4), sqrt(f1)), rational points of small height, and which of
      them have -x and x+4 both squares.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_symmetric/7H-S_derivation.py
"""
import math, random
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari()
pari.allocatemem(400 * 10**6, silent=True)
print("Written by an AI model, not read by a person.")
OK = True
rng = random.Random(20261129)

class G:                      # Gaussian rationals
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __mul__(s, o): return G(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    def conj(s): return G(s.a, -s.b)
    def norm(s): return s.a*s.a + s.b*s.b
    def inv(s): n = s.norm(); return G(s.a/n, -s.b/n)
    def __pow__(s, n):
        if n < 0: return s.inv() ** (-n)
        r = G(1)
        for _ in range(n): r = r * s
        return r
    def __sub__(s, o): return G(s.a-o.a, s.b-o.b)
    def __eq__(s, o): return s.a == o.a and s.b == o.b

def U(n, w):                  # Chebyshev U_n
    a, b = 1, 2*w
    if n == 0: return a
    for _ in range(n-1): a, b = b, 2*w*b - a
    return b

def Spoly(n, z):
    a, b = 1, z
    if n == 0: return a
    for _ in range(n-1): a, b = b, z*b - a
    return b

def f1(k, x): return 4 + x * Spoly(k-1, x+2)**2

# (a), (b), (c): exact, on random Gaussian integers
na = nb = nc = 0
for trial in range(60):
    pi_ = G(rng.randrange(1, 9), rng.randrange(1, 9)); si = G(rng.randrange(1, 9), rng.randrange(1, 9))
    if pi_.a == pi_.b or si.a == si.b: continue
    for k in (4, 5, 6):
        l = k; n = 2*k - 1
        e = pi_.norm()**k * si.norm()**l
        Z = (pi_ * pi_.conj().inv())**2; W = (si * si.conj().inv())**2
        vecs = [(k, k), (k, -(k-1)), (k-1, -k)]
        ims = []
        for (al, be) in vecs:
            G2 = pi_**(2*(k+al)) * pi_.conj()**(2*(k-al)) * si**(2*(l+be)) * si.conj()**(2*(l-be))
            d = G2 - G2.conj()                       # = 2i Im G^2
            im = (Z**al * W**be).b
            OK &= (d.a == 0 and d.b == 2 * e * e * im); na += 1
            ims.append(im)
        A = pi_ * si * (pi_.conj() * si.conj()).inv(); B = pi_ * si.conj() * (pi_.conj() * si).inv()
        c, s = A.a, A.b
        Bn = B**n
        OK &= ims[0] == (A**(2*k)).b and ims[1] == (Bn * A).b and ims[2] == (Bn * A.inv()).b
        OK &= ims[1] + ims[2] == 2 * Bn.b * c and ims[1] - ims[2] == 2 * Bn.a * s
        OK &= ims[0] == 2 * s * c * U(k-1, c*c - s*s); nb += 1
        if s != 0 and c != 0:
            OK &= f1(k, -4*c*c) == 4 - (ims[0]/s)**2 and f1(k, -4*s*s) == 4 - (ims[0]/c)**2; nc += 1
print("(a) (E) = 2i e^2 (C): %d exact cases (vector, pi, sigma, k) ok: %s" % (na, OK))
print("(b) separation identities: %d exact cases (pi, sigma, k); (c) curve identities: %d exact cases; ok: %s" % (nb, nc, OK))

# (d) real points of the relation
nd = 0
for k in (4, 5, 6):
    n = 2*k - 1
    for (e2, e3) in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
        cnt = 0
        while cnt < 25:
            xi = rng.uniform(0, 2*math.pi)
            if e2 == e3:
                rhs = -e2 * math.sin(2*k*xi) / (2*math.cos(xi))
                if abs(rhs) > 0.999: continue
                eta = math.asin(rhs) / n
                x = -4 * math.sin(xi)**2; y = 2 * math.cos(n*eta); u = 2*math.sin(xi)
            else:
                rhs = -e2 * math.sin(2*k*xi) / (2*math.sin(xi))
                if abs(rhs) > 0.999: continue
                eta = math.acos(rhs) / n
                x = -4 * math.cos(xi)**2; y = 2 * math.sin(n*eta); u = 2*math.cos(xi)
            th, ph = xi + eta, xi - eta
            rel = math.sin(k*th + k*ph) + e2*math.sin(k*th - (k-1)*ph) + e3*math.sin((k-1)*th - k*ph)
            w = math.sqrt(max(0.0, x + 4))
            good = abs(rel) < 1e-9 and abs(y*y - f1(k, x)) < 1e-6 and abs((u*y)**2 - (-x*f1(k, x))) < 1e-6 \
                and abs((w*y)**2 - (x+4)*f1(k, x)) < 1e-6 and abs(u*u + x) < 1e-9
            OK &= good; cnt += 1; nd += 1
print("(d) real points: %d (k, signs, xi) cases satisfy (C) and lie on C1, C2, C3: %s" % (nd, OK))

# (e) symmetries
ne = 0
def rel(k, e2, e3, xi, eta):
    n = 2*k - 1
    return math.sin(2*k*xi) + e2*math.sin(n*eta + xi) + e3*math.sin(n*eta - xi)
for k in (4, 5, 6):
    n = 2*k - 1
    for _ in range(40):
        xi, eta = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
        for e in (1, -1):
            # swap of the two primes: eta -> -eta exchanges (1,e,e) and (1,-e,-e)
            OK &= abs(rel(k, e, e, xi, eta) - rel(k, -e, -e, xi, -eta)) < 1e-9
            # xi -> pi - xi exchanges (1,e,-e) and (1,-e,e) up to the global sign
            OK &= abs(rel(k, e, -e, xi, eta) + rel(k, -e, e, math.pi - xi, eta)) < 1e-9
            # (xi, eta) -> (pi/2 - xi, pi/2 - eta) carries equal signs to opposite signs, up to sign
            a = rel(k, e, e, math.pi/2 - xi, math.pi/2 - eta)
            sg = (-1)**(k+1); e2 = e * (-1)**(k-1) * sg
            OK &= min(abs(a - sg*rel(k, e2, -e2, xi, eta)), abs(a - sg*rel(k, -e2, e2, xi, eta))) < 1e-9
            ne += 1
print("(e) symmetries of the sign patterns: %d random (k, xi, eta, sign) cases: %s" % (ne, OK))

# (f) curves
x = pari("x")
pari("S(n,z)=if(n==0,1,if(n==1,z,z*S(n-1,z)-S(n-2,z)))")
def sq(v):
    return pari.issquare(v)
for k in (4, 5, 6):
    F1 = pari("4 + x*S(%d,x+2)^2" % (k-1))
    print("k = %d: f1 = %s" % (k, F1))
    print("   irreducible over Q: %s; disc f1 = %s" % (bool(pari.polisirreducible(F1)), str(pari.factor(pari.poldisc(F1))).replace(" ", "")))
    curves = [("C1", F1), ("C2", -x*F1), ("C3", (x+4)*F1), ("C4", -x*(x+4)*F1)]
    gsum = 0
    for nm, h in curves:
        d = int(pari.poldegree(h)); sqf = int(pari.poldegree(pari.gcd(h, pari.deriv(h)))) == 0
        g = (d - 1)//2
        gsum += g
        pts = pari.hyperellratpoints(h, 100000)
        xs = sorted(set(str(P[0]) for P in pts))
        both = [v for v in xs if sq(-pari(v)) and sq(pari(v) + 4)]
        inf = "one rational point at infinity" if d % 2 else "no rational point at infinity (leading coefficient -1)"
        print("   %s: y^2 = %s; degree %d, squarefree %s, genus %d; %s; affine rational points with height <= 10^5: %d, x in {%s}; x with -x and x+4 both squares: {%s}"
              % (nm, {"C1": "f1", "C2": "-x f1", "C3": "(x+4) f1", "C4": "-x(x+4) f1"}[nm], d, sqf, g, inf, len(pts), ", ".join(xs), ", ".join(both)))
        OK &= sqf and all(v in ("0", "-4") for v in both)
    OK &= gsum == 4*k - 3
    print("   sum of genera = %d = 4k-3 (genus of the full curve; the other three quadratic subfields have genus 0)" % gsum)
    print("   f1(-4) = %s (negative: x = -4 gives no real point of the full curve); f1(0) = 4" % pari.subst(F1, x, -4))
print("# matches" if OK else "# DIFFERS")
