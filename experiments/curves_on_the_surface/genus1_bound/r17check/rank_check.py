# Written by an AI model (agent G1C), not read by a person.
#
# Evaluates the round-17 rank condition on my candidate curves, with my own code.
# Data (untrusted, read-only, only integer coefficients used): new20_exact.json (eta20, row1; degree 20)
# and new24_exact.json (the 12 exact degree-24 tensors pp_1..pp_9, mm_1..mm_3).
#
# Condition (round 17, G1Z-1; re-derived in G1C.md section 10): if a curve of genus <= 1 lies over a plane
# curve Gamma (not a cell line), every regular symmetric m-differential restricts to it as c * dz^m, so along
# the tangent lift (x, y, u = dy/dx) of Gamma the vector N = (N_j), N_j = sum_k A_k^(j)(x,y) u^(m-k), stays
# proportional to a fixed vector; hence rank (N; a; b) <= 2 with a = N_x + u N_y, b = N_u.  For genus 0 the
# tensors vanish on the curve, N = 0.  Necessary condition only; evaluated modulo a prime p at F_p-points of
# the reduction of Gamma (rank 3 there proves the tangent lift of Gamma over Q is not in the locus).
# Degree 20 (2 tensors): the ratio row1/eta20 must be constant along Gamma.
#
# Curves (plane equations in (E : alpha : beta)): F1, F2, F3 (binodal quartics of geometric genus 1 from
# search/d4_quartics.py; their components on V~ have genus 1 + 2^r >= 3); alpha = 0 (the 64+64 conics, genus 0:
# positive control, N must vanish); alpha = beta (curves of genus 5); random conics (negative controls).
#
# Usage: python3 -I rank_check.py new20_exact.json new24_exact.json > rank_check.txt

import json, sys, random
import cypari2
from sympy import symbols, expand, Poly, Rational

pari = cypari2.Pari()
p = 1000000007
random.seed(20261201)

def loadj(path):
    return json.loads(open(path).read().split('\n', 1)[1])

def todict(dd):
    return {tuple(map(int, s.split(','))): int(c) % p for s, c in dd.items()}

d20 = loadj(sys.argv[1])
d24 = loadj(sys.argv[2])
T20 = {key: [todict(d20[key][str(k)]) for k in range(21)] for key in ('row1', 'eta20')}
names24 = sorted(d24['tensors'].keys())
Q24 = {nm: [todict(d24['tensors'][nm].get(str(k), {})) for k in range(25)] for nm in names24}

def ev(P, x, y):
    """value and partials of a dict polynomial mod p."""
    v = dx = dy = 0
    for (a, b), c in P.items():
        xa = pow(x, a, p); yb = pow(y, b, p)
        v += c * xa * yb
        if a:
            dx += c * a * pow(x, a - 1, p) * yb
        if b:
            dy += c * b * xa * pow(y, b - 1, p)
    return v % p, dx % p, dy % p

def A20(key, k, x, y):
    return ev(T20[key][k], x, y)

def A24(nm, k, x, y):
    # A_k = W_k Q_k, W_k = (x^3-x)^(12-floor(k/2)) (y^3-y)^(12-floor((24-k)/2))
    e1 = 12 - k // 2; e2 = 12 - (24 - k) // 2
    fx = (x**3 - x) % p; fy = (y**3 - y) % p
    w = pow(fx, e1, p) * pow(fy, e2, p) % p
    wx = (e1 * pow(fx, e1 - 1, p) * (3 * x * x - 1) * pow(fy, e2, p)) % p if e1 else 0
    wy = (e2 * pow(fy, e2 - 1, p) * (3 * y * y - 1) * pow(fx, e1, p)) % p if e2 else 0
    q, qx, qy = ev(Q24[nm][k], x, y)
    return (w * q) % p, (wx * q + w * qx) % p, (wy * q + w * qy) % p

def rows(Afun, keys, m, x, y, u):
    N, a, b = [], [], []
    for key in keys:
        n = ax = bx = 0
        for k in range(m + 1):
            v, vx, vy = Afun(key, k, x, y)
            uk = pow(u, m - k, p)
            n += v * uk
            ax += (vx + u * vy) * uk
            if m - k:
                bx += v * (m - k) * pow(u, m - k - 1, p)
        N.append(n % p); a.append(ax % p); b.append(bx % p)
    return [N, a, b]

