"""L2: what the box of exc_search.c covers, measured by the centre root. Written by an AI model; not read by a person.
Experiment, not counted; nothing here changes the census.

For the pair (m : n, U : V) of exc_search.c the square is b = mV + nU, d = mV - nU, f = nV + mU, h = nV - mU, centre
root e = c w (c^2 = m^2 + n^2, 2 w^2 = U^2 + V^2), and it is primitive: an odd prime dividing b, d, f, h divides
mV and nU, and then f = nV + mU (mod p) is not 0 (b, d, f, h are odd, as m, n have opposite parities and U, V are
odd). The script checks both facts on every pair of a small box, then counts, for the box X x Y:
  - the pairs with e above 10^9 (seven.c's range) and above 10^14 (Chaffin's centre root), exactly;
  - the largest E such that every pair of the family with e <= E is in the box (the box is complete up to E).
usage: exc_coverage.py X Y"""
import sys, math, bisect

def triples(H):
    """primitive Pythagorean triples (a, b, c) with c <= H, a odd."""
    out = []
    for p in range(2, math.isqrt(H) + 1):
        for q in range(1, p):
            if (p - q) % 2 and math.gcd(p, q) == 1 and p*p + q*q <= H:
                out.append((p*p - q*q, 2*p*q, p*p + q*q))
    return out

def lists(X, Y):
    A = [(max(a, b), min(a, b), c) for a, b, c in triples(2 * X) if max(a, b) <= X]
    B = [(a + b, abs(a - b), c) for a, b, c in triples(2 * Y) if a + b <= Y]
    return A, B

def check_small():
    A, B = lists(300, 300)
    for (m, n, c) in A:
        for (U, V, w) in B:
            b, d, f, h = m*V + n*U, m*V - n*U, n*V + m*U, n*V - m*U
            e = c * w
            assert 2 * e * e == (m*m + n*n) * (U*U + V*V)
            assert b*b + h*h == 2*e*e and d*d + f*f == 2*e*e          # the two lines through the centre
            assert math.gcd(math.gcd(b, d), math.gcd(f, h)) == 1
    return len(A) * len(B)

def main(X, Y):
    k = check_small()
    print('check: on the box 300 x 300 (%d pairs, the trivial ones left out) e = c w, b^2 + h^2 = d^2 + f^2 = 2 e^2, '
          'and gcd(b, d, f, h) = 1' % k)
    A, B = lists(X, Y)
    cs = sorted(c for (_, _, c) in A); na, nb = len(A) + 1, len(B) + 1       # + the trivial (1, 0) and (1, 1)
    print('box X=%d Y=%d: ratios=%d t=%d pairs=%d (with the trivial ones)' % (X, Y, na, nb, na * nb))
    for T in (10**9, 10**14):
        cnt = 0
        for (_, _, w) in B:
            cnt += len(cs) - bisect.bisect_right(cs, T // w)                  # c w > T  <=>  c > floor(T / w)
        print('  nontrivial pairs with centre root e = c w > %s: %d (%.3g of the nontrivial pairs)' % (
            '10^%d' % round(math.log10(T)), cnt, cnt / (len(A) * len(B))))
    print('  largest e in the box: %d' % (max(cs) * max(w for (_, _, w) in B)))
    # complete up to E: the least e of a nontrivial pair outside the box, minus 1
    cmin = min(c for (_, _, c) in A); wmin = min(w for (_, _, w) in B)
    big = [c for (a, b, c) in triples(4 * X + 4) if max(a, b) > X]
    bigw = [c for (a, b, c) in triples(4 * Y + 4) if a + b > Y]
    E = min(min(big) * wmin, min(bigw) * cmin) - 1
    print('  every nontrivial pair of the family with e <= %d is in the box (least c outside: %d, least w outside: %d; '
          'least c, w inside: %d, %d)' % (E, min(big), min(bigw), cmin, wmin))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
