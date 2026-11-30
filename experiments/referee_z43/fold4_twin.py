"""Written by an AI model (z43), not read by a person.

A Python twin of the Lean four-class checker of MagicSquareOfSquares/CoverDescent.lean
(candA, candB, sMask, gMask, formsOk, rec4, recs4, step4, line4, foldl), written by z43 from the Lean
source (lines 627-672, 2456-2650), not from any repository script.  Purpose: test Format A of
LOCAL_STEP_SPEC.md section 6 -- does a fold of lines (p, k) at moduli M = p^k that are small enough
for bit masks leave only boxes in which every (d0, d8) has 2*S*d0*d8 a perfect square?

Semantics mirrored exactly (Lean order, no dedup in step4, dedupL in recs4):
  recs4 m n M p : boxes rec4(u, v) over u, v in range(M), not (p | u and p | v), formsOk(u, v)
  formsOk       : nrm(P0), nrm(P8), nrm(PL), nrm(PU) are squares mod M
  rec4          : (A | d*P0 is a Gaussian square mod M, A | .. P8, B | .. PL, B | .. PU)
  step4         : all nonempty pairwise intersections, in order, no dedup
Usage: python3 -I fold4_twin.py
"""
import itertools, math, sys, time


def primes_of(x):
    ps, d = [], 2
    while d * d <= x:
        if x % d == 0:
            ps.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        ps.append(x)
    return ps


def prods(ps):  # Lean `prods`: prods [] = [1]; prods (p::ps) = prods ps ++ map (p*) (prods ps)
    if not ps:
        return [1]
    r = prods(ps[1:])
    return r + [ps[0] * x for x in r]


def keep8(p):
    return p == 2 or p % 8 in (1, 7)


def cand(m, n, ps, which):
    tgt = 2 * m * n if which == 'A' else 2 * (m + n) * (m - n)
    return prods([p for p in ps if keep8(p) and tgt % p == 0])


def masks(M):
    sq = set((r * r) % M for r in range(M))
    gs = set((((a * a - b * b) % M), (2 * a * b) % M) for a in range(M) for b in range(M))
    return sq, gs


def forms(m, n, u, v):
    P0 = (m * v, n * u)
    P8 = (n * v, m * u)
    PL = ((m + n) * (u - v), (m - n) * (u + v))
    PU = ((m - n) * (u - v), (m + n) * (u + v))
    return P0, P8, PL, PU


def recs4(m, n, M, p, A, B, sq, gs):
    out = []
    seen = set()
    for u in range(M):
        for v in range(M):
            if u % p == 0 and v % p == 0:
                continue
            Fs = forms(m, n, u, v)
            if not all(((x * x + y * y) % M) in sq for (x, y) in Fs):
                continue
            box = []
            for (x, y), L in zip(Fs, (A, A, B, B)):
                box.append(tuple(d for d in L if ((d * x) % M, (d * y) % M) in gs))
            box = tuple(box)
            if box not in seen:
                seen.add(box)
                out.append(box)
    return out


def step4(boxes, rs, dedup=False):
    out = []
    seen = set()
    for b in boxes:
        for r in rs:
            c = tuple(tuple(x for x in b[i] if x in r[i]) for i in range(4))
            if all(c[i] for i in range(4)):
                if dedup:
                    if c in seen:
                        continue
                    seen.add(c)
                out.append(c)
    return out


def is_sq(x):
    return x >= 0 and math.isqrt(x) ** 2 == x


def boxes_ok(boxes, S):
    return all(is_sq(2 * S * x * y) for b in boxes for x in b[0] for y in b[1])


def tuples_of(boxes):
    s = set()
    for b in boxes:
        s.update(itertools.product(*b))
    return s


def run(m, n, lines, dedup=False, verbose=True, cache={}):
    S = m * m + n * n
    ps = primes_of(2 * m * n * (m - n) * (m + n))
    A, B = cand(m, n, ps, 'A'), cand(m, n, ps, 'B')
    boxes = [(tuple(A), tuple(A), tuple(B), tuple(B))]
    log = []
    for (p, k) in lines:
        M = p ** k
        key = (m, n, M)
        if key not in cache:
            sq, gs = masks(M)
            cache[key] = recs4(m, n, M, p, A, B, sq, gs)
        rs = cache[key]
        boxes = step4(boxes, rs, dedup)
        log.append((p, k, len(rs), len(boxes), len(tuples_of(boxes))))
    return A, B, boxes, log


if __name__ == '__main__':
    print(__doc__.splitlines()[0])
    t0 = time.time()
    # the moduli with masks in CoverDescentTable.masks, and 64 (sq64, gs64 in CoverDescent.lean)
    have = [(2, 3), (5, 1), (13, 1), (17, 1), (5, 2), (29, 1), (37, 1), (41, 1), (53, 1), (61, 1),
            (73, 1), (89, 1), (97, 1), (101, 1), (109, 1), (113, 1), (2, 6)]
    for (m, n) in [(195, 28), (440, 279), (223, 167), (719, 161)]:
        S = m * m + n * n
        A, B, boxes, log = run(m, n, have, dedup=True)
        print(f'({m},{n}) S={S} candA={list(A)} candB={list(B)} tuples={len(A)**2*len(B)**2}')
        print('  existing-mask lines (dedup boxes):', ' '.join(f'{p}^{k}:{t}' for p, k, _, _, t in log))
        print('  boxes left', len(boxes), 'tuples left', len(tuples_of(boxes)),
              ' all (d0,d8) with 2S*d0*d8 square:', boxes_ok(boxes, S))
        sys.stdout.flush()
    print(f'# time {time.time() - t0:.1f} s')
