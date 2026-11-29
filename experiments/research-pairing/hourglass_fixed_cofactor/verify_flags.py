# Written by an AI model, not read by a person.
"""Exact follow-up of the event lines printed by hgm_sweep (A4, B, C0) and a summary of its COUNTERS lines.
Usage (repository root): python3 -I experiments/research-pairing/hourglass_fixed_cofactor/verify_flags.py FILE [FILE ...]
A4 M W1 W2 W3 s2 s3 root : step A, N(prim H) = root^4, gcd(root, M) = 1 -> root must be a prime power q^l, then test
                           Im(sigma^(4l) H) = 0 for both sigma above q.
B  M W1 W2 s q a b h W3 e3 v : step B, N(prim H') = q^v, 4 | v -> l = h + v/4, test the relation exactly.
C0 M x1 x2 : a relation x1 + x2 = x3 between deviations at centre root M (would be a configuration)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgm import *
ev = dict(A4=0, B=0, C0=0); sols = []; tot = {}
ranges = []
for fn in sys.argv[1:]:
    for line in open(fn):
        t = line.split()
        if not t: continue
        if t[0] == 'COUNTERS':
            d = dict(x.split('=') for x in t[1:]); ranges.append((int(d['lo']), int(d['hi'])))
            for k, v in d.items():
                if k in ('lo', 'hi'): continue
                tot[k] = max(tot.get(k, 0), int(v)) if k == 'maxtau' else tot.get(k, 0) + int(v)
        elif t[0] == 'A4':
            ev['A4'] += 1
            M = int(t[1]); W = [(int(t[2]), int(t[3])), (int(t[4]), int(t[5])), (int(t[6]), int(t[7]))]
            s2, s3, root = int(t[8]), int(t[9]), int(t[10])
            H = (W[0][0] + s2*W[1][0] + s3*W[2][0], W[0][1] + s2*W[1][1] + s3*W[2][1])
            l = int(pari.isprimepower(root))
            if l == 0: continue
            q = int(pari.sqrtnint(root, l))
            if q % 4 != 1 or M % q == 0: continue
            for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                if gmul(gpow(sg, 4*l), H)[1] == 0: sols.append(line.strip())
        elif t[0] == 'B':
            ev['B'] += 1
            M = int(t[1]); W1 = (int(t[2]), int(t[3])); W2 = (int(t[4]), int(t[5])); s = int(t[6]); q = int(t[7])
            sg = (int(t[8]), int(t[9])); h = int(t[10]); W3 = (int(t[11]), int(t[12])); e3 = int(t[13]); v = int(t[14])
            n3 = v//4; l = h + n3
            x1 = gmul(W1, gpow(sg, 4*l))[1]; x2 = gmul(W2, gpow(sg, 4*l))[1]; x3 = q**(2*h)*gmul(W3, gpow(sg, 4*n3))[1]
            if x3 != 0 and x1 + s*x2 + e3*x3 == 0: sols.append(line.strip())
        elif t[0] == 'C0':
            ev['C0'] += 1; sols.append(line.strip())
ranges.sort()
contig = all(ranges[i][1] == ranges[i+1][0] for i in range(len(ranges)-1))
print("ranges:", ranges[0][0], "to", ranges[-1][1], "contiguous" if contig else "NOT contiguous", "(", len(ranges), "files )")
for k in ('M', 'tau', 'maxtau', 'pairs0', 'sol0', 'triples', 'fourth', 'pairs', 'cand', 'testsB', 'flagged', 'zero'):
    print(k, tot.get(k))
print("event lines:", ev, " configurations confirmed:", len(sols))
for s in sols: print("SOLUTION", s)
print("# matches" if not sols and contig and tot.get('zero') == 0 else "# DIFFERS")
