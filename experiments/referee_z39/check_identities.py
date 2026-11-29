#!/usr/bin/env python3
"""Written by an AI model (z39), not read by a person.

Independent recheck of cert_probe.py (B) and of the (861,620) identification, written from
CoverDescent.lean (P0, P8, PL, PU, Q) and SecondDescentIdentities.lean (L1..L4, q+, q-), not from
cert_probe.py.  Gaussian integers are pairs of integer polynomials (re, im); no sympy I.
"""
import itertools
import sympy as sp

m, n, u, v = sp.symbols("m n u v")


def gm(p, q):
    return (sp.expand(p[0] * q[0] - p[1] * q[1]), sp.expand(p[0] * q[1] + p[1] * q[0]))


def cj(p):
    return (p[0], sp.expand(-p[1]))


def eq(p, q):
    return sp.expand(p[0] - q[0]) == 0 and sp.expand(p[1] - q[1]) == 0


# CoverDescent.lean
P0 = (m * v, n * u)
P8 = (n * v, m * u)
PL = ((m + n) * (u - v), (m - n) * (u + v))
PU = ((m - n) * (u - v), (m + n) * (u + v))


def Q(f):
    a = gm(P0, cj(P8) if f[0] else P8)
    a = gm(a, cj(PL) if f[1] else PL)
    return gm(a, cj(PU) if f[2] else PU)


# SecondDescentIdentities.lean, cleared by v: v*L1 = alpha0 etc. (lin_L1..lin_L4), v^2 q+ = -gL*conj(gU)
# Instead of trusting lin_*, compute v^k * poly(s) at s = -i u/v directly as a Gaussian pair.
# s = -i u / v ; so v*s = (0, -u).
vs = (0, -u)
V = (v, 0)
S = m**2 + n**2
D = m**2 - n**2
vL = {1: (m * v, 0 - n * vs[1] * 0 + n * u),  # placeholder, recomputed below
      }


def lin(a, b):  # v*(a + b*s) with a, b real polynomials
    return (sp.expand(a * v), sp.expand(b * vs[1]) if False else None)


def scal(c, p):
    return (sp.expand(c * p[0]), sp.expand(c * p[1]))


def add(*ps):
    return (sp.expand(sum(p[0] for p in ps)), sp.expand(sum(p[1] for p in ps)))


# v*(a + b s) = a*v + b*(v s) = (a v, 0) + b*(0, -u)
def vlin(a, b):
    return add((a * v, 0), scal(b, vs))


vL = {1: vlin(m, -n), 2: vlin(m, n), 3: vlin(n, m), 4: vlin(n, -m)}
# v^2 (S s^2 -+ 2 D s + S) = S (v s)^2 -+ 2 D v (v s) + S v^2
vs2 = gm(vs, vs)
vq = {"+": add(scal(S, vs2), scal(-2 * D * v, vs), (S * v**2, 0)),
      "-": add(scal(S, vs2), scal(2 * D * v, vs), (S * v**2, 0))}

UNITS = {"1": (1, 0), "-1": (-1, 0), "i": (0, 1), "-i": (0, -1), "2i": (0, 2), "-2i": (0, -2),
         "2": (2, 0), "-2": (-2, 0)}

print("Written by an AI model (z39), not read by a person.  Output of check_identities.py.")
print("(1) eight products Q f of CoverDescent.lean vs c * (v^4 q L_i L_j) or c * conj(...), c in {+-1, +-i, +-2, +-2i}")
hits = []
for f in itertools.product([False, True], repeat=3):
    prod = Q(f)
    found = []
    for sg in "+-":
        for i in (1, 2):
            for j in (3, 4):
                quart = gm(gm(vq[sg], vL[i]), vL[j])
                for lab, target in (("", quart), ("conj ", cj(quart))):
                    for cn, c in UNITS.items():
                        if eq(prod, gm(c, target)):
                            found.append(f"{cn} * {lab}v^4 q{sg} L{i} L{j}")
    print(f"  f = {tuple(int(b) for b in f)}: {found if found else 'none'}")
    hits += [(f, x) for x in found]
print(f"  total matches: {len(hits)}")

# (2) Is the claimed identity for (861,620) consistent: the quartic q+ L2 L3 at (861,620), its class 713842
# equals the class at the degenerate solutions t = +-1 (s = -+ i), from class_p23_square_type: 2D.
mm, nn = 861, 620
SS, DD = mm**2 + nn**2, mm**2 - nn**2
print("(2) (861,620): S =", SS, "= 1061^2:", SS == 1061**2, "; 2D =", 2 * DD, "; structTable class 713842; equal:", 2 * DD == 713842)

# (3) numeric spot check of the GSq statement at the degenerate solution (u, v) = (1, 1) (t = 1):
# class_of_mem_structTable would give 713842 * Q f = (a + i b)^2 for all f.  Test f = (0,0,0) numerically.
import math


def isgsq(x, y):
    # is x + i y a square in Z[i]?
    N = x * x + y * y
    w = math.isqrt(N)
    if w * w != N:
        return False
    for a2 in ((x + w) // 2, (x - w) // 2):
        if (x + w) % 2:
            return False
        if a2 < 0:
            continue
        a = math.isqrt(a2)
        if a * a == a2:
            if a == 0:
                b2 = -x
                b = math.isqrt(b2) if b2 >= 0 else -1
                if b >= 0 and b * b == b2 and 2 * a * b == y:
                    return True
                continue
            if y % (2 * a) == 0:
                b = y // (2 * a)
                if a * a - b * b == x:
                    return True
    return False


for (uu, vv) in [(1, 1), (-1, 1)]:
    sub = {m: mm, n: nn, u: uu, v: vv}
    for f in itertools.product([False, True], repeat=3):
        q = Q(f)
        x, y = int(q[0].subs(sub)), int(q[1].subs(sub))
        ok = isgsq(713842 * x, 713842 * y)
        print(f"  (u,v) = ({uu},{vv}) f = {tuple(int(b) for b in f)}: 713842 * Q is a Gaussian square: {ok}")