def rank(M):
    M = [r[:] for r in M]
    rk = 0; cols = len(M[0])
    for c in range(cols):
        piv = None
        for i in range(rk, len(M)):
            if M[i][c] % p:
                piv = i; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(t * inv) % p for t in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(s - f * t) % p for s, t in zip(M[i], M[rk])]
        rk += 1
    return rk

E, al, be, X, Y = symbols('E alpha beta X Y')

def chart_poly(F):
    G = expand(F.subs({E: (X + Y) / 2, al: (Y - X) / 2, be: 1}, simultaneous=True))
    P = Poly(G, X, Y)
    out = {}
    for (i, j), c in P.terms():
        c = Rational(c)
        out[(i, j)] = int(c.p) * pow(int(c.q), p - 2, p) % p
    return out

def points(Fd, count):
    """F_p-points (x, y, u) on F = 0 away from the cell lines, u = dy/dx = -F_x/F_y."""
    pts = []
    tries = 0
    while len(pts) < count and tries < 2000:
        tries += 1
        x0 = random.randrange(2, p - 2)
        # polynomial in y
        coeffs = {}
        for (i, j), c in Fd.items():
            coeffs[j] = (coeffs.get(j, 0) + c * pow(x0, i, p)) % p
        deg = max(j for j in coeffs if coeffs[j]) if any(coeffs.values()) else -1
        if deg < 1:
            continue
        pol = pari('Mod(1,%d)' % p) * pari(' + '.join('(%d)*y^%d' % (coeffs.get(j, 0), j) for j in range(deg + 1)))
        rts = pari.polrootsmod(pari.lift(pol), p)
        for r in rts:
            y0 = int(pari.lift(r))
            if x0 in (0, 1, p - 1) or y0 in (0, 1, p - 1) or (x0 + y0) % p in (0, 2, p - 2):
                continue
            v, fx, fy = ev(Fd, x0, y0)
            assert v == 0
            if fy == 0:
                continue
            u0 = (-fx * pow(fy, p - 2, p)) % p
            pts.append((x0, y0, u0))
            break
    return pts

curves = {
    'F1': 2 * E**4 - E**2 * (al**2 + be**2) + al**2 * be**2,
    'F2': 3 * E**4 - 6 * E**2 * (al**2 + be**2) - (al**2 - be**2)**2,
    'F3': 5 * E**4 - 2 * E**2 * (al**2 + be**2) + (al**2 - be**2)**2,
    'alpha=0 [N must vanish]': al,
    'alpha=beta': al - be,
    'alpha=-beta': al + be,
    'random conic 1 [negative control]': 3 * E**2 + 5 * E * al - 7 * al**2 + 11 * al * be - 2 * be**2 + 13 * E * be,
    'random conic 2 [negative control]': E**2 - 4 * al**2 + 9 * be**2 + 6 * E * al - al * be,
    'random cubic [negative control]': E**3 + 2 * al**3 - 5 * be**3 + 7 * E * al * be - 3 * E**2 * be,
}

print('Written by an AI model (agent G1C), not read by a person.')
print('rank_check.py: round-17 rank condition on candidate curves, modulo p = %d, own code.' % p)
print('Degree-24 tensors used:', names24)
print()
for name, F in curves.items():
    Fd = chart_poly(F)
    pts = points(Fd, 4)
    print('Curve %s: %d points' % (name, len(pts)))
    for (x0, y0, u0) in pts:
        M24 = rows(A24, names24, 24, x0, y0, u0)
        r24 = rank(M24)
        nz = any(M24[0])
        M20 = rows(A20, ['row1', 'eta20'], 20, x0, y0, u0)
        n1, n2 = M20[0]
        ratio = (n1 * pow(n2, p - 2, p)) % p if n2 else None
        # rank of (N; a; b) restricted to the 9 tensors pp_* (one Klein eigenspace) as well
        pp = [i for i, nm in enumerate(names24) if nm.startswith('pp')]
        r9 = rank([[row[i] for i in pp] for row in M24])
        print('  point (x,y,u)=(%d,%d,%d): N24 nonzero: %s; rank(N;a;b) with 12 tensors = %d, with the 9 pp tensors = %d; row1/eta20 = %s'
              % (x0, y0, u0, nz, r24, r9, ratio))
    print()
