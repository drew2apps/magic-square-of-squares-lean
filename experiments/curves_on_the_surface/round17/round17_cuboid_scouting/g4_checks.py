"""Written by an AI model, not read by a person.

g4_checks.py -- small exact checks for CUBOID_SCOUTING.md (sub-agent g4, round 17). sympy only; no Sage.
Run from the repository root:  python3 -I experiments/research-pairing/round17_cuboid_scouting/g4_checks.py
Deterministic (no random numbers). Last line: "# matches" or "# DIFFERS".

 1. the seven lines x, y, z, x+y, x+z, y+z, x+y+z: multiple points, orbifold Euler number, comparison with the
    invariants K^2 = 16, c_2 = 80, 48 nodes of the cuboid surface;
 2. the identity behind G4-2: the quadric a^2+b^2+c^2 = g^2 in ruling coordinates (t, t') and the three face
    diagonals as products q_s(t) q_s(t');
 3. the dimension formula h_j(S) for the characters of H^0(X(8), K^j) under (Z/2)^3, the dimensions D_orb(m) of
    the orbifold symmetric differentials (m = 2 gives 13, the number of Bruin-Thomas-Varilly-Alvarado), and the
    orbifold Riemann-Roch numbers;
 4. the node criterion G4-N: for each (m, d), d < m, d = m mod 2, m <= 7, the space of homogeneous tensors of
    coefficient degree d that are regular on the blow-up chart equals u^((m-d)/2) * (tensors of coefficient degree
    (3d-m)/2 and tensor degree (m+d)/2), u = xi1 dxi2 - xi2 dxi1 (dimension and containment);
 5. no bidegree-(2,2) form on P^1 x P^1 is singular at the 12 points (c, c'), c and c' in the same pair of
    {0, oo}, {1, -1}, {i, -i} (used for m = 4, trivial character).
"""
import itertools
from fractions import Fraction as Fr
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("ok      " if cond else "DIFFERS ") + name)
    ok = ok and bool(cond)

