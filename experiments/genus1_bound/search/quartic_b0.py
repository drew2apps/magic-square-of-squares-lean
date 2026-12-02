"""Written by an AI model (g1c), not read by a person.

Item 2 search (genus-1 image): plane quartics F over F_p whose restriction to every one of the nine cell lines is
lambda * (binary quadratic)^2 (all contacts even; b = 0).  A genus-1 curve on V over a plane curve Gamma of geometric
genus 1 needs b = 0, i.e. exactly this (for d = 4).  Exhaustive over F_p: F is determined by its restrictions s_1..s_5
to five cell lines with no three concurrent; s_i in S = {lambda q^2}; agreement at the 10 intersection points;
sequential dictionary filtering (about p^5 steps); then the other four lines are checked.  Double conics F = c Q^2
satisfy the condition trivially and are counted and discarded (test: square restriction on 3 random non-cell lines).
Remaining hits are printed and classified (factorisation over F_p; singular points).
Usage: python3 quartic_b0.py p
"""
import sys, itertools, random, time
import sympy as sp

p = int(sys.argv[1])
random.seed(12345)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
FIVE = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1)]
REST = [c for c in CELLS if c not in FIVE]
MONO = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]          # exponents of (E, al, be)
def cross(u, v):
    return ((u[1]*v[2] - u[2]*v[1]) % p, (u[2]*v[0] - u[0]*v[2]) % p, (u[0]*v[1] - u[1]*v[0]) % p)
def line_points(cov):
    """two points spanning the line cov . x = 0"""
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    pts = [cross(cov, e) for e in basis]
    pts = [q for q in pts if any(q)]
    A = pts[0]
    B = next(q for q in pts[1:] if any(x % p for x in cross(A, q)))
    return A, B
def restriction_matrix(A, B):
    """5 x 15 matrix: coefficients (u^4, u^3 v, ..., v^4) of F(uA + vB) in terms of F's coefficients"""
    u, v = sp.symbols('u v')
    X = [u*A[k] + v*B[k] for k in range(3)]
    M = []
    for (a, b, c) in MONO:
        poly = sp.Poly(sp.expand(X[0]**a * X[1]**b * X[2]**c), u, v)
        col = [int(poly.coeff_monomial(u**(4-k) * v**k)) % p for k in range(5)]
        M.append(col)
    return [list(r) for r in zip(*M)]          # 5 x 15
def ev(s, uv):
    u, v = uv
    return sum(s[k] * pow(u, 4 - k, p) * pow(v, k, p) for k in range(5)) % p
COV = {c: (1 % p, c[0] % p, c[1] % p) for c in CELLS}
LP = {c: line_points(COV[c]) for c in CELLS}
RM = {c: restriction_matrix(*LP[c]) for c in CELLS}
def param_of(c, P):
    """(u, v, scale) with u A + v B = scale * P on line c"""
    A, B = LP[c]
    for u in range(p):
        for v in range(p):
            if (u, v) == (0, 0):
                continue
            Q = tuple((u*A[k] + v*B[k]) % p for k in range(3))
            # Q proportional to P ?
            if not any(x % p for x in cross(Q, P)):
                k0 = next(k for k in range(3) if P[k] % p)
                sc = Q[k0] * pow(P[k0], p - 2, p) % p
                return (u, v), sc
    raise ValueError
# S = {lambda q^2}
def sq(q):
    a, b, c = q
    return ((a*a) % p, (2*a*b) % p, (b*b + 2*a*c) % p, (2*b*c) % p, (c*c) % p)
QS = set()
for q in itertools.product(range(p), repeat=3):
    if any(q):
        QS.add(sq(q))
S = set()
for f in QS:
    for lam in range(1, p):
        S.add(tuple((lam * x) % p for x in f))
S = sorted(S)
S1reps = sorted({sq(q) for q in itertools.product(range(p), repeat=3) if any(q) and next(x for x in q if x) == 1})
inS = set(S)
# intersection points among the five lines and their parameters
pairs = {}
for i, j in itertools.combinations(range(5), 2):
    P = cross(COV[FIVE[i]], COV[FIVE[j]])
    (ui, si), (uj, sj) = param_of(FIVE[i], P), param_of(FIVE[j], P)
    # F(u_i A + v_i B) = si^4 F(P), F(u_j...) = sj^4 F(P)  =>  s_i(ui) * sj^4 = s_j(uj) * si^4
    pairs[(i, j)] = (ui, uj, pow(si, 4, p), pow(sj, 4, p))
def key_for(idx, s, earlier):
    """values of s (on line idx) at the intersections with lines in 'earlier', scaled to F(P) * (prod) ..."""
    out = []
    for e in earlier:
        ui, uj, si4, sj4 = pairs[(e, idx)]
        # need s_e(ui)*sj4 == s(uj)*si4 ; store s(uj)*si4 * inv(sj4)
        out.append(ev(s, uj) * si4 % p * pow(sj4, p - 2, p) % p)
    return tuple(out)
