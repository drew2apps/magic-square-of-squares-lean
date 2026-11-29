"""Written by an AI model, not read by a person.

search3.py -- exact search for 3x3 magic squares of squares whose centre root e is built from three Gaussian
"blocks" (Gaussian primes, or pairwise coprime Gaussian integers), all supports and all signs at once.

For e = prod N(xi_i)^{k_i} the deviations x (e^2 - x and e^2 + x both squares) attached to the blocks are
x = |Im(G^2)|, G = prod xi_i^{k_i + a_i} conj(xi_i)^{k_i - a_i}, |a_i| <= k_i (for Gaussian primes xi_i this is the
complete set of such x).  A magic square of nine squares with centre e^2 is a pair a, b of deviations with a + b and
a - b deviations as well; every support and every sign pattern of NINE_THREE_PRIMES.md is a special case.

Parts (all integer arithmetic, deterministic):
 A  control, two primes: e = p^k q^l <= LIMA, all pairs of lines, count of square entries (isqrt).  Expected from
    the repository's search (sunit_theorem/seven.c): 7 squares exactly when e is a multiple of 425.
 B  three primes, exponents (1,1,1), primes <= B1: "three full lines through the centre" (7 squares: x + y = z or
    x + y = 2z among the signed deviations), then the fourth line (8 or 9 squares).
 C  the same with exponents (2,1,1), (1,2,1), (1,1,2), primes <= B2.
 D  full count of square entries (two full lines plus halves, isqrt) for (1,1,1) and (2,1,1) with primes <= B3.
    Expected: (1,1,1): at most 6 squares for e <= 10^9; (2,1,1): 7 squares exactly for e = 425 r.
 E  three pairwise coprime primitive Gaussian integers of norm <= NB (norms need not be prime), exponents (1,1,1):
    three full lines, then the fourth.

Run from the repository root:
  python3 -I experiments/research-pairing/nine_three_primes/search3.py [B1 B2 B3 NB LIMA]
"""
import sys, itertools
from math import isqrt, gcd

args = [int(x) for x in sys.argv[1:]]
B1, B2, B3, NB, LIMA = (args + [3000, 700, 250, 800, 2000000][len(args):])[:5]
ok = True