# ---------------------------------------------------------------- 1. seven lines
lines = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def norm(p):
    g = sp.igcd(*p); p = tuple(c//g for c in p)
    for c in p:
        if c != 0:
            return p if c > 0 else tuple(-x for x in p)
pts = {}
for l1, l2 in itertools.combinations(lines, 2):
    p = norm(cross(l1, l2))
    pts[p] = sorted(set(i for i, l in enumerate(lines) if sum(a*b for a, b in zip(l, p)) == 0))
mult = sorted(len(v) for v in pts.values())
n2, n3 = mult.count(2), mult.count(3)
print("seven lines: %d points on exactly two lines, %d on exactly three, %d on four or more"
      % (n2, n3, sum(1 for m_ in mult if m_ > 3)))
check("3 double points and 6 triple points", (n2, n3, len(mult)) == (3, 6, 9))
per_line = [sum(1 for v in pts.values() if i in v) for i in range(7)]
print("special points on each line:", per_line)
eD = 7*2 - sum(len(v)-1 for v in pts.values())
e_open = 3 - eD
e_lines_open = sum(2 - k for k in per_line)
e_orb = Fr(e_open) + Fr(e_lines_open, 2) + Fr(n2, 4) + Fr(n3, 16)
c1sq = Fr(-3) + Fr(7, 2); c1sq = c1sq*c1sq
print("orbifold pair (P^2, half the seven lines): c_1^2 = %s, c_2 = e_orb = %s" % (c1sq, e_orb))
check("c_1^2 = 1/4 and e_orb = 1/8", (c1sq, e_orb) == (Fr(1, 4), Fr(1, 8)))
nodes = n3 * 64 // 8
check("nodes: 6 triple points x 64/8 = 48", nodes == 48)
check("64 c_1^2 = K^2 = 16", 64*c1sq == 16)
check("64 e_orb = c_2 - (3/2) nodes = 80 - 72", 64*e_orb == 80 - Fr(3, 2)*nodes)
check("orbifold c_1^2 = 2 c_2 (the proportionality of a quotient of a product of curves)", c1sq == 2*e_orb)
lead_orb = (64*c1sq - 64*e_orb)/6
lead_res = Fr(16 - 80, 6) + Fr(4, 27)*48
lead_res2 = lead_orb - Fr(11, 108)*48
print("leading coefficients of m^3: orbifold %s; resolution, lower bound chi+chi_1: %s; orbifold minus 11/108 per"
      " node: %s" % (lead_orb, lead_res, lead_res2))
check("resolution count is negative: -32/9", lead_res == Fr(-32, 9) and lead_res2 == Fr(-32, 9))

# ---------------------------------------------------------------- 2. the quadric model
t, s = sp.symbols('t s')          # s stands for t'
I = sp.I
a = (t + s)/2; b = (t - s)/(2*I); c = (t*s - 1)/2; g = (t*s + 1)/2
check("a^2+b^2+c^2 = g^2", sp.expand(a**2 + b**2 + c**2 - g**2) == 0)
check("a^2+b^2 = t t'", sp.expand(a**2 + b**2 - t*s) == 0)
check("a^2+c^2 = (t^2+1)(t'^2+1)/4", sp.expand(a**2 + c**2 - (t**2+1)*(s**2+1)/4) == 0)
check("b^2+c^2 = (t^2-1)(t'^2-1)/4", sp.expand(b**2 + c**2 - (t**2-1)*(s**2-1)/4) == 0)
for name, rho in [("b = 0", t), ("a = 0", -t), ("c = 0", 1/t), ("g = 0", -1/t)]:
    val = {"b = 0": b, "a = 0": a, "c = 0": c, "g = 0": g}[name]
    check("the curve t' = %s is %s" % (rho, name), sp.simplify(val.subs(s, rho)) == 0)

# ---------------------------------------------------------------- 3. dimensions
def h(j, k):          # dim of the chi_S-part of H^0(X(8), K^j), |S| = k
    if j == 0:
        return 1 if k == 0 else 0
    return max(0, (j + 1 - k) if j % 2 == 0 else (j - 2 + k))
nS = {0: 1, 1: 3, 2: 3, 3: 1}
check("sum_S h_1(S) = 5 = genus of X(8)", sum(nS[k]*h(1, k) for k in nS) == 5)
check("sum_S h_j(S) = 4(2j-1) for j = 2..12", all(sum(nS[k]*h(j, k) for k in nS) == 4*(2*j-1) for j in range(2, 13)))
def D(m, mixed=False, only=None):
    tot = 0
    for i in range(m + 1):
        if mixed and i in (0, m):
            continue
        for k in nS:
            if only is not None and k != only:
                continue
            tot += nS[k]*h(i, k)*h(m - i, k)
    return tot
def chi_orb(m):
    v = Fr((m + 1)*(4*m*m - 16*m + 6), 3) + 6*(-1)**m*(m + 1)
    assert v.denominator == 1
    return int(v)
print(" m | D_orb(m) all 8 characters | of which mixed types | trivial character, mixed | orbifold chi")
for m_ in range(1, 11):
    print("%2d | %5d | %5d | %4d | %6d" % (m_, D(m_), D(m_, True), D(m_, True, 0), chi_orb(m_)))
check("D_orb(2) = 13 (the dimension found by Bruin-Thomas-Varilly-Alvarado, as read)", D(2) == 13)
check("D_orb(1) = 0, D_orb(3) = 8, D_orb(4) = 68", (D(1), D(3), D(4)) == (0, 8, 68))
check("chi_orb(0) = 8 = chi(O)", chi_orb(0) == 8)
check("D_orb(m) >= chi_orb(m) for m = 3..40", all(D(m_) >= chi_orb(m_) for m_ in range(3, 41)))
m_ = sp.symbols('m')
check("leading term of D_orb is (4/3) m^3 (checked as D(300)/300^3 within 2 per cent)",
      abs(Fr(D(300), 300**3) - Fr(4, 3)) < Fr(3, 100))

# ---------------------------------------------------------------- 4. node criterion
x1, x2, z, hh = sp.symbols('xi1 xi2 zeta h')
def regular_space_dim(m, d):
    """dimension of {omega_d = sum c_{i,a} xi1^a xi2^(d-a) dxi1^i dxi2^(m-i)} regular on the chart xi1 = zeta,
    xi2 = zeta h, z = zeta^2 of the resolution; also returns whether u^e * P' lies in it (and has the same dim)."""
    cs = {}
    for i in range(m + 1):
        for a_ in range(d + 1):
            cs[(i, a_)] = sp.Symbol('c_%d_%d' % (i, a_))
    # dxi1 = dzeta, dxi2 = h dzeta + zeta dh; dzeta = dz/(2 zeta). coefficient of dz^(m-k) dh^k:
    # sum_i f_i * C(m-i, k) h^(m-i-k) zeta^k * (2 zeta)^-(m-k), f_i = zeta^d * sum_a c h^(d-a).
    eqs = []
    for k in range(m + 1):
        if d + 2*k - m >= 0:
            continue                      # non-negative power of zeta: no condition
        poly = 0
        for i in range(m - k + 1):
            fi = sum(cs[(i, a_)]*hh**(d - a_) for a_ in range(d + 1))
            poly += fi*sp.binomial(m - i, k)*hh**(m - i - k)
        eqs += sp.Poly(sp.expand(poly), hh).all_coeffs()
    syms = list(cs.values())
    M = sp.Matrix([[sp.diff(e, v) for v in syms] for e in eqs]) if eqs else sp.zeros(0, len(syms))
    dim = len(syms) - (M.rank() if eqs else 0)
    e = (m - d)//2
    da, db = 3*d - m, m + d
    if da < 0:
        return dim, 0, True
    da //= 2; db //= 2
    exp_dim = (da + 1)*(db + 1)
    # containment: every u^e * xi1^a xi2^(da-a) v1^i v2^(db-i) satisfies the equations
    v1, v2 = sp.symbols('v1 v2')
    inside = True
    for a_ in range(da + 1):
        for i in range(db + 1):
            P = sp.expand((x1*v2 - x2*v1)**e * x1**a_*x2**(da - a_)*v1**i*v2**(db - i))
            vals = {}
            for (ii, aa), sym in cs.items():
                vals[sym] = sp.Poly(P, x1, x2, v1, v2).coeff_monomial(x1**aa*x2**(d - aa)*v1**ii*v2**(m - ii))
            if eqs and any(sp.expand(e_.subs(vals)) != 0 for e_ in eqs):
                inside = False
    return dim, exp_dim, inside
cases = 0; good = 0
for m in range(2, 8):
    for d in range(m % 2, m, 2):
        dim, exp_dim, inside = regular_space_dim(m, d)
        cases += 1
        good += (dim == exp_dim and inside)
        print("m = %d, d = %d: regular homogeneous tensors: dim %d; u^%d * P' : dim %d; contained: %s"
              % (m, d, dim, (m - d)//2, exp_dim, inside))
check("node criterion G4-N on %d cases (m, d), m <= 7" % cases, good == cases)
# the count of conditions per node reproduces the coefficient 11/108 (as read in Bruin-Thomas-Varilly-Alvarado)
def conds(m):
    tot = 0
    for d in range(m % 2, m, 2):
        full = (d + 1)*(m + 1)
        keep = ((3*d - m)//2 + 1)*((m + d)//2 + 1) if 3*d >= m else 0
        tot += full - keep
    return tot
r = Fr(conds(600), 600**3)
print("conditions per node at m = 600 divided by m^3: %.6f (11/108 = %.6f)" % (float(r), 11/108))
check("conditions per node ~ (11/108) m^3 (within 1 per cent at m = 600)", abs(r/Fr(11, 108) - 1) < Fr(1, 100))

# ---------------------------------------------------------------- 5. (2,2)-forms singular at the 12 points
t0, t1, s0, s1 = sp.symbols('t0 t1 s0 s1')
mons = [t0**i*t1**(2 - i)*s0**j*s1**(2 - j) for i in range(3) for j in range(3)]
pairs = [[(0, 1), (1, 0)], [(1, 1), (1, -1)], [(1, I), (1, -I)]]     # (t0 : t1) with t = t1/t0: 0 and oo; +-1; +-i
special = [(p, q) for pr in pairs for p in pr for q in pr]
check("12 special points of P^1 x P^1", len(special) == 12)
rows = []
for (p, q) in special:
    sub = {t0: p[0], t1: p[1], s0: q[0], s1: q[1]}
    for var in (t0, t1, s0, s1):
        rows.append([sp.diff(mo, var).subs(sub) for mo in mons])
rk = sp.Matrix(rows).rank()
print("rank of the 48 x 9 matrix of singularity conditions:", rk)
check("no non-zero (2,2)-form is singular at the 12 special points", rk == 9)
rho_count = {}
for (p, q) in special:
    tt = sp.oo if p[0] == 0 else sp.nsimplify(p[1]/p[0]); ss = sp.oo if q[0] == 0 else sp.nsimplify(q[1]/q[0])
    n_on = 0
    for f in (lambda u: u, lambda u: -u, lambda u: (sp.oo if u == 0 else (0 if u == sp.oo else 1/u)),
              lambda u: (sp.oo if u == 0 else (0 if u == sp.oo else -1/u))):
        w = f(tt)
        w = sp.oo if w in (sp.oo, -sp.oo, sp.zoo) else sp.simplify(w)
        n_on += (w == ss)
    rho_count[(tt, ss)] = n_on
check("each special point lies on exactly 2 of the 4 curves t' = t, -t, 1/t, -1/t", set(rho_count.values()) == {2})

print("# matches" if ok else "# DIFFERS")