def need_for(idx, prev, earlier):
    return tuple(ev(prev[e], pairs[(e, idx)][0]) for e in earlier)
t0 = time.time()
index = {}
for idx in range(1, 5 + 0):
    earlier = list(range(idx))
    d_ = {}
    for s in S:
        d_.setdefault(key_for(idx, s, earlier), []).append(s)
    index[idx] = d_
# linear algebra: F from (s1..s5): solve R F = s (25 x 15), via sympy over GF(p) once (pseudo-inverse rows)
R = sp.Matrix(sum((RM[c] for c in FIVE), []))
# choose 15 independent rows and invert
rows = []
Mtmp = []
def rank_p(M):
    M = [list(r) for r in M]
    r = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], p - 2, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
allrows = [list(r) for r in R.tolist()]
for k, r in enumerate(allrows):
    if rank_p(Mtmp + [r]) > len(Mtmp):
        Mtmp.append(r); rows.append(k)
    if len(rows) == 15: break
Rsq = sp.Matrix(Mtmp)
Rinv = Rsq.inv_mod(p)
def solveF(svec):
    rhs = sp.Matrix([svec[k] for k in rows])
    Fv = (Rinv * rhs).applyfunc(lambda x: x % p)
    Fl = [int(x) for x in Fv]
    # verify all 25
    for k, r in enumerate(allrows):
        if sum(a*b for a, b in zip(r, Fl)) % p != svec[k] % p:
            return None
    return Fl
def restrict(Fl, c):
    return tuple(sum(a*b for a, b in zip(r, Fl)) % p for r in RM[c])
# random non-cell lines for the double-conic test
randlines = []
while len(randlines) < 3:
    cov = tuple(random.randrange(p) for _ in range(3))
    if any(cov) and all(any(x % p for x in cross(cov, COV[c])) for c in CELLS):
        randlines.append(cov)
RMrand = [restriction_matrix(*line_points(cv)) for cv in randlines]
n_tuples = n_full = n_double = 0
hits = []
for s1 in S1reps:
    prev = {0: s1}
    for s2 in index[1].get(need_for(1, prev, [0]), []):
        prev[1] = s2
        for s3 in index[2].get(need_for(2, prev, [0, 1]), []):
            prev[2] = s3
            for s4 in index[3].get(need_for(3, prev, [0, 1, 2]), []):
                prev[3] = s4
                for s5 in index[4].get(need_for(4, prev, [0, 1, 2, 3]), []):
                    n_tuples += 1
                    svec = list(s1) + list(s2) + list(s3) + list(s4) + list(s5)
                    Fl = solveF(svec)
                    if Fl is None:
                        continue
                    if all(restrict(Fl, c) in inS for c in REST):
                        n_full += 1
                        rr = [tuple(sum(a*b for a, b in zip(r, Fl)) % p for r in M) for M in RMrand]
                        if all(x in inS or not any(x) for x in rr):
                            n_double += 1
                        else:
                            hits.append(Fl)
print('p=%d: |S| = %d, tuples %d, quartics with all nine restrictions square %d, of which double-conic-like %d, '
      'other %d; time %.1fs' % (p, len(S), n_tuples, n_full, n_double, len(hits), time.time() - t0))
E, al, be = sp.symbols('E al be')
def lines_contained(Fl):
    out = []
    for cov in itertools.product(range(p), repeat=3):
        if not any(cov) or next(x for x in cov if x) != 1:
            continue
        A, B = line_points(cov)
        if not any(restrict_gen(Fl, A, B)):
            out.append(cov)
    return out
def restrict_gen(Fl, A, B):
    M = restriction_matrix(A, B)
    return tuple(sum(a*b for a, b in zip(r, Fl)) % p for r in M)
def sing_points(Fl):
    """F_p-rational singular points of F (all partials vanish)"""
    Fx = sum(c * E**a * al**b * be**cc for c, (a, b, cc) in zip(Fl, MONO))
    grads = [sp.diff(Fx, v) for v in (E, al, be)]
    pts = []
    for P in itertools.product(range(p), repeat=3):
        if not any(P) or next(x for x in P if x) != 1:
            continue
        sub = {E: P[0], al: P[1], be: P[2]}
        if all(int(g.subs(sub)) % p == 0 for g in grads) and int(Fx.subs(sub)) % p == 0:
            pts.append(P)
    return pts
for Fl in hits:
    Fx = sp.Poly(sum(c * E**a * al**b * be**cc for c, (a, b, cc) in zip(Fl, MONO)), E, al, be)
    print('  F =', Fx.as_expr(), '| F_p-lines contained:', lines_contained(Fl), '| F_p-singular points:', sing_points(Fl))
