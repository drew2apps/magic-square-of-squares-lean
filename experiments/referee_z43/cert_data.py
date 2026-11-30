"""Written by an AI model (z43), not read by a person.
Prints the Lean data for the Format A class certificates of LEAN_TARGETS_LOCAL_STEP.md: the entry
(m, n, ps, lines), C = 2*S*c, the root list ws, the final boxes, and the pairs enumerated by recs4.
Uses fold4_twin.py (z43's twin of the Lean checker).  Usage: python3 -I cert_data.py"""
import math, sys
sys.path.insert(0, '.')
from fold4_twin import run, primes_of

for (m, n, c, lines) in [(195, 28, 1, [(2, 3), (5, 2)]), (440, 279, 1, [(2, 3), (13, 1)]),
                         (223, 167, 37241, [(2, 3), (17, 1), (5, 2)]),
                         (719, 161, 115759, [(2, 3), (5, 1), (13, 1), (17, 1)])]:
    S = m * m + n * n
    ps = primes_of(2 * m * n * (m - n) * (m + n))
    A, B, boxes, log = run(m, n, lines)
    C = 2 * S * c
    pairs = sorted(set((x, y) for b in boxes for x in b[0] for y in b[1]))
    ws = []
    for (x, y) in pairs:
        r = math.isqrt(C * x * y)
        assert r * r == C * x * y
        ws.append((x, y, r))
    print(f'({m},{n}) c={c}: entry ({m}, {n}, {ps}, {lines}); C = {C} (= 2*{S}*{c});')
    print(f'   ws = {ws}')
    print(f'   candA = {A}, candB = {B}; boxes after fold (Lean order) = {len(boxes)};'
          f' recs4 pairs enumerated = {sum((p**k)**2 for p, k in lines)}')