def primes1mod4(B):
    s = bytearray([1]) * (B + 1); s[0:2] = b'\0\0'
    for i in range(2, isqrt(B) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [p for p in range(5, B + 1, 4) if s[p]]

def two_squares(p):
    for u in range(1, isqrt(p) + 1):
        v2 = p - u * u; v = isqrt(v2)
        if v * v == v2 and v < u: return (u, v)

def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def conj(a): return (a[0], -a[1])
def cpow(a, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, a)
    return r

def block(xi, k):
    """the 2k+1 Gaussian integers xi^(k+a) conj(xi)^(k-a), a = -k..k"""
    return [mul(cpow(xi, k + a), cpow(conj(xi), k - a)) for a in range(-k, k + 1)]

def deviations(blocks):
    """sorted list of distinct positive deviations |Im(G^2)|"""
    out = set()
    for g in itertools.product(*blocks):
        G = (1, 0)
        for h in g: G = mul(G, h)
        x = abs(2 * G[0] * G[1])
        if x: out.add(x)
    return sorted(out)

def is_sq(n):
    if n < 0: return False
    r = isqrt(n); return r * r == n

def three_lines(D):
    """all (x, y, z, kind): signed x, y in +-D, z in D, x + y = z (kind 'add') or x + y = 2 z (kind 'ap')"""
    S = set(D); S2 = set(2 * x for x in D)
    hits = []
    n = len(D)
    for i in range(n):
        xi = D[i]
        for j in range(i + 1, n):
            yj = D[j]
            s = xi + yj; d = yj - xi
            if s in S: hits.append((xi, yj, s, 'add'))
            if d in S: hits.append((-xi, yj, d, 'add'))
            if s in S2: hits.append((xi, yj, s // 2, 'ap'))
            if d in S2: hits.append((-xi, yj, d // 2, 'ap'))
    return hits

def fast_has_three_lines(D, S, S2):
    n = len(D)
    for i in range(n):
        xi = D[i]
        for j in range(i + 1, n):
            yj = D[j]
            s = xi + yj; d = yj - xi
            if s in S or d in S or s in S2 or d in S2: return True
    return False

def fourth_line(e, hit):
    """for a three-line hit return the best number of square entries (7, 8 or 9) over the completions"""
    x, y, z, kind = hit
    E = e * e
    if kind == 'add':   # x + y = z : roles (a,b,c)=(x,y,z), fourth d = x - y; also (a,b,d)=(z,y,x), c = z + y; (z,x,y), c = z + x
        cands = [x - y, z + y, z + x]
    else:               # x + y = 2z : (c,d,a) = (x,y,z), b = (x - y)/2
        cands = [(x - y) // 2]
    best = 7
    for w in cands:
        best = max(best, 7 + is_sq(E - w) + is_sq(E + w))
    return best

def full_count(e, D):
    """max number of square entries over all magic squares with centre e^2 having two full lines through the centre
    taken from D; returns (best, example)"""
    E = e * e; best = 5; ex = None
    Ds = D
    for i in range(len(Ds)):
        for j in range(len(Ds)):
            if i == j: continue
            x = Ds[i]
            for y in (Ds[j], -Ds[j]):
                # diagonals a = x, b = y (i < j only): c = x + y, d = x - y
                if i < j and y > 0:
                    for (c, d) in ((x + y, x - y),):
                        n = 5 + is_sq(E - c) + is_sq(E + c) + is_sq(E - d) + is_sq(E + d)
                        if n > best: best, ex = n, ('a,b', x, y)
                # diagonal a = x, middle line c = y: b = y - x, d = 2x - y
                b = y - x; d = 2 * x - y
                n = 5 + is_sq(E - b) + is_sq(E + b) + is_sq(E - d) + is_sq(E + d)
                if n > best: best, ex = n, ('a,c', x, y)
                # middle lines c = x, d = y (i < j): a = (x + y)/2, b = (x - y)/2
                if i < j and (x + y) % 2 == 0:
                    a = (x + y) // 2; b = (x - y) // 2
                    n = 5 + is_sq(E - a) + is_sq(E + a) + is_sq(E - b) + is_sq(E + b)
                    if n > best: best, ex = n, ('c,d', x, y)
    return best, ex

print("# search3.py B1=%d B2=%d B3=%d NB=%d LIMA=%d" % (B1, B2, B3, NB, LIMA))

# ---------- A: two-prime control
P = primes1mod4(max(B1, B2, B3, 2000))
xi = {p: two_squares(p) for p in P}
nA = 0; sevenA = []; histA = {}
for i, p in enumerate(P):
    if p * P[0] > LIMA and p > P[0]: break
    for q in P[i + 1:]:
        if p * q > LIMA: break
        k = 1
        while p ** k * q <= LIMA:
            l = 1
            while p ** k * q ** l <= LIMA:
                e = p ** k * q ** l
                D = deviations([block(xi[p], k), block(xi[q], l)])
                assert len(D) == ((2 * k + 1) * (2 * l + 1) - 1) // 2
                for x in D: assert is_sq(e * e - x) and is_sq(e * e + x)
                best, ex = full_count(e, D)
                nA += 1; histA[best] = histA.get(best, 0) + 1
                if best >= 7: sevenA.append((e, best))
                l += 1
            k += 1
sevenA.sort()
print("A two primes: centre roots p^k q^l <= %d tested: %d; best number of squares: %s" % (LIMA, nA, dict(sorted(histA.items()))))
print("A roots with >= 7 squares:", sevenA)
if any(e % 425 for e, b in sevenA) or (LIMA >= 425 and (425, 7) not in sevenA) or any(b > 7 for e, b in sevenA): ok = False
expectA = sorted(425 * 5 ** i * 17 ** j for i in range(12) for j in range(8) if 425 * 5 ** i * 17 ** j <= LIMA)
print("A multiples of 425 of the form 5^i 17^j in range:", expectA)
if [e for e, b in sevenA] != expectA: ok = False

# ---------- B: (1,1,1), primes
def run_triples(Plist, kvec, label):
    global ok
    n = 0; hits = []; nover = 0
    blk = {}
    for k in set(kvec):
        for p in Plist: blk[(p, k)] = block(xi[p], k)
    nd = 1
    for k in kvec: nd *= 2 * k + 1
    nd = (nd - 1) // 2
    L = len(Plist)
    # ordered choice matters only when exponents differ
    def gen():
        if len(set(kvec)) == 1:
            for t in itertools.combinations(Plist, 3): yield t
        else:
            # exactly one exponent differs: put it first
            for p in Plist:
                for q, r in itertools.combinations([x for x in Plist if x != p], 2): yield (p, q, r)
    ks = kvec if len(set(kvec)) == 1 else tuple(sorted(kvec, key=lambda x: -(x != min(kvec))))
    for (p, q, r) in gen():
        b1 = blk[(p, ks[0])]; b2 = blk[(q, ks[1])]; b3 = blk[(r, ks[2])]
        D = set()
        for g1 in b1:
            for g2 in b2:
                a0 = g1[0] * g2[0] - g1[1] * g2[1]; a1 = g1[0] * g2[1] + g1[1] * g2[0]
                for g3 in b3:
                    re = a0 * g3[0] - a1 * g3[1]; im = a0 * g3[1] + a1 * g3[0]
                    x = 2 * re * im
                    if x > 0: D.add(x)
                    elif x < 0: D.add(-x)
        if len(D) != nd: ok = False; print("unexpected number of deviations", p, q, r, len(D))
        Dl = sorted(D); S2 = set(2 * x for x in Dl)
        e = p ** ks[0] * q ** ks[1] * r ** ks[2]
        n += 1
        if e > 10 ** 9: nover += 1
        if fast_has_three_lines(Dl, D, S2):
            for h in three_lines(Dl): hits.append((e, (p, q, r), h, fourth_line(e, h)))
    print("%s exponents %s: triples tested %d (of which centre root > 10^9: %d), deviations per triple %d, "
          "three-full-line configurations (7 squares): %d" % (label, ks, n, nover, nd, len(hits)))
    for h in hits[:20]: print("   hit", h)
    return n, hits

PB = [p for p in P if p <= B1]
nB, hitsB = run_triples(PB, (1, 1, 1), "B primes <= %d," % B1)
PC = [p for p in P if p <= B2]
nC, hitsC = run_triples(PC, (2, 1, 1), "C primes <= %d," % B2)

# ---------- D: full count for small primes
PD = [p for p in P if p <= B3]
hist = {}; nD = 0; seven = []
for (p, q, r) in itertools.combinations(PD, 3):
    e = p * q * r
    D = deviations([block(xi[p], 1), block(xi[q], 1), block(xi[r], 1)])
    best, ex = full_count(e, D); nD += 1; hist[best] = hist.get(best, 0) + 1
    if best >= 7: seven.append((e, best, ex))
print("D (1,1,1), primes <= %d: %d triples, best number of squares: %s; >= 7: %s" % (B3, nD, dict(sorted(hist.items())), seven))
if any(e <= 10 ** 9 for e, b, ex in seven): ok = False
hist = {}; nD2 = 0; seven2 = []
PD2 = [p for p in P if p <= min(B3, 110)]
for p in PD2:
    for q, r in itertools.combinations([x for x in PD2 if x != p], 2):
        e = p * p * q * r
        D = deviations([block(xi[p], 2), block(xi[q], 1), block(xi[r], 1)])
        best, ex = full_count(e, D); nD2 += 1; hist[best] = hist.get(best, 0) + 1
        if best >= 7: seven2.append((e, best))
seven2.sort()
print("D (2,1,1), primes <= %d: %d triples, best number of squares: %s" % (min(B3, 110), nD2, dict(sorted(hist.items()))))
print("D (2,1,1) roots with >= 7 squares:", seven2)
exp2 = sorted(425 * r for r in PD2 if r not in (5, 17))
print("D expected (multiples 425 r):", exp2)
if [e for e, b in seven2] != exp2 or any(b > 7 for e, b in seven2): ok = False

# ---------- E: general blocks
els = []
for u in range(2, isqrt(NB) + 1):
    for v in range(1, u):
        if (u + v) % 2 == 1 and gcd(u, v) == 1 and u * u + v * v <= NB: els.append((u * u + v * v, (u, v)))
els.sort()
nE = 0; hitsE = []; noverE = 0
blkE = [block(x, 1) for (N, x) in els]
for i in range(len(els)):
    Ni = els[i][0]
    for j in range(i + 1, len(els)):
        Nj = els[j][0]
        if gcd(Ni, Nj) != 1: continue
        pre = [mul(g1, g2) for g1 in blkE[i] for g2 in blkE[j]]
        for l in range(j + 1, len(els)):
            Nl = els[l][0]
            if gcd(Ni * Nj, Nl) != 1: continue
            D = set()
            for a in pre:
                for g3 in blkE[l]:
                    x = 2 * (a[0] * g3[0] - a[1] * g3[1]) * (a[0] * g3[1] + a[1] * g3[0])
                    if x: D.add(abs(x))
            nE += 1
            e = Ni * Nj * Nl
            if e > 10 ** 9: noverE += 1
            Dl = sorted(D); S2 = set(2 * x for x in Dl)
            if fast_has_three_lines(Dl, D, S2):
                for h in three_lines(Dl): hitsE.append((e, (els[i][1], els[j][1], els[l][1]), h, fourth_line(e, h)))
print("E blocks: %d primitive Gaussian integers of norm <= %d (up to units and conjugation); triples with pairwise "
      "coprime norms tested: %d (centre root > 10^9: %d); three-full-line configurations: %d"
      % (len(els), NB, nE, noverE, len(hitsE)))
for h in hitsE[:20]: print("   hit", h)
nine = [h for h in hitsB + hitsC + hitsE if h[3] == 9]
eight = [h for h in hitsB + hitsC + hitsE if h[3] == 8]
print("nine-square solutions found: %d; eight-square configurations found: %d" % (len(nine), len(eight)))
print("# matches" if ok else "# DIFFERS")
