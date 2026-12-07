# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REV-L: Lemma F1. For random coprime ratios (odd-odd and opposite parity) with N not a square:
# E'(Q)_tors from PARI elltors; check no point of order 4, and c = (1, 2b, 2b) is not the Kummer image of a 2-torsion point.
import sys, random, math, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def core(x):
    x = pari(x); s = -1 if x < 0 else 1
    return s * int(pari.core(abs(int(pari.numerator(x))) * int(pari.denominator(x))))
rng = random.Random(int(sys.argv[1])); per = int(sys.argv[2]); out = open(sys.argv[3], 'w')
from collections import Counter
st = Counter(); got = {'odd': 0, 'op': 0}
while min(got.values()) < per:
    m = rng.randrange(3, 5000); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1: continue
    tag = 'odd' if (m - n) % 2 == 0 else 'op'
    if got[tag] >= per: continue
    b = m*m + n*n; N = b // 2 if tag == 'odd' else b
    if math.isqrt(N)**2 == N: continue
    got[tag] += 1
    e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    E = pari.ellinit([0, -sum(e), 0, e[0]*e[1] + e[0]*e[2] + e[1]*e[2], -e[0]*e[1]*e[2]])
    T = pari.elltors(E); struct = tuple(int(x) for x in T[1])
    c = (1, core(2*b), core(2*b))
    imgs = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        comp = [None]*3; comp[j] = core(e[i]-e[j]); comp[k] = core(e[i]-e[k]); comp[i] = core((e[i]-e[j])*(e[i]-e[k]))
        imgs.append(tuple(comp))
    has4 = any(s % 4 == 0 for s in struct)
    c_tors = c in imgs or c == (1, 1, 1)
    st[(tag, struct, has4, c_tors)] += 1
    out.write(json.dumps({'m': m, 'n': n, 'tag': tag, 'tors': struct, 'order4': has4, 'c_in_tors_image': c_tors}) + '\n')
for k, v in sorted(st.items()): print(k, v)
