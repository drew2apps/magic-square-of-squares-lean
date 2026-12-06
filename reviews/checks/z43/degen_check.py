"""Written by an AI model (z43), not read by a person.
Sanity check of the Format A fold (fold4_twin.py): the exact GSqP classes of the degenerate points
(u, v) = (1, 1), (-1, 1) [S a square] or (0, 1), (1, 0) [S twice a square] lie in the final boxes,
and the 2S*d0*d8*c square condition holds there.  GSqP d (x, y): d*(x + iy) = (a + ib)^2 exactly
(searched by a, b with a^2 + b^2 = d*sqrt(x^2+y^2)).  Usage: python3 -I degen_check.py"""
import math, sys
sys.path.insert(0, '.')
from fold4_twin import run, forms, is_sq

def gsq(d, x, y):
    X, Y = d * x, d * y
    N = X * X + Y * Y
    r = math.isqrt(N)
    if r * r != N:
        return False
    # a^2 - b^2 = X, 2ab = Y, a^2 + b^2 = r
    if (r + X) % 2: return False
    a2 = (r + X) // 2; b2 = (r - X) // 2
    a, b = math.isqrt(a2), math.isqrt(b2)
    if a * a != a2 or b * b != b2: return False
    return any(2 * sa * a * sb * b == Y for sa in (1, -1) for sb in (1, -1))

for (m, n, c, lines, pts) in [(195, 28, 1, [(2, 3), (5, 2)], [(1, 1), (-1, 1)]),
                              (440, 279, 1, [(2, 3), (13, 1)], [(1, 1), (-1, 1)]),
                              (223, 167, 37241, [(2, 3), (17, 1), (5, 2)], [(0, 1), (1, 0)]),
                              (719, 161, 115759, [(2, 3), (5, 1), (13, 1), (17, 1)], [(0, 1), (1, 0)])]:
    A, B, boxes, _ = run(m, n, lines)
    S = m * m + n * n
    for (u, v) in pts:
        Fs = forms(m, n, u, v)
        cl = []
        for (x, y), L in zip(Fs, (A, A, B, B)):
            ds = [d for d in L if gsq(d, x, y)]
            cl.append(ds)
        inbox = any(all(any(d in b[i] for d in cl[i]) for i in range(4)) for b in boxes)
        print(f'({m},{n}) point {(u, v)}: classes in candidate lists {cl}; in a final box: {inbox};'
              f' 2S*d0*d8*c square: {[is_sq(2*S*x*y*c) for x in cl[0] for y in cl[1]]}')
