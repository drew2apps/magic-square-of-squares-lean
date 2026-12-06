"""dh_param.py -- input I1 of delta_half/PROOF.md (w1 tier-promotion work; an AI model, Claude).
Python standard library only; exact integer arithmetic; independent of the repository's scripts.

Checks, as polynomial identities over Z (each side has degree <= 4 in each of m, n, u, v, E, p, q,
so agreement on a grid of 6 values per variable proves the identity):
 P1  the general 3x3 magic square with centre E,
         E+p    E-p-q  E+q
         E-p+q  E      E+p-q
         E-q    E+p+q  E-p
     has all eight lines summing to 3E, and its cells satisfy
         A + I = C + G = B + H = D + F = 2E   (I, the cell opposite A, etc.)
         F + H = 2A,  D + H = 2C,  B + F = 2G,  B + D = 2I
     (A..I the cells read row by row).  [Every 3x3 magic square over a field of characteristic 0 has
     this form: the space of magic squares is 3-dimensional and (E, p, q) are free.]
 P2  with b = (mu+nv)/2, d = (mu-nv)/2, f = (nu+mv)/2, h = (nu-mv)/2:
         b^2 + h^2 = d^2 + f^2,   b + d = m u,   h + f = n u,   b - d = n v,   f - h = m v,
     and, writing the corner/centre roots a, c, e, g, i through 2a^2 = f^2+h^2, 2c^2 = d^2+h^2,
     2e^2 = b^2+h^2, 2g^2 = b^2+f^2, 2i^2 = b^2+d^2:
         4a^2 = F0(u, v) = m^2 v^2 + n^2 u^2,       4i^2 = F8(u, v) = m^2 u^2 + n^2 v^2,
         16c^2 = FL(u, v) = (m+n)^2 (u-v)^2 + (m-n)^2 (u+v)^2,
         16g^2 = FU(u, v) = (m-n)^2 (u-v)^2 + (m+n)^2 (u+v)^2,
         16e^2 = F4(u, v) = 2 (m^2+n^2)(u^2+v^2).
     (With t = u/v these are the five forms of the curve C(m:n); n = 1, m = x gives C_eta.)
 P3  converse: if b^2 + h^2 = d^2 + f^2, h + f != 0, and x = (b+d)/(h+f), then with u = h+f,
     v = b - d one has b = (xu+v)/2, d = (xu-v)/2, f = (u+xv)/2, h = (u-xv)/2.  Checked on all
     integer points of the quadric b^2+h^2 = d^2+f^2 with |b|,|d|,|f|,|h| <= 12 and h+f != 0.
Usage: python3 dh_param.py
"""
import sys
from fractions import Fraction as Fr
from itertools import product

ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg)
    ok = ok and c

G = range(-2, 4)   # 6 values per variable

# P1
bad = 0
for E, p, q in product(G, G, G):
    A, B, C = E + p, E - p - q, E + q
    D, E_, F = E - p + q, E, E + p - q
    Gc, H, I = E - q, E + p + q, E - p
    lines = [A + B + C, D + E_ + F, Gc + H + I, A + D + Gc, B + E_ + H, C + F + I, A + E_ + I, C + E_ + Gc]
    if any(s != 3 * E for s in lines): bad += 1
    if not (A + I == C + Gc == B + H == D + F == 2 * E): bad += 1
    if not (F + H == 2 * A and D + H == 2 * C and B + F == 2 * Gc and B + D == 2 * I): bad += 1
check(bad == 0, "P1: magic-square layout, eight line sums 3E, and the five 'twice a cell' relations")

# P2
bad = 0
for m, n, u, v in product(G, G, G, G):
    b, d = Fr(m * u + n * v, 2), Fr(m * u - n * v, 2)
    f, h = Fr(n * u + m * v, 2), Fr(n * u - m * v, 2)
    if b * b + h * h != d * d + f * f: bad += 1
    if (b + d, h + f, b - d, f - h) != (m * u, n * u, n * v, m * v): bad += 1
    a2 = (f * f + h * h) / 2; c2 = (d * d + h * h) / 2; e2 = (b * b + h * h) / 2
    g2 = (b * b + f * f) / 2; i2 = (b * b + d * d) / 2
    F0 = m * m * v * v + n * n * u * u
    F8 = m * m * u * u + n * n * v * v
    FL = (m + n) ** 2 * (u - v) ** 2 + (m - n) ** 2 * (u + v) ** 2
    FU = (m - n) ** 2 * (u - v) ** 2 + (m + n) ** 2 * (u + v) ** 2
    F4 = 2 * (m * m + n * n) * (u * u + v * v)
    if (4 * a2, 4 * i2, 16 * c2, 16 * g2, 16 * e2) != (F0, F8, FL, FU, F4): bad += 1
check(bad == 0, "P2: b,d,f,h parametrisation of b^2+h^2 = d^2+f^2 with (b+d):(h+f) = m:n, and 4a^2=F0, 4i^2=F8, 16c^2=FL, 16g^2=FU, 16e^2=F4")

# P3
bad = cnt = 0
R = range(-12, 13)
for b, d, f, h in product(R, R, R, R):
    if b * b + h * h != d * d + f * f or h + f == 0:
        continue
    cnt += 1
    x = Fr(b + d, h + f); u = h + f; v = b - d
    if (b, d, f, h) != ((x * u + v) / 2, (x * u - v) / 2, (u + x * v) / 2, (u - x * v) / 2): bad += 1
check(bad == 0 and cnt > 0, f"P3: inverse formulas on all {cnt} integer points of the quadric in the box (h+f != 0)")

print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
