"""Written by an AI model, not read by a person.

G1 (round 17), script 2: the exact criterion at a node for every degree m, the count of local conditions, and the
smallest degrees at which Riemann-Roch forces symmetric differentials on the resolution V~ of the surface of
3x3 magic squares of squares.

Run from the repository root:  python3 -I experiments/research-pairing/round17_genus1_bound/g1_node_criterion.py
Needs sympy only.  Deterministic.  About 1 minute.

Part A (G1-6).  C^2/+-1 with coordinates xi1, xi2, minimal resolution with chart zeta = xi1, eta = xi2/xi1,
z = zeta^2.  For 1 <= m <= 9 and every nu < m, nu = m mod 2: the space of tensors
    sum c_{l,j} xi1^(nu-j) xi2^j dxi1^(m-l) dxi2^l
that are regular along the exceptional curve is computed by linear algebra (no negative power of z in the
coefficient of dz^(m-i) deta^i) and compared with the statement
    regular  <=>  divisible by theta^k,  theta = xi1 dxi2 - xi2 dxi1,  k = (m - nu)/2,
i.e. with the dimension (m-k+1)(nu-k+1) if nu >= k and 0 otherwise, and theta^k * (monomials) is checked to
lie in the regular space.
Part B.  c(m) = number of conditions a node imposes on tensors regular on the punctured neighbourhood
       = sum over k = 1..floor(m/2) of (m+1)(m-2k+1) - max(0, (m-k+1)(m-3k+1)),
compared with the formulas of Bruin-Thomas-Varilly-Alvarado for chi^1 (their Prop. 3.7, as read through a
summarising reader) through chi^0 + chi^1 = (m+1)(2m^2+4m-1)/8 + (-1)^m (m+1)/8 (difference of the orbifold
and the smooth Riemann-Roch numbers per node), for 3 <= m <= 300.
Part C.  V~: K^2 = 576, c_2 = 768, 256 nodes, H = pull-back of a line, H^2 = 256, K = (3/2) H.
    L0(m) = chi(V~, S^m Omega) + 256 chi^1(m)                 (lower bound for h^0(V~, S^m Omega), m >= 3)
    L1(m) = L0(m) - 192 (m^2 - 1) + 128 (m + 1)               (the same for S^m Omega(-H), m >= 4)
The first m with L0 > 0, with L1 >= 1, with L1 >= 2.
Part D.  The numbers in Miyaoka's inequality for V~, X_exc, X_max and for V as an orbifold.
Last line: '# matches' or '# DIFFERS'.
"""
from fractions import Fraction as Fr
from math import isqrt, sqrt
from sympy import symbols, expand, Poly, Matrix, Rational, binomial

print("Written by an AI model, not read by a person.")
ok = True
def check(name, cond):
    global ok
    if not cond:
        ok = False
    print(f"   [{'ok' if cond else 'FAIL'}] {name}")

zeta, eta, X, Y = symbols('zeta eta X Y')   # X = dzeta, Y = deta

def chart(j, l, m, nu):
    """the monomial xi1^(nu-j) xi2^j dxi1^(m-l) dxi2^l in the chart: a polynomial in zeta, eta, X, Y"""
    return expand(zeta**nu*eta**j*X**(m - l)*(eta*X + zeta*Y)**l)

def conditions(expr, m, nu):
    """coefficients (polynomials in eta) of X^(m-i) Y^i for i < k = (m-nu)/2: they must vanish.
    (X = dz/(2 zeta): the coefficient of dz^(m-i) deta^i is zeta^(nu-m+2i) times a polynomial in eta.)"""
    k = (m - nu)//2
    P = Poly(expr, X, Y)
    out = []
    for i in range(k):
        cf = P.coeff_monomial(X**(m - i)*Y**i)
        cf = Poly(cf, zeta, eta)
        for (ez, ee), v in cf.terms():
            if v == 0:
                continue
            assert ez == nu + i
            out.append(((i, ee), v))
    return out

