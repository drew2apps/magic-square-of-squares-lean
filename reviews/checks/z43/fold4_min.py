"""Written by an AI model (z43), not read by a person.
Minimal line lists for Format A (fold4_twin.py semantics, Lean order, NO dedup in step4 as in Lean),
for the R2 target at (195,28), (440,279) (class 1) and the direct class targets at (223,167) (37241),
(719,161) (115759).  Usage: python3 -I fold4_min.py"""
import sys, time, math
sys.path.insert(0, '.')
from fold4_twin import run, tuples_of, is_sq

have = [(2, 3), (5, 1), (13, 1), (17, 1), (5, 2), (29, 1), (37, 1), (41, 1), (53, 1), (61, 1),
        (73, 1), (89, 1), (97, 1), (101, 1), (109, 1), (113, 1)]

def ok(m, n, c, boxes):
    S = m * m + n * n
    return all(is_sq(2 * S * x * y * c) for b in boxes for x in b[0] for y in b[1])

t0 = time.time()
for (m, n, c) in [(195, 28, 1), (440, 279, 1), (223, 167, 37241), (719, 161, 115759)]:
    lines = list(have)
    A, B, boxes, log = run(m, n, lines)
    print(f'({m},{n}) class {c}: all 16 existing-mask lines (no 64): ok={ok(m, n, c, boxes)}, boxes={len(boxes)}, tuples={sorted(tuples_of(boxes))}')
    if not ok(m, n, c, boxes):
        continue
    # greedy: drop lines from the end while still ok
    i = len(lines) - 1
    while i >= 0:
        trial = lines[:i] + lines[i + 1:]
        _, _, bx, _ = run(m, n, trial)
        if ok(m, n, c, bx):
            lines = trial
        i -= 1
    A, B, boxes, log = run(m, n, lines)
    print(f'  minimal (greedy) lines: {lines}')
    print('  after each line (p^k: |recs4| boxes, |fold| boxes no dedup, tuples):',
          '; '.join(f'{p}^{k}: {r}, {b}, {t}' for p, k, r, b, t in log))
    print(f'  final boxes: {boxes}')
    sys.stdout.flush()
print(f'# time {time.time() - t0:.1f} s')
