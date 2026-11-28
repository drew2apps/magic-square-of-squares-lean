"""L2: an independent brute force of exc_search.c on a small box. Written by an AI model; not read by a person.
Experiment, not counted; nothing here changes the census.

It does not use the parametrisation: it lists every coprime m > n >= 0 with m, n <= X and m^2 + n^2 a square, and every
coprime U >= V >= 1 with U <= Y and U^2 + V^2 twice a square, by an exact integer square root, and tests the four
forms of exc_search.c with math.isqrt (exact integers, no filters). It prints the same three lines as exc_search.c
(with K = 1), then how many pairs have 0, 1, 2, 3, 4 of the four forms square, and with which pattern.
usage: exc_brute.py X Y"""
import sys, math
from collections import Counter

def sq(v):
    r = math.isqrt(v); return r * r == v

def main(X, Y):
    A = [(m, n) for m in range(1, X + 1) for n in range(0, m) if math.gcd(m, n) == 1 and sq(m*m + n*n)]
    B = [(U, V) for U in range(1, Y + 1) for V in range(1, U + 1) if math.gcd(U, V) == 1 and (U*U + V*V) % 2 == 0 and sq((U*U + V*V) // 2)]
    hits = deg = 0; near = [0] * 4; nearnd = [0] * 4; pat = Counter(); out = []
    for (U, V) in B:
        for (m, n) in A:
            e = math.isqrt((m*m + n*n) * (U*U + V*V) // 2)
            assert 2 * e * e == (m*m + n*n) * (U*U + V*V)
            q = 2 * m * n * U * V
            s = (sq(m*m*V*V + n*n*U*U), sq(n*n*V*V + m*m*U*U), sq(e*e - q), sq(e*e + q))
            pat[s] += 1
            d = (U, V) == (1, 1) or n == 0
            if sum(s) == 4:
                hits += 1; deg += d
                if not d: out.append('HIT m=%d n=%d U=%d V=%d' % (m, n, U, V))
            elif sum(s) == 3:
                i = s.index(False); near[i] += 1; nearnd[i] += not d
    print('X=%d Y=%d part=0/1 ratios=%d t=%d (of the part: %d) pairs=%d' % (X, Y, len(A), len(B), len(B), len(A) * len(B)))
    for l in out: print(l)
    print('hits=%d degenerate=%d nondegenerate=%d' % (hits, deg, hits - deg))
    print('near misses (three of four squares; the non-square form): F0=%d F8=%d L=%d U=%d | nondegenerate: F0=%d F8=%d L=%d U=%d' % (*near, *nearnd))
    for k in range(5):
        print('pairs with %d of (F0, F8, L, U) square: %d' % (k, sum(c for s, c in pat.items() if sum(s) == k)),
              ' '.join('%s:%d' % (''.join('1' if b else '0' for b in s), c) for s, c in sorted(pat.items()) if sum(s) == k))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