print("A. the exact criterion at a node, by linear algebra")
cases = 0; good = 0
for m in range(1, 10):
    for nu in range(m % 2, m, 2):
        k = (m - nu)//2
        mons = [(j, l) for l in range(m + 1) for j in range(nu + 1)]
        rows = {}
        for col, (j, l) in enumerate(mons):
            for key, v in conditions(chart(j, l, m, nu), m, nu):
                rows.setdefault(key, {})[col] = v
        M = Matrix(len(rows), len(mons), lambda r, c: 0)
        for r, key in enumerate(sorted(rows)):
            for c, v in rows[key].items():
                M[r, c] = v
        dim_reg = len(mons) - M.rank()
        formula = (m - k + 1)*(nu - k + 1) if nu >= k else 0
        # theta^k * monomials are regular
        th_ok = True
        if nu >= k:
            x1, x2, d1, d2 = symbols('x1 x2 d1 d2')
            theta = x1*d2 - x2*d1
            for l in range(m - k + 1):
                for j in range(nu - k + 1):
                    t = expand(theta**k*x1**(nu - k - j)*x2**j*d1**(m - k - l)*d2**l)
                    t = expand(t.subs({x1: zeta, x2: zeta*eta, d1: X, d2: eta*X + zeta*Y}, simultaneous=True))
                    if any(v != 0 for _, v in conditions(t, m, nu)):
                        th_ok = False
        cases += 1
        if dim_reg == formula and th_ok:
            good += 1
        else:
            print(f"   m = {m}, nu = {nu}: regular dimension {dim_reg}, formula {formula}, theta-multiples regular: {th_ok}")
print(f"   (m, nu) with 1 <= m <= 9, nu < m, nu = m mod 2: {cases} cases; regular space = theta^k * (tensors of degree m-k with coefficients of degree nu-k) in {good} of {cases}")
check("criterion confirmed in all cases", good == cases)
print("   in particular: no regular tensor at all in weight nu < m/3; the erratum's example (m, nu) = (3, 1) is theta * dxi1^2")

