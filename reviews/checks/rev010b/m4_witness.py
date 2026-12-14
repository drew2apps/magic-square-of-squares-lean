# Written with Claude (an AI model). rev010_B: coordinator item (a). M4-H's witness tuples in the coordinates of (3').
# Mapping (derived by hand, checked at tau = 2+i): ratio (m, n) = (s2, s1), (u, v) = (t1+t2, t1-t2):
#   gamma0 = i conj(Z3), gamma8 = conj(Z4), gammaL = -2i Z2, gammaU = 2i Z1, gamma4 = -2 conj(tau^2) conj(Z5)
#   => (d0, d8, dL, dU; d4) = (2 d3, d4, d2, d1; 2 d5).
# M4 witnesses (2,1,1,7; 2) and (2,1,14,2; 1) are my (d1..d5) = (7,1,1,1,1) and (2,14,1,1,2): law B holds (d3 d4 = 1),
# law A (d1 d2 = core|ab|) fails unless core|ab| = 7.
# Test: family-shaped tau = (s+1) + i s, s = 1 + N k, N = 2 M_P (M4 section 2) with small P; at which primes
# l <= B is the witness tuple OUTSIDE the exact local image (own code mydesc.local_image)?
import sys, json, math
sys.path.insert(0, '.')
import mydesc
pari = mydesc.pari
def M(P):
    m = 2**3 * 5**3 * 7**2
    for p in pari.primes(int(pari.primepi(P))):
        p = int(p)
        if 70 % p: m *= p
    return m
def run(r, s, B, wits):
    s1, s2 = r*r - s*s, 2*r*s
    forms = mydesc.fibre_forms(s1, s2, 1, 0)
    kill = {w: [] for w in wits}
    for l in pari.primes(int(pari.primepi(B))):
        l = int(l)
        im, u = mydesc.local_image(l, forms)
        for w in wits:
            if tuple(mydesc.rclass(d, l) for d in w) not in im:
                kill[w].append(l)
    return s1, s2, kill
wits = [(7, 1, 1, 1, 1), (2, 14, 1, 1, 2)]
# control: tau = 2+i (ratio 4:3), the witnesses are its degenerate tuples
print('control 2+i', run(2, 1, 400, wits)[2], flush=True)
B = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
for P in [int(x) for x in sys.argv[1].split(',')]:
    N = 2*M(P)
    for k in range(1, 4):
        s = 1 + N*k; r = s + 1
        s1, s2, kill = run(r, s, B, wits)
        ab = abs((s1 + s2)*(s1 - s2))
        print(json.dumps({'P': P, 'k': k, 'tau': [r, s], 'core|ab| != 7': ab != 7, 'killing primes <= %d' % B:
                          {str(w): kill[w][:12] for w in wits}}), flush=True)
