# Written by an AI model (REV09-T), not read by a person.
# Independent numerical check of thm96/PROOF.md Lemma 3.2: at random complex points of V (z_c = sqrt(l_c(x)), random
# branches), R(a, b) = [s_b(sigma_a z)/s_b(z)] / [s_a(sigma_b z)/s_a(z)] is +-1, equal to -1 iff a != b lie on a common
# progression; then the F2-rank of B on F2^9 is 8 with radical {0, 1}. Also sigma_c^* F = s_c^2 F. Own code (mpmath-free,
# complex floats, tolerances 1e-8), not commutator.py.
import cmath, random, itertools
random.seed(51226)
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
progs = []
for P in itertools.combinations(cells, 3):
    (a1, b1), (a2, b2), (a3, b3) = P
    if (a2 - a1)*(b3 - b1) - (a3 - a1)*(b2 - b1) == 0:
        # order as (outer, middle, outer): middle is the average
        for mid in P:
            o = [c for c in P if c != mid]
            if o[0][0] + o[1][0] == 2*mid[0] and o[0][1] + o[1][1] == 2*mid[1]:
                progs.append((o[0], mid, o[1]))
assert len(progs) == 8
I = 1j; s2 = cmath.sqrt(2)
def point():
    E, al, be = (complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(3))
    return {c: cmath.sqrt(E + c[0]*al + c[1]*be) * random.choice((1, -1)) for c in cells}
def fP(z, P): return z[P[0]] + I*z[P[2]]
def F(z):
    v = 1
    for P in progs: v *= fP(z, P)
    return v / z[(0, 0)]**8
def s(z, c):
    v = 1
    for P in progs:
        if c == P[0]: v *= I*s2*z[P[1]]/fP(z, P)
        elif c == P[2]: v *= s2*z[P[1]]/fP(z, P)
    return v
def flip(z, c): w = dict(z); w[c] = -w[c]; return w
ok = True; B = {}
for trial in range(20):
    z = point()
    # check sigma_c^* F = s_c^2 F (the l_c relations hold by construction: z_c^2 = l_c)
    for c in cells:
        if abs(F(flip(z, c)) - s(z, c)**2 * F(z)) > 1e-8 * abs(F(z)): ok = False
    for a, b in itertools.combinations(cells, 2):
        R = (s(flip(z, a), b)/s(z, b)) / (s(flip(z, b), a)/s(z, a))
        sgn = 1 if abs(R - 1) < 1e-8 else (-1 if abs(R + 1) < 1e-8 else None)
        if sgn is None: ok = False; continue
        B.setdefault((a, b), set()).add(sgn)
collinear = lambda a, b: any(a in P and b in P for P in progs)
consistent = all(len(v) == 1 for v in B.values())
match = all((next(iter(v)) == -1) == collinear(a, b) for (a, b), v in B.items())
# F2 rank of B
M = [[0]*9 for _ in range(9)]
for (a, b), v in B.items():
    x = 1 if next(iter(v)) == -1 else 0
    M[cells.index(a)][cells.index(b)] = M[cells.index(b)][cells.index(a)] = x
rows = [int(''.join(map(str, row)), 2) for row in M]
basis = []
for rw in rows:
    for bb in basis: rw = min(rw, rw ^ bb)
    if rw: basis.append(rw)
ones_in_radical = all(sum(row) % 2 == 0 for row in M)
print('sigma_c^* F = s_c^2 F at 20 points x 9 cells:', ok)
print('commutator signs constant over the 20 points:', consistent, '; -1 exactly for collinear pairs:', match)
print('F2-rank of B:', len(basis), '; all-ones vector in the radical:', ones_in_radical)
print('RESULT', 'PASS' if ok and consistent and match and len(basis) == 8 and ones_in_radical else 'FAIL')