def c0(m):
    return sum((m + 1)*(m - 2*k + 1) - max(0, (m - k + 1)*(m - 3*k + 1)) for k in range(1, m//2 + 1))

def chi1_btv(m):
    r = m % 3
    base = Fr(4, 27)*m**3 + Fr(4, 9)*m**2
    if r == 0:
        return base + Fr(1, 3)*m
    if r == 1:
        return base + Fr(1, 3)*m + Fr(2, 27)
    return base + Fr(1, 9)*m - Fr(5, 27)

def per_node_total(m):
    return Fr((m + 1)*(2*m*m + 4*m - 1), 8) + Fr((-1)**m*(m + 1), 8)

print("B. the number c(m) of conditions per node")
print("   m: c(m) =", ", ".join(f"{m}: {c0(m)}" for m in range(1, 13)))
agree = sum(1 for m in range(3, 301) if c0(m) + chi1_btv(m) == per_node_total(m))
print(f"   c(m) + chi^1_BTV(m) = (m+1)(2m^2+4m-1)/8 + (-1)^m (m+1)/8 for {agree} of 298 values 3 <= m <= 300")
check("agreement with the formula of Bruin-Thomas-Varilly-Alvarado for every 3 <= m <= 300", agree == 298)
print(f"   c(m)/m^3 at m = 3000: {c0(3000)/3000**3:.6f}; 11/108 = {11/108:.6f}")

K2, c2, nodes, H2, KH = 576, 768, 256, 256, 384
def chi_smooth(m, K2=K2, c2=c2):
    return Fr((m + 1)*((2*m*m - 2*m + 1)*K2 - (2*m*m + 4*m - 1)*c2), 12)
def chi_orb(m):
    return chi_smooth(m, K2, c2 - Fr(3, 2)*nodes) + nodes*Fr((-1)**m*(m + 1), 8)
def L0(m):
    return chi_orb(m) - nodes*c0(m)
def L1(m):
    return L0(m) - Fr(KH, 2)*(m*m - 1) + Fr(H2, 2)*(m + 1)

print("C. forced sections on V~ (K^2 = 576, c_2 = 768, 256 nodes; H^2 = 256, K.H = 384)")
check("chi_orb(m) = 32 m^3 - 192 m^2 - 144 m + 80 + 32 (-1)^m (m+1) for m <= 100",
      all(chi_orb(m) == 32*m**3 - 192*m**2 - 144*m + 80 + 32*(-1)**m*(m + 1) for m in range(0, 101)))
check("chi_orb(0) = 1 + p_g = 112", chi_orb(0) == 112)
check("L0(m) = chi(V~, S^m Omega) + 256 chi^1_BTV(m) for 3 <= m <= 300", all(L0(m) == chi_smooth(m) + nodes*chi1_btv(m) for m in range(3, 301)))
print("   known h^0 of the tensors regular on the smooth locus, all characters (retest p18): m = 2..9: 0, 1, 16, 12, 226, 1076, 3626, 6880")
print("   chi_orb(m), m = 2..9:", [int(chi_orb(m)) for m in range(2, 10)], " 256 c(m):", [nodes*c0(m) for m in range(2, 10)])
m0 = next(m for m in range(3, 500) if L0(m) > 0)
allpos0 = all(L0(m) > 0 for m in range(m0, 2000))
print(f"   L0(m) > 0 first at m = {m0}: L0 = {L0(m0)}; L0({m0 - 1}) = {L0(m0 - 1)}; positive for all {m0} <= m < 2000: {allpos0}")
check("first m with a forced section of S^m Omega is 47, with h^0 >= 8448 (the numbers in Bruin-Thomas-Varilly-Alvarado, section 1.4.2, as read)", m0 == 47 and L0(47) == 8448)
m1 = next(m for m in range(4, 500) if L1(m) >= 1)
m2 = next(m for m in range(4, 500) if L1(m) >= 2)
allpos1 = all(L1(m) > 0 for m in range(m1, 2000))
print(f"   L1(m) >= 1 first at m = {m1}: L1 = {L1(m1)}; L1({m1 - 1}) = {L1(m1 - 1)}; positive for all {m1} <= m < 2000: {allpos1}; L1 >= 2 first at m = {m2}")
for m in (m1, m1 + 1, m1 + 2, 60):
    print(f"      m = {m}: L0 = {L0(m)}, L1 = {L1(m)}, chi_orb = {chi_orb(m)}, chi_orb/256 = {float(chi_orb(m)/256):.0f} per character on average; "
          f"bound H.C <= 128 m (3m - 4) = {128*m*(3*m - 4)} from two sections of S^m Omega(-H) without common component")
print(f"   leading coefficients: L0, L1 ~ ({Fr(K2 - c2, 6) + nodes*Fr(4, 27)}) m^3; the m^2 coefficient of L1 is {Fr(-c2, 2) + nodes*Fr(4, 9) - Fr(KH, 2)} (= -c_2/2 + 256*4/9 - 192)")

print("D. Miyaoka's inequality 1.3 (ii) with the Hodge index theorem, genus 1: 2 k^2 <= a (k^2/K^2 + 3k), a = 3 c_2 - K^2")
for name, k2, cc in (("V~ (smooth model)", 576, 768), ("resolution of X_exc", 1152, 1344), ("resolution of X_max", 18432, 15360),
                     ("V as an orbifold (256 nodes of weight 2; NOT covered by the theorem as read)", 576, 384)):
    a = 3*cc - k2
    if a < 2*k2:
        print(f"   {name}: K^2 = {k2}, c_2 = {cc}, a = {a} < 2 K^2: K.C <= 3 a K^2/(2 K^2 - a) = {Fr(3*a*k2, 2*k2 - a)}")
    else:
        print(f"   {name}: K^2 = {k2}, c_2 = {cc}, a = {a} >= 2 K^2 = {2*k2}: no bound (the inequality holds for every k)")
print("   orbifold form with n passages through nodes (gamma = g_orb - 1 = n/4; an EXPECTED form, not a quoted theorem):")
print("   2 (k - 3 gamma)^2 <= 576 (k^2/576 + 3k - 6 gamma)  <=>  k <= 6 gamma + 864 + sqrt(18 gamma^2 + 6912 gamma + 864^2)")
for n in (0, 4, 16, 64, 256, 1024, 10**6):
    g = n/4
    print(f"      n = {n}: K.C <= {6*g + 864 + sqrt(18*g*g + 6912*g + 864**2):.1f}")
print(f"   slope for large n: (6 + 3 sqrt 2)/4 = {(6 + 3*sqrt(2))/4:.4f} per passage; a curve over a plane curve of degree d with cover degree 2^r has K.C = (3/2) 2^r d")
print(f"   and n <= 2^r (n1/2 + n2), n2 <= 3d/2 unramified passages: the inequality bounds d only if n2 < {6/(6 + 3*sqrt(2)):.4f} d - const; 3/2 is not below that")

print("# matches" if ok else "# DIFFERS")
